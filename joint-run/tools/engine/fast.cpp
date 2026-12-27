// Fast engine for The Addams Family (SNES): a 65816 interpreter that runs only the program. No picture, no sound chip.
// One call = one video frame: NMI handler with the pad, then the main loop until it waits again (or until the frame's cycles are used up: lag).
#include <stdint.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
#define API extern "C" __attribute__((visibility("default")))
typedef uint8_t u8; typedef uint16_t u16; typedef uint32_t u32; typedef int8_t s8;
struct State {               // everything that is saved
  u16 a, x, y, s, d, pc; u8 db, pb, n, v, m, xf, dec, i, z, c, e, waiting;   // z holds "is zero"
  u8 mul_a, apu, apu_first, apu_mode, nmi_on, pad_l, pad_h, wake; u16 mul; int32_t cyc; u32 lagged; u32 frames; u16 dmasz[8]; u8 dmareg[128];
  u8 ram[0x20000];
};
static State S; static u8 *rom; static u32 romn; static int lagf;
static u8 *covmap; static int APUW = 420;
#define R S.ram
static u8 *RP[2048], *WP[2048];   // 8 KB pages; null = hardware registers or nothing
static u8 slow_rd(u32 a);
static inline u8 rd(u32 a) { u8 *p = RP[a >> 13 & 2047]; if (__builtin_expect(p != 0, 1)) return p[a & 0x1fff]; return slow_rd(a); }
static __attribute__((noinline)) u8 slow_rd(u32 a) {
  u32 b = a >> 16, o = a & 0xffff;
  if ((b & 0xfe) == 0x7e) return R[a & 0x1ffff];
  if ((b & 0x40) == 0) { if (o < 0x2000) return R[o]; if (o < 0x6000) {
      switch (o) { case 0x4210: return 0xc2; case 0x4218: return S.pad_l; case 0x4219: return S.pad_h; case 0x4216: return S.mul; case 0x4217: return S.mul >> 8; case 0x4212: return 0;
        case 0x2140: if (S.apu_mode) { S.cyc += APUW; return S.apu; } if (S.apu_first) { S.apu_first = 0; return S.apu; } return 0x55; case 0x2141: return S.apu_mode ? 0xbb : 0; } return 0; } }
  if (o < 0x8000) return 0;
  return rom[((b & 0x7f) << 15 | (o & 0x7fff)) & (romn - 1)];
}
static inline void io_w(u32 o, u8 v) {
  if (o == 0x4202) S.mul_a = v; else if (o == 0x4203) S.mul = S.mul_a * v; else if (o == 0x2140) { if (S.apu_mode) { S.apu = v; if (v == 0xfe && S.pc >= 0xf866 && S.pc <= 0xf870) { S.apu_mode = 0; S.apu_first = 0; } } else if (v == 0xff) { S.apu_mode = 1; S.apu = 0xaa; } else { S.apu = v; S.apu_first = (v == 1 || v == 3); } }
  else if (o == 0x4200) S.nmi_on = v; else if (o >= 0x4300 && o < 0x4380) S.dmareg[o - 0x4300] = v;
  else if (o == 0x420b) for (int c = 0; c < 8; c++) if (v >> c & 1) { u8 *q = S.dmareg + c * 16; u32 n = q[5] | q[6] << 8; if (!n) n = 65536; S.cyc += n * 8 + 24; q[5] = q[6] = 0; }
}
static __attribute__((noinline)) void slow_wr(u32 a, u8 v);
static inline void wr(u32 a, u8 v) { u8 *p = WP[a >> 13 & 2047]; if (__builtin_expect(p != 0, 1)) { p[a & 0x1fff] = v; return; } slow_wr(a, v); }
static __attribute__((noinline)) void slow_wr(u32 a, u8 v) {
  u32 b = a >> 16, o = a & 0xffff;
  if ((b & 0xfe) == 0x7e) { R[a & 0x1ffff] = v; return; }
  if ((b & 0x40) == 0) { if (o < 0x2000) { R[o] = v; return; } if (o < 0x6000) io_w(o, v); }
}
static inline u16 rd16(u32 a) { return rd(a) | rd((a + 1) & 0xffffff) << 8; }
static inline void wr16(u32 a, u16 v) { wr(a, v); wr((a + 1) & 0xffffff, v >> 8); }
static inline u8 z8(u16 a) { return R[a]; }                 // bank 0 below $2000 is all the direct page and stack ever use
static inline u8 b0(u16 a) { return a < 0x2000 ? R[a] : rd(a); }
static inline void w0(u16 a, u8 v) { if (a < 0x2000) R[a] = v; else wr(a, v); }
static inline u16 b016(u16 a) { return b0(a) | b0(a + 1) << 8; }
static inline u8 getp() { return (S.n ? 0x80 : 0) | (S.v ? 0x40 : 0) | (S.m ? 0x20 : 0) | (S.xf ? 0x10 : 0) | (S.dec ? 8 : 0) | (S.i ? 4 : 0) | (S.z ? 2 : 0) | (S.c ? 1 : 0); }
static inline void setp(u8 p) { S.n = p >> 7; S.v = p >> 6 & 1; S.m = p >> 5 & 1; S.xf = p >> 4 & 1; S.dec = p >> 3 & 1; S.i = p >> 2 & 1; S.z = p >> 1 & 1; S.c = p & 1; if (S.xf) { S.x &= 0xff; S.y &= 0xff; } }
static inline void push(u8 v) { w0(S.s, v); S.s--; }
static inline u8 pull() { S.s++; return b0(S.s); }
static inline void push16(u16 v) { push(v >> 8); push(v); }
static inline u16 pull16() { u16 l = pull(); return l | pull() << 8; }
#define CY(n) S.cyc += (n)
template <int M> static inline void nz(u16 v) { if (M) { S.n = v >> 7 & 1; S.z = !(v & 0xff); } else { S.n = v >> 15; S.z = !v; } }
template <int M> static inline u16 load(u32 a) { return M ? rd(a) : rd16(a); }
template <int M> static inline void store(u32 a, u16 v) { if (M) wr(a, v); else wr16(a, v); }
template <int M> static void adc(u16 v) {
  u32 a = M ? S.a & 0xff : S.a, r; const u32 top = M ? 0x80 : 0x8000, lim = M ? 0xff : 0xffff; if (M) v &= 0xff;
  if (!S.dec) { r = a + v + S.c; S.v = (~(a ^ v) & (a ^ r) & top) != 0; S.c = r > lim; }
  else { r = 0; u32 c = S.c; for (int s = 0; s < (M ? 8 : 16); s += 4) { u32 d = (a >> s & 15) + (v >> s & 15) + c; if (s == (M ? 4 : 12)) S.v = (~(a ^ v) & (a ^ (r | d << s)) & top) != 0; c = d > 9; if (c) d += 6; r |= (d & 15) << s; } S.c = c; }
  r &= lim; if (M) S.a = (S.a & 0xff00) | r; else S.a = r; nz<M>(r);
}
template <int M> static void sbc(u16 v) {
  u32 a = M ? S.a & 0xff : S.a; const u32 top = M ? 0x80 : 0x8000, lim = M ? 0xff : 0xffff; v = ~v & lim; u32 r;
  if (!S.dec) { r = a + v + S.c; S.v = (~(a ^ v) & (a ^ r) & top) != 0; S.c = r > lim; }
  else { r = 0; u32 c = S.c; for (int s = 0; s < (M ? 8 : 16); s += 4) { int d = (int)(a >> s & 15) + (int)(v >> s & 15) + (int)c; if (s == (M ? 4 : 12)) S.v = (~(a ^ v) & (a ^ (r | (u32)d << s)) & top) != 0; c = d > 15; if (!c) d -= 6; r |= (u32)(d & 15) << s; } S.c = c; }
  r &= lim; if (M) S.a = (S.a & 0xff00) | r; else S.a = r; nz<M>(r);
}
template <int M> static inline void cmp(u16 r, u16 v) { if (M) { r &= 0xff; v &= 0xff; } int d = (int)r - (int)v; S.c = d >= 0; nz<M>((u16)d); }
template <int M> static inline void seta(u16 v) { if (M) S.a = (S.a & 0xff00) | (v & 0xff); else S.a = v; nz<M>(v); }
static u32 T1, T2;

#define LOADR u16 rA = S.a, rX = S.x, rY = S.y, rS = S.s; u32 rPC = S.pc; const u8 *code = rom; u16 rD = S.d; u32 rDB = (u32)S.db << 16; int32_t rCY = S.cyc; S.cyc = 0; u32 fN = S.n, fZ = S.z, fC = S.c, fV = S.v, rDEC = S.dec; const int32_t lim = stop > 0 ? stop : 20000000;
#define SAVER (S.a = rA, S.x = rX, S.y = rY, S.s = rS, S.pc = rPC, S.d = rD, S.db = rDB >> 16, S.cyc += rCY, S.n = fN, S.z = fZ, S.c = fC, S.v = fV, S.dec = rDEC)
#define RELOADP (fN = S.n, fZ = S.z, fC = S.c, fV = S.v, rDEC = S.dec, rX = S.x, rY = S.y)
#define SPILLP (S.n = fN, S.z = fZ, S.c = fC, S.v = fV, S.dec = rDEC, S.x = rX, S.y = rY)
#define GETP() (SPILLP, getp())
#define SETP(p) (SPILLP, setp(p), RELOADP)
#define NZ_(M8, V) do { u32 q_ = (V); if (M8) { fN = q_ >> 7 & 1; fZ = !(q_ & 0xff); } else { fN = q_ >> 15 & 1; fZ = !(q_ & 0xffff); } } while (0)
#define SETA_(M8, V) do { u32 w_ = (V); if (M8) rA = (rA & 0xff00) | (w_ & 0xff); else rA = w_; NZ_(M8, w_); } while (0)
#define CMP_(M8, L, V) do { u32 l_ = (L), v_ = (V); if (M8) { l_ &= 0xff; v_ &= 0xff; } else { l_ &= 0xffff; v_ &= 0xffff; } fC = l_ >= v_; NZ_(M8, l_ - v_); } while (0)
#define ADC_(M8, V) do { u16 v_ = (V); if (!rDEC) { u32 a_ = M8 ? rA & 0xff : rA, b_ = M8 ? v_ & 0xff : v_, r_ = a_ + b_ + fC; fV = (~(a_ ^ b_) & (a_ ^ r_) & (M8 ? 0x80 : 0x8000)) != 0; fC = r_ > (M8 ? 0xffu : 0xffffu); SETA_(M8, r_); } else { S.a = rA; S.c = fC; S.dec = 1; adc<M8>(v_); rA = S.a; fC = S.c; fN = S.n; fZ = S.z; fV = S.v; } } while (0)
#define SBC_(M8, V) do { u16 v_ = (V); if (!rDEC) { u32 a_ = M8 ? rA & 0xff : rA, b_ = M8 ? (u8)~v_ : (u16)~v_, r_ = a_ + b_ + fC; fV = (~(a_ ^ b_) & (a_ ^ r_) & (M8 ? 0x80 : 0x8000)) != 0; fC = r_ > (M8 ? 0xffu : 0xffffu); SETA_(M8, r_); } else { S.a = rA; S.c = fC; S.dec = 1; sbc<M8>(v_); rA = S.a; fC = S.c; fN = S.n; fZ = S.z; fV = S.v; } } while (0)
#define PUSH(V) do { R[rS & 0x1fff] = (V); rS--; } while (0)
#define PULL() (rS++, R[rS & 0x1fff])
#define PUSH16(V) do { u32 p_ = (V); PUSH(p_ >> 8); PUSH(p_); } while (0)
#define PULL16() (T1 = PULL(), (u16)(T1 | PULL() << 8))
#define LD_(M8, A) (M8 ? (u16)rd(A) : rd16(A))
#define ST_(M8, A, V) (S.pc = rPC, M8 ? wr(A, V) : wr16(A, V))
// runs until WAI, or until rCY reaches `stop` if stop > 0. Returns 1 if waiting
template <int M, int X> static int core(int32_t stop) {
  const int W = M ? 0 : 8, XW = X ? 0 : 8; LOADR
#define PCX rPC
#define F8() (code[rPC++ & 0x7fff])
#define F16() (T1 = F8(), T1 | F8() << 8)
#define F24() (T2 = F16(), T2 | (u32)F8() << 16)
#define DBA(o) ((rDB + (o)) & 0xffffff)
#define DPX (rD & 0xff ? (CY(6), 0) : 0)
#define A_dp(e) (DPX, e = (u16)(rD + F8()), CY(16))
#define A_dpx(e) (DPX, e = (u16)(rD + F8() + rX), CY(22))
#define A_dpy(e) (DPX, e = (u16)(rD + F8() + rY), CY(22))
#define A_abs(e) (e = DBA(F16()), CY(24))
#define A_absx(e) (e = DBA(F16() + rX), CY(24 + (X ? 0 : 6)))
#define A_absy(e) (e = DBA(F16() + rY), CY(24 + (X ? 0 : 6)))
#define A_long(e) (e = F24(), CY(32))
#define A_longx(e) (e = (F24() + rX) & 0xffffff, CY(32))
#define A_ind(e) (DPX, e = DBA(b016((u16)(rD + F8()))), CY(32))
#define A_indy(e) (DPX, e = DBA(b016((u16)(rD + F8())) + rY), CY(32 + (X ? 0 : 6)))
#define A_xind(e) (DPX, e = DBA(b016((u16)(rD + F8() + rX))), CY(38))
#define A_indl(e) (DPX, T1 = (u16)(rD + F8()), e = b016(T1) | (u32)b0(T1 + 2) << 16, CY(40))
#define A_indly(e) (DPX, T1 = (u16)(rD + F8()), e = ((b016(T1) | (u32)b0(T1 + 2) << 16) + rY) & 0xffffff, CY(40))
#define A_sr(e) (e = (u16)(rS + F8()), CY(22))
#define A_sry(e) (e = DBA(b016((u16)(rS + F8())) + rY), CY(44))
#define GRP(base, OPR) \
    case base + 0x01: A_xind(e); OPR; break; case base + 0x03: A_sr(e); OPR; break; case base + 0x05: A_dp(e); OPR; break; case base + 0x07: A_indl(e); OPR; break; \
    case base + 0x0d: A_abs(e); OPR; break; case base + 0x0f: A_long(e); OPR; break; case base + 0x11: A_indy(e); OPR; break; case base + 0x12: A_ind(e); OPR; break; \
    case base + 0x13: A_sry(e); OPR; break; case base + 0x15: A_dpx(e); OPR; break; case base + 0x17: A_indly(e); OPR; break; case base + 0x19: A_absy(e); OPR; break; \
    case base + 0x1d: A_absx(e); OPR; break; case base + 0x1f: A_longx(e); OPR; break;
#define LDV (CY(8 + W), LD_(M, e))
#define IMMM (M ? (CY(16), (u16)F8()) : (CY(24), (u16)F16()))
#define IMMX (X ? (CY(16), (u16)F8()) : (CY(24), (u16)F16()))
#define BR(cond) { s8 r = (s8)F8(); CY(16); if (cond) { rPC += r; CY(6); } } break
#define RMW(A, EXPR) { A(e); CY(22 + 2 * W); u16 t = LD_(M, e); EXPR; ST_(M, e, t); } break
#define ASLt { fC = t >> (M ? 7 : 15) & 1; t <<= 1; if (M) t &= 0xff; NZ_(M, t); }
#define LSRt { fC = t & 1; t >>= 1; NZ_(M, t); }
#define ROLt { u8 c = fC; fC = t >> (M ? 7 : 15) & 1; t = t << 1 | c; if (M) t &= 0xff; NZ_(M, t); }
#define RORt { u8 c = fC; fC = t & 1; t = t >> 1 | c << (M ? 7 : 15); NZ_(M, t); }
#define INCt { t++; if (M) t &= 0xff; NZ_(M, t); }
#define DECt { t--; if (M) t &= 0xff; NZ_(M, t); }
#define ACC(OPR) { u16 t = M ? rA & 0xff : rA; OPR; if (M) rA = (rA & 0xff00) | t; else rA = t; CY(14); } break
#define XM (X ? 0xff : 0xffff)
#define MODE { SAVER; return 2; }
  for (;;) {
    if (__builtin_expect(S.cyc + rCY >= lim, 0)) { SAVER; return 0; }
    
    u32 e; u8 op = F8();
    switch (op) {
      GRP(0x00, SETA_(M, rA | LDV)) GRP(0x20, SETA_(M, rA & LDV)) GRP(0x40, SETA_(M, rA ^ LDV)) GRP(0x60, ADC_(M, LDV)) GRP(0x80, (CY(8 + W), ST_(M, e, rA))) GRP(0xa0, SETA_(M, LDV)) GRP(0xc0, CMP_(M, rA, LDV)) GRP(0xe0, SBC_(M, LDV))
      case 0x09: SETA_(M, rA | IMMM); break; case 0x29: SETA_(M, rA & IMMM); break; case 0x49: SETA_(M, rA ^ IMMM); break; case 0x69: ADC_(M, IMMM); break;
      case 0xa9: SETA_(M, IMMM); break; case 0xc9: CMP_(M, rA, IMMM); break; case 0xe9: SBC_(M, IMMM); break;
      case 0x89: { u16 v = IMMM; fZ = !((rA & v) & (M ? 0xff : 0xffff)); } break;
#define BITop(A) { A(e); u16 v = LDV; fZ = !((rA & v) & (M ? 0xff : 0xffff)); fN = v >> (M ? 7 : 15) & 1; fV = v >> (M ? 6 : 14) & 1; } break
      case 0x24: BITop(A_dp); case 0x2c: BITop(A_abs); case 0x34: BITop(A_dpx); case 0x3c: BITop(A_absx);
      case 0x04: RMW(A_dp, { fZ = !((t & rA) & (M ? 0xff : 0xffff)); t |= rA; }); case 0x0c: RMW(A_abs, { fZ = !((t & rA) & (M ? 0xff : 0xffff)); t |= rA; });
      case 0x14: RMW(A_dp, { fZ = !((t & rA) & (M ? 0xff : 0xffff)); t &= ~rA; }); case 0x1c: RMW(A_abs, { fZ = !((t & rA) & (M ? 0xff : 0xffff)); t &= ~rA; });
      case 0x06: RMW(A_dp, ASLt); case 0x0e: RMW(A_abs, ASLt); case 0x16: RMW(A_dpx, ASLt); case 0x1e: RMW(A_absx, ASLt); case 0x0a: ACC(ASLt);
      case 0x46: RMW(A_dp, LSRt); case 0x4e: RMW(A_abs, LSRt); case 0x56: RMW(A_dpx, LSRt); case 0x5e: RMW(A_absx, LSRt); case 0x4a: ACC(LSRt);
      case 0x26: RMW(A_dp, ROLt); case 0x2e: RMW(A_abs, ROLt); case 0x36: RMW(A_dpx, ROLt); case 0x3e: RMW(A_absx, ROLt); case 0x2a: ACC(ROLt);
      case 0x66: RMW(A_dp, RORt); case 0x6e: RMW(A_abs, RORt); case 0x76: RMW(A_dpx, RORt); case 0x7e: RMW(A_absx, RORt); case 0x6a: ACC(RORt);
      case 0xe6: RMW(A_dp, INCt); case 0xee: RMW(A_abs, INCt); case 0xf6: RMW(A_dpx, INCt); case 0xfe: RMW(A_absx, INCt); case 0x1a: ACC(INCt);
      case 0xc6: RMW(A_dp, DECt); case 0xce: RMW(A_abs, DECt); case 0xd6: RMW(A_dpx, DECt); case 0xde: RMW(A_absx, DECt); case 0x3a: ACC(DECt);
      case 0x64: A_dp(e); CY(8 + W); ST_(M, e, 0); break; case 0x74: A_dpx(e); CY(8 + W); ST_(M, e, 0); break; case 0x9c: A_abs(e); CY(8 + W); ST_(M, e, 0); break; case 0x9e: A_absx(e); CY(8 + W); ST_(M, e, 0); break;
#define LX(r, A) { A(e); CY(8 + XW); r = LD_(X, e); NZ_(X, r); } break
      case 0xa2: rX = IMMX; NZ_(X, rX); break; case 0xa6: LX(rX, A_dp); case 0xae: LX(rX, A_abs); case 0xb6: LX(rX, A_dpy); case 0xbe: LX(rX, A_absy);
      case 0xa0: rY = IMMX; NZ_(X, rY); break; case 0xa4: LX(rY, A_dp); case 0xac: LX(rY, A_abs); case 0xb4: LX(rY, A_dpx); case 0xbc: LX(rY, A_absx);
      case 0x86: A_dp(e); CY(8 + XW); ST_(X, e, rX); break; case 0x8e: A_abs(e); CY(8 + XW); ST_(X, e, rX); break; case 0x96: A_dpy(e); CY(8 + XW); ST_(X, e, rX); break;
      case 0x84: A_dp(e); CY(8 + XW); ST_(X, e, rY); break; case 0x8c: A_abs(e); CY(8 + XW); ST_(X, e, rY); break; case 0x94: A_dpx(e); CY(8 + XW); ST_(X, e, rY); break;
      case 0xe0: CMP_(X, rX, IMMX); break; case 0xe4: A_dp(e); CY(8 + XW); CMP_(X, rX, LD_(X, e)); break; case 0xec: A_abs(e); CY(8 + XW); CMP_(X, rX, LD_(X, e)); break;
      case 0xc0: CMP_(X, rY, IMMX); break; case 0xc4: A_dp(e); CY(8 + XW); CMP_(X, rY, LD_(X, e)); break; case 0xcc: A_abs(e); CY(8 + XW); CMP_(X, rY, LD_(X, e)); break;
      case 0xe8: rX = (rX + 1) & XM; NZ_(X, rX); CY(14); break; case 0xc8: rY = (rY + 1) & XM; NZ_(X, rY); CY(14); break;
      case 0xca: rX = (rX - 1) & XM; NZ_(X, rX); CY(14); break; case 0x88: rY = (rY - 1) & XM; NZ_(X, rY); CY(14); break;
      case 0xaa: rX = rA & XM; NZ_(X, rX); CY(14); break; case 0xa8: rY = rA & XM; NZ_(X, rY); CY(14); break;
      case 0x8a: SETA_(M, rX); CY(14); break; case 0x98: SETA_(M, rY); CY(14); break; case 0x9b: rY = rX; NZ_(X, rY); CY(14); break; case 0xbb: rX = rY; NZ_(X, rX); CY(14); break;
      case 0x9a: rS = rX; CY(14); break; case 0xba: rX = rS & XM; NZ_(X, rX); CY(14); break; case 0x1b: rS = rA; CY(14); break; case 0x3b: rA = rS; NZ_(0, rA); CY(14); break;
      case 0x5b: rD = rA; NZ_(0, rD); CY(14); break; case 0x7b: rA = rD; NZ_(0, rA); CY(14); break; case 0xeb: rA = rA << 8 | rA >> 8; NZ_(1, rA & 0xff); CY(20); break;
      case 0x18: fC = 0; CY(14); break; case 0x38: fC = 1; CY(14); break; case 0x58: S.i = 0; CY(14); break; case 0x78: S.i = 1; CY(14); break; case 0xb8: fV = 0; CY(14); break; case 0xd8: rDEC = 0; CY(14); break; case 0xf8: rDEC = 1; CY(14); break; case 0xea: CY(14); break;
      case 0x10: BR(!fN); case 0x30: BR(fN); case 0x50: BR(!fV); case 0x70: BR(fV); case 0x80: BR(1); case 0x90: BR(!fC); case 0xb0: BR(fC); case 0xd0: BR(!fZ); case 0xf0: BR(fZ);
      case 0x82: { u16 r = F16(); rPC += r; CY(30); } break; case 0x4c: rPC = F16(); CY(24); break; case 0x5c: { u32 t = F24(); rPC = t; S.pb = t >> 16; CY(32); } break;
      case 0x6c: { u16 t = F16(); rPC = b016(t); CY(40); } break; case 0x7c: { u16 t = F16() + rX; rPC = rd16((u32)S.pb << 16 | t); CY(46); } break; case 0xdc: { u16 t = F16(); rPC = b016(t); S.pb = b0(t + 2); CY(48); } break;
      case 0x20: { u16 t = F16(); PUSH16(rPC - 1); rPC = t; CY(46); } break; case 0xfc: { u16 t = F16() + rX; PUSH16(rPC - 1); rPC = rd16((u32)S.pb << 16 | t); CY(62); } break;
      case 0x22: { u32 t = F24(); PUSH(S.pb); PUSH16(rPC - 1); rPC = t; S.pb = t >> 16; CY(62); } break; case 0x60: rPC = PULL16() + 1; CY(42); break; case 0x6b: rPC = PULL16() + 1; S.pb = PULL(); CY(44); break;
      case 0x40: { u8 p = PULL(); rPC = PULL16(); S.pb = PULL(); SETP(p); CY(52); { SAVER; return 3; } }
      case 0x48: if (!M) PUSH(rA >> 8); PUSH(rA); CY(22 + W); break; case 0xda: if (!X) PUSH(rX >> 8); PUSH(rX); CY(22 + XW); break; case 0x5a: if (!X) PUSH(rY >> 8); PUSH(rY); CY(22 + XW); break;
      case 0x68: { u16 v = PULL(); if (!M) v |= PULL() << 8; SETA_(M, v); CY(28 + W); } break; case 0xfa: { u16 v = PULL(); if (!X) v |= PULL() << 8; rX = v; NZ_(X, v); CY(28 + XW); } break; case 0x7a: { u16 v = PULL(); if (!X) v |= PULL() << 8; rY = v; NZ_(X, v); CY(28 + XW); } break;
      case 0x8b: PUSH(rDB >> 16); CY(22); break; case 0xab: rDB = (u32)PULL() << 16; NZ_(1, rDB >> 16); CY(28); break; case 0x4b: PUSH(S.pb); CY(22); break; case 0x0b: PUSH16(rD); CY(30); break; case 0x2b: rD = PULL16(); NZ_(0, rD); CY(36); break;
      case 0x08: PUSH(GETP()); CY(22); break; case 0x28: SETP(PULL()); CY(28); MODE; case 0xc2: { u8 p = GETP() & ~F8(); SETP(p); CY(22); } MODE; case 0xe2: { u8 p = GETP() | F8(); SETP(p); CY(22); } MODE;
      case 0xf4: PUSH16(F16()); CY(40); break; case 0xd4: { u16 t = rD + F8(); PUSH16(b016(t)); CY(48); } break; case 0x62: { u16 r = F16(); PUSH16(rPC + r); CY(46); } break;
      case 0x54: case 0x44: { u8 db = F8(), sb = F8(); rDB = (u32)db << 16; int d = op == 0x54 ? 1 : -1; u32 n = (u32)rA + 1; for (u32 k = 0; k < n; k++) { wr((u32)db << 16 | rY, rd((u32)sb << 16 | rX)); rX = (rX + d) & XM; rY = (rY + d) & XM; } rA = 0xffff; CY(52 * n); } break;
      case 0xcb: CY(20); S.waiting = 1; SAVER; return 1;
      case 0xfb: { u8 t = fC; fC = S.e; S.e = t; CY(14); } break;
      default: fprintf(stderr, "op %02x at %02x%04x\n", op, S.pb, rPC - 1); { SAVER; return 4; }
    }
  }
}
static int runcpu(int32_t stop) {
  for (;;) { int r = S.m ? (S.xf ? core<1, 1>(stop) : core<1, 0>(stop)) : (S.xf ? core<0, 1>(stop) : core<0, 0>(stop)); if (r != 2) return r; }
}
// master cycles of a frame that the program can use: 262 lines of 1364, minus memory refresh (40 a line)
static int FRAME = 262 * (1364 - 40), dead;
static void nmi() { S.waiting = 0; push(S.pb); push16(S.pc); push(getp()); S.i = 1; S.dec = 0; S.pb = 0; S.pc = rd16(0xffea); CY(48); int r = runcpu(0); if (r != 3) dead = 1; }
API void f_frame(u32 pad) {   // pad: movie columns U D L R Sel Sta Y B X A L R
  S.pad_h = (pad >> 7 & 1) << 7 | (pad >> 6 & 1) << 6 | (pad >> 4 & 1) << 5 | (pad >> 5 & 1) << 4 | (pad & 1) << 3 | (pad >> 1 & 1) << 2 | (pad >> 2 & 1) << 1 | (pad >> 3 & 1);
  S.pad_l = (pad >> 9 & 1) << 7 | (pad >> 8 & 1) << 6 | (pad >> 10 & 1) << 5 | (pad >> 11 & 1) << 4;
  S.cyc = S.waiting ? 0 : S.cyc - FRAME > 0 ? S.cyc - FRAME : 0; S.frames++;
  if (S.nmi_on & 0x80) nmi(); lagf = 0;
  if (dead) return;
  int r = runcpu(FRAME); if (r == 0) { lagf = 1; S.lagged++; } else if (r != 1) dead = 1;
}
static void maps() { for (u32 i = 0; i < 2048; i++) { u32 b = i >> 3, o = (i & 7) << 13; RP[i] = WP[i] = 0; if ((b & 0xfe) == 0x7e) RP[i] = WP[i] = R + ((b & 1) << 16 | o); else if ((b & 0x40) == 0 && o == 0) RP[i] = WP[i] = R; else if (o >= 0x8000) RP[i] = rom + (((b & 0x7f) << 15 | (o & 0x7fff)) & (romn - 1)); } }
API int f_init(const char *path) { FILE *f = fopen(path, "rb"); if (!f) return 0; rom = (u8 *)malloc(1 << 20); romn = fread(rom, 1, 1 << 20, f); fclose(f); maps(); return romn == 1 << 20; }
API u8 *f_ram() { return S.ram; }
API int f_lag() { return lagf; }
API int f_dead() { int d = dead; dead = 0; return d; }
API int f_cyc() { return S.cyc; }
API u32 f_pc() { return S.pc; }
API void f_setcpu(const u32 *r) { S.a = r[0]; S.x = r[1]; S.y = r[2]; S.s = r[3]; S.d = r[4]; S.db = r[5]; setp(r[6]); S.pb = r[7] >> 16; S.pc = r[7]; S.waiting = r[8]; S.nmi_on = 0x81; S.apu_first = 0; S.apu_mode = 0; dead = 0; S.cyc = 0; }
API void f_cover(u8 *m) { covmap = m; }
API u32 f_size() { return sizeof(State); }
API void f_save(void *p) { memcpy(p, &S, sizeof S); }
API void f_load(const void *p) { memcpy(&S, p, sizeof S); dead = 0; }
API void f_apuw(int c) { APUW = c; }
API void f_setframe(int c) { FRAME = c; }
API void f_run(const u16 *p, int n) { for (int i = 0; i < n; i++) f_frame(p[i]); }
