/* sk (research/audit/blastskin): the "skin" chain of research/blast/density (third task), written from that
 * README's prose and docs/AUTOMATON.md for an outside audit; not from its nzd.c or the referee's rd.c.
 * The rule and the bit-sliced step (512 hulls, one AVX-512 word per cell) are the lead's research/audit/blast/fd.c.
 *
 * Vessel: a hull file of skgeom.py (n; nbr[n][12]; dep[n][8]).  Face f = the cells with dep[.][f] == 0; f = 0 is
 * the watched face (+,+,+).  Plan: skgeom.py's (n; T[n]): T < 0 a real cell, else a cell of N with coin threshold T.
 *
 * One generation:  (1) every real cell takes gump's rule from the previous state (all 512 hulls);
 *                  (2) every cell of N, in the order of the vessel file, takes a fresh coin in every hull:
 *                      coin = (U < T), U = 16 fresh bits, most significant first, each bit one 512-bit word of the
 *                      coin generator (bit r of the word belongs to hull r);
 *                  (3) the faces are looked at; a hull with any face empty ends its life and is replaced by a soup.
 *   So the rule's output on N is never read, and the next step reads the coins.  With SK_M > 0 instead of (2):
 *   every cell is stepped, then darts as in research/blast/noisy (each hull: K ~ Binomial(M, |N|/B) darts, B the
 *   smallest power of two >= 4|N|, each on a uniform cell of N; a cell that was hit takes its coin (U < T)).
 * Generators: soups (and dart squares) from splitmix64 started at mix(seed + G); coins from eight xoshiro256++
 *   (one per 64 hulls) whose 32 state words are a second splitmix64 stream started at mix(~seed + G2).  Seeds are
 *   hashed, so neighbouring seeds do not share a stream.
 *
 *   sk VESSEL PLAN info
 *   sk VESSEL PLAN cdf                           (SK_M > 0) the thresholds of the darts' binomial, one a line
 *   sk VESSEL PLAN trace INIT GENS OUT SEED      INIT: lines "hull cell"; OUT: generations 0..GENS, the n bits of
 *                                                hulls 0, 77, 300, 511 (hulls not in INIT start empty)
 *   sk VESSEL PLAN cstat NGEN SEED               ones per cell of N over NGEN draws of all coins (512 hulls each)
 *   sk VESSEL PLAN run SEED GENS [BURN=200] [REPORT=1000000] [SOUP=0.35] [H=0 -> (A+1)/4]
 *       Life protocol of research/blast/noisy/README.md: soup 0.35, age 0; a life ends at the first generation at
 *       which any face is empty; a hull-generation is exposure when the age after the step exceeds BURN.
 *       Every REPORT generations (the last line is the result):
 *       RES n A nN M seed gens exposure d0..d7 ties young settled frozen dips cdip hit1 chit1 popsum
 *         d_f: lives older than BURN at whose end face f was empty (ties: those of d0 with another face empty too);
 *         settled (no coins): hulls identical to themselves 840 generations before (checked every 840);
 *         frozen (coins): hulls whose watched face is identical to itself 840 or 792 generations before;
 *         both are replaced by a soup, not a death.  On a hull none was ever seen; on a wrapped face they are
 *         common (the face behind a firewall of dead layers, T3) and would otherwise run for ever;
 *         dips: descents of the watched face from >= H cells to < H in a counted hull-generation; hit1: dips in
 *         which the face reached <= 1 cell (counted at the first such generation); cdip, chit1: dips, and dips that
 *         had reached <= 1, cut short by another face's death (the watched face not empty);
 *         popsum: the watched face's population summed over the exposure.
 *       AGE lower_edge exposure d0 d0+...+d7        the same by the age of the hull
 *     env SK_ONLY0=1: only the watched face is looked at (a life ends when it is empty); cells of the other faces
 *         may then be in N.  Used for "the face and d - 1 layers over a bath": N = every cell at depth >= d.
 *     env SK_NOGUARD=1: settled and frozen hulls are not replaced (to show what that does on a wrapped face).
 *     env SK_NF=2: only faces 0 and 1 are looked at (a slab vessel: its two faces).
 *     env SK_RELEVANT=1: coins are drawn only for the cells of N that have a real neighbour (the others are never
 *         read by a real cell, so the law of the real cells is the same; they are left as they are).
 *     env SK_DENS=k SK_DENSOUT=file: every k-th generation add each cell's live hulls among the counted ones;
 *         at the end write "DEN denominator" and "CELL i count" lines.
 *     env SK_DUMP=file: per generation, per hull, two bytes before any replacement: the watched population and
 *         the bit mask of empty faces (for the recount of the bookkeeping in validate.py).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef uint64_t u64;
typedef u64 v8 __attribute__((vector_size(64), aligned(64)));
#define NREP 512
#define G1 0x9e3779b97f4a7c15ULL
#define G2 0x632be59bd9b4e019ULL
static const int TR[4] = {0, 77, 300, 511};

static inline u64 mix64(u64 z) { z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31); }
static u64 sm;
static inline u64 rnd(void) { return mix64(sm += G1); }
static v8 xs0, xs1, xs2, xs3;
static inline v8 rotl(v8 x, int k) { return (x << k) | (x >> (64 - k)); }
static inline v8 vrand(void) {
  v8 r = rotl(xs0 + xs3, 23) + xs0, t = xs1 << 17;
  xs2 ^= xs0; xs3 ^= xs1; xs1 ^= xs2; xs0 ^= xs3; xs2 ^= t; xs3 = rotl(xs3, 45);
  return r;
}
static void seed_all(u64 seed) {
  sm = mix64(seed + G1);
  u64 c = mix64(~seed + G2);
  v8 *st[4] = {&xs0, &xs1, &xs2, &xs3};
  for (int k = 0; k < 4; k++) for (int w = 0; w < 8; w++) (*st[k])[w] = mix64(c += G1);
}
static inline v8 coin(int T) {
  v8 und = ~(v8){0}, res = (v8){0};
  for (int j = 15; j >= 0; j--) {
    v8 r = vrand();
    if ((T >> j) & 1) { res |= und & ~r; und &= r; } else und &= ~r;
  }
  return res;
}

static int n, A, nN, nreal, M, B;
static int *nb, *dep, *Nc, *Nt, *real, *fc[8];

static inline v8 rule(const v8 *x, v8 me) {
#define FA(s, c, p, q, r) do { v8 t_ = (p) ^ (q); s = t_ ^ (r); c = ((p) & (q)) | (t_ & (r)); } while (0)
  v8 s1, c1, s2, c2, s3, c3, s4, c4, S, C5, b0, C6, t1, d1, t2, d2, b1, e, b2, b3;
  FA(s1, c1, x[0], x[1], x[2]); FA(s2, c2, x[3], x[4], x[5]); FA(s3, c3, x[6], x[7], x[8]); FA(s4, c4, x[9], x[10], x[11]);
  FA(S, C5, s1, s2, s3); b0 = S ^ s4; C6 = S & s4;
  FA(t1, d1, c1, c2, c3); FA(t2, d2, c4, C5, C6); b1 = t1 ^ t2; e = t1 & t2;
  FA(b2, b3, d1, d2, e);
  return ~b3 & ((b2 & ~b1) | (me & ~b2 & b1 & b0));
}
static inline int bitof(const v8 *s, int cell, int r) { return (int)((s[cell][r >> 6] >> (r & 63)) & 1); }
static inline void setbit(v8 *s, int cell, int r, int v) {
  u64 m = 1ULL << (r & 63);
  s[cell][r >> 6] = (s[cell][r >> 6] & ~m) | (v ? m : 0);
}
static inline int pc(v8 x) { int s = 0; for (int w = 0; w < 8; w++) s += __builtin_popcountll(x[w]); return s; }
static double soup = 0.35;
static void reseed(v8 *s, int r) { for (int i = 0; i < n; i++) setbit(s, i, r, rnd() < (u64)(soup * 18446744073709551616.0)); }

/* darts (SK_M > 0): the law of research/blast/noisy, in the form of the lead's nb.c MODE F */
static u64 *bcdf, *hm;
static void setup_binom(void) {
  bcdf = malloc(sizeof(u64) * (M + 1));
  long double p = (long double)nN / B, acc = 0;
  for (int k = 0; k <= M; k++) {
    long double lp = lgammal(M + 1.0L) - lgammal(k + 1.0L) - lgammal(M - k + 1.0L) + k * logl(p) + (M - k) * log1pl(-p);
    acc += expl(lp);
    long double t = acc * 18446744073709551616.0L;
    bcdf[k] = (k == M || t >= 18446744073709551615.0L) ? UINT64_MAX : (u64)t;
  }
  hm = malloc(sizeof(u64) * 8 * (nN + 1));
}
static inline unsigned cellidx(uint32_t x) {
  u64 p = (u64)x * (uint32_t)nN;
  if ((uint32_t)p < (uint32_t)nN) {
    uint32_t t = (uint32_t)(-(uint32_t)nN) % (uint32_t)nN;
    while ((uint32_t)p < t) { x = (uint32_t)rnd(); p = (u64)x * (uint32_t)nN; }
  }
  return (unsigned)(p >> 32);
}
static void darts(v8 *s) {
  memset(hm, 0, sizeof(u64) * 8 * nN);
  for (int r = 0; r < NREP; r++) {
    u64 u = rnd(); int K = 0, hi = M;                       /* the smallest K with u < bcdf[K] (bcdf[M] = max) */
    while (K < hi) { int mid = (K + hi) >> 1; if (u >= bcdf[mid]) K = mid + 1; else hi = mid; }
    u64 *col = hm + (r >> 6), m = 1ULL << (r & 63);
    for (int j = 0; j < K; j++) col[8 * cellidx((uint32_t)rnd())] |= m;
  }
  for (int k = 0; k < nN; k++) {
    v8 c = coin(Nt[k]), mk;
    for (int w = 0; w < 8; w++) mk[w] = hm[8 * k + w];
    s[Nc[k]] = (s[Nc[k]] & ~mk) | (c & mk);
  }
}
static void generation(const v8 *a, v8 *b) {
  for (int k = 0; k < nreal; k++) {
    int i = real[k]; const int *q = nb + 12 * i;
    v8 x[12];
    for (int t = 0; t < 12; t++) x[t] = a[q[t]];
    b[i] = rule(x, a[i]);
  }
  b[n] = (v8){0};
  if (M) darts(b);
  else for (int k = 0; k < nN; k++) b[Nc[k]] = coin(Nt[k]);
}

#define NAB 12
static const u64 aedge[NAB + 1] = {0, 1000, 3000, 10000, 30000, 100000, 300000, 1000000, 3000000, 10000000, 30000000, 100000000, UINT64_MAX};
static void age_exposure(u64 *aE, u64 age, u64 burn) {       /* exposure of one hull that reached `age`, by age bin */
  for (int k = 0; k < NAB; k++) {
    u64 lo = aedge[k] > burn + 1 ? aedge[k] : burn + 1, hi = aedge[k + 1] - 1 < age ? aedge[k + 1] - 1 : age;
    if (hi >= lo) aE[k] += hi - lo + 1;
  }
}
static int agebin(u64 age) { int k = 0; while (k + 1 < NAB && age >= aedge[k + 1]) k++; return k; }

int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage: see the head of sk.c\n"); return 1; }
  FILE *fp = fopen(argv[1], "rb"); if (!fp) { perror(argv[1]); return 1; }
  int32_t v;
#define RD() (fread(&v, 4, 1, fp) == 1 ? v : (fprintf(stderr, "short read\n"), exit(1), 0))
  n = RD(); nb = malloc(sizeof(int) * 12 * n); dep = malloc(sizeof(int) * 8 * n);
  for (int i = 0; i < 12 * n; i++) nb[i] = RD();
  for (int i = 0; i < 8 * n; i++) dep[i] = RD();
  fclose(fp);
  fp = fopen(argv[2], "rb"); if (!fp) { perror(argv[2]); return 1; }
  if (RD() != n) { fprintf(stderr, "plan and vessel differ in n\n"); return 1; }
  Nc = malloc(sizeof(int) * n); Nt = malloc(sizeof(int) * n); real = malloc(sizeof(int) * n);
  M = getenv("SK_M") ? atoi(getenv("SK_M")) : 0;
  int only0 = getenv("SK_ONLY0") ? atoi(getenv("SK_ONLY0")) : 0, relevant = getenv("SK_RELEVANT") ? atoi(getenv("SK_RELEVANT")) : 0;
  int nfw = only0 ? 1 : (getenv("SK_NF") ? atoi(getenv("SK_NF")) : 8), nNall = 0;   /* SK_NF=2: a slab (faces 0 and 1) */
  int *pt = malloc(sizeof(int) * (n + 1));
  for (int i = 0; i < n; i++) pt[i] = RD();
  pt[n] = 0;                                              /* the outside: not a real cell */
  fclose(fp);
  if (relevant && M) { fprintf(stderr, "SK_RELEVANT is for full replacement only\n"); return 1; }
  for (int i = 0; i < n; i++) {
    int t = pt[i];
    if (t >= 0) {
      int rel = !relevant;
      for (int j = 0; j < 12 && !rel; j++) rel = pt[nb[12 * i + j]] < 0;
      nNall++;
      if (rel) { Nc[nN] = i; Nt[nN++] = t; }
    }
    if (t < 0 || M) real[nreal++] = i;
  }
  for (int f = 0; f < 8; f++) {
    fc[f] = malloc(sizeof(int) * n); int k = 0;
    for (int i = 0; i < n; i++) if (dep[8 * i + f] == 0) fc[f][k++] = i;
    if (f == 0) A = k; else if (k != A) { fprintf(stderr, "faces differ in size\n"); return 1; }
  }
  for (int i = 0; i < n; i++) for (int f = 0; f < nfw; f++) if (pt[i] >= 0 && dep[8 * i + f] == 0) { fprintf(stderr, "a cell of a watched face in N\n"); return 1; }
  for (B = 1; B < 4 * nN; B <<= 1);
  if (M) setup_binom();
  if (!strcmp(argv[3], "info")) { printf("n %d A %d nN %d nreal %d M %d B %d nNall %d only0 %d\n", n, A, nN, nreal, M, B, nNall, only0); return 0; }
  if (!strcmp(argv[3], "cdf")) { for (int k = 0; k <= M; k++) printf("%llu\n", (unsigned long long)bcdf[k]); return 0; }
  v8 *a = aligned_alloc(64, sizeof(v8) * (n + 1)), *b = aligned_alloc(64, sizeof(v8) * (n + 1));
  memset(a, 0, sizeof(v8) * (n + 1)); memset(b, 0, sizeof(v8) * (n + 1));

  if (!strcmp(argv[3], "trace")) {
    FILE *in = fopen(argv[4], "r"); int r, c; while (fscanf(in, "%d %d", &r, &c) == 2) setbit(a, c, r, 1); fclose(in);
    long gens = atol(argv[5]); FILE *o = fopen(argv[6], "wb");
    seed_all(strtoull(argv[7], 0, 10));
    uint8_t *row = malloc((n + 7) / 8);
    for (long g = 0; g <= gens; g++) {
      if (g) { generation(a, b); v8 *t = a; a = b; b = t; }
      for (int rr = 0; rr < 4; rr++) {
        memset(row, 0, (n + 7) / 8);
        for (int i = 0; i < n; i++) if (bitof(a, i, TR[rr])) row[i >> 3] |= (uint8_t)(1 << (i & 7));
        fwrite(row, 1, (n + 7) / 8, o);
      }
    }
    fclose(o); return 0;
  }
  if (!strcmp(argv[3], "cstat")) {
    long ng = atol(argv[4]); seed_all(strtoull(argv[5], 0, 10));
    u64 *ones = calloc(nN, sizeof(u64)), *same = calloc(nN, sizeof(u64)), *adj = calloc(nN, sizeof(u64));
    v8 *prev = aligned_alloc(64, sizeof(v8) * (nN + 1));
    for (long g = 0; g < ng; g++)
      for (int k = 0; k < nN; k++) {
        v8 c = coin(Nt[k]);
        ones[k] += (u64)pc(c);
        if (g) same[k] += (u64)pc(c & prev[k]);                       /* two successive draws of one cell both 1 */
        v8 sh; for (int w = 0; w < 8; w++) sh[w] = (c[w] >> 1);       /* neighbouring hulls both 1 (63 pairs a word) */
        adj[k] += (u64)pc(c & sh);
        prev[k] = c;
      }
    for (int k = 0; k < nN; k++) printf("CSTAT %d %d %d %llu %llu %llu\n", k, Nc[k], Nt[k], (unsigned long long)ones[k],
                                        (unsigned long long)same[k], (unsigned long long)adj[k]);
    return 0;
  }
  if (strcmp(argv[3], "run")) { fprintf(stderr, "unknown mode\n"); return 1; }

  u64 seed = strtoull(argv[4], 0, 10); seed_all(seed);
  u64 gens = strtoull(argv[5], 0, 10);
  u64 burn = argc > 6 ? strtoull(argv[6], 0, 10) : 200;
  u64 report = argc > 7 ? strtoull(argv[7], 0, 10) : 1000000;
  if (argc > 8) soup = atof(argv[8]);
  int H = argc > 9 ? atoi(argv[9]) : 0; if (H <= 0) H = (A + 1) / 4;
  int dens = getenv("SK_DENS") ? atoi(getenv("SK_DENS")) : 0;
  int noguard = getenv("SK_NOGUARD") ? atoi(getenv("SK_NOGUARD")) : 0;   /* 1: settled and frozen hulls are left running */
  FILE *dump = getenv("SK_DUMP") ? fopen(getenv("SK_DUMP"), "wb") : NULL;
  u64 *dcnt = calloc(n, sizeof(u64)), dden = 0;
  static u64 born[NREP], qg[NREP]; static int ql[NREP]; int qh = 0, qt = 0, qn = 0;   /* activation queue (FIFO) */
  for (int r = 0; r < NREP; r++) { reseed(a, r); born[r] = 0; qg[qt] = burn + 1; ql[qt] = r; qt = (qt + 1) % NREP; qn++; }
  v8 *snap = aligned_alloc(64, sizeof(v8) * (n + 1)); memcpy(snap, a, sizeof(v8) * (n + 1));
  v8 *snap2 = aligned_alloc(64, sizeof(v8) * (n + 1)); memcpy(snap2, a, sizeof(v8) * (n + 1));
  v8 cm = (v8){0}, inexc = (v8){0}, hit1 = (v8){0};
  u64 exposure = 0, d[8] = {0}, ties = 0, young = 0, settled = 0, frozen = 0, dips = 0, cdip = 0, nhit1 = 0, chit1 = 0, popsum = 0;
  static u64 aE[NAB], aD0[NAB], aD[NAB];
  uint8_t *drow = malloc(2 * NREP);
  for (u64 g = 1; g <= gens; g++) {
    generation(a, b); { v8 *t = a; a = b; b = t; }
    while (qn && qg[qh] == g) { cm[ql[qh] >> 6] |= 1ULL << (ql[qh] & 63); qh = (qh + 1) % NREP; qn--; }
    v8 dead = (v8){0}, fdv[8];
    for (int f = 0; f < 8; f++) {
      v8 any = (v8){0};
      if (f < nfw) for (int k = 0; k < A; k++) any |= a[fc[f][k]]; else any = ~any;
      fdv[f] = ~any; dead |= ~any;
    }
    v8 c[8]; for (int j = 0; j < 8; j++) c[j] = (v8){0};
    for (int k = 0; k < A; k++) {
      v8 carry = a[fc[0][k]];
      for (int j = 0; j < 8; j++) { v8 t = c[j] & carry; c[j] ^= carry; carry = t; }
    }
    v8 le1 = ~(c[1] | c[2] | c[3] | c[4] | c[5] | c[6] | c[7]), low = (v8){0}, und = ~(v8){0};
    for (int j = 7; j >= 0; j--) { if ((H >> j) & 1) { low |= und & ~c[j]; und &= c[j]; } else und &= ~c[j]; }
    exposure += (u64)pc(cm);
    for (int j = 0; j < 8; j++) popsum += (u64)pc(c[j] & cm) << j;
    dips += (u64)pc(low & ~inexc & cm);
    hit1 &= low;
    nhit1 += (u64)pc(le1 & ~hit1 & cm);
    hit1 |= le1; inexc = low;
    if (dens && g % (u64)dens == 0) { dden += (u64)pc(cm); for (int i = 0; i < n; i++) dcnt[i] += (u64)pc(a[i] & cm); }
    if (dump) {
      for (int r = 0; r < NREP; r++) {
        int p = 0, fm = 0;
        for (int j = 0; j < 8; j++) p |= (int)((c[j][r >> 6] >> (r & 63)) & 1) << j;
        for (int f = 0; f < 8; f++) fm |= (int)((fdv[f][r >> 6] >> (r & 63)) & 1) << f;
        drow[2 * r] = (uint8_t)p; drow[2 * r + 1] = (uint8_t)fm;
      }
      fwrite(drow, 1, 2 * NREP, dump);
    }
    for (int w = 0; w < 8; w++) while (dead[w]) {
      int s = __builtin_ctzll(dead[w]); dead[w] &= dead[w] - 1; int r = w * 64 + s;
      u64 age = g - born[r], bit = 1ULL << s;
      if (age > burn) {
        int nd = 0, f0 = (int)((fdv[0][w] >> s) & 1);
        for (int f = 0; f < 8; f++) if ((fdv[f][w] >> s) & 1) { d[f]++; nd++; }
        if (f0 && nd > 1) ties++;
        if (!f0) { cdip += (inexc[w] >> s) & 1; chit1 += (hit1[w] >> s) & 1; }
        int k = agebin(age); aD[k] += (u64)nd; aD0[k] += (u64)f0;
      } else young++;
      age_exposure(aE, age, burn);
      reseed(a, r); born[r] = g; cm[w] &= ~bit; inexc[w] &= ~bit; hit1[w] &= ~bit;
      for (int i = 0; i < n; i++) { setbit(snap, i, r, !bitof(a, i, r)); setbit(snap2, i, r, !bitof(a, i, r)); }
      /* a lane still waiting in the queue is young: its old entry would activate it too early, so rebuild the queue */
      int m = 0; static u64 tg[NREP]; static int tl[NREP];
      for (int q = 0, h = qh; q < qn; q++, h = (h + 1) % NREP) if (ql[h] != r) { tg[m] = qg[h]; tl[m++] = ql[h]; }
      tg[m] = g + burn + 1; tl[m++] = r;
      memcpy(qg, tg, sizeof(u64) * m); memcpy(ql, tl, sizeof(int) * m); qh = 0; qn = m; qt = m % NREP;
    }
    /* settled (no coins): the whole hull identical to itself 840 generations before.
       frozen (coins): the watched face identical to itself 840, or 792, generations before (every period up to 12
       divides one of the two): a face cut off from the coins by dead layers.  Replaced by a soup, not a death. */
    for (int pass = 0; pass < (noguard ? 0 : nN ? 2 : 1); pass++) {
      u64 per = pass ? 792 : 840; v8 *sp = pass ? snap2 : snap;
      if (g % per) continue;
      v8 df = (v8){0};
      if (nN) for (int k = 0; k < A; k++) df |= a[fc[0][k]] ^ sp[fc[0][k]];
      else for (int k = 0; k < nreal; k++) df |= a[real[k]] ^ sp[real[k]];
      for (int r = 0; r < NREP; r++) if (!((df[r >> 6] >> (r & 63)) & 1)) {
        if (nN) frozen++; else settled++;
        u64 age = g - born[r], bit = 1ULL << (r & 63); int w = r >> 6;
        age_exposure(aE, age, burn);
        reseed(a, r); born[r] = g; cm[w] &= ~bit; inexc[w] &= ~bit; hit1[w] &= ~bit;
        for (int i = 0; i < n; i++) { setbit(snap, i, r, !bitof(a, i, r)); setbit(snap2, i, r, !bitof(a, i, r)); }
        int m = 0; static u64 tg[NREP]; static int tl[NREP];
        for (int q = 0, h = qh; q < qn; q++, h = (h + 1) % NREP) if (ql[h] != r) { tg[m] = qg[h]; tl[m++] = ql[h]; }
        tg[m] = g + burn + 1; tl[m++] = r;
        memcpy(qg, tg, sizeof(u64) * m); memcpy(ql, tl, sizeof(int) * m); qh = 0; qn = m; qt = m % NREP;
      }
      memcpy(sp, a, sizeof(v8) * (n + 1));
    }
    if (g % report == 0 || g == gens) {
      printf("RES n %d A %d nN %d M %d seed %llu gens %llu exposure %llu d", n, A, nNall, M, (unsigned long long)seed,
             (unsigned long long)g, (unsigned long long)exposure);
      for (int f = 0; f < 8; f++) printf(" %llu", (unsigned long long)d[f]);
      printf(" ties %llu young %llu settled %llu frozen %llu dips %llu cdip %llu hit1 %llu chit1 %llu popsum %llu H %d\n",
             (unsigned long long)ties, (unsigned long long)young, (unsigned long long)settled, (unsigned long long)frozen,
             (unsigned long long)dips, (unsigned long long)cdip, (unsigned long long)nhit1, (unsigned long long)chit1,
             (unsigned long long)popsum, H);
      if (only0 || relevant || nfw != 8 || noguard) printf("OPT only0 %d relevant %d coins_drawn %d nf %d noguard %d\n", only0, relevant, nN, nfw, noguard);
      u64 tE[NAB]; memcpy(tE, aE, sizeof(tE));
      for (int r = 0; r < NREP; r++) age_exposure(tE, g - born[r], burn);
      for (int k = 0; k < NAB; k++) if (tE[k]) printf("AGE %llu %llu %llu %llu\n", (unsigned long long)aedge[k],
                                                      (unsigned long long)tE[k], (unsigned long long)aD0[k], (unsigned long long)aD[k]);
      fflush(stdout);
    }
  }
  if (dens && getenv("SK_DENSOUT")) {
    FILE *o = fopen(getenv("SK_DENSOUT"), "w");
    fprintf(o, "DEN %llu\n", (unsigned long long)dden);
    for (int i = 0; i < n; i++) fprintf(o, "CELL %d %llu\n", i, (unsigned long long)dcnt[i]);
    fclose(o);
  }
  if (dump) fclose(dump);
  return 0;
}
