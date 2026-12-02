/* ffsw.c (research/blast/ffsw): rare-event splitting (fixed-effort forward flux) for the death of a wrapped face on
 * the SKIN CHAIN, 512 lanes bit-sliced (AVX-512 through gcc vector extensions).
 *
 * Vessel: 8 consecutive {111} layers l = 0..7 (cubes (i,j,k), l = i+j+k; a cell = the +a face of a cube, doubled
 * coordinates 2(i,j,k)+e_a), periodic in the plane under cube translations (x,y,-x-y), (x,y) in the lattice spanned
 * by (H,K),(0,D); A = 3HD cells a layer; cell id = (l*H*D + i'*D + j')*3 + a with i' = i mod H, j' = (j - floor(i/H)K)
 * mod D; everything outside the 8 layers is dead (T2).
 *
 * Skin chain with L real layers: the state is the configuration of layers 0..L-1 (L*A bits). One step: draw every
 * cell of layers L and L+1 (L+1 only if < 8) as an independent coin of its layer's bias (CB-bit thresholds), then
 * apply gump's rule B45/S345 synchronously to layers 0..L-1 (they read layers <= L+1 only). Death: layer 0 empty
 * (absorbing by T2). L = 8 is gump itself on the slab (no coins).
 *
 *   ffsw H K D dens SEED GENS                       gump (L = 8): layer densities, face population, deaths of either face
 *   ffsw H K D brute SEED GENS L B_L,B_L+1          the chain by brute force: exposure, deaths, ln tau
 *   ffsw H K D ffs SEED REPS L B_L,B_L+1 G0 M ZA Z0 DLAM [DUMPFILE]
 *        REPS independent replications of: basin run of G0 generations x 512 lanes (after 200 of ageing) counting
 *        first crossings of lam0 since the last visit to {pop >= lamA}; then for interfaces lam0 > lam0-DLAM > ... > 0,
 *        M trials each, every trial started from a uniformly drawn stored crossing state of the previous interface
 *        and run until pop <= next interface (stored) or pop >= lamA (failed). rate = flux * prod(successes/M).
 *        lamA = round(mu - ZA*sd), lam0 = round(mu - Z0*sd) from one pilot run (seed 99991, the same for every REP).
 *   ffsw H K D ffslook SEED REPS L BIASES G0 M LAMA LAM0 DLAM LK [LM LB]   look-ahead coordinate (README, "The estimator")
 *   ffsw H K D commit SEED GENS L BIASES NDEATH R; ffsw H K D qpath SEED GENS L BIASES NDEATH WIN CMAX SMIN [OUT];
 *   ffsw H K D cpath SEED GENS L BIASES NDEATH OUT        commitment tables, committor along death paths, coins under them
 *   -DLIB: the stepper, the coins and the lane tools for validate.py.
 */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef uint64_t u64;
#define W 8
#define NL 512
#define NB 9
#define T0 200
#define CB 12
#define MLAY 8
#ifndef LOOK
#define LOOK 1      /* 1: the progress coordinate is the face population one generation ahead (states are stored one step back) */
#endif
typedef u64 vec __attribute__((vector_size(64)));
static int H_, K_, D_, A, n, Lr = 8;
static int *nb;
static vec *a, *b;
static unsigned cth[MLAY];
static u64 sm;
static vec xs0, xs1, xs2, xs3;
static inline u64 fin64(u64 z) { z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31); }
static inline u64 rnd(void) { return fin64(sm += 0x9e3779b97f4a7c15ULL); }
static inline vec rotl(vec x, int k) { return (x << k) | (x >> (64 - k)); }
static inline vec vnext(void) {                       /* 8 independent xoshiro256++ streams */
  vec r = rotl(xs0 + xs3, 23) + xs0, t = xs1 << 17;
  xs2 ^= xs0; xs3 ^= xs1; xs1 ^= xs2; xs0 ^= xs3; xs2 ^= t; xs3 = rotl(xs3, 45); return r;
}
void seed_all(u64 seed) {
  sm = fin64(seed * 0x2545F4914F6CDD1DULL + 7); u64 s2 = fin64(fin64(seed + 0x632BE59BD9B4E019ULL) ^ 0xD1B54A32D192ED03ULL);
  vec *st[4] = {&xs0, &xs1, &xs2, &xs3};
  for (int v = 0; v < 4; v++) for (int w = 0; w < W; w++) (*st[v])[w] = fin64(s2 += 0x9e3779b97f4a7c15ULL);
}
static int fdiv(int x, int m) { int q = x / m; if (x % m < 0) q--; return q; }
static int cid(int l, int i, int j, int ax) { int q = fdiv(i, H_); i -= q * H_; j = (((j - q * K_) % D_) + D_) % D_; return (l * H_ * D_ + i * D_ + j) * 3 + ax; }
int geom(int H, int K, int D) {
  H_ = H; K_ = K; D_ = D; A = 3 * H * D; n = MLAY * A;
  nb = malloc(sizeof(int) * 12 * (size_t)n);
  for (int l = 0; l < MLAY; l++) for (int i = 0; i < H; i++) for (int j = 0; j < D; j++) for (int ax = 0; ax < 3; ax++) {
    int k = l - i - j, me = cid(l, i, j, ax), p[3] = {2 * i, 2 * j, 2 * k}, bx = (ax + 1) % 3, cx = (ax + 2) % 3, t = 0, o[12][3];
    p[ax] += 1; memset(o, 0, sizeof o);
    for (int sb = -2; sb <= 2; sb += 4) for (int sc = -2; sc <= 2; sc += 4) { o[t][bx] = sb; o[t][cx] = sc; t++; }
    for (int sa = -1; sa <= 1; sa += 2) for (int u = 0; u < 2; u++) for (int st = -1; st <= 1; st += 2) { o[t][ax] = sa; o[t][u ? cx : bx] = st; t++; }
    for (t = 0; t < 12; t++) {
      int q[3] = {p[0] + o[t][0], p[1] + o[t][1], p[2] + o[t][2]}, a2 = (q[0] & 1) ? 0 : (q[1] & 1) ? 1 : 2, c[3];
      for (int x = 0; x < 3; x++) c[x] = (q[x] - (x == a2)) / 2;
      int l2 = c[0] + c[1] + c[2];
      nb[12 * me + t] = (l2 >= 0 && l2 < MLAY) ? cid(l2, c[0], c[1], a2) : n;
    }
  }
  a = aligned_alloc(64, (size_t)(n + 1) * 64); b = aligned_alloc(64, (size_t)(n + 1) * 64);
  memset(a, 0, (size_t)(n + 1) * 64); memset(b, 0, (size_t)(n + 1) * 64); return n;
}
#define FA(s, c, p, q, r) do { vec t_ = (p) ^ (q); s = t_ ^ (r); c = ((p) & (q)) | (t_ & (r)); } while (0)
static inline vec rule(const vec *x, vec me) {         /* B45/S345 on the 12-neighbour count */
  vec s0, c0, s1, c1, s2, c2, s3, c3, u, cu, b0, cv, p, cp, q, cq, b1, cw, b2, b3;
  FA(s0, c0, x[0], x[1], x[2]); FA(s1, c1, x[3], x[4], x[5]); FA(s2, c2, x[6], x[7], x[8]); FA(s3, c3, x[9], x[10], x[11]);
  FA(u, cu, s0, s1, s2); b0 = u ^ s3; cv = u & s3;
  FA(p, cp, c0, c1, c2); FA(q, cq, c3, cu, cv); b1 = p ^ q; cw = p & q;
  FA(b2, b3, cp, cq, cw);
  return ~b3 & ((b2 & ~b1) | (me & ~b2 & b1 & b0));
}
void step(void) {                                      /* layers 0..Lr-1 from the present state of layers 0..Lr+1 */
  int nr = Lr * A;
  for (int i = 0; i < nr; i++) { const int *q = nb + 12 * (size_t)i; vec x[12]; for (int t = 0; t < 12; t++) x[t] = a[q[t]]; b[i] = rule(x, a[i]); }
  vec *t = a; a = b; b = t;
}
void coins(void) {                                     /* fresh coins on layers Lr, Lr+1 of the present state */
  for (int l = Lr; l < Lr + 2 && l < MLAY; l++) {
    unsigned th = cth[l]; vec *x = a + (size_t)l * A;
    if (th == 0) { memset(x, 0, (size_t)A * 64); continue; }
    if (th >= (1u << CB)) { memset(x, 0xff, (size_t)A * 64); continue; }
    int z = __builtin_ctz(th);
    for (int i = 0; i < A; i++) { vec r = vnext(); for (int k = z + 1; k < CB; k++) { vec y = vnext(); r = ((th >> k) & 1) ? (y | r) : (y & r); } x[i] = r; }
  }
}
static vec cc[NB];
static void popcount(int layer) { for (int k = 0; k < NB; k++) cc[k] = (vec){0};
  const vec *x0 = a + (size_t)layer * A;
  for (int i = 0; i < A; i++) { vec x = x0[i]; for (int k = 0; k < NB; k++) { vec t = cc[k] & x; cc[k] ^= x; x = t; } } }
static inline int lanepop(int l) { int p = 0, w = l >> 6, s = l & 63; for (int k = 0; k < NB; k++) p |= (int)((cc[k][w] >> s) & 1) << k; return p; }
static vec lt_const(int c) { vec lt = (vec){0}, eq = ~(vec){0};      /* lanes with pop < c */
  if (c >= (1 << NB)) return eq; if (c <= 0) return lt;
  for (int k = NB - 1; k >= 0; k--) { if ((c >> k) & 1) { lt |= eq & ~cc[k]; eq &= cc[k]; } else eq &= ~cc[k]; } return lt; }
static void lane_load(int l, const u64 *cfg, int nbits) { int w = l >> 6; u64 bit = 1ULL << (l & 63);
  for (int i = 0; i < nbits; i++) { u64 x = a[i][w]; a[i][w] = (x & ~bit) | ((0 - ((cfg[i >> 6] >> (i & 63)) & 1)) & bit); } }
static void lane_store(const vec *src, int l, u64 *cfg, int nbits) { int w = l >> 6, s = l & 63; memset(cfg, 0, (size_t)((nbits + 63) / 64) * 8);
  for (int i = 0; i < nbits; i++) cfg[i >> 6] |= ((src[i][w] >> s) & 1) << (i & 63); }
static void soup(int l) { int w = l >> 6; u64 bit = 1ULL << (l & 63), th = (u64)(0.35 * 18446744073709551616.0); int nr = Lr * A;
  for (int i = 0; i < nr; i++) { if (rnd() < th) a[i][w] |= bit; else a[i][w] &= ~bit; } }
#ifdef LIB
void v_set(int lane, const uint8_t *c) { for (int i = 0; i < n; i++) a[i][lane >> 6] = (a[i][lane >> 6] & ~(1ULL << (lane & 63))) | ((u64)(c[i] & 1) << (lane & 63)); }
void v_get(int lane, uint8_t *c) { for (int i = 0; i < n; i++) c[i] = (a[i][lane >> 6] >> (lane & 63)) & 1; }
void v_clear(void) { memset(a, 0, (size_t)(n + 1) * 64); memset(b, 0, (size_t)(n + 1) * 64); }
void v_swap(int i, int j, int v) { nb[12 * i + j] = v; }
int v_nb(int i, int j) { return nb[12 * i + j]; }
void v_chain(int L, int t0, int t1) { Lr = L; if (L < MLAY) cth[L] = t0; if (L + 1 < MLAY) cth[L + 1] = t1; }
int v_A(void) { return A; }
void v_pops(int layer, int *out) { popcount(layer); for (int l = 0; l < NL; l++) out[l] = lanepop(l); }
void v_lt(int layer, int c, uint8_t *out) { popcount(layer); vec m = lt_const(c); for (int l = 0; l < NL; l++) out[l] = (m[l >> 6] >> (l & 63)) & 1; }
void v_roundtrip(int from, int to) { int nbits = Lr * A; u64 *cfg = malloc((size_t)((nbits + 63) / 64) * 8); lane_store(a, from, cfg, nbits); lane_load(to, cfg, nbits); free(cfg); }
#else
typedef struct { long cnt, cap; int nw; u64 *cfg; int *par, *tm, *root; short *pop; float *sc; } pool;
static void pool_init(pool *p, long cap, int nw) { p->cnt = 0; p->cap = cap; p->nw = nw; p->cfg = malloc((size_t)cap * nw * 8); p->par = malloc(sizeof(int) * cap); p->tm = malloc(sizeof(int) * cap); p->root = malloc(sizeof(int) * cap); p->sc = malloc(sizeof(float) * cap); p->pop = malloc(sizeof(short) * cap);
  if (!p->cfg || !p->par || !p->tm || !p->pop) { fprintf(stderr, "out of memory\n"); exit(3); } }
static void pool_free(pool *p) { free(p->cfg); free(p->par); free(p->tm); free(p->root); free(p->sc); free(p->pop); p->cfg = 0; p->cnt = 0; }
#define MAXST 400
/* Band holes. v = a shortest vector of the period lattice (hex coordinates); the coordinate across it, w6 = 6x v2 - 6y v1
 * with (6x, 6y) = (6i + 3[a=0] - 2l - 1, 6j + 3[a=1] - 2l - 1), is defined mod 6HD; cells of a face layer are binned by it
 * (bin width = gcd of the differences). A band (b, w) = bins b..b+w-1 (cyclic); it wraps the torus along v. */
static int nbins, *binof[2], *bincnt[2], bandv[2], holes_on; static double *Nocc, *Nnew, Nsamp;
static int gcd_(int x, int y) { x = abs(x); y = abs(y); while (y) { int t = x % y; x = y; y = t; } return x; }
static void bands_init(void) {
  int best = 1 << 30, n6 = 6 * H_ * D_;
  for (int m = -12; m <= 12; m++) for (int j = -40; j <= 40; j++) { int x = m * H_, y = m * K_ + j * D_, q = x * x + x * y + y * y; if (q > 0 && q < best) { best = q; bandv[0] = x; bandv[1] = y; } }
  int *w6 = malloc(sizeof(int) * 2 * A), g = n6, ref = 0;
  for (int f = 0; f < 2; f++) { int l = f ? MLAY - 1 : 0;
    for (int i = 0; i < H_; i++) for (int j = 0; j < D_; j++) for (int ax = 0; ax < 3; ax++) { int c = cid(l, i, j, ax) - l * A;
      int x6 = 6 * i + 3 * (ax == 0) - 2 * l - 1, y6 = 6 * j + 3 * (ax == 1) - 2 * l - 1; w6[f * A + c] = (((x6 * bandv[1] - y6 * bandv[0]) % n6) + n6) % n6; }
    if (f == 0) ref = w6[0];
    for (int c = 0; c < A; c++) g = gcd_(g, w6[f * A + c] - (f ? w6[A] : ref)); }
  nbins = n6 / g;
  for (int f = 0; f < 2; f++) { binof[f] = malloc(sizeof(int) * A); bincnt[f] = calloc(nbins, sizeof(int)); int r0 = w6[f * A] % g;
    for (int c = 0; c < A; c++) { binof[f][c] = ((w6[f * A + c] - r0) / g) % nbins; bincnt[f][binof[f][c]]++; } }
  Nocc = calloc(nbins + 1, sizeof(double)); Nnew = calloc(nbins + 1, sizeof(double)); free(w6);
}
static inline double vpop(vec x) { long t = 0; for (int w = 0; w < W; w++) t += __builtin_popcountll(x[w]); return (double)t; }
static void bands_count(const long *age) {            /* call after step, before the lane loop */
  static vec *occ, *pocc, *E, *PE; static int first = 1;
  if (!occ) { occ = aligned_alloc(64, (size_t)2 * nbins * 64); pocc = aligned_alloc(64, (size_t)2 * nbins * 64); E = aligned_alloc(64, (size_t)nbins * 64); PE = aligned_alloc(64, (size_t)nbins * 64); }
  vec cnt = (vec){0}; long nc = 0; popcount(3); vec lo3 = lt_const(A / 10); popcount(4); vec lo4 = lt_const(A / 10);      /* lanes whose mid-slab is nearly dead are left out */
  for (int l = 0; l < NL; l++) if (age[l] + 1 > T0 + 1 && !(((lo3[l >> 6] & lo4[l >> 6]) >> (l & 63)) & 1)) { cnt[l >> 6] |= 1ULL << (l & 63); nc++; }
  for (int f = 0; f < 2; f++) { vec *oc = occ + (size_t)f * nbins, *po = pocc + (size_t)f * nbins; const vec *x = a + (size_t)(f ? MLAY - 1 : 0) * A;
    memcpy(po, oc, (size_t)nbins * 64); memset(oc, 0, (size_t)nbins * 64);
    for (int c = 0; c < A; c++) oc[binof[f][c]] |= x[c];
    if (first) continue;
    for (int bq = 0; bq < nbins; bq++) { E[bq] = ~oc[bq] & cnt; PE[bq] = ~po[bq]; }
    for (int w = 1; w <= nbins; w++) { double s1 = 0, s2 = 0; int any = 0;
      for (int bq = 0; bq < nbins; bq++) { vec e = E[bq]; int nz = 0; for (int q = 0; q < W; q++) nz |= e[q] != 0; if (!nz) continue; any = 1; s1 += vpop(e); s2 += vpop(e & ~PE[bq]); }
      Nocc[w] += s1; Nnew[w] += s2; if (!any || w == nbins) break;
      for (int bq = 0; bq < nbins; bq++) { int nx = (bq + w) % nbins; E[bq] &= ~oc[nx]; PE[bq] &= ~po[nx]; } }
  }
  if (!first) Nsamp += (double)nc; first = 0;
}
static int lamA, lam0, dlam, nst, lam[MAXST];
/* Progress coordinate. coord 0: the face population. coord 1: PHI = sum over the clusters of the face (connected through the
 * 6 in-layer neighbours) of fsc(size), a stand-in for -ln P(no cluster regrows the face); PHI = 1e9 when the population
 * exceeds PMAX. Any function of the state gives an unbiased estimate; a good one gives a small variance. */
static int coord, PMAX; static double LA, L0, LV[MAXST];
static int (*inl)[6], *ninl;
static double fsc(int k) { static const double t[13] = {0, 0.105, 0.456, 1.29, 2.0, 2.55, 3.1, 4.0, 4.6, 5.3, 5.9, 6.5, 7.0}; return k <= 12 ? t[k] : 0.6 * k; }
static void phi_init(void) { inl = malloc(sizeof(int[6]) * A); ninl = calloc(A, sizeof(int));
  for (int c = 0; c < A; c++) for (int t = 0; t < 12; t++) if (nb[12 * c + t] < A) inl[c][ninl[c]++] = nb[12 * c + t]; }
static double phi_lane(int l) { static unsigned char al[512]; static int list[512], st[512]; int w = l >> 6, sh = l & 63, m = 0; double tot = 0;
  for (int c = 0; c < A; c++) { al[c] = (a[c][w] >> sh) & 1; if (al[c]) list[m++] = c; }
  for (int q = 0; q < m; q++) { int c = list[q]; if (al[c] != 1) continue; int sp = 0, size = 0; st[sp++] = c; al[c] = 2;
    while (sp) { int x = st[--sp]; size++; for (int t = 0; t < ninl[x]; t++) { int y = inl[x][t]; if (al[y] == 1) { al[y] = 2; st[sp++] = y; } } }
    tot += fsc(size); }
  return tot; }
static double pilot_mu, pilot_sd;
#define GUARD 840
#define STUCK 2000
#define TMAXT 3000     /* a trial longer than this is a failure: the face sits in the immortal class */
static long ntimeout;
static long nstuck; static double stuckpop;
static vec *snap; static long nfrozen;
#define MOVT 48
static const char *movie_path; static long movie_max = 4000;

/* basin / brute run. mode 0: gump (Lr = 8, a life ends when layer 0 or layer 7 is empty); mode 1: chain brute;
 * mode 2: chain, also collecting first crossings of lam0 into P (reservoir of P->cap). Returns exposure. */
static double basin(long gens, int mode, pool *P, long *ncross_, long *deaths_, double *mu_, double *sd_, int verbose) {
  static long age[NL]; static unsigned char armed[NL]; static int p7[NL];
  double E = 0, s1 = 0, s2 = 0, LYs[MLAY] = {0}, LYn = 0; long ncross = 0, deaths = 0, d0 = 0, d7 = 0;
  int nbits = Lr * A; static long hist[1 << NB]; memset(hist, 0, sizeof hist);
  static short ring[NL][64][MLAY]; static double hs[64][MLAY], hq[64][MLAY]; static long hn; int dh = verbose == 3 && mode == 1; if (dh) { memset(hs, 0, sizeof hs); memset(hq, 0, sizeof hq); hn = 0; }
  static vec *fring; static FILE *mov; if (dh && movie_path) { fring = aligned_alloc(64, (size_t)MOVT * 2 * A * 64); memset(fring, 0, (size_t)MOVT * 2 * A * 64); mov = fopen(movie_path, "wb"); int hd[4] = {A, MOVT, 2, H_ * 1000000 + K_ * 1000 + D_}; fwrite(hd, 4, 4, mov); }
  for (int l = 0; l < NL; l++) { soup(l); age[l] = 0; armed[l] = 0; }
  coins();
  for (long g = 0; g < gens + T0; g++) {
    step(); coins();
    if (mode == 0 && holes_on && g >= T0) bands_count(age);
    if (mode == 0 && g % GUARD == 0) {                /* a lane whose whole state repeats after GUARD generations is frozen debris: restarted, not a death */
      if (!snap) { snap = aligned_alloc(64, (size_t)n * 64); memset(snap, 0, (size_t)n * 64); }
      vec df = (vec){0}; for (int i = 0; i < n; i++) { df |= a[i] ^ snap[i]; snap[i] = a[i]; }
      if (g > 0) for (int l = 0; l < NL; l++) if (!((df[l >> 6] >> (l & 63)) & 1) && age[l] > GUARD) { nfrozen++; soup(l); age[l] = 0; armed[l] = 0; }
    }
    if (mode == 0) { popcount(7); for (int l = 0; l < NL; l++) p7[l] = lanepop(l);
      if (g >= T0 && (g & 7) == 0) { for (int y = 0; y < MLAY; y++) { popcount(y); for (int l = 0; l < NL; l++) if (age[l] + 1 > T0) LYs[y] += lanepop(l); } for (int l = 0; l < NL; l++) if (age[l] + 1 > T0) LYn += 1; } }
    if (dh && mov) memcpy(fring + (size_t)(g % MOVT) * 2 * A, a, (size_t)2 * A * 64);
    if (dh) for (int y = 1; y < Lr; y++) { popcount(y); for (int l = 0; l < NL; l++) ring[l][g & 63][y] = (short)lanepop(l); }
    popcount(0);
    for (int l = 0; l < NL; l++) {
      int p = lanepop(l); age[l]++; int counted = age[l] > T0;
      if (dh) { ring[l][g & 63][0] = (short)p; if (p == 0 && age[l] > T0 + 64) { hn++;
        if (mov && hn <= movie_max) { static unsigned char buf[2 * 512]; for (int k = MOVT - 1; k >= 0; k--) { const vec *fr = fring + (size_t)((g - k) % MOVT) * 2 * A; for (int i = 0; i < 2 * A; i++) buf[i] = (fr[i][l >> 6] >> (l & 63)) & 1; fwrite(buf, 1, 2 * A, mov); } } for (int k = 0; k < 64; k++) for (int y = 0; y < Lr; y++) { double v = ring[l][(g - k) & 63][y]; hs[k][y] += v; hq[k][y] += v * v; } } }
      if (counted) { E += 1; s1 += p; s2 += (double)p * p; hist[p]++; }
      if (mode >= 1) { static int lastp[NL]; static long since[NL];        /* a face unchanged in population for STUCK generations: frozen debris over dead layers, restarted, not a death */
        if (p != lastp[l] || age[l] <= 1) { lastp[l] = p; since[l] = g; }
        else if (g - since[l] >= STUCK && p > 0) { nstuck++; stuckpop += p; if (counted) { E -= STUCK; s1 -= (double)STUCK * p; s2 -= (double)STUCK * p * p; hist[p] -= STUCK; } soup(l); age[l] = 0; armed[l] = 0; since[l] = g; continue; } }
      int dead0 = p == 0, dead7 = mode == 0 && p7[l] == 0;
      if (dead0 || dead7) { if (counted) { deaths++; d0 += dead0; d7 += dead7; } soup(l); age[l] = 0; armed[l] = 0; continue; }
      if (mode == 2) {
        double sc = !coord ? (double)p : p > PMAX ? 1e9 : phi_lane(l);
        if (sc >= LA) armed[l] = 1;
        else if (armed[l] && sc <= L0) { armed[l] = 0;
          if (counted) { long slot = -1; if (P->cnt < P->cap) slot = P->cnt++; else { u64 j = rnd() % (u64)(ncross + 1); if (j < (u64)P->cap) slot = (long)j; }
            ncross++; if (slot >= 0) { lane_store(LOOK ? b : a, l, P->cfg + (size_t)slot * P->nw, nbits); P->par[slot] = -1; P->root[slot] = (int)slot; P->tm[slot] = 0; P->pop[slot] = (short)p; P->sc[slot] = (float)sc; } } }
      }
    }
  }
  double mu = s1 / E, sd = sqrt(s2 / E - mu * mu);
  if (verbose) {
    printf("BASIN mode %d A %d L %d exposure %.6e deaths %ld (layer0 %ld layer7 %ld) pop_mean %.4f pop_sd %.4f", mode, A, Lr, E, deaths, d0, d7, mu, sd);
    if (deaths) printf(" lntau_face %.4f +- %.4f", log((mode == 0 ? 2 : 1) * E / (mode == 0 ? d0 + d7 : deaths)), 1 / sqrt((double)(mode == 0 ? d0 + d7 : deaths)));
    printf("\n");
    if (mode == 1) printf("STUCK faces restarted (population unchanged for %d generations; their exposure removed) %ld mean_pop %.2f\n", STUCK, nstuck, nstuck ? stuckpop / nstuck : 0.0);
    if (mode == 0) printf("GUARD frozen lanes restarted (state repeats after %d generations) %ld\n", GUARD, nfrozen);
    if (mode == 0) { printf("LAYERS"); for (int y = 0; y < MLAY; y++) printf(" %.5f", LYs[y] / LYn / A); printf("\n"); }
    if (mode == 0 && holes_on) { printf("BANDS v %d %d loop2 %d nbins %d cells_per_bin", bandv[0], bandv[1], bandv[0] * bandv[0] + bandv[0] * bandv[1] + bandv[1] * bandv[1], nbins); for (int q = 0; q < 6 && q < nbins; q++) printf(" %d", bincnt[0][q]);
      printf(" lane_generations %.6e (x2 faces x nbins positions)\n", Nsamp);
      for (int w = 1; w <= nbins; w++) if (Nocc[w] > 0) printf("BAND w %d empty %.0f newly_empty %.0f\n", w, Nocc[w], Nnew[w]); }
    if (dh && hn) { printf("DEATHHIST deaths %ld: generations before death, then mean(sd) of the population of each real layer\n", hn); for (int k = 0; k < 40; k++) { printf("  -%2d", k); for (int y = 0; y < Lr; y++) { double m = hs[k][y] / hn; printf("  %6.2f(%5.2f)", m, sqrt(hq[k][y] / hn - m * m)); } printf("\n"); } }
    if (verbose > 1) { printf("HIST"); for (int p = 0; p <= A; p++) if (hist[p]) printf(" %d:%ld", p, hist[p]); printf("\n"); }
  }
  if (ncross_) *ncross_ = ncross; if (deaths_) *deaths_ = deaths; if (mu_) *mu_ = mu; if (sd_) *sd_ = sd;
  return E;
}

static double ffs_once(u64 seed, long G0, long M, int verbose, const char *dump, double *flux_out) {
  seed_all(seed);
  int nbits = Lr * A, nw = (nbits + 63) / 64; long N0cap = 400000;
  static pool pools[MAXST]; int keep = dump != 0;
  pool_init(&pools[0], N0cap, nw);
  long ncross, bdeaths; double E = basin(G0, 2, &pools[0], &ncross, &bdeaths, 0, 0, 0);
  double flux = (double)ncross / E, lnP = 0; if (flux_out) *flux_out = flux;
  if (verbose) printf("  basin: exposure %.4e crossings %ld stored %ld deaths %ld flux %.6e\n", E, ncross, pools[0].cnt, bdeaths, flux);
  if (ncross == 0) return INFINITY;
  static int src[NL], t0s[NL]; static long start[NL]; long gstep = 0; double tot_lanegens = 0;
  for (int s = 0; s < nst; s++) {
    pool *cur = &pools[s], *nxt = &pools[s + 1]; double ln = LV[s + 1]; static float scl[NL];
    pool_init(nxt, M, nw);
    long launched = 0, done = 0, succ = 0; u64 run[W] = {0}; int nrun = 0; double dur_s = 0, dur_f = 0, tm_s = 0;
    while (done < M) {
      if (launched < M && nrun < NL) for (int l = 0; l < NL && launched < M; l++) {
        if ((run[l >> 6] >> (l & 63)) & 1) continue;
        for (;;) {
          if (launched >= M) break;
          long r = (long)(rnd() % (u64)cur->cnt); launched++;
          if (cur->sc[r] <= ln) { long k = nxt->cnt++; memcpy(nxt->cfg + (size_t)k * nw, cur->cfg + (size_t)r * nw, (size_t)nw * 8); nxt->par[k] = (int)r; nxt->root[k] = cur->root[r]; nxt->tm[k] = cur->tm[r]; nxt->pop[k] = cur->pop[r]; nxt->sc[k] = cur->sc[r]; succ++; done++; tm_s += cur->tm[r]; continue; }
          lane_load(l, cur->cfg + (size_t)r * nw, nbits); src[l] = (int)r; t0s[l] = cur->tm[r] - LOOK; start[l] = gstep; run[l >> 6] |= 1ULL << (l & 63); nrun++; break;
        }
      }
      if (nrun == 0) continue;
      step(); coins(); gstep++; tot_lanegens += nrun;
      popcount(0); vec le, ge;
      if (!coord) { le = lt_const((int)ln + 1); ge = ~lt_const(lamA); }
      else { vec lowp = lt_const(PMAX + 1); le = (vec){0}; ge = ~lowp;
        for (int w = 0; w < W; w++) { u64 f = lowp[w] & run[w]; while (f) { int bpos = __builtin_ctzll(f); f &= f - 1; int l = w * 64 + bpos; double sc = phi_lane(l); scl[l] = (float)sc;
          if (sc <= ln) le[w] |= 1ULL << bpos; else if (sc >= LA) ge[w] |= 1ULL << bpos; } } }
      if ((gstep & 255) == 0) for (int l = 0; l < NL; l++) if (((run[l >> 6] >> (l & 63)) & 1) && gstep - start[l] > TMAXT) { ge[l >> 6] |= 1ULL << (l & 63); le[l >> 6] &= ~(1ULL << (l & 63)); ntimeout++; }
      for (int w = 0; w < W; w++) { u64 f = (le[w] | ge[w]) & run[w];
        while (f) { int bpos = __builtin_ctzll(f); f &= f - 1; int l = w * 64 + bpos; long tt = gstep - start[l];
          if ((le[w] >> bpos) & 1) { long k = nxt->cnt++; lane_store(LOOK ? b : a, l, nxt->cfg + (size_t)k * nw, nbits); nxt->par[k] = src[l]; nxt->root[k] = cur->root[src[l]]; nxt->tm[k] = t0s[l] + (int)tt; nxt->pop[k] = (short)lanepop(l); nxt->sc[k] = coord ? scl[l] : (float)nxt->pop[k]; succ++; dur_s += tt; tm_s += t0s[l] + tt; }
          else dur_f += tt;
          done++; run[w] &= ~(1ULL << bpos); nrun--; } }
    }
    double P = (double)succ / M; lnP += log(P);
    long nroot = 0; { static unsigned char *mark; static long mcap; if (mcap < pools[0].cap) { free(mark); mcap = pools[0].cap; mark = malloc(mcap); } memset(mark, 0, mcap);
      for (long k = 0; k < nxt->cnt; k++) if (!mark[nxt->root[k]]) { mark[nxt->root[k]] = 1; nroot++; } }
    if (verbose) printf("  stage %2d lam %6.2f -> %6.2f pool %7ld P %.5f cum_lnP %9.4f dur_succ %7.2f dur_fail %7.2f mean_time_since_lam0 %8.2f roots %ld\n", s, LV[s], ln, cur->cnt, P, lnP, succ ? dur_s / succ : 0.0, M - succ ? dur_f / (M - succ) : 0.0, succ ? tm_s / succ : 0.0, nroot);
    if (!keep) pool_free(cur);
    if (succ == 0) { for (int q = 0; q <= s + 1; q++) if (pools[q].cfg) pool_free(&pools[q]); return INFINITY; }
  }
  if (verbose) printf("  lane-generations in trials %.4e; trials ended by the time limit so far %ld\n", tot_lanegens, ntimeout);
  if (keep) {       /* lineages of deaths, and a sample of every interface's crossing ensemble */
    FILE *f = fopen(dump, "wb"); pool *fin = &pools[nst]; int nlin = fin->cnt < 4000 ? (int)fin->cnt : 4000, nsamp = 1000;
    int hd[8] = {A, Lr, nbits, nw, nst + 1, nlin, nsamp, lamA}; fwrite(hd, 4, 8, f); fwrite(lam, 4, nst + 1, f);
    for (int q = 0; q < nlin; q++) { long idx = fin->cnt <= 4000 ? q : (long)(rnd() % (u64)fin->cnt); long chain[MAXST];
      for (int s = nst; s >= 0; s--) { chain[s] = idx; idx = pools[s].par[idx]; }
      for (int s = 0; s <= nst; s++) { int rec[3] = {pools[s].tm[chain[s]], pools[s].pop[chain[s]], (int)chain[s]}; fwrite(rec, 4, 3, f); fwrite(pools[s].cfg + (size_t)chain[s] * nw, 8, nw, f); } }
    for (int s = 0; s <= nst; s++) for (int q = 0; q < nsamp; q++) { long idx = (long)(rnd() % (u64)pools[s].cnt); int rec[3] = {pools[s].tm[idx], pools[s].pop[idx], (int)idx}; fwrite(rec, 4, 3, f); fwrite(pools[s].cfg + (size_t)idx * nw, 8, nw, f); }
    fclose(f);
  }
  for (int q = 0; q <= nst; q++) if (pools[q].cfg) pool_free(&pools[q]);
  return -log(flux) - lnP;
}

/* ---- coordinate 2: look-ahead by a clone. The chain is augmented by U_t = the smallest face population met by one clone of
 * X_t run LK generations on coins of its own (then discarded); g = U_t while the face lives, -1 once it is dead. (X_t, U_t)
 * is a Markov chain, so the flux-times-probability identity holds for it; a state is stored at the time its U crosses a
 * level, i.e. LK generations before a population-based interface would see the fall. ---- */
static vec *sv; static int LK = 6, LM = 1, LB = -1; static short Umin[NL];
/* LM > 1 (successor's ladder): Umin[l] = LM - (number of LM clones of lane l, each on its own coins, whose face falls to
 * LB or below within LK generations), i.e. LM when no clone busts; the ffslook machinery is otherwise unchanged. */
static void lookahead(void) { size_t nr = (size_t)Lr * A; if (!sv) sv = aligned_alloc(64, nr * 64);
  memcpy(sv, a, nr * 64); for (int l = 0; l < NL; l++) Umin[l] = 32767;
  if (LM > 1) { static short nbust[NL]; memset(nbust, 0, sizeof nbust);
    for (int m = 0; m < LM; m++) { if (m) { memcpy(a, sv, nr * 64); coins(); } vec bm = (vec){0};
      for (int j = 0; j < LK; j++) { step(); coins(); popcount(0); bm |= lt_const(LB + 1); }
      for (int l = 0; l < NL; l++) nbust[l] += (short)((bm[l >> 6] >> (l & 63)) & 1); }
    for (int l = 0; l < NL; l++) Umin[l] = (short)(LM - nbust[l]);
    memcpy(a, sv, nr * 64); coins(); return; }
  for (int j = 0; j < LK; j++) { step(); coins(); popcount(0); for (int l = 0; l < NL; l++) { int p = lanepop(l); if (p < Umin[l]) Umin[l] = (short)p; } }
  memcpy(a, sv, nr * 64); coins(); }
static double ffs_look(u64 seed, long G0, long M, int verbose, double *flux_out) {
  seed_all(seed); int nbits = Lr * A, nw = (nbits + 63) / 64; static pool pools[MAXST];
  static long age[NL]; static unsigned char armed[NL]; static short pp[NL]; double E = 0, lnP = 0; long ncross = 0, deaths = 0;
  pool *P = &pools[0]; pool_init(P, 400000, nw);
  for (int l = 0; l < NL; l++) { soup(l); age[l] = 0; armed[l] = 0; } coins();
  for (long g = 0; g < G0 + T0; g++) {
    step(); coins(); popcount(0); for (int l = 0; l < NL; l++) pp[l] = (short)lanepop(l);
    lookahead();
    for (int l = 0; l < NL; l++) { int p = pp[l]; age[l]++; int counted = age[l] > T0; if (counted) E += 1;
      if (p == 0) { if (counted) deaths++; soup(l); age[l] = 0; armed[l] = 0; continue; }
      double sc = Umin[l];
      if (sc >= LA) armed[l] = 1;
      else if (armed[l] && sc <= L0) { armed[l] = 0;
        if (counted) { long slot = -1; if (P->cnt < P->cap) slot = P->cnt++; else { u64 j = rnd() % (u64)(ncross + 1); if (j < (u64)P->cap) slot = (long)j; }
          ncross++; if (slot >= 0) { lane_store(a, l, P->cfg + (size_t)slot * nw, nbits); P->par[slot] = -1; P->root[slot] = (int)slot; P->tm[slot] = 0; P->pop[slot] = (short)p; P->sc[slot] = (float)sc; } } } } }
  double flux = (double)ncross / E; if (flux_out) *flux_out = flux;
  if (verbose) printf("  basin: exposure %.4e crossings %ld stored %ld deaths %ld flux %.6e\n", E, ncross, P->cnt, deaths, flux);
  if (ncross == 0) return INFINITY;
  static int src[NL], t0s[NL]; static long start[NL]; long gstep = 0; double tot = 0;
  for (int s = 0; s < nst; s++) { pool *cur = &pools[s], *nxt = &pools[s + 1]; double ln = LV[s + 1]; pool_init(nxt, M, nw);
    long launched = 0, done = 0, succ = 0; u64 run[W] = {0}; int nrun = 0; double dur_s = 0, dur_f = 0, tm_s = 0;
    while (done < M) {
      if (launched < M && nrun < NL) for (int l = 0; l < NL && launched < M; l++) { if ((run[l >> 6] >> (l & 63)) & 1) continue;
        for (;;) { if (launched >= M) break; long r = (long)(rnd() % (u64)cur->cnt); launched++;
          if (cur->sc[r] <= ln) { long k = nxt->cnt++; memcpy(nxt->cfg + (size_t)k * nw, cur->cfg + (size_t)r * nw, (size_t)nw * 8); nxt->par[k] = (int)r; nxt->root[k] = cur->root[r]; nxt->tm[k] = cur->tm[r]; nxt->pop[k] = cur->pop[r]; nxt->sc[k] = cur->sc[r]; succ++; done++; tm_s += cur->tm[r]; continue; }
          lane_load(l, cur->cfg + (size_t)r * nw, nbits); src[l] = (int)r; t0s[l] = cur->tm[r]; start[l] = gstep; run[l >> 6] |= 1ULL << (l & 63); nrun++; break; } }
      if (nrun == 0) continue;
      step(); coins(); gstep++; tot += nrun; popcount(0); for (int l = 0; l < NL; l++) pp[l] = (short)lanepop(l);
      lookahead();
      for (int w = 0; w < W; w++) { u64 f = run[w]; while (f) { int bpos = __builtin_ctzll(f); f &= f - 1; int l = w * 64 + bpos; long tt = gstep - start[l];
        double sc = pp[l] == 0 ? -1 : Umin[l];
        if (sc <= ln) { long k = nxt->cnt++; lane_store(a, l, nxt->cfg + (size_t)k * nw, nbits); nxt->par[k] = src[l]; nxt->root[k] = cur->root[src[l]]; nxt->tm[k] = t0s[l] + (int)tt; nxt->pop[k] = pp[l]; nxt->sc[k] = (float)sc; succ++; dur_s += tt; tm_s += t0s[l] + tt; }
        else if (sc >= LA || tt > TMAXT) { dur_f += tt; ntimeout += tt > TMAXT; } else continue;
        done++; run[w] &= ~(1ULL << bpos); nrun--; } }
    }
    double Pq = (double)succ / M; lnP += log(Pq);
    long nroot = 0; { static unsigned char *mark; if (!mark) mark = malloc(400000); memset(mark, 0, 400000); for (long k = 0; k < nxt->cnt; k++) if (!mark[nxt->root[k]]) { mark[nxt->root[k]] = 1; nroot++; } }
    if (verbose) printf("  stage %2d lam %6.2f -> %6.2f pool %7ld P %.5f cum_lnP %9.4f dur_succ %7.2f dur_fail %7.2f mean_time_since_lam0 %8.2f roots %ld\n", s, LV[s], ln, cur->cnt, Pq, lnP, succ ? dur_s / succ : 0.0, M - succ ? dur_f / (M - succ) : 0.0, succ ? tm_s / succ : 0.0, nroot);
    pool_free(cur);
    if (succ == 0) { pool_free(nxt); return INFINITY; } }
  if (verbose) printf("  particle-generations in trials %.4e (each costs 1 + LK = %d steps); trials ended by the time limit so far %ld\n", tot, 1 + LK, ntimeout);
  pool_free(&pools[nst]);
  return -log(flux) - lnP;
}

/* ---- commitment: how early is a death decided? For each of NDEATH deaths met by plain running, the state k generations
 * before the death (k = 1 .. KB-1) is cloned R times on fresh coins; p = the share of clones whose face is empty within
 * k + 20 generations. ---- */
#define KB 24
static void commit_mode(long gens, int ndeath, int R) {
  int nbits = Lr * A, nw = (nbits + 63) / 64, nd = 0, per = NL / R; size_t nr = (size_t)Lr * A;
  vec *ring = aligned_alloc(64, (size_t)KB * nr * 64); u64 *cfg = malloc((size_t)ndeath * KB * nw * 8); static long age[NL];
  for (int l = 0; l < NL; l++) { soup(l); age[l] = 0; } coins();
  for (long g = 0; g < gens + T0 && nd < ndeath; g++) {
    step(); coins(); memcpy(ring + (size_t)(g % KB) * nr, a, nr * 64); popcount(0);
    for (int l = 0; l < NL; l++) { int p = lanepop(l); age[l]++;
      if (p == 0) { if (age[l] > T0 + KB && nd < ndeath) { for (int k = 1; k < KB; k++) lane_store(ring + (size_t)((g - k) % KB) * nr, l, cfg + ((size_t)nd * KB + k) * nw, nbits); nd++; } soup(l); age[l] = 0; } } }
  printf("COMMIT A %d L %d deaths %d clones %d window k+20\n  k  mean_p  median_p  share(p>=0.9)  share(p>=0.5)  share(p<=0.1)  share(p=0)  mean(-ln max(p,1/2R))\n", A, Lr, nd, R);
  double *pv = malloc(sizeof(double) * nd);
  for (int k = 1; k < KB; k++) {
    for (int d0 = 0; d0 < nd; d0 += per) {
      for (int j = 0; j < per && d0 + j < nd; j++) for (int r = 0; r < R; r++) lane_load(j * R + r, cfg + ((size_t)(d0 + j) * KB + k) * nw, nbits);
      coins(); vec died = (vec){0};
      for (int t = 0; t < k + 20; t++) { step(); coins(); popcount(0); died |= lt_const(1); }
      for (int j = 0; j < per && d0 + j < nd; j++) { int c = 0; for (int r = 0; r < R; r++) { int l = j * R + r; c += (int)((died[l >> 6] >> (l & 63)) & 1); } pv[d0 + j] = (double)c / R; } }
    double sm = 0, sl = 0; int n9 = 0, n5 = 0, n1 = 0, n0 = 0;
    for (int d = 0; d < nd; d++) { double q = pv[d]; sm += q; sl += -log(q > 0.5 / R ? q : 0.5 / R); n9 += q >= 0.9; n5 += q >= 0.5; n1 += q <= 0.1; n0 += q == 0; }
    for (int x = 1; x < nd; x++) { double v = pv[x]; int y = x - 1; while (y >= 0 && pv[y] > v) { pv[y + 1] = pv[y]; y--; } pv[y + 1] = v; }
    printf(" %2d  %.4f  %.4f  %.4f  %.4f  %.4f  %.4f  %.3f\n", k, sm / nd, pv[nd / 2], (double)n9 / nd, (double)n5 / nd, (double)n1 / nd, (double)n0 / nd, sl / nd); fflush(stdout);
  }
}

/* ---- qpath (agent ffsw's successor): the committor along real death paths, resolved to small values. Plain running
 * collects NDEATH deaths (lane older than T0 + KB2); for each, the real layers of the state k generations before the
 * empty face (k = 1 .. KB2-1) are copied into all 512 lanes and run on fresh coins for k + WIN generations, batch after
 * batch, until SMIN clones have died or CMAX clones have run; q = died / run. Output: one line per (death, k) with the
 * counts; OUTFILE receives the states (header int32 {A, Lr, nbits, nw, KB2, ndeath}, then per death per k = 0..KB2-1
 * the nw words of the real layers; k = 0 is the empty face). ---- */
#define KB2 32
static void bcast(const u64 *cfg, int nbits) { for (int i = 0; i < nbits; i++) { u64 v = 0 - ((cfg[i >> 6] >> (i & 63)) & 1); for (int w = 0; w < W; w++) a[i][w] = v; } }
static void qpath_mode(long gens, int ndeath, int win, long cmax, long smin, const char *outp) {
  int nbits = Lr * A, nw = (nbits + 63) / 64, nd = 0; size_t nr = (size_t)Lr * A;
  vec *ring = aligned_alloc(64, (size_t)KB2 * nr * 64); u64 *cfg = malloc((size_t)ndeath * KB2 * nw * 8); static long age[NL];
  for (int l = 0; l < NL; l++) { soup(l); age[l] = 0; } coins(); long g;
  for (g = 0; g < gens + T0 && nd < ndeath; g++) {
    step(); coins(); memcpy(ring + (size_t)(g % KB2) * nr, a, nr * 64); popcount(0);
    for (int l = 0; l < NL; l++) { int p = lanepop(l); age[l]++;
      if (p == 0) { if (age[l] > T0 + KB2 && nd < ndeath) { for (int k = 0; k < KB2; k++) lane_store(ring + (size_t)((g - k) % KB2) * nr, l, cfg + ((size_t)nd * KB2 + k) * nw, nbits); nd++; } soup(l); age[l] = 0; } } }
  printf("QPATH A %d L %d deaths %d after %ld generations x 512 lanes; window k+%d; clones per state until %ld died or %ld run\n", A, Lr, nd, g, win, smin, cmax); fflush(stdout);
  if (outp) { FILE *f = fopen(outp, "wb"); int hd[6] = {A, Lr, nbits, nw, KB2, nd}; fwrite(hd, 4, 6, f); fwrite(cfg, 8, (size_t)nd * KB2 * nw, f); fclose(f); }
  for (int d = 0; d < nd; d++) for (int k = 1; k < KB2; k++) {
    long run = 0, died = 0;
    while (run < cmax && died < smin) {
      bcast(cfg + ((size_t)d * KB2 + k) * nw, nbits); coins(); vec dm = (vec){0};
      for (int t = 0; t < k + win; t++) { step(); coins(); popcount(0); dm |= lt_const(1); }
      died += (long)vpop(dm); run += NL; }
    printf("Q %d %d %ld %ld\n", d, k, died, run); fflush(stdout); }
}

/* ---- cpath: the coins under real death paths. Plain running as in qpath, but each stored state holds the real layers
 * AND the coin layers drawn with it (layers 0 .. min(Lr+2, 8)-1: the coins the next step will read); no clones.
 * OUTFILE: header int32 {A, Lr, nbits, nw, KB2, ndeath}, then per death per k = 0 .. KB2-1 the nw words. ---- */
static void cpath_mode(long gens, int ndeath, const char *outp) {
  int nl = Lr + 2 < MLAY ? Lr + 2 : MLAY, nbits = nl * A, nw = (nbits + 63) / 64, nd = 0; size_t nr = (size_t)nl * A;
  vec *ring = aligned_alloc(64, (size_t)KB2 * nr * 64); u64 *cfg = malloc((size_t)ndeath * KB2 * nw * 8); static long age[NL];
  for (int l = 0; l < NL; l++) { soup(l); age[l] = 0; } coins(); long g;
  for (g = 0; g < gens + T0 && nd < ndeath; g++) {
    step(); coins(); memcpy(ring + (size_t)(g % KB2) * nr, a, nr * 64); popcount(0);
    for (int l = 0; l < NL; l++) { int p = lanepop(l); age[l]++;
      if (p == 0) { if (age[l] > T0 + KB2 && nd < ndeath) { for (int k = 0; k < KB2; k++) lane_store(ring + (size_t)((g - k) % KB2) * nr, l, cfg + ((size_t)nd * KB2 + k) * nw, nbits); nd++; } soup(l); age[l] = 0; } } }
  printf("CPATH A %d L %d deaths %d after %ld generations x 512 lanes; stored layers 0..%d\n", A, Lr, nd, g, nl - 1);
  FILE *f = fopen(outp, "wb"); int hd[6] = {A, Lr, nbits, nw, KB2, nd}; fwrite(hd, 4, 6, f); fwrite(cfg, 8, (size_t)nd * KB2 * nw, f); fclose(f);
}

static void parse_bias(const char *s) { char buf[256]; strncpy(buf, s, 255); buf[255] = 0; int l = Lr;
  for (char *t = strtok(buf, ","); t && l < MLAY; t = strtok(0, ","), l++) cth[l] = (unsigned)floor(atof(t) * (1 << CB) + 0.5); }

int main(int argc, char **argv) {
  if (argc < 7) { fprintf(stderr, "usage: see the head of ffsw.c\n"); return 2; }
  geom(atoi(argv[1]), atoi(argv[2]), atoi(argv[3])); u64 seed = strtoull(argv[5], 0, 10);
  if (!strcmp(argv[4], "dens")) { Lr = 8; seed_all(seed); if (argc > 7 && !strcmp(argv[7], "holes")) { holes_on = 1; bands_init(); } printf("DENS %s %s %s seed %llu gens %s\n", argv[1], argv[2], argv[3], (unsigned long long)seed, argv[6]); basin(atol(argv[6]), 0, 0, 0, 0, 0, 0, 2); return 0; }
  if (!strcmp(argv[4], "brute") && argc >= 9) { Lr = atoi(argv[7]); parse_bias(argv[8]); seed_all(seed);
    printf("BRUTE %s %s %s seed %llu gens %s L %d biases %.5f %.5f\n", argv[1], argv[2], argv[3], (unsigned long long)seed, argv[6], Lr, Lr < 8 ? cth[Lr] / (double)(1 << CB) : -1, Lr < 7 ? cth[Lr + 1] / (double)(1 << CB) : -1);
    if (argc > 10) movie_path = argv[10];
    basin(atol(argv[6]), 1, 0, 0, 0, 0, 0, argc > 9 ? 3 : 2); if (movie_path) fflush(0); return 0; }
  if (!strcmp(argv[4], "ffs") && argc >= 14) {
    int reps = atoi(argv[6]); Lr = atoi(argv[7]); parse_bias(argv[8]); long G0 = atol(argv[9]), M = atol(argv[10]); double zA = atof(argv[11]), z0 = atof(argv[12]); dlam = atoi(argv[13]);
    const char *dump = argc > 14 ? argv[14] : 0;
    seed_all(99991); basin(2000, 1, 0, 0, 0, &pilot_mu, &pilot_sd, 0);
    lamA = argv[11][0] == '=' ? atoi(argv[11] + 1) : (int)floor(pilot_mu - zA * pilot_sd + 0.5); lam0 = argv[12][0] == '=' ? atoi(argv[12] + 1) : (int)floor(pilot_mu - z0 * pilot_sd + 0.5); if (lam0 >= lamA) lam0 = lamA - 1;
    nst = 0; lam[0] = lam0; while (lam[nst] > 0) { lam[nst + 1] = lam[nst] - dlam > 0 ? lam[nst] - dlam : 0; nst++; }
    LA = lamA; L0 = lam0; for (int q = 0; q <= nst; q++) LV[q] = lam[q];
    printf("FFS %s %s %s A %d L %d biases %.5f %.5f seed %llu reps %d G0 %ld M %ld pilot_mu %.3f pilot_sd %.3f lamA %d lam0 %d dlam %d stages %d\n", argv[1], argv[2], argv[3], A, Lr,
           Lr < 8 ? cth[Lr] / (double)(1 << CB) : -1, Lr < 7 ? cth[Lr + 1] / (double)(1 << CB) : -1, (unsigned long long)seed, reps, G0, M, pilot_mu, pilot_sd, lamA, lam0, dlam, nst);
    double s1 = 0, s2 = 0, r1 = 0, r2 = 0; int ok = 0;
    for (int r = 0; r < reps; r++) { double flux; double lt = ffs_once(seed + 1000003ULL * (u64)r, G0, M, r == 0, r == 0 ? dump : 0, &flux);
      printf("REP %d seed %llu flux %.6e lntau %.5f\n", r, (unsigned long long)(seed + 1000003ULL * (u64)r), flux, lt); fflush(stdout);
      if (isfinite(lt)) { ok++; s1 += lt; s2 += lt * lt; } double rate = isfinite(lt) ? exp(-lt) : 0; r1 += rate; r2 += rate * rate; }
    double m = s1 / ok, sd = ok > 1 ? sqrt((s2 - ok * m * m) / (ok - 1)) : 0, rm = r1 / reps, rsd = reps > 1 ? sqrt((r2 - reps * rm * rm) / (reps - 1)) : 0;
    printf("RESULT %s %s %s A %d L %d reps %d finite %d mean_lntau %.5f sd_rep %.5f sem %.5f | ln_tau_of_mean_rate %.5f +- %.5f\n", argv[1], argv[2], argv[3], A, Lr, reps, ok, m, sd, sd / sqrt((double)ok), -log(rm), rsd / rm / sqrt((double)reps));
    return 0; }
  if (!strcmp(argv[4], "ffsphi") && argc >= 14) {     /* ffsw H K D ffsphi SEED REPS L BIASES G0 M PHIA PHI0 DPHI [PMAX] */
    int reps = atoi(argv[6]); Lr = atoi(argv[7]); parse_bias(argv[8]); long G0 = atol(argv[9]), M = atol(argv[10]); coord = 1; LA = atof(argv[11]); L0 = atof(argv[12]); double dphi = atof(argv[13]);
    PMAX = argc > 14 ? atoi(argv[14]) : A / 3; phi_init(); lamA = 1 << 20;
    nst = 0; LV[0] = L0; while (LV[nst] > 0) { LV[nst + 1] = LV[nst] - dphi > 1e-9 ? LV[nst] - dphi : 0; nst++; }
    printf("FFSPHI %s %s %s A %d L %d biases %.5f %.5f seed %llu reps %d G0 %ld M %ld PHIA %.2f PHI0 %.2f DPHI %.2f PMAX %d stages %d\n", argv[1], argv[2], argv[3], A, Lr,
           Lr < 8 ? cth[Lr] / (double)(1 << CB) : -1, Lr < 7 ? cth[Lr + 1] / (double)(1 << CB) : -1, (unsigned long long)seed, reps, G0, M, LA, L0, dphi, PMAX, nst);
    double s1 = 0, s2 = 0, r1 = 0, r2 = 0; int ok = 0;
    for (int r = 0; r < reps; r++) { double flux; double lt = ffs_once(seed + 1000003ULL * (u64)r, G0, M, r == 0, 0, &flux);
      printf("REP %d seed %llu flux %.6e lntau %.5f\n", r, (unsigned long long)(seed + 1000003ULL * (u64)r), flux, lt); fflush(stdout);
      if (isfinite(lt)) { ok++; s1 += lt; s2 += lt * lt; } double rate = isfinite(lt) ? exp(-lt) : 0; r1 += rate; r2 += rate * rate; }
    double m = s1 / ok, sd = ok > 1 ? sqrt((s2 - ok * m * m) / (ok - 1)) : 0, rm = r1 / reps, rsd = reps > 1 ? sqrt((r2 - reps * rm * rm) / (reps - 1)) : 0;
    printf("RESULT %s %s %s A %d L %d reps %d finite %d mean_lntau %.5f sd_rep %.5f sem %.5f | ln_tau_of_mean_rate %.5f +- %.5f\n", argv[1], argv[2], argv[3], A, Lr, reps, ok, m, sd, sd / sqrt((double)ok), -log(rm), rsd / rm / sqrt((double)reps));
    return 0; }
  if (!strcmp(argv[4], "ffslook") && argc >= 15) {    /* ffsw H K D ffslook SEED REPS L BIASES G0 M LAMA LAM0 DLAM LK */
    int reps = atoi(argv[6]); Lr = atoi(argv[7]); parse_bias(argv[8]); long G0 = atol(argv[9]), M = atol(argv[10]); coord = 2; LA = atof(argv[11]); L0 = atof(argv[12]); double dl = atof(argv[13]); LK = atoi(argv[14]);
    if (argc > 16) { LM = atoi(argv[15]); LB = atoi(argv[16]); }      /* [LM LB]: the coordinate is LM - (clones that bust to <= LB) */
    nst = 0; LV[0] = L0; while (LV[nst] > 0) { LV[nst + 1] = LV[nst] - dl > 0 ? LV[nst] - dl : 0; nst++; } LV[nst + 1] = -1; nst++;
    printf("FFSLOOK %s %s %s A %d L %d biases %.5f %.5f seed %llu reps %d G0 %ld M %ld LAMA %.0f LAM0 %.0f DLAM %.0f LK %d stages %d clones %d bust_level %d\n", argv[1], argv[2], argv[3], A, Lr,
           Lr < 8 ? cth[Lr] / (double)(1 << CB) : -1, Lr < 7 ? cth[Lr + 1] / (double)(1 << CB) : -1, (unsigned long long)seed, reps, G0, M, LA, L0, dl, LK, nst, LM, LB);
    double s1 = 0, s2 = 0, r1 = 0, r2 = 0; int ok = 0;
    for (int r = 0; r < reps; r++) { double flux; double lt = ffs_look(seed + 1000003ULL * (u64)r, G0, M, r == 0, &flux);
      printf("REP %d seed %llu flux %.6e lntau %.5f\n", r, (unsigned long long)(seed + 1000003ULL * (u64)r), flux, lt); fflush(stdout);
      if (isfinite(lt)) { ok++; s1 += lt; s2 += lt * lt; } double rate = isfinite(lt) ? exp(-lt) : 0; r1 += rate; r2 += rate * rate; }
    double m = s1 / ok, sd = ok > 1 ? sqrt((s2 - ok * m * m) / (ok - 1)) : 0, rm = r1 / reps, rsd = reps > 1 ? sqrt((r2 - reps * rm * rm) / (reps - 1)) : 0;
    printf("RESULT %s %s %s A %d L %d reps %d finite %d mean_lntau %.5f sd_rep %.5f sem %.5f | ln_tau_of_mean_rate %.5f +- %.5f\n", argv[1], argv[2], argv[3], A, Lr, reps, ok, m, sd, sd / sqrt((double)ok), -log(rm), rsd / rm / sqrt((double)reps));
    return 0; }
  if (!strcmp(argv[4], "commit") && argc >= 11) {     /* ffsw H K D commit SEED GENS L BIASES NDEATH R */
    Lr = atoi(argv[7]); parse_bias(argv[8]); seed_all(seed); commit_mode(atol(argv[6]), atoi(argv[9]), atoi(argv[10])); return 0; }
  if (!strcmp(argv[4], "qpath") && argc >= 13) {      /* ffsw H K D qpath SEED GENS L BIASES NDEATH WIN CMAX SMIN [OUTFILE] */
    Lr = atoi(argv[7]); parse_bias(argv[8]); seed_all(seed); qpath_mode(atol(argv[6]), atoi(argv[9]), atoi(argv[10]), atol(argv[11]), atol(argv[12]), argc > 13 ? argv[13] : 0); return 0; }
  if (!strcmp(argv[4], "cpath") && argc >= 11) {      /* ffsw H K D cpath SEED GENS L BIASES NDEATH OUTFILE */
    Lr = atoi(argv[7]); parse_bias(argv[8]); seed_all(seed); cpath_mode(atol(argv[6]), atoi(argv[9]), argv[10]); return 0; }
  fprintf(stderr, "bad mode\n"); return 2;
}
#endif
