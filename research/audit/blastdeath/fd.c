/* fd (research/audit/blastdeath): the skin chain with instruments for the review of "How a face dies"
 * (research/audit/REVIEW-blast-facedeath.md).  Derived from the outside reviewer's research/audit/blastskin/sk.c:
 * the rule, the bit-sliced step (512 hulls), the coin generator, the vessel and plan files, the life protocol and the
 * `info` and `trace` modes are sk.c's, unchanged (so skgeom.py and validate.py's trace_check apply to this binary).
 * Changed against sk.c: darts removed; a coin threshold T >= 65536 is a cell that is always alive (T = 0: always
 * dead); the states of the last K + 2 generations are kept in a ring; everything under "instruments" is new.
 * Not derived from research/blast/ffs or ffs2 (their code was not read before this was written).
 *
 * One generation (as sk.c): (1) every real cell takes gump's rule from the previous state; (2) every cell of N takes
 * a fresh coin (U < T, 16 bits); (3) the faces are looked at; a hull with any watched face empty ends its life and is
 * replaced by a soup.  A hull-generation is "counted" (exposure) when the hull's age after the step exceeds BURN.
 * Time index: C(s) = the coins standing in the state of generation s; they are read by the step s -> s + 1.
 * "Lag k" before an event at t = the coins C(t - k).  (C(t - 1) cannot reach the face by t when d = 4: a control.)
 *
 *   fd VESSEL PLAN info | trace INIT GENS OUT SEED          (sk.c's)
 *   fd VESSEL PLAN run SEED GENS OUT [BURN=200] [REPORT=1000000] [SOUP=0.35]
 *     stdout: RES n A nN seed gens exposure d0..d7 ties young settled frozen popsum, then AGE lines (as sk.c).
 *     OUT.sum (at the end):
 *       EV e n                   number of events of type e: 0 = watched deaths (face 0 empty at t, hull counted),
 *                                1 = control (every counted hull, not dying on face 0, at each generation with a death),
 *                                2 = falls "A" (first generation with face population <= LF since it was last >= LA;
 *                                hull counted), 3 = falls "B" (F(t-1) >= HI and F(t) <= LO, both generations counted)
 *       CNT e lag i ones         live coins of the i-th cell of N at that lag, summed over the events (lag 1..K; falls 1..KF)
 *       PS e layer lag sum       population of real layer 0..3 (depth under face 0) at that lag (0..), summed over the events
 *       NC i cell T depth0 mindepth_others
 *     OUT.dump (binary; first FD_DUMP deaths): per death two records (the death, then a control = a uniformly drawn
 *       counted hull at the same generation other than the dying ones): 1 byte type (0/1), 4*(K+1) bytes populations
 *       [lag 0..K][layer 0..3], ceil(K*nN/8) bytes of coins, bit (lag-1)*nN + i, little-endian bit order.
 *     OUT.rep (text; replays, see below): "R id ev variant k nelig censored j:count ..."
 *   env SK_ONLY0=1, SK_RELEVANT=1, SK_NOGUARD=1: as sk.c.   FD_GUARDALL=1: the settled-guard compares every real cell
 *       (for chains without randomness), not only the watched face.
 *   env FD_K (48) lags kept; FD_FALLS=1 FD_LF FD_LA FD_HI FD_LO FD_KF (12): the two kinds of falls.
 *   env FD_DUMP (0): number of deaths dumped.
 *   Replays (a second coin stream; the main chain is the same with or without them), for the first FD_NRP deaths:
 *     F  k in FD_KS: 512 copies of the dying hull's real cells at t - k, fresh coins, k + FD_XW steps; j:count = copies
 *        whose FIRST generation with face 0 empty is step j; censored = copies in which another watched face emptied first.
 *     O  (first FD_NCHK deaths) the same with the hull's own coins: every copy must die at step k exactly (a check).
 *     T1,T2,T4  k in FD_TKS: every hull's state at t - k, with the dying hull's real cells at depth < 1, 2, 4 under
 *        face 0 copied into it; fresh coins; k steps; counted over the hulls that were counted at t - k (nelig).
 *     C  k in FD_CKS: every hull's own state at t - k driven for k steps by the dying hull's coins C(t-k..t-1).
 *     c  the same states with fresh coins (the paired control; also the unconditional law of a death at step j).
 *   and for every fall of each kind at the generations divisible by FD_FEVERY (first FD_FRP of each): variants F, C, c at k in FD_FKS,
 *     k steps; ev A: j:count = first generation with population <= LF (no other face empty) is step j;
 *     ev B: j:count = hulls with F(j-1) >= HI and F(j) <= LO (not first passage), any face empty removes the hull.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
typedef uint64_t u64;
typedef uint32_t u32;
typedef u64 v8 __attribute__((vector_size(64), aligned(64)));
#define NREP 512
#define G1 0x9e3779b97f4a7c15ULL
#define G2 0x632be59bd9b4e019ULL
#define G3 0xd1b54a32d192ed03ULL
static const int TR[4] = {0, 77, 300, 511};

static inline u64 mix64(u64 z) { z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31); }
static u64 sm, sm2;
static inline u64 rnd(void) { return mix64(sm += G1); }
static inline u64 rnd2(void) { return mix64(sm2 += G1); }          /* instruments only (choice of control hulls) */
static v8 xs0, xs1, xs2, xs3, xr0, xr1, xr2, xr3;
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
  c = mix64(seed * 0x2545f4914f6cdd1dULL + G3);            /* the replay stream and the instruments' stream */
  v8 *sr[4] = {&xr0, &xr1, &xr2, &xr3};
  for (int k = 0; k < 4; k++) for (int w = 0; w < 8; w++) (*sr[k])[w] = mix64(c += G1);
  sm2 = mix64(seed ^ G3);
}
static void swaprng(void) { v8 t; t = xs0; xs0 = xr0; xr0 = t; t = xs1; xs1 = xr1; xr1 = t; t = xs2; xs2 = xr2; xr2 = t; t = xs3; xs3 = xr3; xr3 = t; }
static inline v8 coin(int T) {
  if (T >= 65536) return ~(v8){0};
  v8 und = ~(v8){0}, res = (v8){0};
  for (int j = 15; j >= 0; j--) {
    v8 r = vrand();
    if ((T >> j) & 1) { res |= und & ~r; und &= r; } else und &= ~r;
  }
  return res;
}

static int n, A, nN, nreal, nfw = 8;
static int *nb, *dep, *Nc, *Nt, *real, *fc[8], *lay[4], nl[4];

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
static inline int anyv(v8 x) { u64 s = 0; for (int w = 0; w < 8; w++) s |= x[w]; return s != 0; }
static inline int lanebit(v8 x, int r) { return (int)((x[r >> 6] >> (r & 63)) & 1); }
static double soup = 0.35;
static void reseed(v8 *s, int r) { for (int i = 0; i < n; i++) setbit(s, i, r, rnd() < (u64)(soup * 18446744073709551616.0)); }

static void step_real(const v8 *a, v8 *b) {
  for (int k = 0; k < nreal; k++) {
    int i = real[k]; const int *q = nb + 12 * i;
    v8 x[12];
    for (int t = 0; t < 12; t++) x[t] = a[q[t]];
    b[i] = rule(x, a[i]);
  }
  b[n] = (v8){0};
}
static void generation(const v8 *a, v8 *b) {
  step_real(a, b);
  for (int k = 0; k < nN; k++) b[Nc[k]] = coin(Nt[k]);
}

/* ---------------------------------------------------------------- instruments */
static void popslice(const v8 *a, const int *cells, int m, v8 *c) {      /* c[0..7]: the population, bit-sliced */
  for (int j = 0; j < 8; j++) c[j] = (v8){0};
  for (int k = 0; k < m; k++) {
    v8 carry = a[cells[k]];
    for (int j = 0; j < 8; j++) { v8 t = c[j] & carry; c[j] ^= carry; carry = t; }
  }
}
static v8 lt_mask(const v8 *c, int H) {                                  /* hulls with population < H (0 <= H < 256) */
  v8 low = (v8){0}, und = ~(v8){0};
  for (int j = 7; j >= 0; j--) { if ((H >> j) & 1) { low |= und & ~c[j]; und &= c[j]; } else und &= ~c[j]; }
  return low;
}
static inline int popof(const v8 *c, int r) { int p = 0; for (int j = 0; j < 8; j++) p |= lanebit(c[j], r) << j; return p; }

#define NE 4
#define KMAX 128
static int K = 48, KF = 12, RK;
static v8 **S;                 /* ring of states */
static v8 (*PR)[4][8];         /* ring of the four layers' populations (after the step, before any replacement) */
static v8 *CM;                 /* ring of the counted masks (after replacement) */
static u64 *cnt[NE], nev[NE], psum[NE][4][KMAX + 1];
static int LF = 12, LA = 22, HI = 22, LO = 14;
static const v8 ONES = {~0ULL, ~0ULL, ~0ULL, ~0ULL, ~0ULL, ~0ULL, ~0ULL, ~0ULL};
static inline v8 rep(const v8 *s, int cell, int l) { return bitof(s, cell, l) ? ONES : (v8){0}; }

static void accumulate(int e, v8 E, u64 g, int lags) {
  int m = pc(E); if (!m) return;
  nev[e] += (u64)m;
  for (int k = 1; k <= lags; k++) {
    const v8 *s = S[(g - (u64)k) % (u64)RK]; u64 *row = cnt[e] + (size_t)k * nN;
    for (int i = 0; i < nN; i++) row[i] += (u64)pc(E & s[Nc[i]]);
  }
  for (int k = 0; k <= lags; k++) for (int d = 0; d < 4; d++) {
    const v8 *c = PR[(g - (u64)k) % (u64)RK][d];
    for (int j = 0; j < 8; j++) psum[e][d][k] += (u64)pc(E & c[j]) << j;
  }
}
static FILE *fdump, *frep;
static void dump_record(int type, int l, u64 g) {
  static uint8_t buf[4 * (KMAX + 1) + 1 + (KMAX * 2048) / 8];
  int nb8 = (K * nN + 7) / 8, o = 0;
  buf[o++] = (uint8_t)type;
  for (int k = 0; k <= K; k++) for (int d = 0; d < 4; d++) buf[o++] = (uint8_t)popof(PR[(g - (u64)k) % (u64)RK][d], l);
  memset(buf + o, 0, (size_t)nb8);
  for (int k = 1; k <= K; k++) {
    const v8 *s = S[(g - (u64)k) % (u64)RK];
    for (int i = 0; i < nN; i++) if (bitof(s, Nc[i], l)) { int b = (k - 1) * nN + i; buf[o + (b >> 3)] |= (uint8_t)(1 << (b & 7)); }
  }
  fwrite(buf, 1, (size_t)(o + nb8), fdump);
}

/* The arena: a (step 0, its cells of N already set) is run nsteps generations.  own >= 0: after step j the cells of N
 * take hull `own`'s coins C(t0 + j) from the ring (all copies the same coin); own < 0: fresh coins.
 * mode 0: death (first generation with face 0 empty); 1: fall A; 2: fall B.  hist[j]: events at step j among elig. */
static v8 *AR0, *AR1;
static u32 hist[2 * KMAX + 2];
static u32 run_arena(int nsteps, int own, u64 t0, int mode, v8 elig) {
  v8 *a = AR0, *b = AR1, alive = ONES, c[8], prevhi = (v8){0};
  u32 cens = 0;
  if (mode == 2) { popslice(a, lay[0], nl[0], c); prevhi = ~lt_mask(c, HI); }
  for (int j = 0; j <= nsteps; j++) hist[j] = 0;
  for (int j = 1; j <= nsteps; j++) {
    step_real(a, b);
    if (own >= 0) { const v8 *s = S[(t0 + (u64)j) % (u64)RK]; for (int i = 0; i < nN; i++) b[Nc[i]] = rep(s, Nc[i], own); }
    else for (int i = 0; i < nN; i++) b[Nc[i]] = coin(Nt[i]);
    { v8 *t = a; a = b; b = t; }
    v8 fd0, oth = (v8){0}, any = (v8){0}, ev;
    for (int k = 0; k < A; k++) any |= a[fc[0][k]];
    fd0 = ~any;
    for (int f = 1; f < nfw; f++) { any = (v8){0}; for (int k = 0; k < A; k++) any |= a[fc[f][k]]; oth |= ~any; }
    if (mode == 0) ev = fd0;
    else {
      popslice(a, lay[0], nl[0], c);
      if (mode == 1) ev = lt_mask(c, LF + 1) & ~oth;
      else { ev = prevhi & lt_mask(c, LO + 1) & ~oth; prevhi = ~lt_mask(c, HI); }
    }
    hist[j] = (u32)pc(ev & alive & elig);
    cens += (u32)pc(oth & ~ev & alive & elig);
    if (mode == 2) alive &= ~(fd0 | oth); else alive &= ~(ev | oth | fd0);
  }
  return cens;
}
static void rep_line(u64 id, char ev, const char *var, int k, int nsteps, int nelig, u32 cens) {
  fprintf(frep, "R %llu %c %s %d %d %u", (unsigned long long)id, ev, var, k, nelig, cens);
  for (int j = 1; j <= nsteps; j++) if (hist[j]) fprintf(frep, " %d:%u", j, hist[j]);
  fputc('\n', frep);
}
static int KS[64], nKS, TKS[64], nTKS, CKS[64], nCKS, FKS[64], nFKS, XW = 24;
static int parse_list(const char *s, int *out) {
  int m = 0; if (!s) return 0;
  while (*s) { out[m++] = (int)strtol(s, (char **)&s, 10); if (*s == ',') s++; }
  return m;
}
static u64 own_mismatch = 0, own_checks = 0;
static void load_own(const v8 *src, int l, int withN) {           /* 512 copies of hull l's real cells (and coins) */
  for (int i = 0; i <= n; i++) AR0[i] = (v8){0};
  for (int k = 0; k < nreal; k++) AR0[real[k]] = rep(src, real[k], l);
  for (int i = 0; i < nN; i++) AR0[Nc[i]] = withN ? rep(src, Nc[i], l) : coin(Nt[i]);
}
static void load_others(const v8 *src, int l, int own_coins, int tdepth) {
  memcpy(AR0, src, sizeof(v8) * (size_t)(n + 1));
  for (int k = 0; k < nreal; k++) { int i = real[k]; if (dep[8 * i] < tdepth) AR0[i] = rep(src, i, l); }
  for (int i = 0; i < nN; i++) AR0[Nc[i]] = own_coins ? rep(src, Nc[i], l) : coin(Nt[i]);
}
static void replay_event(u64 id, char ev, int mode, int l, u64 g, int check) {
  swaprng();
  v8 lb = (v8){0}; lb[l >> 6] = 1ULL << (l & 63);
  if (mode == 0) {
    for (int q = 0; q < nKS; q++) {
      int k = KS[q]; const v8 *src = S[(g - (u64)k) % (u64)RK];
      load_own(src, l, 0);
      u32 cens = run_arena(k + XW, -1, 0, 0, ONES); rep_line(id, ev, "F", k, k + XW, NREP, cens);
      if (check) {
        load_own(src, l, 1);
        cens = run_arena(k, l, g - (u64)k, 0, ONES);
        own_checks++; if (hist[k] != NREP || cens) own_mismatch++;
      }
    }
    for (int q = 0; q < nTKS; q++) {
      int k = TKS[q]; const v8 *src = S[(g - (u64)k) % (u64)RK];
      v8 elig = CM[(g - (u64)k) % (u64)RK] & ~lb;
      static const int td[3] = {1, 2, 4}; static const char *tn[3] = {"T1", "T2", "T4"};
      for (int m = 0; m < 3; m++) {
        load_others(src, l, 0, td[m]);
        u32 cens = run_arena(k, -1, 0, 0, elig); rep_line(id, ev, tn[m], k, k, pc(elig), cens);
      }
    }
  } else {
    for (int q = 0; q < nFKS; q++) {
      int k = FKS[q]; const v8 *src = S[(g - (u64)k) % (u64)RK];
      load_own(src, l, 0);
      u32 cens = run_arena(k, -1, 0, mode, ONES); rep_line(id, ev, "F", k, k, NREP, cens);
    }
  }
  int *cks = mode == 0 ? CKS : FKS, ncks = mode == 0 ? nCKS : nFKS;
  for (int q = 0; q < ncks; q++) {
    int k = cks[q]; const v8 *src = S[(g - (u64)k) % (u64)RK];
    v8 elig = CM[(g - (u64)k) % (u64)RK] & ~lb;
    load_others(src, l, 1, 0);
    u32 cens = run_arena(k, l, g - (u64)k, mode, elig); rep_line(id, ev, "C", k, k, pc(elig), cens);
    load_others(src, l, 0, 0);
    cens = run_arena(k, -1, 0, mode, elig); rep_line(id, ev, "c", k, k, pc(elig), cens);
  }
  swaprng();
}
static int pick_lane(v8 m) {                                    /* a uniformly drawn set bit (instruments' stream) */
  int c = pc(m); if (!c) return -1;
  int t = (int)(rnd2() % (u64)c);
  for (int w = 0; w < 8; w++) { int q = __builtin_popcountll(m[w]); if (t >= q) { t -= q; continue; }
    u64 x = m[w]; while (t--) x &= x - 1; return w * 64 + __builtin_ctzll(x); }
  return -1;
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
static long envl(const char *s, long d) { return getenv(s) ? atol(getenv(s)) : d; }

int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage: see the head of fd.c\n"); return 1; }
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
  int only0 = (int)envl("SK_ONLY0", 0), relevant = (int)envl("SK_RELEVANT", 0), nNall = 0;
  nfw = only0 ? 1 : (int)envl("SK_NF", 8);
  int *pt = malloc(sizeof(int) * (n + 1));
  for (int i = 0; i < n; i++) pt[i] = RD();
  pt[n] = 0;                                              /* the outside: not a real cell */
  fclose(fp);
  for (int i = 0; i < n; i++) {
    int t = pt[i];
    if (t >= 0) {
      int rel = !relevant;
      for (int j = 0; j < 12 && !rel; j++) rel = pt[nb[12 * i + j]] < 0;
      nNall++;
      if (rel) { Nc[nN] = i; Nt[nN++] = t; }
    }
    if (t < 0) real[nreal++] = i;
  }
  for (int f = 0; f < 8; f++) {
    fc[f] = malloc(sizeof(int) * n); int k = 0;
    for (int i = 0; i < n; i++) if (dep[8 * i + f] == 0) fc[f][k++] = i;
    if (f == 0) A = k; else if (k != A) { fprintf(stderr, "faces differ in size\n"); return 1; }
  }
  for (int i = 0; i < n; i++) for (int f = 0; f < nfw; f++) if (pt[i] >= 0 && dep[8 * i + f] == 0) { fprintf(stderr, "a cell of a watched face in N\n"); return 1; }
  for (int d = 0; d < 4; d++) { lay[d] = malloc(sizeof(int) * n); nl[d] = 0; for (int i = 0; i < n; i++) if (dep[8 * i] == d && pt[i] < 0) lay[d][nl[d]++] = i; }
  if (!strcmp(argv[3], "info")) { printf("n %d A %d nN %d nreal %d M %d B %d nNall %d only0 %d\n", n, A, nN, nreal, 0, 0, nNall, only0); return 0; }

  if (!strcmp(argv[3], "trace")) {
    v8 *a = aligned_alloc(64, sizeof(v8) * (n + 1)), *b = aligned_alloc(64, sizeof(v8) * (n + 1));
    memset(a, 0, sizeof(v8) * (n + 1)); memset(b, 0, sizeof(v8) * (n + 1));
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
  if (strcmp(argv[3], "run") || argc < 7) { fprintf(stderr, "unknown mode\n"); return 1; }

  u64 seed = strtoull(argv[4], 0, 10); seed_all(seed);
  u64 gens = strtoull(argv[5], 0, 10);
  const char *out = argv[6]; char fn[1024];
  u64 burn = argc > 7 ? strtoull(argv[7], 0, 10) : 200;
  u64 report = argc > 8 ? strtoull(argv[8], 0, 10) : 1000000;
  if (argc > 9) soup = atof(argv[9]);
  int noguard = (int)envl("SK_NOGUARD", 0), guardall = (int)envl("FD_GUARDALL", 0);
  K = (int)envl("FD_K", 48); KF = (int)envl("FD_KF", 12); RK = K + 2;
  if (K > KMAX || KF > K || (u64)K >= burn || nN > 2048) { fprintf(stderr, "K too large\n"); return 1; }
  int falls = (int)envl("FD_FALLS", 0);
  LF = (int)envl("FD_LF", LF); LA = (int)envl("FD_LA", LA); HI = (int)envl("FD_HI", HI); LO = (int)envl("FD_LO", LO);
  u64 ndump = (u64)envl("FD_DUMP", 0), nrp = (u64)envl("FD_NRP", 0), nchk = (u64)envl("FD_NCHK", 200), frp = (u64)envl("FD_FRP", 0);
  u64 fevery = (u64)envl("FD_FEVERY", 50);
  XW = (int)envl("FD_XW", 24);
  nKS = parse_list(getenv("FD_KS") ? getenv("FD_KS") : "2,3,4,6,8,10,13,16,20,24,30,40", KS);
  nTKS = parse_list(getenv("FD_TKS") ? getenv("FD_TKS") : "4,6,8,10,13,16,20", TKS);
  nCKS = parse_list(getenv("FD_CKS") ? getenv("FD_CKS") : "8,16,24", CKS);
  nFKS = parse_list(getenv("FD_FKS") ? getenv("FD_FKS") : "3,4,5,6", FKS);
  for (int q = 0; q < nKS; q++) if (KS[q] > K || KS[q] + XW > 2 * KMAX) { fprintf(stderr, "FD_KS beyond the ring\n"); return 1; }
  for (int q = 0; q < nTKS; q++) if (TKS[q] > K) { fprintf(stderr, "FD_TKS beyond the ring\n"); return 1; }
  for (int q = 0; q < nCKS; q++) if (CKS[q] > K) { fprintf(stderr, "FD_CKS beyond the ring\n"); return 1; }
  S = malloc(sizeof(v8 *) * RK);
  for (int k = 0; k < RK; k++) { S[k] = aligned_alloc(64, sizeof(v8) * (n + 1)); memset(S[k], 0, sizeof(v8) * (n + 1)); }
  PR = aligned_alloc(64, sizeof(v8) * 32 * RK); memset(PR, 0, sizeof(v8) * 32 * RK);
  CM = aligned_alloc(64, sizeof(v8) * RK); memset(CM, 0, sizeof(v8) * RK);
  AR0 = aligned_alloc(64, sizeof(v8) * (n + 1)); AR1 = aligned_alloc(64, sizeof(v8) * (n + 1));
  memset(AR0, 0, sizeof(v8) * (n + 1)); memset(AR1, 0, sizeof(v8) * (n + 1));
  for (int e = 0; e < NE; e++) cnt[e] = calloc((size_t)(K + 1) * (nN ? nN : 1), sizeof(u64));
  if (ndump) { snprintf(fn, sizeof fn, "%s.dump", out); fdump = fopen(fn, "wb"); }
  if (nrp || frp) { snprintf(fn, sizeof fn, "%s.rep", out); frep = fopen(fn, "w"); }

  v8 *a = S[0];
  static u64 born[NREP], qg[NREP]; static int ql[NREP]; int qh = 0, qt = 0, qn = 0;   /* activation queue (FIFO) */
  for (int r = 0; r < NREP; r++) { reseed(a, r); born[r] = 0; qg[qt] = burn + 1; ql[qt] = r; qt = (qt + 1) % NREP; qn++; }
  v8 *snap = aligned_alloc(64, sizeof(v8) * (n + 1)); memcpy(snap, a, sizeof(v8) * (n + 1));
  v8 *snap2 = aligned_alloc(64, sizeof(v8) * (n + 1)); memcpy(snap2, a, sizeof(v8) * (n + 1));
  v8 cm = (v8){0}, armed = (v8){0}, prevhi = (v8){0};
  u64 exposure = 0, d[8] = {0}, ties = 0, young = 0, settled = 0, frozen = 0, popsum = 0, ndumped = 0, nreplayed = 0, nfr[2] = {0, 0}, evid = 0;
  static u64 aE[NAB], aD0[NAB], aD[NAB];
  for (u64 g = 1; g <= gens; g++) {
    const v8 *pa = S[(g - 1) % (u64)RK]; a = S[g % (u64)RK];
    generation(pa, a);
    while (qn && qg[qh] == g) { cm[ql[qh] >> 6] |= 1ULL << (ql[qh] & 63); qh = (qh + 1) % NREP; qn--; }
    v8 dead = (v8){0}, fdv[8];
    for (int f = 0; f < 8; f++) {
      v8 any = (v8){0};
      if (f < nfw) for (int k = 0; k < A; k++) any |= a[fc[f][k]]; else any = ~any;
      fdv[f] = ~any; dead |= ~any;
    }
    v8 (*pr)[8] = PR[g % (u64)RK];
    for (int dd = 0; dd < 4; dd++) popslice(a, lay[dd], nl[dd], pr[dd]);
    const v8 *c = pr[0];
    exposure += (u64)pc(cm);
    for (int j = 0; j < 8; j++) popsum += (u64)pc(c[j] & cm) << j;

    /* ---- events */
    v8 D = fdv[0] & cm, F1 = (v8){0}, F2 = (v8){0};
    if (anyv(D)) { accumulate(0, D, g, K); accumulate(1, cm & ~D, g, K); }
    if (falls) {
      v8 low1 = lt_mask(c, LF + 1);
      F1 = armed & low1 & cm; armed &= ~low1; armed |= ~lt_mask(c, LA);
      F2 = prevhi & lt_mask(c, LO + 1) & cm & CM[(g - 1) % (u64)RK]; prevhi = ~lt_mask(c, HI);
      accumulate(2, F1, g, KF); accumulate(3, F2, g, KF);
      if (frp && g % fevery == 0) {
        /* every fall of the sampled generation (one fall drawn per generation would leave the other hulls of that
           generation with fewer falls than typical, and the replays of their states from t - k inherit that) */
        for (int r = 0; r < NREP; r++) {
          if (lanebit(F1, r) && nfr[0] < frp) { replay_event(evid++, 'A', 1, r, g, 0); nfr[0]++; }
          if (lanebit(F2, r) && nfr[1] < frp) { replay_event(evid++, 'B', 2, r, g, 0); nfr[1]++; }
        }
      }
    }
    if (anyv(D) && (ndumped < ndump || nreplayed < nrp)) {
      for (int r = 0; r < NREP; r++) if (lanebit(D, r)) {
        if (ndumped < ndump) { dump_record(0, r, g); int cl = pick_lane(cm & ~D); if (cl >= 0) dump_record(1, cl, g); else dump_record(1, r, g); ndumped++; }
        if (nreplayed < nrp) { replay_event(evid++, 'D', 0, r, g, nreplayed < nchk); nreplayed++; }
      }
    }

    for (int w = 0; w < 8; w++) while (dead[w]) {
      int s = __builtin_ctzll(dead[w]); dead[w] &= dead[w] - 1; int r = w * 64 + s;
      u64 age = g - born[r], bit = 1ULL << s;
      if (age > burn) {
        int nd = 0, f0 = (int)((fdv[0][w] >> s) & 1);
        for (int f = 0; f < 8; f++) if ((fdv[f][w] >> s) & 1) { d[f]++; nd++; }
        if (f0 && nd > 1) ties++;
        int k = agebin(age); aD[k] += (u64)nd; aD0[k] += (u64)f0;
      } else young++;
      age_exposure(aE, age, burn);
      reseed(a, r); born[r] = g; cm[w] &= ~bit; armed[w] &= ~bit; prevhi[w] &= ~bit;
      for (int i = 0; i < n; i++) { setbit(snap, i, r, !bitof(a, i, r)); setbit(snap2, i, r, !bitof(a, i, r)); }
      /* a lane still waiting in the queue is young: its old entry would activate it too early, so rebuild the queue */
      int m = 0; static u64 tg[NREP]; static int tl[NREP];
      for (int q = 0, h = qh; q < qn; q++, h = (h + 1) % NREP) if (ql[h] != r) { tg[m] = qg[h]; tl[m++] = ql[h]; }
      tg[m] = g + burn + 1; tl[m++] = r;
      memcpy(qg, tg, sizeof(u64) * m); memcpy(ql, tl, sizeof(int) * m); qh = 0; qn = m; qt = m % NREP;
    }
    /* settled / frozen guard, as sk.c (FD_GUARDALL: every real cell compared even when there are coins) */
    for (int pass = 0; pass < (noguard ? 0 : nN ? 2 : 1); pass++) {
      u64 per = pass ? 792 : 840; v8 *sp = pass ? snap2 : snap;
      if (g % per) continue;
      v8 df = (v8){0};
      if (nN && !guardall) for (int k = 0; k < A; k++) df |= a[fc[0][k]] ^ sp[fc[0][k]];
      else for (int k = 0; k < nreal; k++) df |= a[real[k]] ^ sp[real[k]];
      for (int r = 0; r < NREP; r++) if (!((df[r >> 6] >> (r & 63)) & 1)) {
        if (nN && !guardall) frozen++; else settled++;
        u64 age = g - born[r], bit = 1ULL << (r & 63); int w = r >> 6;
        age_exposure(aE, age, burn);
        reseed(a, r); born[r] = g; cm[w] &= ~bit; armed[w] &= ~bit; prevhi[w] &= ~bit;
        for (int i = 0; i < n; i++) { setbit(snap, i, r, !bitof(a, i, r)); setbit(snap2, i, r, !bitof(a, i, r)); }
        int m = 0; static u64 tg[NREP]; static int tl[NREP];
        for (int q = 0, h = qh; q < qn; q++, h = (h + 1) % NREP) if (ql[h] != r) { tg[m] = qg[h]; tl[m++] = ql[h]; }
        tg[m] = g + burn + 1; tl[m++] = r;
        memcpy(qg, tg, sizeof(u64) * m); memcpy(ql, tl, sizeof(int) * m); qh = 0; qn = m; qt = m % NREP;
      }
      memcpy(sp, a, sizeof(v8) * (n + 1));
    }
    CM[g % (u64)RK] = cm;
    if (g % report == 0 || g == gens) {
      printf("RES n %d A %d nN %d M 0 seed %llu gens %llu exposure %llu d", n, A, nNall, (unsigned long long)seed,
             (unsigned long long)g, (unsigned long long)exposure);
      for (int f = 0; f < 8; f++) printf(" %llu", (unsigned long long)d[f]);
      printf(" ties %llu young %llu settled %llu frozen %llu popsum %llu falls %llu %llu own_checks %llu own_mismatch %llu\n",
             (unsigned long long)ties, (unsigned long long)young, (unsigned long long)settled, (unsigned long long)frozen,
             (unsigned long long)popsum, (unsigned long long)nev[2], (unsigned long long)nev[3],
             (unsigned long long)own_checks, (unsigned long long)own_mismatch);
      if (only0 || relevant || nfw != 8 || noguard || guardall) printf("OPT only0 %d relevant %d coins_drawn %d nf %d noguard %d guardall %d\n", only0, relevant, nN, nfw, noguard, guardall);
      u64 tE[NAB]; memcpy(tE, aE, sizeof(tE));
      for (int r = 0; r < NREP; r++) age_exposure(tE, g - born[r], burn);
      for (int k = 0; k < NAB; k++) if (tE[k]) printf("AGE %llu %llu %llu %llu\n", (unsigned long long)aedge[k],
                                                      (unsigned long long)tE[k], (unsigned long long)aD0[k], (unsigned long long)aD[k]);
      fflush(stdout);
      if (frep) fflush(frep);
    }
  }
  snprintf(fn, sizeof fn, "%s.sum", out);
  FILE *o = fopen(fn, "w");
  fprintf(o, "PAR n %d A %d nN %d K %d KF %d LF %d LA %d HI %d LO %d seed %llu gens %llu exposure %llu d0 %llu\n", n, A, nN, K, KF, LF, LA, HI, LO,
          (unsigned long long)seed, (unsigned long long)gens, (unsigned long long)exposure, (unsigned long long)d[0]);
  for (int i = 0; i < nN; i++) {
    int mo = 1 << 30; for (int f = 1; f < 8; f++) if (dep[8 * Nc[i] + f] < mo) mo = dep[8 * Nc[i] + f];
    fprintf(o, "NC %d %d %d %d %d\n", i, Nc[i], Nt[i], dep[8 * Nc[i]], mo);
  }
  for (int e = 0; e < NE; e++) {
    fprintf(o, "EV %d %llu\n", e, (unsigned long long)nev[e]);
    if (!nev[e]) continue;
    int lags = e < 2 ? K : KF;
    for (int k = 1; k <= lags; k++) for (int i = 0; i < nN; i++) fprintf(o, "CNT %d %d %d %llu\n", e, k, i, (unsigned long long)cnt[e][(size_t)k * nN + i]);
    for (int dd = 0; dd < 4; dd++) for (int k = 0; k <= lags; k++) fprintf(o, "PS %d %d %d %llu\n", e, dd, k, (unsigned long long)psum[e][dd][k]);
  }
  fclose(o);
  if (fdump) fclose(fdump);
  if (frep) fclose(frep);
  return 0;
}
