/* trig.c (research/blast/ffs): anatomy of the coins that trigger a fall of the watched hull face, on the skin chain
 * of research/blast/density/nzd.c (full replacement; d = DW real layers under the watched face, DO = 3 under the
 * others; stepper, coins and observation included verbatim with -DLIB, as ffs.c).
 *
 *   trig R DW DO BIAS SEED G0 LF [KR]       events to stdout
 *     LF   fall level: a FALL of lane l at time t is p_t <= LF while the lane is armed (armed = p >= lamA since its
 *          last fall; lamA = round(mean face population of generations 50..149), as ffs.c); it disarms the lane.
 *     KR   generations of history kept and written per event (default 6, at most 32).
 *   env TRIG_NRP=n (default 0): replay tests at the first n counted falls (below); TRIG_KS="3,4,5": their lookbacks.
 *       TRIG_FSUB=f: write one fall in f (default 1). TRIG_CTRL=1: one control line per written fall.
 *       TRIG_OWNX=x: own_fresh runs x batches of 512 copies (default 1). TRIG_FULLV=0: only own_own, own_fresh, oth_own,
 *       oth_fresh. LF = 0 makes every counted death of an armed lane a "fall" (replays of deaths).
 *       TRIG_MIX="3,7,...": transplant variants mixM: in every eligible lane (its own state at t - k), l's real cells of
 *       the depth classes in the bit mask M (bit d = depth d under the watched face, d = 0..3; bit 4 = depth >= 4, the other faces' real
 *       layers) replace the lane's own; fresh coins; TRIG_OWNX batches. mix3 = l's face and layer 1 on other baths; mix31 = all.
 *       TRIG_NFLIP=f: also f replays (TRIG_OWNX batches each) of l's own state with one uniformly drawn face cell
 *       inverted, and f with one layer-1 cell inverted (variants flipF_<cell>, flipL_<cell>), fresh coins.
 *       TRIG_UNTIL=epoch: end the basin run at that time (END line as usual); output is flushed after every replayed fall.
 *       TRIG_MIXC=1: the classes are instead 0 = face and layer 1 at rim distance dmo = 0, 1 = face and layer 1 with
 *       dmo >= 1, 2 = depths 2-3, 3 = deeper (dmo = least depth under the other seven faces).
 *
 * Time convention: X_s = the real cells at time s, C_s = the coins drawn just before the step s -> s+1 (they are read
 * by that step only). sring_[s % KR] holds (X_s, C_s) for every lane. A fall at time t is made by X_{t-k} and
 * C_{t-k}, ..., C_{t-1}; "lag k" = time t - k. With DW = 4 the face at t reads depths <= 2 at t - 1, and coins reach
 * depth 2 at the earliest one step after they are drawn: C_{t-1} cannot change p_t [proved: T1's offsets].
 *
 * Event lines (one per counted fall F, watched death D, control C = a uniformly drawn counted lane at the same time
 * with p_t > LF):
 *   <F|D|C> seed t lane age P p_{t-KR} .. p_t L1 .. L2 .. L3 .. CO hex(C_{t-KR}) .. hex(C_{t-1}) FA hex(face_{t-KR}) .. hex(face_t)
 *   ... [B1 hex(layer 1)_{t-KR} .. _t B2 ... with TRIG_LBITS=1; LAYER lines give their cells in bit order]
 *   ... PU h2,h3,ho,np,nh (lags KR..1): the coins' pushes on their readers (pushes(): H at depth 2, 3, elsewhere; pivotal coins; harmful ones)
 *   L_j = population of the real layer at depth j under the face; hex(C) = the bits of the coin cells listed in the
 *   COIN header lines (coin index i = bit i, bytes little-endian, two hex digits a byte); hex(face) likewise for
 *   face cells 0..A-1 (CELL lines).
 * Replay lines (TRIG_NRP): for a counted fall of lane l at t and each k, every variant loads a state at t - k into all
 *   512 lanes, runs k steps with the coins it prescribes, and counts the lanes with p > LF at steps 1..k-1, p <= LF
 *   at step k and no other face empty ("falls at exactly step k"):
 *   own_own      X_{t-k} of l in every lane, l's own coins at every lag (determinism check: must be all lanes)
 *   own_fresh    X_{t-k} of l, fresh coins                                -> P(fall at k | X_{t-k})
 *   oth_own      every lane's own X_{t-k} (eligible lanes: same life, armed, p_{t-k} > LF), l's coins -> coins alone
 *   oth_fresh    the same lanes, fresh coins                               (baseline of oth_own)
 *   own_lagJ     X_{t-k} of l, l's coins except those of lag J (fresh)    (J = 1..k)
 *   own_dD       X_{t-k} of l, l's coins except those at depth D under the face (fresh): D = 4, 5, 6+ (6+: all deeper)
 *   RP seed t lane k variant n_success n_eligible [x f: own_own only; f = 1 when l itself had p > LF at t-k+1..t-1]
 */
#define LIB
#include "../density/nzd.c"
#include <time.h>

#define KRMAX 32
static int KR = 6;
static u64 *sring_[KRMAX];
static int *rcell, nreal, *ccell, ncoin, *lcell[4], nlc[4], cbytes, fbytes;
static uint8_t armh[KRMAX][NL];
static double LF, lamA;

static inline long urand(long m) { return (long)(((rnd() >> 32) * (u64)m) >> 32); }
static inline int bit(const u64 *s, int cell, int l) { return (int)((s[(size_t)cell * W + (l >> 6)] >> (l & 63)) & 1); }
static void hexbits(FILE *f, const u64 *s, const int *cells, int nc, int l) {
  int nbyte = (nc + 7) / 8; fputc(' ', f);
  for (int bb = 0; bb < nbyte; bb++) { int v = 0; for (int q = 0; q < 8 && 8 * bb + q < nc; q++) v |= bit(s, cells[8 * bb + q], l) << q; fprintf(f, "%02x", v); }
}
static int popof(const u64 *s, const int *cells, int nc, int l) { int p = 0; for (int i = 0; i < nc; i++) p += bit(s, cells[i], l); return p; }
static int lbits = 0;        /* TRIG_LBITS=1: also the bits of real layers 1 and 2 (LAYER lines list their cells) */
static int *fcells, *rdr, *nrdr;     /* readers of coin i: the real cells that have it as a neighbour (rdr[12 i + ...]) */
static int nextstate(int n_, int x) { return x ? (n_ >= 3 && n_ <= 5) : (n_ == 4 || n_ == 5); }
/* the coin's push on its readers in state S, lane l: e_j = next(j | coin alive) - next(j | coin dead), j a reader;
   H_g = sum over coins of (c_i - p_i) * sum_{readers j in group g} e_j: positive = the coins helped. Groups: readers at
   depth 2 and 3 under the watched face, readers elsewhere (under the other faces). Also the number of pivotal coins. */
static void pushes(const u64 *S, int l, double *H2, double *H3, double *Ho, int *npiv, int *nharmful) {
  *H2 = *H3 = *Ho = 0; *npiv = 0; *nharmful = 0;
  for (int i = 0; i < ncoin; i++) { int c = ccell[i], e2 = 0, e3 = 0, eo = 0; double dc = bit(S, c, l) - cbias[dep0[c]];
    for (int q = 0; q < nrdr[i]; q++) { int j = rdr[12 * i + q], n_ = 0; for (int r = 0; r < 12; r++) { int y = nb[12 * j + r]; if (y != c && y < n) n_ += bit(S, y, l); }
      int x = bit(S, j, l), e = nextstate(n_ + 1, x) - nextstate(n_, x);
      if (dep0[j] == 2) e2 += e; else if (dep0[j] == 3) e3 += e; else eo += e; }
    *H2 += dc * e2; *H3 += dc * e3; *Ho += dc * eo; if (e2 || e3 || eo) (*npiv)++;
    int et = e2 + e3 + eo; if ((et < 0 && bit(S, c, l)) || (et > 0 && !bit(S, c, l))) (*nharmful)++; }
}
static void event_line(char type, u64 seed, long t, int l, long age) {
  const u64 *S[KRMAX + 1];
  for (int k = KR; k >= 1; k--) S[KR - k] = sring_[(t - k) % KR];
  S[KR] = a;
  printf("%c %llu %ld %d %ld P", type, (unsigned long long)seed, t, l, age);
  for (int j = 0; j <= KR; j++) printf(" %d", popof(S[j], fcells, A, l));
  for (int d = 1; d <= 3; d++) { printf(" L%d", d); for (int j = 0; j <= KR; j++) printf(" %d", popof(S[j], lcell[d], nlc[d], l)); }
  printf(" CO"); for (int j = 0; j < KR; j++) hexbits(stdout, S[j], ccell, ncoin, l);
  printf(" FA"); for (int j = 0; j <= KR; j++) hexbits(stdout, S[j], fcells, A, l);
  if (lbits) for (int d = 1; d <= 2; d++) { printf(" B%d", d); for (int j = 0; j <= KR; j++) hexbits(stdout, S[j], lcell[d], nlc[d], l); }
  printf(" PU"); for (int j = 0; j < KR; j++) { double h2, h3, ho; int np_, nh; pushes(S[j], l, &h2, &h3, &ho, &np_, &nh); printf(" %.3f,%.3f,%.3f,%d,%d", h2, h3, ho, np_, nh); }
  printf("\n");
}

/* ---- replays ---- */
static u64 *save;
static void bcast_cells(const u64 *src, const int *cells, int nc, int l) {      /* lane l's bits of these cells into every lane of a */
  for (int i = 0; i < nc; i++) { u64 v = bit(src, cells[i], l) ? ~0ULL : 0; u64 *x = a + (size_t)cells[i] * W; for (int w = 0; w < W; w++) x[w] = v; }
}
static int cgrp[4096];       /* group of coin i: 4, 5 or 6 (= depth >= 6) */
/* mode: own (1) or other (0) states; coinmask(lag j, coin group) says whether lane l's coin is imposed */
static int mixmask = 0, *mcell, nmcell;    /* transplant: l's real cells whose depth class is in mixmask go into every eligible lane */
static int mixc = 0;          /* TRIG_MIXC=1: classes by rim: 0 = face and layer 1 with dmo = 0 (the outer band), 1 = face and layer 1 with dmo >= 1, 2 = depths 2-3, 3 = deeper */
static int dclass(int c) { if (mixc) return dep0[c] <= 1 ? (dmo[c] == 0 ? 0 : 1) : dep0[c] <= 3 ? 2 : 3; return dep0[c] <= 3 ? dep0[c] : 4; }       /* 0 face, 1, 2, 3; 4 = depth >= 4 (the other faces' real layers) */
static int flipcell = -1;     /* >= 0: in own replays, this cell's state is inverted in every lane before the first step */
static int replay(long t, int l, int k, int own, int lagfresh, int depfresh, int allfresh, const uint8_t *elig, int *nel) {
  memcpy(a, sring_[(t - k) % KR], (size_t)(n + 1) * W * 8);
  if (own) bcast_cells(sring_[(t - k) % KR], rcell, nreal, l);
  if (own && flipcell >= 0) { u64 *x = a + (size_t)flipcell * W; for (int w = 0; w < W; w++) x[w] = ~x[w]; }
  else if (mixmask) { nmcell = 0; for (int i = 0; i < nreal; i++) if (mixmask >> dclass(rcell[i]) & 1) mcell[nmcell++] = rcell[i];
    bcast_cells(sring_[(t - k) % KR], mcell, nmcell, l); }
  static int ok[NL]; for (int m = 0; m < NL; m++) ok[m] = own ? 1 : elig[m];
  for (int j = k; j >= 1; j--) {
    noise_full();
    if (!allfresh && j != lagfresh) { const u64 *src = sring_[(t - j) % KR];
      for (int i = 0; i < ncoin; i++) { if (cgrp[i] == depfresh) continue; u64 v = bit(src, ccell[i], l) ? ~0ULL : 0; u64 *x = a + (size_t)ccell[i] * W; for (int w = 0; w < W; w++) x[w] = v; } }
    step(); observe();
    for (int m = 0; m < NL; m++) { if (!ok[m]) continue; int odl = (int)((od[m >> 6] >> (m & 63)) & 1);
      if (pop[m] > 0 && odl) ok[m] = 0; else if (j > 1 && pop[m] <= LF) ok[m] = 0; else if (j == 1 && pop[m] > LF) ok[m] = 0; }
  }
  int s = 0, e = 0; for (int m = 0; m < NL; m++) { e += own ? 1 : elig[m]; s += ok[m]; } *nel = e; return s;
}

static void parse_bias_t(const char *s) {
  for (int d = 1; d < MAXD; d++) set_coin(d, 0.5);
  if (!s || !strcmp(s, "f")) return;
  char buf[2048]; strncpy(buf, s, 2047); buf[2047] = 0; double star = 0.5, val[MAXD]; int have[MAXD] = {0};
  for (char *tok = strtok(buf, ","); tok; tok = strtok(0, ",")) {
    char *c = strchr(tok, ':'); if (!c) exit(2); *c = 0; double v = atof(c + 1);
    if (!strcmp(tok, "*")) star = v; else { int d = atoi(tok); have[d] = 1; val[d] = v; } }
  for (int d = 1; d < MAXD; d++) set_coin(d, have[d] ? val[d] : star);
}

int main(int argc, char **argv) {
  if (argc < 8) { fprintf(stderr, "usage: trig R DW DO BIAS SEED G0 LF [KR]\n"); return 2; }
  int R_ = atoi(argv[1]), dw = atoi(argv[2]), dov = atoi(argv[3]); u64 seed = strtoull(argv[5], 0, 10); long G0 = atol(argv[6]); LF = atof(argv[7]);
  if (argc > 8) KR = atoi(argv[8]);
  if (KR < 2 || KR > KRMAX) return 2;
  int NRP = getenv("TRIG_NRP") ? atoi(getenv("TRIG_NRP")) : 0, FSUB = getenv("TRIG_FSUB") ? atoi(getenv("TRIG_FSUB")) : 1, CTRL = getenv("TRIG_CTRL") ? atoi(getenv("TRIG_CTRL")) : 1;
  int OWNX = getenv("TRIG_OWNX") ? atoi(getenv("TRIG_OWNX")) : 1, FULLV = getenv("TRIG_FULLV") ? atoi(getenv("TRIG_FULLV")) : 1;
  if (getenv("TRIG_MIXC")) mixc = atoi(getenv("TRIG_MIXC"));
  int NFLIP = getenv("TRIG_NFLIP") ? atoi(getenv("TRIG_NFLIP")) : 0;
  int mixv[8], nmix = 0; if (getenv("TRIG_MIX")) { char buf[64]; strncpy(buf, getenv("TRIG_MIX"), 63); buf[63] = 0; for (char *t = strtok(buf, ","); t && nmix < 8; t = strtok(0, ",")) mixv[nmix++] = atoi(t); }
  int KS[16], nks = 0; { char buf[64]; strncpy(buf, getenv("TRIG_KS") ? getenv("TRIG_KS") : "3,4,5", 63); buf[63] = 0; for (char *t = strtok(buf, ","); t && nks < 16; t = strtok(0, ",")) KS[nks++] = atoi(t); }
  for (int q = 0; q < nks; q++) if (KS[q] > KR) { fprintf(stderr, "lookback > KR\n"); return 2; }
  geom_init(R_, dw, dov); parse_bias_t(argv[4]);
  char *isN = calloc(n + 1, 1); for (int j = 0; j < nN; j++) isN[Ncell[j]] = 1;
  rcell = malloc(sizeof(int) * n); nreal = 0; for (int i = 0; i < n; i++) if (!isN[i]) rcell[nreal++] = i;
  ccell = malloc(sizeof(int) * nN); ncoin = 0;
  for (int j = 0; j < nN; j++) { int c = Ncell[j], any = 0; for (int q = 0; q < 12; q++) { int x = nb[12 * c + q]; if (x < n && !isN[x]) any = 1; } if (any) { cgrp[ncoin] = dep0[c] >= 6 ? 6 : dep0[c]; ccell[ncoin++] = c; } }
  rdr = malloc(sizeof(int) * 12 * ncoin); nrdr = calloc(ncoin, sizeof(int));
  for (int i = 0; i < ncoin; i++) for (int j = 0; j < n; j++) if (!isN[j]) for (int q = 0; q < 12; q++) if (nb[12 * j + q] == ccell[i]) { rdr[12 * i + nrdr[i]++] = j; break; }
  mcell = malloc(sizeof(int) * n);
  fcells = malloc(sizeof(int) * A); for (int i = 0; i < A; i++) fcells[i] = i;
  for (int d = 1; d <= 3; d++) { lcell[d] = malloc(sizeof(int) * n); nlc[d] = 0; for (int i = 0; i < n; i++) if (dep0[i] == d && !isN[i]) lcell[d][nlc[d]++] = i; }
  printf("GEOM R %d A %d n %d DW %d DO %d nN %d ncoin %d KR %d LF %.2f G0 %ld seed %llu bias", R, A, n, DW, DO, nN, ncoin, KR, LF, G0, (unsigned long long)seed);
  for (int d = 1; d < 20; d++) printf(" %d:%.5f", d, cbias[d]); printf("\n");
  for (int i = 0; i < A; i++) printf("CELL %d %d %d %d\n", i, co[3 * i], co[3 * i + 1], co[3 * i + 2]);
  if (getenv("TRIG_LBITS")) lbits = atoi(getenv("TRIG_LBITS"));
  if (lbits) for (int d = 1; d <= 2; d++) for (int i = 0; i < nlc[d]; i++) { int c = lcell[d][i]; printf("LAYER %d %d %d %d %d dmo %d\n", d, i, co[3 * c], co[3 * c + 1], co[3 * c + 2], dmo[c]); }
  for (int i = 0; i < ncoin; i++) { int c = ccell[i]; printf("COIN %d %d %d %d dep0 %d dmo %d bias %.5f\n", i, co[3 * c], co[3 * c + 1], co[3 * c + 2], dep0[c], dmo[c], cbias[dep0[c]]); }
  for (int k = 0; k < KR; k++) sring_[k] = aligned_alloc(64, (size_t)(n + 1) * W * 8);
  save = aligned_alloc(64, (size_t)(n + 1) * W * 8);
  sm = seed * 0x2545F4914F6CDD1DULL + 7; sm2 = stream2_start(seed); cbpos = 4 * CBN;
  static long age[NL]; static int armed[NL]; double E = 0, ps = 0, pss = 0, pn = 0; long nfall = 0, nfallw = 0, ndeath = 0, nrp = 0, nmis = 0;
  for (int l = 0; l < NL; l++) { lane_soup(l); age[l] = 0; armed[l] = 0; }
  lamA = 1e9; clock_t c0 = clock();
  int fl[NL], nfl;
  long until = getenv("TRIG_UNTIL") ? atol(getenv("TRIG_UNTIL")) : 0;     /* stop the basin at this epoch second (checked every 1024 generations) */
  for (long g = 0; g < G0; g++) {
    if (until && (g & 1023) == 0 && time(0) >= until) { printf("STOPPED at generation %ld (TRIG_UNTIL)\n", g); break; }
    noise_full(); memcpy(sring_[g % KR], a, (size_t)(n + 1) * W * 8);
    for (int l = 0; l < NL; l++) armh[g % KR][l] = (uint8_t)armed[l];
    step(); observe();
    long t = g + 1;
    if (g >= 50 && g < 150) for (int l = 0; l < NL; l++) if (pop[l]) { ps += pop[l]; pss += (double)pop[l] * pop[l]; pn += 1; }
    if (g == 149) { double m = ps / pn; lamA = floor(m + 0.5); printf("LEVELS mean %.3f sd %.3f lamA %.0f LF %.2f\n", m, sqrt(pss / pn - m * m), lamA, LF); }
    nfl = 0;
    for (int l = 0; l < NL; l++) {
      age[l]++; int p = pop[l], dead0 = (p == 0), odl = (int)((od[l >> 6] >> (l & 63)) & 1);
      int counted = (g >= 200 && age[l] > 200 + KR);
      if (counted) E += 1;
      if (g >= 150 && (dead0 || !odl)) {
        if (p >= lamA) armed[l] = 1;
        else if (armed[l] && p <= LF) { armed[l] = 0;
          if (counted) { nfall++; if (nfall % FSUB == 0) { event_line('F', seed, t, l, age[l]); nfallw++;
              if (CTRL) { int m, tries = 0; do { m = (int)urand(NL); tries++; } while (tries < 1000 && !(age[m] > 200 + KR + 1 && pop[m] > LF && pop[m] > 0 && !((od[m >> 6] >> (m & 63)) & 1)));
                if (tries < 1000) event_line('C', seed, t, m, age[m]); }
              if (nrp < NRP) fl[nfl++] = l; } } }
      }
      if (counted && dead0) { ndeath++; event_line('D', seed, t, l, age[l]); }
      if (dead0 || odl) { lane_soup(l); age[l] = 0; armed[l] = 0; }
    }
    if (nfl) {        /* replays after the lane loop; the basin's state is restored afterwards */
      memcpy(save, a, (size_t)(n + 1) * W * 8);
      static uint8_t elig[NL];
      for (int q = 0; q < nfl && nrp < NRP; q++, nrp++) { int l = fl[q];
        for (int kk = 0; kk < nks; kk++) { int k = KS[kk], ne;
          for (int m = 0; m < NL; m++) elig[m] = (m != l && age[m] > (long)k + 1 && age[m] - k > 200 && armh[(t - k) % KR][m] && popof(sring_[(t - k) % KR], fcells, A, m) > LF);
          int x = 1; for (int j = 1; j < k; j++) if (popof(sring_[(t - j) % KR], fcells, A, l) <= LF) x = 0;      /* l itself fell at exactly step k */
          int s = replay(t, l, k, 1, -1, -1, 0, elig, &ne); printf("RP %llu %ld %d %d own_own %d %d x %d\n", (unsigned long long)seed, t, l, k, s, ne, x); if (s != (x ? ne : 0)) nmis++;
          { int ss = 0, nn = 0; for (int xx = 0; xx < OWNX; xx++) { ss += replay(t, l, k, 1, -1, -1, 1, elig, &ne); nn += ne; }
            printf("RP %llu %ld %d %d own_fresh %d %d\n", (unsigned long long)seed, t, l, k, ss, nn); }
          s = replay(t, l, k, 0, -1, -1, 0, elig, &ne); printf("RP %llu %ld %d %d oth_own %d %d\n", (unsigned long long)seed, t, l, k, s, ne);
          s = replay(t, l, k, 0, -1, -1, 1, elig, &ne); printf("RP %llu %ld %d %d oth_fresh %d %d\n", (unsigned long long)seed, t, l, k, s, ne);
          for (int q = 0; q < nmix; q++) { int ss = 0, nn = 0; mixmask = mixv[q];
            for (int xx = 0; xx < OWNX; xx++) { ss += replay(t, l, k, 0, -1, -1, 1, elig, &ne); nn += ne; }
            mixmask = 0; printf("RP %llu %ld %d %d mix%d %d %d\n", (unsigned long long)seed, t, l, k, mixv[q], ss, nn); }
          for (int q = 0; q < 2 * NFLIP; q++) {      /* TRIG_NFLIP: single-cell perturbations of l's state (face cells, then layer-1 cells) */
            int c = q < NFLIP ? fcells[urand(A)] : lcell[1][urand(nlc[1])]; int ss = 0, nn = 0; flipcell = c;
            for (int xx = 0; xx < OWNX; xx++) { ss += replay(t, l, k, 1, -1, -1, 1, elig, &ne); nn += ne; }
            flipcell = -1; printf("RP %llu %ld %d %d flip%s_%d %d %d\n", (unsigned long long)seed, t, l, k, q < NFLIP ? "F" : "L", c, ss, nn); }
          if (!FULLV) continue;
          for (int J = 1; J <= k; J++) { s = replay(t, l, k, 1, J, -1, 0, elig, &ne); printf("RP %llu %ld %d %d own_lag%d %d %d\n", (unsigned long long)seed, t, l, k, J, s, ne); }
          for (int D = 4; D <= 6; D++) { s = replay(t, l, k, 1, -1, D, 0, elig, &ne); printf("RP %llu %ld %d %d own_d%d %d %d\n", (unsigned long long)seed, t, l, k, D, s, ne); }
        } }
      memcpy(a, save, (size_t)(n + 1) * W * 8); fflush(stdout);
    }
  }
  printf("END seed %llu exposure %.6e falls %ld written %ld deaths %ld lntau_brute %.4f nu_fall %.6e replays %ld own_own_mismatch %ld sec %.1f\n", (unsigned long long)seed, E, nfall, nfallw, ndeath,
         ndeath ? log(E / ndeath) : -1.0, nfall / E, nrp, nmis, (double)(clock() - c0) / CLOCKS_PER_SEC);
  return 0;
}
