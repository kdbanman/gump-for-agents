/* sf (research/audit/blaststrips): face lifetimes on a vessel graph written by vessel.py, with the firewall exit
 * booked three ways.  Bit-sliced B45/S345, 512 lanes (one AVX-512 word per cell); the stepper is the lead's fd.c
 * (research/audit/blast), the bookkeeping is new.  Written without reading research/blast/strips/strips.c.
 *
 *   sf VESSEL trace INIT GENS OUT     lane 0 from the cells listed in INIT; OUT: its state, n bits a row, generations
 *                                     0..GENS; OUT.ev: per generation "g dead-face-mask T3 |K|" (checked by vessel.py)
 *   sf VESSEL life SEED T0 MAXD MAXSECS [SOUP=0.4] [PK=0]
 *
 * A lane runs successive lives.  A life starts from a soup of density SOUP and ends at the first generation g at which
 * the face layer of any face is empty (a face death, timed at g), or when the lane is found periodic (equal to its
 * state at the last multiple of 64 or of 4096 generations, compared in every generation: censored at that snapshot,
 * no death); the lane is then reseeded.  Only ages >= T0 count.  ln tau_face = ln(nfaces * exposure / deaths), one death a life however many faces are empty.
 * Three bookings, all from the same lives:
 *   all   every first face death; exposure to the death.
 *   t3    a "T3 wall" is three cyclically consecutive dead layers of a winding diagonal (docs/AUTOMATON.md, T3),
 *         looked for in every generation.  The life is censored at the first generation with a wall: exposure to that
 *         generation, and a death counts only if no wall was present at any earlier generation (a wall first present
 *         in the generation of the death itself does not censor; such deaths are counted in `same`).
 *   k     the same with "the largest dead sealed set K is non-empty" (T6: the 9-core of the dead cells and the
 *         outside; every T3 wall is in it) in place of the wall: looked for every PK generations (0: never) and, for
 *         every death, exactly in the generation before it.
 * One line of output: the counts, then age=LO:D:E (t3 booking by age bins LO*2^j), the delay from the first wall to
 * the death, and the smallest of the face populations at the first wall (fwmin) and in ordinary time (ordmin);
 * for sealed sets found by the periodic search while no wall was present: the delay to the face death if no wall
 * ever came (kdelay_nowall) and to the first wall if one came (k2wall), and their sizes in cells (ksize; three
 * layers of a winding diagonal hold 3n/nlayers cells).  Delays are binned by 1 + floor(log2).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <math.h>
typedef uint64_t u64;
typedef u64 v8 __attribute__((vector_size(64), aligned(64)));
#define NREP 512
#define MAXP 512

static u64 sm;
static inline u64 rnd(void) { u64 z = (sm += 0x9e3779b97f4a7c15ULL); z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
  z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31); }

static int n, nf, nd;
static int *nb, *fsz, **fc, *dnl, **dlsz, ***dlc;

#define FA(s, c, p, q, r) do { v8 t_ = (p) ^ (q); s = t_ ^ (r); c = ((p) & (q)) | (t_ & (r)); } while (0)
#define COUNT12(x) \
  v8 s1, c1, s2, c2, s3, c3, s4, c4, S_, C5, b0, C6, t1, d1, t2, d2, b1, e, b2, b3; \
  FA(s1, c1, x[0], x[1], x[2]); FA(s2, c2, x[3], x[4], x[5]); FA(s3, c3, x[6], x[7], x[8]); FA(s4, c4, x[9], x[10], x[11]); \
  FA(S_, C5, s1, s2, s3); b0 = S_ ^ s4; C6 = S_ & s4; \
  FA(t1, d1, c1, c2, c3); FA(t2, d2, c4, C5, C6); b1 = t1 ^ t2; e = t1 & t2; \
  FA(b2, b3, d1, d2, e);
static inline v8 rule(const v8 *x, v8 me) {
  COUNT12(x)
  return ~b3 & ((b2 & ~b1) | (me & ~b2 & b1 & b0));     /* 4 or 5: alive; 3: alive if it was */
}
static void step(const v8 *a, v8 *b) {
  for (int i = 0; i < n; i++) {
    const int *q = nb + 12 * i;
    v8 x[12];
    for (int t = 0; t < 12; t++) x[t] = a[q[t]];
    b[i] = rule(x, a[i]);
  }
  b[n] = (v8){0};
}
static inline int bitof(const v8 *s, int cell, int r) { return (int)((s[cell][r >> 6] >> (r & 63)) & 1); }
static void setbit(v8 *s, int cell, int r, int v) {
  u64 m = 1ULL << (r & 63);
  if (v) s[cell][r >> 6] |= m; else s[cell][r >> 6] &= ~m;
}
static double soup = 0.4;
static void reseed(v8 *s, int r) { u64 thr = (u64)(soup * 18446744073709551616.0);
  for (int i = 0; i < n; i++) setbit(s, i, r, rnd() < thr); }

/* lanes with an empty face (dead), per face (fdead), and with a T3 wall (wall) */
static v8 *lay;
static void look(const v8 *cur, v8 *dead, v8 *fdead, v8 *wall) {
  *dead = (v8){0};
  for (int f = 0; f < nf; f++) {
    v8 any = (v8){0};
    for (int k = 0; k < fsz[f]; k++) any |= cur[fc[f][k]];
    fdead[f] = ~any; *dead |= ~any;
  }
  *wall = (v8){0};
  for (int d = 0; d < nd; d++) {
    int m = dnl[d];
    for (int l = 0; l < m; l++) {
      v8 any = (v8){0};
      for (int k = 0; k < dlsz[d][l]; k++) any |= cur[dlc[d][l][k]];
      lay[l] = any;
    }
    for (int l = 0; l < m; l++) *wall |= ~(lay[l] | lay[(l + 1) % m] | lay[(l + 2) % m]);
  }
}
/* the largest dead sealed set, all lanes: lanes where it is non-empty.  In-place sweeps (the greatest fixed point
 * does not depend on the order of removal). */
static v8 *K;
static v8 peel(const v8 *cur) {
  for (int i = 0; i < n; i++) K[i] = ~cur[i];
  K[n] = ~(v8){0};
  for (int it = 0;; it++) {
    v8 chg = (v8){0}, any = (v8){0};
    for (int j = 0; j < n; j++) {
      int i = (it & 1) ? n - 1 - j : j;
      const int *q = nb + 12 * i;
      v8 x[12];
      for (int t = 0; t < 12; t++) x[t] = ~K[q[t]];
      COUNT12(x)
      v8 nw = K[i] & ~(b2 | b3);                       /* 4 or more neighbours outside the set: leaves it */
      (void)b0; (void)b1;
      chg |= K[i] ^ nw; K[i] = nw; any |= nw;
    }
    int c = 0; for (int w = 0; w < 8; w++) c |= chg[w] != 0;
    if (!c) return any;
  }
}
/* the same for one lane, scalar: its size */
static int peel1(const v8 *cur, int r) {
  static uint8_t *in; static int *out, *stk;
  if (!in) { in = malloc(n + 1); out = malloc(sizeof(int) * (n + 1)); stk = malloc(sizeof(int) * (n + 1)); }
  int sp = 0, size = 0;
  for (int i = 0; i < n; i++) { in[i] = !bitof(cur, i, r); } in[n] = 1;
  for (int i = 0; i < n; i++) { out[i] = 0; for (int t = 0; t < 12; t++) out[i] += !in[nb[12 * i + t]]; }
  for (int i = 0; i < n; i++) if (in[i] && out[i] >= 4) { in[i] = 0; stk[sp++] = i; }
  while (sp) {
    int i = stk[--sp];
    for (int t = 0; t < 12; t++) { int j = nb[12 * i + t];       /* the neighbour relation is symmetric */
      if (j < n && in[j] && ++out[j] >= 4) { in[j] = 0; stk[sp++] = j; } }
  }
  for (int i = 0; i < n; i++) size += in[i];
  return size;
}
static int minface(const v8 *cur, int r) {
  int mn = 1 << 30;
  for (int f = 0; f < nf; f++) { int c = 0; for (int k = 0; k < fsz[f]; k++) c += bitof(cur, fc[f][k], r); if (c < mn) mn = c; }
  return mn;
}
static double quant(const u64 *h, double q) {
  u64 tot = 0, acc = 0; for (int p = 0; p < MAXP; p++) tot += h[p];
  if (!tot) return -1;
  for (int p = 0; p < MAXP; p++) { acc += h[p]; if ((double)acc >= q * (double)tot) return p; }
  return MAXP;
}
static double hmean(const u64 *h) { u64 tot = 0; double s = 0; for (int p = 0; p < MAXP; p++) { tot += h[p]; s += (double)p * (double)h[p]; }
  return tot ? s / (double)tot : -1; }

#define NBIN 40
static u64 T0;
static u64 expo(u64 age) { return age >= T0 ? age - T0 + 1 : 0; }          /* generations of ages T0..age */
static void binexpo(u64 age, u64 *E) {                                    /* the same, split over bins T0*2^j */
  for (int j = 0; j < NBIN; j++) { u64 lo = T0 << j, hi = T0 << (j + 1);
    if (age < lo) break; E[j] += (age < hi ? age + 1 : hi) - lo; }
}
static int binof(u64 age) { int j = 0; while (j + 1 < NBIN && age >= (T0 << (j + 1))) j++; return j; }

int main(int argc, char **argv) {
  if (argc < 6) { fprintf(stderr, "usage: see the head of sf.c\n"); return 1; }
  FILE *fp = fopen(argv[1], "rb"); if (!fp) { perror(argv[1]); return 1; }
  int32_t v;
#define RD() (fread(&v, 4, 1, fp) == 1 ? v : (fprintf(stderr, "short read\n"), exit(1), 0))
  n = RD(); nb = malloc(sizeof(int) * 12 * n);
  for (int i = 0; i < 12 * n; i++) nb[i] = RD();
  nf = RD(); fsz = malloc(sizeof(int) * nf); fc = malloc(sizeof(int *) * nf);
  for (int f = 0; f < nf; f++) { fsz[f] = RD(); fc[f] = malloc(sizeof(int) * fsz[f]); for (int k = 0; k < fsz[f]; k++) fc[f][k] = RD(); }
  nd = RD(); dnl = malloc(sizeof(int) * (nd + 1)); dlsz = malloc(sizeof(int *) * (nd + 1)); dlc = malloc(sizeof(int **) * (nd + 1));
  int maxl = 1;
  for (int d = 0; d < nd; d++) {
    dnl[d] = RD(); if (dnl[d] > maxl) maxl = dnl[d];
    dlsz[d] = malloc(sizeof(int) * dnl[d]); dlc[d] = malloc(sizeof(int *) * dnl[d]);
    for (int l = 0; l < dnl[d]; l++) { dlsz[d][l] = RD(); dlc[d][l] = malloc(sizeof(int) * dlsz[d][l]);
      for (int k = 0; k < dlsz[d][l]; k++) dlc[d][l][k] = RD(); }
  }
  fclose(fp);
  if (nf > 60 || fsz[0] >= MAXP) { fprintf(stderr, "too many faces or face too large\n"); return 1; }
  v8 *A = aligned_alloc(64, sizeof(v8) * (n + 1)), *B = aligned_alloc(64, sizeof(v8) * (n + 1));
  v8 *snap = aligned_alloc(64, sizeof(v8) * (n + 1)), *snas = aligned_alloc(64, sizeof(v8) * (n + 1));
  K = aligned_alloc(64, sizeof(v8) * (n + 1)); lay = aligned_alloc(64, sizeof(v8) * maxl);
  memset(A, 0, sizeof(v8) * (n + 1)); memset(B, 0, sizeof(v8) * (n + 1));
  v8 dead, wall; static v8 fdead[64];

  if (!strcmp(argv[2], "trace")) {
    FILE *in = fopen(argv[3], "r"); int c; while (fscanf(in, "%d", &c) == 1) setbit(A, c, 0, 1); fclose(in);
    long gens = atol(argv[4]); FILE *out = fopen(argv[5], "wb");
    char pe[1024]; snprintf(pe, sizeof pe, "%s.ev", argv[5]); FILE *ev = fopen(pe, "w");
    uint8_t *row = malloc((n + 7) / 8);
    for (long g = 0; g <= gens; g++) {
      if (g) { step(A, B); v8 *t = A; A = B; B = t; }
      memset(row, 0, (n + 7) / 8);
      for (int i = 0; i < n; i++) if (bitof(A, i, 0)) row[i >> 3] |= (uint8_t)(1 << (i & 7));
      fwrite(row, 1, (n + 7) / 8, out);
      look(A, &dead, fdead, &wall);
      int fm = 0; for (int f = 0; f < nf; f++) fm |= (int)(fdead[f][0] & 1) << f;
      int k1 = peel1(A, 0); v8 kk = peel(A);
      int kc = 0; for (int i = 0; i < n; i++) kc += bitof(K, i, 0);
      if (kc != k1 || (int)(kk[0] & 1) != (k1 > 0)) { fprintf(stderr, "peel and peel1 disagree at %ld: %d %d\n", g, kc, k1); return 2; }
      fprintf(ev, "%ld %d %d %d\n", g, fm, (int)(wall[0] & 1), k1);
    }
    fclose(out); fclose(ev); return 0;
  }

  u64 seed = strtoull(argv[3], 0, 10);
  sm = seed * 0x9e3779b97f4a7c15ULL + 12345;
  T0 = strtoull(argv[4], 0, 10);
  u64 maxd = strtoull(argv[5], 0, 10);
  double maxsecs = argc > 6 ? atof(argv[6]) : 60;
  if (argc > 7) soup = atof(argv[7]);
  u64 pk = argc > 8 ? strtoull(argv[8], 0, 10) : 0;

  static u64 born[NREP], gT3[NREP], gK[NREP];          /* generation of the first wall / first sealed set, 0: none */
  u64 D_all = 0, D_t3 = 0, D_same = 0, D_k = 0, D_konly = 0, multi = 0, young = 0, periodic = 0;
  u64 E_all = 0, E_t3 = 0, E_k = 0, NFW = 0, NKP = 0, NKP_not3 = 0, ksum = 0, kcnt = 0;
  static u64 Dbin[NBIN], Ebin[NBIN], hfw[MAXP], hord[MAXP], hdelay[64], hkd[64], hkw[64];
  u64 tsnap = 0, tsnas = 0; static u64 hks[4097];
  double delaysum = 0; u64 delayn = 0;
  for (int r = 0; r < NREP; r++) reseed(A, r);
  memcpy(snap, A, sizeof(v8) * (n + 1)); memcpy(snas, A, sizeof(v8) * (n + 1));
  struct timespec ts0, ts1; clock_gettime(CLOCK_MONOTONIC, &ts0);
  u64 g; double secs = 0;
  for (g = 1;; g++) {
    v8 *prev = A, *cur = B;
    step(prev, cur);
    look(cur, &dead, fdead, &wall);
    for (int w = 0; w < 8; w++) for (u64 m = dead[w]; m; m &= m - 1) {
      int s = __builtin_ctzll(m), r = w * 64 + s; u64 age = g - born[r];
      if (age >= T0) {
        int nfd = 0; for (int f = 0; f < nf; f++) nfd += (int)((fdead[f][w] >> s) & 1);
        D_all++; multi += nfd > 1; E_all += expo(age);
        if (!gT3[r]) { D_t3++; E_t3 += expo(age); Dbin[binof(age)]++; binexpo(age, Ebin); D_same += (wall[w] >> s) & 1; }
        else { E_t3 += expo(gT3[r] - born[r]); binexpo(gT3[r] - born[r], Ebin);
          u64 dl = g - gT3[r]; delaysum += (double)dl; delayn++; hdelay[64 - __builtin_clzll(dl | 1)]++; }
        if (gK[r]) { E_k += expo(gK[r] - born[r]); if (!gT3[r]) D_konly++;
          if (!gT3[r]) hkd[64 - __builtin_clzll((g - gK[r]) | 1)]++;
          else if (gT3[r] > gK[r]) hkw[64 - __builtin_clzll((gT3[r] - gK[r]) | 1)]++; }
        else { E_k += expo(age); int k1 = peel1(prev, r);
          if (!k1) D_k++; else { ksum += (u64)k1; kcnt++; if (!gT3[r]) D_konly++; } }
      } else young++;
      reseed(cur, r); born[r] = g; gT3[r] = 0; gK[r] = 0;
      for (int i = 0; i < n; i++) { int b = !bitof(cur, i, r); setbit(snap, i, r, b); setbit(snas, i, r, b); }
      wall[w] &= ~(1ULL << s);
    }
    for (int w = 0; w < 8; w++) for (u64 m = wall[w]; m; m &= m - 1) {
      int s = __builtin_ctzll(m), r = w * 64 + s;
      if (gT3[r]) continue;
      gT3[r] = g;
      if (g - born[r] >= T0) { NFW++; hfw[minface(cur, r)]++; }
    }
    if (pk && g % pk == 0) {
      v8 kk = peel(cur);
      for (int w = 0; w < 8; w++) for (u64 m = kk[w]; m; m &= m - 1) {
        int s = __builtin_ctzll(m), r = w * 64 + s;
        if (gK[r]) continue;
        gK[r] = g;
        if (g - born[r] >= T0) { NKP++; NKP_not3 += !gT3[r];
          if (!gT3[r]) { int c = 0; for (int i = 0; i < n; i++) c += bitof(K, i, r); hks[c < 4096 ? c : 4096]++; } }
      }
    }
    { v8 d = (v8){0}, ds = (v8){0};
      for (int i = 0; i < n; i++) { d |= cur[i] ^ snap[i]; ds |= cur[i] ^ snas[i]; }
      for (int w = 0; w < 8; w++) for (u64 m = ~(d[w] & ds[w]); m; m &= m - 1) {
        int s = __builtin_ctzll(m), r = w * 64 + s;
        /* periodic since the snapshot it equals: at risk only up to that snapshot (the later one if both) */
        u64 te = ((ds[w] >> s) & 1) ? tsnap : tsnas, age = te - born[r];
        u64 a3 = gT3[r] && gT3[r] < te ? gT3[r] - born[r] : age, ak = gK[r] && gK[r] < te ? gK[r] - born[r] : age;
        periodic++;
        E_all += expo(age); E_t3 += expo(a3); binexpo(a3, Ebin); E_k += expo(ak);
        reseed(cur, r); born[r] = g; gT3[r] = 0; gK[r] = 0;
        for (int i = 0; i < n; i++) { int b = !bitof(cur, i, r); setbit(snap, i, r, b); setbit(snas, i, r, b); }
      }
    }
    if (g % 4096 == 0) { memcpy(snap, cur, sizeof(v8) * (n + 1)); tsnap = g; }
    if (g % 64 == 0) { memcpy(snas, cur, sizeof(v8) * (n + 1)); tsnas = g; }
    if (g % 1024 == 0) {
      for (int r = (int)((g >> 10) & 7); r < NREP; r += 8) if (g - born[r] >= T0 && !gT3[r]) hord[minface(cur, r)]++;
      clock_gettime(CLOCK_MONOTONIC, &ts1);
      secs = (double)(ts1.tv_sec - ts0.tv_sec) + 1e-9 * (double)(ts1.tv_nsec - ts0.tv_nsec);
      if (secs >= maxsecs || D_all >= maxd) { A = cur; B = prev; break; }
    }
    A = cur; B = prev;
  }
  for (int r = 0; r < NREP; r++) { u64 age = g - born[r];
    E_all += expo(age);
    E_t3 += expo(gT3[r] ? gT3[r] - born[r] : age); binexpo(gT3[r] ? gT3[r] - born[r] : age, Ebin);
    E_k += expo(gK[r] ? gK[r] - born[r] : age); }
#define LT(D, E) ((D) ? log((double)nf * (double)(E) / (double)(D)) : 0.0)
#define ER(D) ((D) ? 1.0 / sqrt((double)(D)) : 0.0)
  printf("RUN vessel=%s n=%d nf=%d A=%d seed=%llu T0=%llu soup=%.2f pk=%llu gens=%llu secs=%.0f ns_cellgen=%.2f "
         "D_all=%llu E_all=%llu lt_all=%.4f+-%.4f D_t3=%llu E_t3=%llu lt_t3=%.4f+-%.4f same=%llu walls=%llu "
         "D_k=%llu E_k=%llu lt_k=%.4f+-%.4f sealed_before_death_no_wall=%llu sealed_periodic=%llu sealed_periodic_no_wall=%llu "
         "sealed_size_mean=%.1f multi=%llu young=%llu periodic=%llu delay_mean=%.0f delay_n=%llu ",
         strrchr(argv[1], '/') ? strrchr(argv[1], '/') + 1 : argv[1], n, nf, fsz[0], (unsigned long long)seed,
         (unsigned long long)T0, soup, (unsigned long long)pk, (unsigned long long)g, secs,
         1e9 * secs / ((double)g * (double)n),
         (unsigned long long)D_all, (unsigned long long)E_all, LT(D_all, E_all), ER(D_all),
         (unsigned long long)D_t3, (unsigned long long)E_t3, LT(D_t3, E_t3), ER(D_t3), (unsigned long long)D_same,
         (unsigned long long)NFW, (unsigned long long)D_k, (unsigned long long)E_k, LT(D_k, E_k), ER(D_k),
         (unsigned long long)D_konly, (unsigned long long)NKP, (unsigned long long)NKP_not3,
         kcnt ? (double)ksum / (double)kcnt : 0.0, (unsigned long long)multi, (unsigned long long)young,
         (unsigned long long)periodic, delayn ? delaysum / (double)delayn : 0.0, (unsigned long long)delayn);
  printf("delay_log2=");
  for (int j = 0; j < 64; j++) if (hdelay[j]) printf("%d:%llu,", j, (unsigned long long)hdelay[j]);
  printf(" kdelay_nowall_log2=");
  for (int j = 0; j < 64; j++) if (hkd[j]) printf("%d:%llu,", j, (unsigned long long)hkd[j]);
  printf(" k2wall_log2=");
  for (int j = 0; j < 64; j++) if (hkw[j]) printf("%d:%llu,", j, (unsigned long long)hkw[j]);
  { u64 tot = 0, acc = 0; int mn = -1, q10 = -1, q50 = -1;      /* sizes of the sealed sets found with no wall present */
    for (int c = 0; c <= 4096; c++) tot += hks[c];
    for (int c = 0; c <= 4096; c++) if (hks[c]) { if (mn < 0) mn = c; acc += hks[c];
      if (q10 < 0 && 10 * acc >= tot) q10 = c; if (q50 < 0 && 2 * acc >= tot) q50 = c; }
    printf(" ksize_min=%d ksize_q10=%d ksize_q50=%d", mn, q10, q50); }
  printf(" fwmin_mean=%.1f fwmin_q10=%.0f fwmin_q50=%.0f ordmin_mean=%.1f ordmin_q01=%.0f ordmin_q10=%.0f ordmin_q50=%.0f age=",
         hmean(hfw), quant(hfw, 0.1), quant(hfw, 0.5), hmean(hord), quant(hord, 0.01), quant(hord, 0.1), quant(hord, 0.5));
  for (int j = 0; j < NBIN; j++) if (Ebin[j]) printf("%llu:%llu:%llu,", (unsigned long long)(T0 << j),
                                                     (unsigned long long)Dbin[j], (unsigned long long)Ebin[j]);
  printf("\n");
  return 0;
}
