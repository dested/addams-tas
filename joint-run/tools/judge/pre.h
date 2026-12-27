#include <stdint.h>
#include <time.h>
#include <string.h>
#include <stdlib.h>
#include <math.h>
#include <ctype.h>
#include <assert.h>
#ifdef __cplusplus
#include <vector>
#include <string>
#include <algorithm>
#include <queue>
#include <initializer_list>
#include <utility>
#include <functional>
#include <stdio.h>
extern "C" { void *j_malloc(size_t) noexcept; void *j_realloc(void *, size_t) noexcept; void j_free(void *) noexcept; void *j_calloc(size_t, size_t) noexcept; char *j_strdup(const char *) noexcept; }
#else
void *j_malloc(size_t); void *j_realloc(void *, size_t); void j_free(void *); void *j_calloc(size_t, size_t);
#endif
#define malloc j_malloc
#define realloc j_realloc
#define free j_free
#define calloc j_calloc
#define strdup j_strdup
