// Headless frontend for the libsnes (bsnes v087) of BizHawk 2.2.1, driven the way LibsnesCore.cs drives it:
// one movie line = one CMD_run = up to the next scanline 225 (240 with overscan); a frame is a lag frame if no joypad register was read in it.
#include "snes/snes.hpp"
#include "target-libsnes/libsnes.hpp"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define API extern "C" __attribute__((visibility("default")))
extern "C" { void *alloc_sealed(size_t n) { return calloc(1, n + 64); } void *alloc_invisible(size_t n) { return calloc(1, n + 64); } void *alloc_plain(size_t n) { return calloc(1, n + 64); } void _debug_puts(const char *) {} }

// buttons in the order of the movie's log: U D L R Select Start Y B X A L R
static const int order[12] = {7, 6, 4, 5, 0, 1, 2, 3, 9, 8, 10, 11};   // shift register position (B Y Sel Sta U D L R A X L R) -> movie column
static uint32_t pad; static bool lag; static int lags; static uint32_t shot[512 * 480]; static int sw, sh; static int polls;
static int16_t input_state(unsigned port, unsigned, unsigned, unsigned id) { if (port || id >= 12) return 0; polls++; return pad >> order[id] & 1; }
static void input_notify(int index) { if (index >= 0x4000) lag = false; }
static void input_poll() {}
static bool want;
static void video(const uint32_t *d, unsigned w, unsigned h) { sw = w; sh = h; if (want) for (unsigned y = 0; y < h; y++) memcpy(shot + y * w, d + y * 1024, w * 4); }
static int16_t snd[1 << 16]; static int sndn; static bool wantsnd;
static void audio(uint16_t l, uint16_t r) { if (wantsnd && sndn < (1 << 15)) { snd[sndn * 2] = l; snd[sndn * 2 + 1] = r; sndn++; } }
static const char *path_request(int, const char *) { return ""; }
static void *sharedAlloc(const char *, size_t n) { return calloc(1, n + 64); }
static void sharedFree(void *p) { free(p); }
void pwrap_init() {
  snes_set_video_refresh(video); snes_set_audio_sample(audio); snes_set_input_poll(input_poll); snes_set_input_state(input_state);
  snes_set_input_notify(input_notify); snes_set_path_request(path_request); snes_set_allocSharedMemory(sharedAlloc); snes_set_freeSharedMemory(sharedFree);
}
API int j_init(const char *rom) {
  FILE *f = fopen(rom, "rb"); if (!f) return 0; static uint8_t buf[8 << 20]; size_t n = fread(buf, 1, sizeof buf, f); fclose(f);
  const uint8_t *p = buf; if ((n & 0x7fff) == 512) { p += 512; n -= 512; }
  snes_init();
  SNES::input.connect(SNES::Controller::Port1, SNES::Input::Device::Joypad); SNES::input.connect(SNES::Controller::Port2, SNES::Input::Device::Joypad);
  SNES::config.controller_port1 = SNES::Input::Device::Joypad; SNES::config.controller_port2 = SNES::Input::Device::Joypad;
  static uint32_t lut[16 * 32768];
  for (int l = 0; l < 16; l++) for (int c = 0; c < 32768; c++) { int r = c & 31, g = c >> 5 & 31, b = c >> 10 & 31; double k = l / 15.0; lut[l << 15 | c] = (uint32_t)(r * k * 255 / 31 + .5) << 16 | (uint32_t)(g * k * 255 / 31 + .5) << 8 | (uint32_t)(b * k * 255 / 31 + .5); }
  snes_set_color_lut(lut);
  if (!snes_load_cartridge_normal(nullptr, p, n)) return 0;
  snes_power(); pad = 0; lags = 0; return 1;
}
API void j_frame(uint32_t buttons) {
  pad = buttons; lag = true; sndn = 0;
  for (;;) {
    SNES::scheduler.sync = SNES::Scheduler::SynchronizeMode::None; SNES::scheduler.clearExitReason(); SNES::scheduler.enter();
    if (SNES::scheduler.exit_reason() == SNES::Scheduler::ExitReason::FrameEvent) { SNES::video.update(); break; }
    if (SNES::scheduler.exit_reason() == SNES::Scheduler::ExitReason::DebuggerEvent) break;
  }
  lags += lag;
}
API void j_power() { snes_power(); lags = 0; }
API int j_lag() { return lag; }
API int j_lags() { return lags; }
API uint8_t *j_wram() { return SNES::cpu.wram; }
API uint8_t *j_vram() { return snes_get_memory_data(SNES_MEMORY_VRAM); }
API uint8_t *j_apuram() { return snes_get_memory_data(SNES_MEMORY_APURAM); }
API uint32_t j_pc() { return (uint32_t)SNES::cpu.regs.pc; }
API uint32_t j_reg(int i) { auto &r = SNES::cpu.regs; switch (i) { case 0: return r.a.w; case 1: return r.x.w; case 2: return r.y.w; case 3: return r.s.w; case 4: return r.d.w; case 5: return r.db; case 6: return (uint32_t)(uint8_t)r.p; } return SNES::cpu.vcounter(); }
API void j_want(int v, int a) { want = v; wantsnd = a; }
API uint32_t *j_shot(int *w, int *h) { *w = sw; *h = sh; return shot; }
API int16_t *j_audio(int *n) { *n = sndn; return snd; }
// optional trace hooks (never used while judging)
static uint32_t *wlog; static int wcap, wn; static uint32_t wlo, whi;
static void on_write(uint24 a, uint8 v) { uint32_t x = a; if ((x & 0x40e000) == 0) x = 0x7e0000 | (x & 0x1fff); if (x >= wlo && x <= whi && wn < wcap) { wlog[wn * 2] = x | (uint32_t)v << 24; wlog[wn * 2 + 1] = (uint32_t)SNES::cpu.regs.pc; wn++; } }
API void j_watch(uint32_t lo, uint32_t hi, uint32_t *log, int cap) { wlo = lo; whi = hi; wlog = log; wcap = cap; wn = 0; SNES::cpu.debugger.op_write = cap ? hook<void(uint24, uint8)>(on_write) : hook<void(uint24, uint8)>(); }
API int j_watched() { int n = wn; wn = 0; return n; }
static uint8_t *cov; static void on_exec(uint24 a) { cov[(uint32_t)a & 0xffffff] |= 1 | ((uint8_t)SNES::cpu.regs.p & 0x30) | (SNES::cpu.regs.e ? 2 : 0); }
API void j_cover(uint8_t *map) { cov = map; SNES::cpu.debugger.op_exec = map ? hook<void(uint24)>(on_exec) : hook<void(uint24)>(); }

// snapshots: the writable memory of this library (data, bss with the arena and the coroutine stacks)
void *operator new(size_t n) { return j_malloc(n); } void *operator new[](size_t n) { return j_malloc(n); } void operator delete(void *p) noexcept { j_free(p); } void operator delete[](void *p) noexcept { j_free(p); } void operator delete(void *p, size_t) noexcept { j_free(p); } void operator delete[](void *p, size_t) noexcept { j_free(p); }
extern "C" unsigned char j_arena[]; extern "C" size_t j_used; extern "C" unsigned char co_arena[];
static struct { uint8_t *p; size_t n; } reg[16] __attribute__((section(".keep"))) = {{0, 0}}; static int nreg __attribute__((section(".keep"))) = 0;
API void j_region(void *p, size_t n) { reg[nreg].p = (uint8_t *)p; reg[nreg++].n = n; }
API void *j_arena_at() { return j_arena; }
API size_t j_arena_used() { return j_used; }
API size_t j_ssize() { size_t n = 0; for (int i = 0; i < nreg; i++) n += reg[i].n; return n; }
API void j_save(uint8_t *o) { for (int i = 0; i < nreg; i++) { memcpy(o, reg[i].p, reg[i].n); o += reg[i].n; } }
API void j_load(const uint8_t *o) { auto r = reg; int m = nreg; for (int i = 0; i < m; i++) { memcpy(r[i].p, o, r[i].n); o += r[i].n; } }
