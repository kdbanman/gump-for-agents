/* ffs.c (research/blast/ffs): forward flux sampling of a hull face's death on the skin chain of
 * research/blast/density/nzd.c (full replacement: every cell at depth >= DW under the watched face and >= DO under
 * the other seven is a fresh independent coin of its depth's bias every generation; all other cells follow gump).
 *
 * The stepper, the coins and the observation are nzd.c's, included verbatim (-DLIB): noise_full(); step(); observe()
 * (nzd.c's brute path calls step(); noise_full(); observe(): the same chain, the coins drawn just before the step
 * that reads them instead of just after the one before). Nothing of the three functions is changed here. This file
 * adds lane cloning and the bookkeeping of the estimator.
 *
 *   ffs R DW DO BIAS SEED NREP G0 M [MP PT]
 *     BIAS  "k:v,k:v,...,*:v" (depth:bias; "*" every depth not listed), or one number, or "f" (fair)
 *     SEED  first seed; replication r uses seed SEED + r (main stream and a hashed coin stream, as nzd.c)
 *     NREP  number of independent replications (each prints its own RESULT line)
 *     G0    generations of the basin run (512 lanes; the first T0 = 200 are ageing-in)
 *     M     trials per stage;  MP pilot trials per stage (default M/20);  PT target stage probability (default 0.1)
 *   env FFS_K (0..3, default 1): lookback.  FFS_ALPHA (default 0), FFS_W="w1,w2,.." (default none): the progress
 *   coordinate is m_t = ALPHA m_{t-1} + (1 - ALPHA) (p_t + sum_j w_j p_j,t), p = the watched face's population, p_j =
 *   the population of layer j under it (real layers only: j <= DW - 1; the lookback K needs j + 2K <= DW - 1).
 *   The text below says "p" for m; death is always p == 0.  FFS_CA, FFS_C0 (default 0, 1.5): lamA = round(mean - CA sd),
 *   lam0 = round(mean - C0 sd) of the face population in generations 50..149; or FFS_LAMA, FFS_LAM0 (integers).
 *   FFS_LEVELS="l1,l2,...,0": fixed levels, no pilots.  FFS_PATHS=file, FFS_NPATH=k: write k death paths (pops and
 *   face frames every generation) of each replication to file.
 *
 * The estimator (one replication):
 *   Basin run: 512 lanes from soups, restarted from a soup at any face's death, counted at age > T0, exactly as
 *   nzd.c's brute path (E = counted lane-generations; n0 = watched deaths; the same BRUTE numbers come out).
 *   A lane is "armed" once the watched population p >= lamA. An armed lane whose p falls to <= lam0 is a crossing:
 *   it is disarmed, and if counted, N0++ and the lane's state ONE GENERATION EARLIER (K = 1; the state itself if
 *   K = 0) goes into store 0. Flux = N0 / E.
 *   Stage i = 1..n, level lam_i < lam_{i-1}, lam_n = 0: M trials. A trial loads a uniformly drawn member of store
 *   i-1 into a lane with FRESH coins on the replaced cells, and runs until p == 0 or p <= lam_i (success; the state
 *   one generation earlier goes to store i), or another face is empty with p > 0 (censored = failure, as the brute
 *   path ends that life without a watched death), or p >= lamA (failure). With K = 1 the first step of a trial
 *   replays the parent's crossing (p and the other faces after one step are a function of the real cells alone when
 *   DW >= 3 and DO >= 3: they read depths <= 2) and is asserted to give the stored p; checks start at step 2.
 *   So the chain is the real cells, the progress coordinate of a state is "the watched population one generation
 *   later", and everything is first-entry bookkeeping for that coordinate.
 *   rate = (N0 / E) prod_i (S_i / M_i), S_i = successes of stage i. All successes are stored; each trial draws its
 *   parent independently and uniformly: the product is unbiased for flux x P(death before return to lamA | crossing)
 *   (the martingale of fixed-effort splitting), for ANY levels chosen without looking at the stage's own trials.
 *   Levels: before stage i, MP pilot trials from store i-1 run until death or return to lamA; lam_i = the PT-quantile
 *   of their lowest populations (at most lam_{i-1} - 1; 0 = death ends the ladder). Pilot trials are not used again.
 */
#define LIB
#include "../density/nzd.c"
#include <time.h>

#define HB 256          /* pops kept before a basin crossing */
#define HBF 96          /* face frames kept before a basin crossing (path mode) */
#define SEGMAX 1024     /* longest recorded segment; longer trials keep their last SEGMAX generations */
#define MAXST 200

typedef struct {
  long cnt, cap; uint8_t *cfg; int *parent; double *cp, *rcx; long *segoff; int *seglen;
  uint8_t *segpop; long segtot, segcap; uint8_t *segface; double lam;
} Store;
static Store st[MAXST];
static int Klook = 1, nbytes, abytes, recface = 0;
static double lamA, lam0, ALPHA = 0;
static long nmismatch = 0, nreplay = 0, nmiss = 0; static double sumabs = 0;
#define KMAX 3
static u64 *sring[KMAX]; static long gstep = 0;      /* sring[g % K] = the state K generations before generation g */
static double mcur[NL], mring[NL][KMAX];
#define NLAY 5
static double WL[NLAY + 1]; static int JMAX = 0;      /* m uses p + sum_j WL[j] * (population of layer j under the face), j = 1..JMAX */
static int popl[NLAY + 1][NL], *lcell[NLAY + 1], nlc[NLAY + 1];
static void observe1(void) {      /* populations of layers 1..JMAX under the watched face, every lane */
  for (int j = 1; j <= JMAX; j++) { if (WL[j] == 0) continue;
    vec cc[NB]; for (int k = 0; k < NB; k++) cc[k] = (vec){0};
    for (int q = 0; q < nlc[j]; q++) { vec x; memcpy(&x, a + (size_t)lcell[j][q] * W, 64); for (int k = 0; k < NB; k++) { vec t = cc[k] & x; cc[k] ^= x; x = t; } }
    u64 c[NB][W]; for (int k = 0; k < NB; k++) memcpy(c[k], &cc[k], 64);
    for (int l = 0; l < NL; l++) { int p = 0; for (int k = 0; k < NB; k++) p |= (int)((c[k][l >> 6] >> (l & 63)) & 1) << k; popl[j][l] = p; } }
}
/* one generation of every lane; afterwards past() is the state K generations ago and mpast(l) the coordinate then */
static inline const u64 *past(void) { return Klook ? sring[gstep % Klook] : a; }
static inline double mpast(int l) { return Klook ? mring[l][gstep % Klook] : mcur[l]; }
/* fresh coins on every replaced cell, then one generation of gump: the real cells after it are a function of the real
   cells before it and of these coins; what the rule writes into the replaced cells is never read (they are redrawn
   before the next step and no observation looks at them) */
static void advance(void) { noise_full(); step(); observe(); observe1(); gstep++; }
static void remember(void) { if (Klook) { memcpy(sring[gstep % Klook], a, (size_t)(n + 1) * W * 8); for (int l = 0; l < NL; l++) mring[l][gstep % Klook] = mcur[l]; } }
static inline double mupdate(int l) { double v = pop[l]; for (int j = 1; j <= JMAX; j++) v += WL[j] * popl[j][l]; mcur[l] = mcur[l] < 0 ? v : ALPHA * mcur[l] + (1 - ALPHA) * v; return mcur[l]; }

static inline long urand(long m) { return (long)(((rnd() >> 32) * (u64)m) >> 32); }
static int *rcell, nreal;      /* the real (not replaced) cells: all that is stored of a state */
static void lane_store_from(const u64 *src, int l, uint8_t *dst) {
  int w = l >> 6, k = l & 63; memset(dst, 0, nbytes);
  for (int j = 0; j < nreal; j++) dst[j >> 3] |= (uint8_t)(((src[(size_t)rcell[j] * W + w] >> k) & 1) << (j & 7));
}
static void lane_load(int l, const uint8_t *src) {     /* the real cells from src; the replaced cells are redrawn by the next advance() */
  int w = l >> 6, k = l & 63; u64 nbit = ~(1ULL << k);
  for (int j = 0; j < nreal; j++) { u64 *x = a + (size_t)rcell[j] * W + w; *x = (*x & nbit) | ((u64)((src[j >> 3] >> (j & 7)) & 1) << k); }
}
static void face_frame(int l, uint8_t *dst) {   /* the watched face (cells 0..A-1) of lane l, state a */
  int w = l >> 6, k = l & 63; memset(dst, 0, abytes);
  for (int i = 0; i < A; i++) dst[i >> 3] |= (uint8_t)(((a[(size_t)i * W + w] >> k) & 1) << (i & 7));
}
static void st_init(Store *s, double lam) { memset(s, 0, sizeof *s); s->lam = lam; }
static void st_free_cfg(Store *s) { free(s->cfg); s->cfg = 0; }
static void st_free(Store *s) { free(s->cfg); free(s->parent); free(s->cp); free(s->rcx); free(s->segoff); free(s->seglen); free(s->segpop); free(s->segface); memset(s, 0, sizeof *s); }
static long st_add(Store *s, int parent, double cp, double rcx, const uint8_t *pops, const uint8_t *faces, int len) {
  if (s->cnt == s->cap) { s->cap = s->cap ? 2 * s->cap : 4096;
    s->cfg = realloc(s->cfg, (size_t)s->cap * nbytes); s->parent = realloc(s->parent, sizeof(int) * s->cap); s->cp = realloc(s->cp, sizeof(double) * s->cap); s->rcx = realloc(s->rcx, sizeof(double) * s->cap);
    s->segoff = realloc(s->segoff, sizeof(long) * s->cap); s->seglen = realloc(s->seglen, sizeof(int) * s->cap); }
  if (s->segtot + len > s->segcap) { s->segcap = 2 * (s->segtot + len) + 65536; s->segpop = realloc(s->segpop, s->segcap);
    if (recface) s->segface = realloc(s->segface, (size_t)s->segcap * abytes); }
  long j = s->cnt++; s->parent[j] = parent; s->cp[j] = cp; s->rcx[j] = rcx; s->segoff[j] = s->segtot; s->seglen[j] = len;
  if (len) { memcpy(s->segpop + s->segtot, pops, len); if (recface) memcpy(s->segface + (size_t)s->segtot * abytes, faces, (size_t)len * abytes); }
  s->segtot += len; return j;
}
static int cmp_d(const void *x, const void *y) { double u = *(const double *)x, v = *(const double *)y; return u < v ? -1 : u > v; }

/* per-lane trial state */
static int t_act[NL], t_par[NL], t_steps[NL], t_len[NL]; static double t_min[NL];
static uint8_t t_pops[NL][SEGMAX]; static uint8_t *t_faces;
typedef struct { long M, S, imm, cens, fail, steps_s, steps_f, lanegens; } StageStat;

/* run M trials from prev. Production: success = death, or (unless final) m <= lam_next. Pilot: run to death or return,
   record the lowest m in minp[] (-1 = death). A stored member with cp < 0 is dead; cp = its m at the crossing. */
static void run_stage(Store *prev, Store *next, double lam_next, int final, long M, int pilot, double *minp, StageStat *ss) {
  long launched = 0, finished = 0; memset(ss, 0, sizeof *ss); ss->M = M;
  #define LAUNCH(l) do { t_act[l] = 0; \
    while (launched < M) { long pi = urand(prev->cnt); launched++; double c0 = prev->cp[pi]; \
      if (!pilot && (c0 < 0 || (!final && c0 <= lam_next))) { long j = st_add(next, (int)pi, c0, prev->rcx[pi], 0, 0, 0); memcpy(next->cfg + (size_t)j * nbytes, prev->cfg + (size_t)pi * nbytes, nbytes); ss->imm++; ss->S++; finished++; continue; } \
      if (pilot && c0 < 0) { minp[finished++] = -1; continue; } \
      lane_load(l, prev->cfg + (size_t)pi * nbytes); mcur[l] = prev->rcx[pi]; t_par[l] = (int)pi; t_steps[l] = 0; t_min[l] = c0; t_len[l] = 0; t_act[l] = 1; break; } } while (0)
  for (int l = 0; l < NL; l++) LAUNCH(l);
  remember();
  while (finished < M) {
    advance();
    for (int l = 0; l < NL; l++) {
      if (!t_act[l]) continue;
      ss->lanegens++;
      int s = ++t_steps[l], p = pop[l], odl = (int)((od[l >> 6] >> (l & 63)) & 1); double m = mupdate(l);
      if (p > 0 && odl) { if (pilot) minp[finished++] = t_min[l]; else { ss->cens++; ss->fail++; ss->steps_f += s; finished++; } LAUNCH(l); continue; }
      if (s <= Klook) { if (s == Klook) { nreplay++; double dv = m - prev->cp[t_par[l]]; if (fabs(dv) > 1e-9) { nmismatch++; sumabs += fabs(dv); if (m > prev->lam) nmiss++; } } continue; }       /* the replayed crossing */
      if (!pilot) { int q = t_len[l] < SEGMAX ? t_len[l] : SEGMAX - 1;
        if (t_len[l] >= SEGMAX) { memmove(t_pops[l], t_pops[l] + 1, SEGMAX - 1); if (recface) memmove(t_faces + ((size_t)l * SEGMAX) * abytes, t_faces + ((size_t)l * SEGMAX + 1) * abytes, (size_t)(SEGMAX - 1) * abytes); }
        else t_len[l]++;
        t_pops[l][q] = (uint8_t)p; if (recface) face_frame(l, t_faces + ((size_t)l * SEGMAX + q) * abytes); }
      if (m < t_min[l]) t_min[l] = m;
      if (pilot) { if (p == 0 || m >= lamA) { minp[finished++] = p == 0 ? -1 : t_min[l]; LAUNCH(l); } continue; }
      if (p == 0 || (!final && m <= lam_next)) {
        long j = st_add(next, t_par[l], p == 0 ? -1 : m, mpast(l), t_pops[l], recface ? t_faces + (size_t)l * SEGMAX * abytes : 0, t_len[l]);
        lane_store_from(past(), l, next->cfg + (size_t)j * nbytes);
        ss->S++; ss->steps_s += s; finished++; LAUNCH(l);
      } else if (m >= lamA) { ss->fail++; ss->steps_f += s; finished++; LAUNCH(l); }
    }
    remember();
  }
}

static void parse_bias_ffs(const char *s) {
  for (int d = 1; d < MAXD; d++) set_coin(d, 0.5);
  if (!s || !strcmp(s, "f")) return;
  if (!strchr(s, ':')) { double p = atof(s); for (int d = 1; d < MAXD; d++) set_coin(d, p); return; }
  char buf[2048]; strncpy(buf, s, 2047); buf[2047] = 0; double star = 0.5, val[MAXD]; int have[MAXD] = {0};
  for (char *tok = strtok(buf, ","); tok; tok = strtok(0, ",")) {
    char *c = strchr(tok, ':'); if (!c) { fprintf(stderr, "bad bias %s\n", tok); exit(2); } *c = 0;
    double v = !strcmp(c + 1, "f") ? 0.5 : atof(c + 1);
    if (!strcmp(tok, "*")) star = v; else { int d = atoi(tok); if (d < 1 || d >= MAXD) exit(2); have[d] = 1; val[d] = v; } }
  for (int d = 1; d < MAXD; d++) set_coin(d, have[d] ? val[d] : star);
}

int main(int argc, char **argv) {
  if (argc < 9) { fprintf(stderr, "usage: ffs R DW DO BIAS SEED NREP G0 M [MP PT]\n"); return 2; }
  int R_ = atoi(argv[1]), dw = atoi(argv[2]), dov = atoi(argv[3]); u64 seed0 = strtoull(argv[5], 0, 10);
  int nrep = atoi(argv[6]); long G0 = atol(argv[7]), M = atol(argv[8]), MP = argc > 9 ? atol(argv[9]) : M / 20; double PT = argc > 10 ? atof(argv[10]) : 0.1;
  if (getenv("FFS_K")) Klook = atoi(getenv("FFS_K"));
  if (getenv("FFS_ALPHA")) ALPHA = atof(getenv("FFS_ALPHA"));
  if (getenv("FFS_BETA")) { WL[1] = atof(getenv("FFS_BETA")); JMAX = 1; }
  if (getenv("FFS_W")) { char buf[256]; strncpy(buf, getenv("FFS_W"), 255); buf[255] = 0; int j = 1; for (char *t = strtok(buf, ","); t && j <= NLAY; t = strtok(0, ","), j++) { WL[j] = atof(t); if (WL[j] != 0) JMAX = j; } }
  double CA = getenv("FFS_CA") ? atof(getenv("FFS_CA")) : 0.0, C0 = getenv("FFS_C0") ? atof(getenv("FFS_C0")) : 1.5;
  double M1F = getenv("FFS_M1F") ? atof(getenv("FFS_M1F")) : 1.0;   /* stage i runs M * max(1, M1F / 2^(i-1)) trials */
  double fixlev[MAXST]; int nfix = 0;
  if (getenv("FFS_LEVELS")) { char buf[2048]; strncpy(buf, getenv("FFS_LEVELS"), 2047); buf[2047] = 0; for (char *t = strtok(buf, ","); t; t = strtok(0, ",")) fixlev[nfix++] = atof(t); }
  FILE *pf = getenv("FFS_PATHS") ? fopen(getenv("FFS_PATHS"), "w") : 0; long npath = getenv("FFS_NPATH") ? atol(getenv("FFS_NPATH")) : 1000;
  recface = pf != 0;
  FILE *featf = getenv("FFS_FEAT") ? fopen(getenv("FFS_FEAT"), "w") : 0;   /* features of the basin crossings and their death counts */
  geom_init(R_, dw, dov); parse_bias_ffs(argv[4]);
  int kmax = (dw - 1 - JMAX) / 2; if (dov < 3 && kmax > 0) kmax = 0;
  if (JMAX > dw - 1) { fprintf(stderr, "the coordinate may use real layers only (1..%d)\n", dw - 1); return 2; }
  if (NB < 10 && R_ > 21) { fprintf(stderr, "layer too large for the counter\n"); return 2; }
  if (getenv("FFS_FORCEK")) kmax = KMAX;     /* diagnostics only: the replay is then not deterministic, the estimate invalid; "mismatch" counts how often it differs */
  if (Klook > kmax || Klook > KMAX) { fprintf(stderr, "K = %d is not exact here (at most %d)\n", Klook, kmax < KMAX ? kmax : KMAX); return 2; }
  { char *isN = calloc(n + 1, 1); for (int j = 0; j < nN; j++) isN[Ncell[j]] = 1; rcell = malloc(sizeof(int) * n); nreal = 0; for (int i = 0; i < n; i++) if (!isN[i]) rcell[nreal++] = i; free(isN); }
  nbytes = (nreal + 7) / 8; abytes = (A + 7) / 8;
  for (int k = 0; k < Klook; k++) sring[k] = aligned_alloc(64, (size_t)(n + 1) * W * 8);
  for (int j = 1; j <= NLAY; j++) { lcell[j] = malloc(sizeof(int) * n); nlc[j] = 0; for (int i = 0; i < n; i++) if (dep0[i] == j) lcell[j][nlc[j]++] = i; }
  if (recface) t_faces = malloc((size_t)NL * SEGMAX * abytes);
  printf("GEOM R %d A %d n %d DW %d DO %d nN %d K %d alpha %.4f W %.3f,%.3f,%.3f,%.3f G0 %ld M %ld M1F %.1f MP %ld PT %.3f CA %.2f C0 %.2f bias :", R, A, n, DW, DO, nN, Klook, ALPHA, WL[1], WL[2], WL[3], WL[4], G0, M, M1F, MP, PT, CA, C0);
  for (int d = DW; d <= R; d++) { int any = 0; for (int j = 0; j < nN; j++) if (dep0[Ncell[j]] == d) any++; if (any) printf(" %d(%d):%.5f", d, any, cbias[d]); }
  printf("\n");
  if (pf) { fprintf(pf, "GEOM R %d A %d DW %d DO %d\n", R, A, DW, DO); for (int i = 0; i < A; i++) fprintf(pf, "CELL %d %d %d %d\n", i, co[3 * i], co[3 * i + 1], co[3 * i + 2]); }
  double *minp = malloc(sizeof(double) * (MP + 16));
  static uint8_t hist[NL][HB]; uint8_t *fhist = recface ? malloc((size_t)NL * HBF * abytes) : 0;
  for (int rep = 0; rep < nrep; rep++) {
    u64 seed = seed0 + rep; clock_t c0 = clock();
    sm = seed * 0x2545F4914F6CDD1DULL + 7; sm2 = stream2_start(seed); cbpos = 4 * CBN; nmismatch = 0;
    /* ---- basin run ---- */
    static long age[NL]; static int armed[NL]; double E = 0, sp = 0, spp = 0, ns = 0; long Dany = 0, n0 = 0, N0 = 0, lanegens = 0;
    for (int l = 0; l < NL; l++) { lane_soup(l); age[l] = 0; armed[l] = 0; mcur[l] = -1; }
    int havelam = (getenv("FFS_LAMA") && getenv("FFS_LAM0")); if (havelam) { lamA = atof(getenv("FFS_LAMA")); lam0 = atof(getenv("FFS_LAM0")); }
    double ps = 0, pss = 0, pn = 0, mean0 = 0, sd0 = 0;
    st_init(&st[0], 0); remember();
    for (long g = 0; g < G0; g++) {
      advance(); lanegens += NL;
      for (int l = 0; l < NL; l++) mupdate(l);
      if (g >= 50 && g < 150) for (int l = 0; l < NL; l++) if (pop[l]) { ps += mcur[l]; pss += mcur[l] * mcur[l]; pn += 1; }
      if (g == 149) { mean0 = ps / pn; sd0 = sqrt(pss / pn - mean0 * mean0);
        if (!havelam) { lamA = mean0 - CA * sd0; lam0 = mean0 - C0 * sd0; if (ALPHA == 0 && JMAX == 0) { lamA = floor(lamA + 0.5); lam0 = floor(lam0 + 0.5); } }
        st[0].lam = lam0; }
      int hq = (int)(g % HB), fq = (int)(g % HBF);
      for (int l = 0; l < NL; l++) {
        age[l]++; int p = pop[l], counted = (g >= T0 && age[l] > T0), dead0 = (p == 0), odl = (int)((od[l >> 6] >> (l & 63)) & 1); double m = mcur[l];
        hist[l][hq] = (uint8_t)p; if (recface) face_frame(l, fhist + ((size_t)l * HBF + fq) * abytes);
        if (counted) { E += 1; if (!dead0 && !odl) { sp += p; spp += (double)p * p; ns += 1; } }
        if (g >= 150 && (dead0 || !odl)) {
          if (m >= lamA && !dead0) armed[l] = 1;
          else if (armed[l] && (dead0 || m <= lam0)) { armed[l] = 0;
            if (counted && age[l] > T0 + Klook) { N0++;
              /* the last HB pops up to this generation, oldest first; the last HBF face frames likewise */
              uint8_t hp[HB]; int len = (int)(age[l] < HB ? age[l] : HB); for (int j = 0; j < len; j++) hp[j] = hist[l][(hq - len + 1 + j + 2 * HB) % HB];
              uint8_t *hf = 0; int flen = (int)(age[l] < HBF ? age[l] : HBF);
              if (recface) { if (len > flen) { memmove(hp, hp + len - flen, flen); len = flen; } hf = malloc((size_t)len * abytes);
                for (int j = 0; j < len; j++) memcpy(hf + (size_t)j * abytes, fhist + ((size_t)l * HBF + (fq - len + 1 + j + 2 * HBF) % HBF) * abytes, abytes); }
              long j = st_add(&st[0], -1, dead0 ? -1 : m, mpast(l), hp, hf, len); free(hf);
              lane_store_from(past(), l, st[0].cfg + (size_t)j * nbytes); } }
        }
        if (dead0 || odl) { if (counted) { Dany++; if (dead0) n0++; } lane_soup(l); age[l] = 0; armed[l] = 0; mcur[l] = -1; }
      }
      remember();
    }
    double flux = N0 / E, pb = sp / ns;
    printf("BASIN seed %llu R %d A %d DW %d lamA %.3f lam0 %.3f pre_mean %.3f pre_sd %.3f exposure %.6e N0 %ld flux %.6e Pbar %.4f sigP %.4f watched %ld deaths_any %ld",
           (unsigned long long)seed, R, A, DW, lamA, lam0, mean0, sd0, E, N0, flux, pb, sqrt(spp / ns - pb * pb), n0, Dany);
    if (n0) printf(" lntau_brute %.4f +- %.4f", log(E / n0), 1 / sqrt((double)n0));
    printf("\n"); fflush(stdout);
    /* ---- stages ---- */
    double lnP = 0, cur = lam0; int ns_ = 0, zero = (N0 == 0), final = 0; long totS = 0;
    while (!final && !zero) {
      double nxt = 0; StageStat ss;
      if (nfix) { nxt = fixlev[ns_ < nfix ? ns_ : nfix - 1]; final = (ns_ >= nfix - 1) || nxt < 0; }
      else { run_stage(&st[ns_], 0, 0, 0, MP, 1, minp, &ss); lanegens += ss.lanegens; qsort(minp, MP, sizeof(double), cmp_d);
        nxt = minp[(long)(PT * MP)]; final = nxt < 0;
        if (!final && nxt > cur - 0.25) nxt = cur - 0.25; }
      long Mi = M; { double f = M1F / pow(2.0, ns_); if (f > 1) Mi = (long)(M * f); }
      st_init(&st[ns_ + 1], final ? -1 : nxt);
      run_stage(&st[ns_], &st[ns_ + 1], nxt, final, Mi, 0, 0, &ss); lanegens += ss.lanegens;
      /* distinct parents among the successes */
      long dp = 0; { char *seen = calloc(st[ns_].cnt + 1, 1); for (long j = 0; j < st[ns_ + 1].cnt; j++) if (!seen[st[ns_ + 1].parent[j]]) { seen[st[ns_ + 1].parent[j]] = 1; dp++; } free(seen); }
      printf("STAGE seed %llu i %d from %.3f to %.3f parents %ld M %ld S %ld p %.6f immediate %ld censored %ld steps_succ %.1f steps_fail %.1f distinct_parents %ld\n",
             (unsigned long long)seed, ns_ + 1, cur, final ? -1.0 : nxt, st[ns_].cnt, ss.M, ss.S, (double)ss.S / ss.M, ss.imm, ss.cens,
             ss.S - ss.imm ? (double)ss.steps_s / (ss.S - ss.imm) : 0.0, ss.fail ? (double)ss.steps_f / ss.fail : 0.0, dp);
      fflush(stdout);
      if (ss.S == 0) { zero = 1; } else lnP += log((double)ss.S / ss.M);
      if (getenv("FFS_FORCEK")) { printf("REPLAY stage %d: replays %ld differing %ld (%.3f) of which above the level %ld (%.3f) mean |difference| %.2f\n", ns_ + 1, nreplay, nmismatch, (double)nmismatch / (nreplay ? nreplay : 1), nmiss, (double)nmiss / (nreplay ? nreplay : 1), nmismatch ? sumabs / nmismatch : 0.0); nreplay = nmismatch = nmiss = 0; sumabs = 0; }
      if (!(featf && ns_ == 0)) st_free_cfg(&st[ns_]);
      ns_++; cur = nxt; totS = ss.S;
    }
    /* lineages: distinct ancestors of the deaths in store 0 */
    long danc = 0;
    if (!zero && ns_ > 0) { Store *f = &st[ns_]; char *seen = calloc(st[0].cnt + 1, 1);
      for (long j = 0; j < f->cnt; j++) { long x = j; for (int s = ns_; s > 0; s--) x = st[s].parent[x]; if (!seen[x]) { seen[x] = 1; danc++; } } free(seen); }
    /* effective number of families of the deaths at every level: (sum n)^2 / sum n^2 over the members of store s */
    if (!zero && ns_ > 0) { Store *f = &st[ns_]; long *x = malloc(sizeof(long) * f->cnt); for (long j = 0; j < f->cnt; j++) x[j] = j;
      printf("ESS seed %llu deaths %ld :", (unsigned long long)seed, f->cnt);
      for (int s = ns_; s >= 0; s--) { long *c = calloc(st[s].cnt + 1, sizeof(long)); double s2 = 0; long mx = 0, nz = 0;
        for (long j = 0; j < f->cnt; j++) c[x[j]]++;
        for (long j = 0; j < st[s].cnt; j++) { s2 += (double)c[j] * c[j]; if (c[j] > mx) mx = c[j]; nz += c[j] > 0; }
        printf(" L%d(%.1f): n %ld ess %.1f top %.3f", s, st[s].lam, nz, (double)f->cnt * f->cnt / s2, (double)mx / f->cnt);
        if (s) for (long j = 0; j < f->cnt; j++) x[j] = st[s].parent[x[j]];
        free(c); }
      printf("\n"); free(x); }
    if (featf && !zero && ns_ > 0) { Store *f = &st[ns_]; long *c = calloc(st[0].cnt + 1, sizeof(long));
      for (long j = 0; j < f->cnt; j++) { long x = j; for (int s = ns_; s > 0; s--) x = st[s].parent[x]; c[x]++; }
      long *c1 = calloc(st[0].cnt + 1, sizeof(long)); for (long j = 0; j < st[1].cnt; j++) c1[st[1].parent[j]]++;
      for (long j = 0; j < st[0].cnt; j++) { if (!c[j] && !c1[j] && urand(100) >= 2) continue;
        int dp[8] = {0}; const uint8_t *q = st[0].cfg + (size_t)j * nbytes; for (int i = 0; i < nreal; i++) if (dep0[rcell[i]] < 8 && ((q[i >> 3] >> (i & 7)) & 1)) dp[dep0[rcell[i]]]++;
        fprintf(featf, "F %llu %ld deaths %ld succ1 %ld cp %.2f layers", (unsigned long long)seed, j, c[j], c1[j], st[0].cp[j]); for (int d = 0; d < 8; d++) fprintf(featf, " %d", dp[d]);
        fprintf(featf, " hist"); { const uint8_t *h = st[0].segpop + st[0].segoff[j]; int len = st[0].seglen[j]; for (int t = len > 40 ? len - 40 : 0; t < len; t++) fprintf(featf, " %d", h[t]); }
        fprintf(featf, "\n"); }
      free(c); free(c1); fflush(featf); }
    double sec = (double)(clock() - c0) / CLOCKS_PER_SEC;
    if (zero) printf("RESULT seed %llu R %d A %d DW %d DO %d K %d lamA %.3f lam0 %.3f stages %d flux %.6e lnP -inf rate 0 lntau inf deaths 0 ancestors 0 mismatch %ld lanegens %ld sec %.1f\n",
                     (unsigned long long)seed, R, A, DW, DO, Klook, lamA, lam0, ns_, flux, nmismatch, lanegens, sec);
    else printf("RESULT seed %llu R %d A %d DW %d DO %d K %d lamA %.3f lam0 %.3f stages %d flux %.6e lnP %.5f rate %.6e lntau %.5f deaths %ld ancestors %ld mismatch %ld lanegens %ld sec %.1f\n",
                (unsigned long long)seed, R, A, DW, DO, Klook, lamA, lam0, ns_, flux, lnP, flux * exp(lnP), -(log(flux) + lnP), totS, danc, nmismatch, lanegens, sec);
    fflush(stdout);
    /* ---- death paths ---- */
    if (pf && !zero && ns_ > 0) { Store *f = &st[ns_]; long want = npath < f->cnt ? npath : f->cnt;
      char *take = calloc(f->cnt, 1); for (long k = 0; k < want; ) { long j = urand(f->cnt); if (!take[j]) { take[j] = 1; k++; } }
      for (long j = 0; j < f->cnt; j++) { if (!take[j]) continue;
        long idx[MAXST]; long x = j; for (int s = ns_; s >= 0; s--) { idx[s] = x; if (s) x = st[s].parent[x]; }
        long tot = 0; for (int s = 0; s <= ns_; s++) tot += st[s].seglen[idx[s]];
        fprintf(pf, "PATH seed %llu death %ld anc %ld frames %ld levels", (unsigned long long)seed, j, idx[0], tot);
        { long t = 0; for (int s = 0; s <= ns_; s++) { t += st[s].seglen[idx[s]]; fprintf(pf, " %.2f:%ld", st[s].lam, t); } }
        fprintf(pf, "\nPOPS");
        for (int s = 0; s <= ns_; s++) { const uint8_t *q = st[s].segpop + st[s].segoff[idx[s]]; for (int t = 0; t < st[s].seglen[idx[s]]; t++) fprintf(pf, " %d", q[t]); }
        fprintf(pf, "\nFACE");
        for (int s = 0; s <= ns_; s++) { const uint8_t *q = st[s].segface + (size_t)st[s].segoff[idx[s]] * abytes;
          for (int t = 0; t < st[s].seglen[idx[s]]; t++) { fputc(' ', pf); for (int z = 0; z < abytes; z++) fprintf(pf, "%02x", q[(size_t)t * abytes + z]); } }
        fprintf(pf, "\n"); }
      free(take); fflush(pf); }
    for (int s = 0; s <= ns_; s++) st_free(&st[s]);
  }
  if (pf) fclose(pf);
  free(minp);
  return 0;
}
