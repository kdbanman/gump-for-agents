/* cointest (research/audit/blastdeath): the dispersion of fd.c's coins across the 512 hulls of one draw.
 *   cointest T NDRAW SEED
 * Draws coin(T) NDRAW times (the generator and coin() are fd.c's, copied) and prints the mean of the number of live
 * hulls per draw against 512 T / 65536 and its variance against the binomial's, for the 512 hulls and for each
 * 64-hull word, and the correlation of successive draws' counts.  Under independence the variance ratio is
 * 1 +- sqrt(2 / NDRAW). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef uint64_t u64;
typedef u64 v8 __attribute__((vector_size(64), aligned(64)));
#define G1 0x9e3779b97f4a7c15ULL
#define G2 0x632be59bd9b4e019ULL
static inline u64 mix64(u64 z) { z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31); }
static v8 xs0, xs1, xs2, xs3;
static inline v8 rotl(v8 x, int k) { return (x << k) | (x >> (64 - k)); }
static inline v8 vrand(void) {
  v8 r = rotl(xs0 + xs3, 23) + xs0, t = xs1 << 17;
  xs2 ^= xs0; xs3 ^= xs1; xs1 ^= xs2; xs0 ^= xs3; xs2 ^= t; xs3 = rotl(xs3, 45);
  return r;
}
static inline v8 coin(int T) {
  v8 und = ~(v8){0}, res = (v8){0};
  for (int j = 15; j >= 0; j--) {
    v8 r = vrand();
    if ((T >> j) & 1) { res |= und & ~r; und &= r; } else und &= ~r;
  }
  return res;
}
int main(int argc, char **argv) {
  int T = atoi(argv[1]); long nd = atol(argv[2]); u64 seed = strtoull(argv[3], 0, 10);
  u64 c = mix64(~seed + G2);
  v8 *st[4] = {&xs0, &xs1, &xs2, &xs3};
  for (int k = 0; k < 4; k++) for (int w = 0; w < 8; w++) (*st[k])[w] = mix64(c += G1);
  double p = T / 65536.0, s1 = 0, s2 = 0, w1[8] = {0}, w2[8] = {0}, lagc = 0, prev = 0;
  for (long d = 0; d < nd; d++) {
    v8 x = coin(T); int tot = 0;
    for (int w = 0; w < 8; w++) { int q = __builtin_popcountll(x[w]); tot += q; double e = q - 64 * p; w1[w] += e; w2[w] += e * e; }
    double e = tot - 512 * p; s1 += e; s2 += e * e; if (d) lagc += e * prev; prev = e;
  }
  double v = 512 * p * (1 - p);
  printf("T %d draws %ld: mean excess per draw %+.5f +- %.5f; variance / binomial %.5f +- %.5f; successive draws' correlation %+.5f +- %.5f\n",
         T, nd, s1 / nd, sqrt(v / nd), s2 / nd / v, sqrt(2.0 / nd), lagc / nd / v, sqrt(1.0 / nd));
  printf("  per 64-hull word, variance / binomial:");
  for (int w = 0; w < 8; w++) printf(" %.4f", w2[w] / nd / (64 * p * (1 - p)));
  printf("  (+- %.4f)\n", sqrt(2.0 / nd));
  return 0;
}
