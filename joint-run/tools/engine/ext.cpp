#include <cstddef>
#include "fast.cpp"
#define NF 36
static int nreg = 3; static u32 ro[8] = {0, 0x2000, 0x12000}, rn[8] = {0x1800, 0x2800, 0xc00};
static const u32 HEAD = offsetof(State, ram);
API u32 c_size() { u32 n = HEAD; for (int i = 0; i < nreg; i++) n += rn[i]; return n; }
API void c_regions(const u32 *o, const u32 *n, int c) { nreg = c; for (int i = 0; i < c; i++) ro[i] = o[i], rn[i] = n[i]; }
API void c_save(u8 *p) { memcpy(p, &S, HEAD); p += HEAD; for (int i = 0; i < nreg; i++) { memcpy(p, R + ro[i], rn[i]); p += rn[i]; } }
API void c_load(const u8 *p) { memcpy(&S, p, HEAD); p += HEAD; for (int i = 0; i < nreg; i++) { memcpy(R + ro[i], p, rn[i]); p += rn[i]; } dead = 0; }
static inline int sg16(u32 a) { return (int16_t)(R[a] | R[a + 1] << 8); }
static u32 mix(u32 h, u32 v) { h ^= v; h *= 0x9E3779B1u; return h ^ (h >> 15); }
static int xw[4]; API void c_extra(const int *a) { for (int i = 0; i < 4; i++) xw[i] = a[i]; }
API void c_feat(int32_t *f) {
  f[0] = sg16(0x6e) + sg16(0x9b); f[1] = sg16(0x70) + sg16(0x9d); f[2] = (s8)R[0x7f]; f[3] = (s8)R[0x81]; f[4] = R[0x74]; f[5] = R[0x75]; f[6] = R[0x82]; f[7] = R[0x73];
  f[8] = R[0x8a]; f[9] = R[0x8b]; f[10] = R[0x89]; f[11] = R[0x84]; f[12] = R[0xc3]; f[13] = R[0xc6]; f[14] = sg16(0x6e); f[15] = sg16(0x70);
  u32 h = 1, k = 7; static const u8 key[] = {0x6e,0x6f,0x70,0x71,0x9b,0x9c,0x9d,0x9e,0x7f,0x81,0x74,0x75,0x82,0x80,0x73,0xf2,0x88,0x62,0x6c,0x6d,0x8a,0x8b,0x89,0x02,0x04,0x06,0x08,0x0a,0xc6,0x84,0xc3,0x5e,0x65,0x60};
  for (u8 a : key) h = mix(h, R[a]), k = mix(k ^ 0x1234567, R[a] * 257u); for (int a = 0x0c; a < 0x34; a += 2) k = mix(k, R[a]);
  f[16] = h; f[17] = k; f[18] = R[0xf2]; f[19] = (s8)R[0x80]; f[20] = R[0x62]; f[21] = R[0x5e]; f[22] = R[0x12d]; f[23] = sg16(0x9b); f[24] = sg16(0x9d); f[25] = R[0x60]; f[26] = S.lagged; f[27] = dead;
  int w = R[0x93]; auto tile0 = [&](int px, int py) { int col = px >> 4, row = py >> 4; return (int)R[(0x3000 + (row & 0xff) * w + (row >= 4096 / 16 ? 0 : 0) + col) & 0xffff]; };
  auto tl = [&](int px, int py) { int col = px >> 4, row = py >> 4; if (row >= 0) row &= 255; return (int)R[(0x3000 + row * w + col) & 0xffff]; };
  f[28] = R[0x400 + tl(f[0] + 16, f[1] + 16)]; f[29] = tl(f[0] + 15, f[1] + 31); { auto so = [&](int a, int b) { return R[0x400 + tl(f[0] + a, f[1] + b)] == 2; }; f[30] = (so(3, 24) || so(3, 40) || so(3, 6)) | (so(29, 24) || so(29, 40) || so(29, 6)) << 1; } { int v = (s8)R[0x7f]; if (v < 0) v = -v; f[31] = v < 4 ? R[2 + 2 * v] : 0; f[32] = R[4]; f[33] = R[6]; f[34] = R[8]; f[35] = xw[0] ? R[xw[0]] : R[0xf0]; }
}
API void c_expand(const u8 *parent, const u16 *acts, int n, int k, int32_t *feat) { for (int i = 0; i < n; i++) { c_load(parent); for (int j = 0; j < k; j++) f_frame(acts[i]); c_feat(feat + i * NF); dead = 0; } }
API void c_commit(const u8 *parents, u8 *children, uint64_t stride, const int32_t *lst, int n, int k) { for (int i = 0; i < n; i++) { const int32_t *q = lst + i * 3; c_load(parents + q[1] * stride); for (int j = 0; j < k; j++) f_frame(q[2]); c_save(children + q[0] * stride); } }
// selection for the beam: walk candidates in score order, skip seen states, keep at most `cap` per bucket
#include <vector>
static std::vector<uint64_t> seenT(1 << 22, 0), bk(1 << 18, 0); static std::vector<int> bc(1 << 18, 0); static size_t seenN = 0;
API void c_seen_clear() { std::fill(seenT.begin(), seenT.end(), 0); seenN = 0; }
API int c_select(const int64_t *order, const double *score, const uint64_t *key, const int64_t *bucket, int n, int width, int cap, int32_t *keep) {
  if (seenN > (1 << 21)) c_seen_clear(); std::fill(bk.begin(), bk.end(), 0); int m = 0;
  for (int i = 0; i < n && m < width; i++) { int64_t c = order[i]; if (score[c] <= -1e17) break; uint64_t k = key[c] | 1; size_t h = (k * 0x9E3779B97F4A7C15ull) >> 42; bool dup = false;
    while (seenT[h]) { if (seenT[h] == k) { dup = true; break; } h = (h + 1) & ((1 << 22) - 1); } if (dup) continue;
    if (bucket) { uint64_t b = (uint64_t)bucket[c] * 2 + 1; size_t g = (b * 0x9E3779B97F4A7C15ull) >> 46; while (bk[g] && bk[g] != b) g = (g + 1) & ((1 << 18) - 1); if (!bk[g]) { bk[g] = b; bc[g] = 0; } if (bc[g] >= cap) continue; bc[g]++; }
    seenT[h] = k; seenN++; keep[m++] = (int32_t)c; }
  return m; }
// how long would the reference run still need from here? best over its frames of: frames left + distance in frames + mismatch
API void c_ref(const int32_t *ref, int T, const int32_t *f, int n, float vx, float vy, float wv, float wf, float *out, int32_t *at) {
#pragma GCC ivdep
  for (int i = 0; i < n; i++) { const int32_t *q = f + i * NF; float b = 1e9f; int bj = 0; float x = q[0], y = q[1], v = q[2], w = q[3]; int fc = q[7] != 0, in = q[28] == 2, st = q[4];
    for (int j = 0; j < T; j++) { const int32_t *r = ref + j * 8; float dx = x - r[0], dy = y - r[1]; if (dx < 0) dx = -dx; if (dy < 0) dy = -dy; float dv = v - r[2], dw = w - r[3]; if (dv < 0) dv = -dv; if (dw < 0) dw = -dw;
      float c = (T - j) + (dx * vx > dy * vy ? dx * vx : dy * vy) + wv * dv + 0.3f * wv * dw + (fc != r[4] ? wf : 0) + (in != r[5] ? 3 : 0) + (st != r[6] ? 0.5f * wf : 0); if (c < b) b = c, bj = j; }
    out[i] = b; at[i] = bj; } }
