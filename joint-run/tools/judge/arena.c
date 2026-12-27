/* every allocation of the core comes from one static block, so that a snapshot is a copy of the library's writable memory */
#undef malloc
#undef realloc
#undef free
#undef calloc
#include <stdint.h>
#include <stddef.h>
#include <string.h>
#define CAP (40u << 20)
unsigned char j_arena[CAP] __attribute__((aligned(64))); size_t j_used;
static void *fl[40];   /* free lists by power of two; the lists live in the arena's own memory */
static int cls(size_t n) { int c = 6; while (((size_t)1 << c) < n) c++; return c; }
#include <sys/mman.h>
/* blocks of 4 MB and more are the bus lookup tables: filled when the cartridge is loaded and constant from then on, so they stay out of the snapshot */
void *j_malloc(size_t n) { if (n >= (4u << 20)) { size_t *b = mmap(0, n + 4096, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0); b[0] = n; return (char *)b + 16; } int c = cls(n + 16); unsigned char *p; if (fl[c]) { p = fl[c]; fl[c] = *(void **)p; } else { size_t s = (size_t)1 << c; if (j_used + s > CAP) { extern int printf(const char *, ...); printf("arena full: %zu asked, %zu used\n", n, j_used); extern int fflush(void *); fflush(0); __builtin_trap(); } p = j_arena + j_used; j_used += s; } *(size_t *)p = n; return p + 16; }
extern unsigned char co_arena[]; void j_free(void *q) { if (!q) return; if (((unsigned char *)q < j_arena || (unsigned char *)q >= j_arena + CAP) && *(size_t *)((char *)q - 16) < (4u << 20)) { extern int printf(const char *, ...); printf("foreign free %p\n", q); extern int fflush(void *); fflush(0); __builtin_trap(); } unsigned char *p = (unsigned char *)q - 16; if (*(size_t *)p >= (4u << 20)) return; int c = cls(*(size_t *)p + 16); *(void **)p = fl[c]; fl[c] = p; }
void *j_calloc(size_t a, size_t b) { void *p = j_malloc(a * b); memset(p, 0, a * b); return p; }
void *j_realloc(void *p, size_t n) { void *q = j_malloc(n); if (p) { size_t o = *(size_t *)((unsigned char *)p - 16); memcpy(q, p, o < n ? o : n); j_free(p); } return q; }
char *j_strdup(const char *s) { size_t n = strlen(s) + 1; return memcpy(j_malloc(n), s, n); }
