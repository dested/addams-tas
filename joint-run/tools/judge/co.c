/* libco's four functions for x86-64 System V. All stacks live in one block (co_arena), so that a snapshot can copy them. */
#include "libco.h"
#include <stdint.h>
#include <string.h>
#define N 16
#define SZ (256 * 1024)
unsigned char co_arena[N * SZ] __attribute__((aligned(4096)));
struct co { void *sp; void (*fn)(void); };
struct co co_tab[N + 1]; int co_used; struct co *co_cur = &co_tab[N];
__attribute__((naked, noinline)) static void swap(void **from, void *to) {
  __asm__("pushq %rbp\n pushq %rbx\n pushq %r12\n pushq %r13\n pushq %r14\n pushq %r15\n movq %rsp,(%rdi)\n movq %rsi,%rsp\n popq %r15\n popq %r14\n popq %r13\n popq %r12\n popq %rbx\n popq %rbp\n ret");
}
static void entry(void) { co_cur->fn(); __builtin_trap(); }
cothread_t co_active(void) { return co_cur; }
cothread_t co_create(unsigned size, void (*fn)(void)) {
  int i; for (i = 0; i < N; i++) if (!co_tab[i].fn) break;
  if (i == N) return 0;
  uint64_t *sp = (uint64_t *)(co_arena + (i + 1) * SZ - 64);
  *--sp = 0; *--sp = (uint64_t)entry; for (int k = 0; k < 6; k++) *--sp = 0;
  co_tab[i].sp = sp; co_tab[i].fn = fn; return &co_tab[i];
}
void co_delete(cothread_t t) { if (t) ((struct co *)t)->fn = 0; }
void co_switch(cothread_t t) { struct co *f = co_cur; co_cur = (struct co *)t; swap(&f->sp, co_cur->sp); }
