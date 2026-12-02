/* isd.c (research/blast/ffs): importance sampling of a hull face's death on the skin chain by tilting the coins'
 * biases (a check of the obstruction in README.md, "Importance sampling over the coins"). Stepper, coins and
 * observation are research/blast/density/nzd.c's (included with -DLIB), as in ffs.c and trig.c.
 *
 *   isd R DW DO BIAS SEED NREP NSNAP SPACING T G DELTA4 DELTA5
 *
 * One replication (seed SEED + r): a basin of 512 lanes from soups, restarted at any face's death (nzd.c's protocol);
 * after 400 generations of warm-up, every SPACING generations the whole basin state is copied and a TRIAL of T steps is
 * run from the copy (then the basin goes on from where it was): in steps s = T - G .. T - 1 of the trial the coins of
 * depth 4 and 5 under the watched face have biases q_d = p_d + DELTA_d (exact 16-bit thresholds), all other coins and
 * steps have their own biases. A lane is ELIGIBLE if at the copy it is alive, no face is empty and it is older than 200
 * generations; it SCORES if the watched face is alive at steps 1..T-1, empty at step T, and no other face was empty at
 * steps 1..T with the watched face alive (as trig.c's replays). Its weight is
 *   W = prod over the tilted coins of (p/q)^c ((1-p)/(1-q))^(1-c)        (the likelihood ratio dP/dQ of those coins)
 * The estimate of the replication: r = sum over eligible lanes of trials of W 1{scores} / number of eligible lanes.
 * [proved] E[r] = E_pi[P(death at exactly step T | X_0)] for every DELTA (change of measure; X_0 and the untilted coins
 * have the same law under both), the same target as DELTA = 0, i.e. brute force at fixed T. The per-sample second
 * moment S2 = mean of W^2 1{scores} is printed; with the mean m, the relative variance of one sample is S2/m^2 - 1.
 *   RESULT seed .. eligible .. scores .. est .. s2 .. basin_deaths .. basin_exposure ..
 */
#define LIB
#include "../density/nzd.c"
#include <time.h>

int main(int argc, char **argv) {
  if (argc < 13) { fprintf(stderr, "usage: isd R DW DO BIAS SEED NREP NSNAP SPACING T G DELTA4 DELTA5\n"); return 2; }
  int R_ = atoi(argv[1]), dw = atoi(argv[2]), dov = atoi(argv[3]); u64 seed0 = strtoull(argv[5], 0, 10);
  int nrep = atoi(argv[6]); long nsnap = atol(argv[7]); int spacing = atoi(argv[8]), T = atoi(argv[9]), G = atoi(argv[10]);
  double del[2] = {atof(argv[11]), atof(argv[12])};
  geom_init(R_, dw, dov);
  { char buf[1024]; strncpy(buf, argv[4], 1023); buf[1023] = 0; for (int d = 1; d < MAXD; d++) set_coin(d, 0.5);
    for (char *t = strtok(buf, ","); t; t = strtok(0, ",")) { char *c = strchr(t, ':'); *c = 0; set_coin(atoi(t), atof(c + 1)); } }
  double p[2] = {cbias[4], cbias[5]}, q[2]; u64 thp[2] = {cthr[4], cthr[5]}, thq[2];
  for (int j = 0; j < 2; j++) { set_coin(4 + j, p[j] + del[j]); q[j] = cbias[4 + j]; thq[j] = cthr[4 + j]; set_coin(4 + j, p[j]); }
  double a1[2], a0[2]; for (int j = 0; j < 2; j++) { a1[j] = log(p[j] / q[j]); a0[j] = log((1 - p[j]) / (1 - q[j])); }
  int *cd[2], ncd[2] = {0, 0}; for (int j = 0; j < 2; j++) cd[j] = malloc(sizeof(int) * nN);
  for (int k = 0; k < nN; k++) { int c = Ncell[k], d = dep0[c]; if (d == 4 || d == 5) cd[d - 4][ncd[d - 4]++] = c; }
  printf("GEOM R %d A %d DW %d DO %d T %d G %d p4 %.5f q4 %.5f p5 %.5f q5 %.5f coins4 %d coins5 %d nsnap %ld spacing %d\n", R, A, DW, DO, T, G, p[0], q[0], p[1], q[1], ncd[0], ncd[1], nsnap, spacing);
  u64 *save = aligned_alloc(64, (size_t)(n + 1) * W * 8);
  for (int rep = 0; rep < nrep; rep++) {
    u64 seed = seed0 + rep; clock_t c0 = clock();
    sm = seed * 0x2545F4914F6CDD1DULL + 7; sm2 = stream2_start(seed); cbpos = 4 * CBN;
    static long age[NL]; for (int l = 0; l < NL; l++) { lane_soup(l); age[l] = 0; }
    double E = 0, sw = 0, sw2 = 0, nel = 0; long nd = 0, nsc = 0;
    long G0 = 400 + nsnap * (long)spacing;
    for (long g = 0; g < G0; g++) {
      if (g >= 400 && (g - 400) % spacing == 0) {       /* a trial from the current basin state */
        memcpy(save, a, (size_t)(n + 1) * W * 8);
        static int ok[NL]; static double lw[NL]; int el = 0;
        for (int l = 0; l < NL; l++) { ok[l] = age[l] > 200 && pop[l] > 0 && !((od[l >> 6] >> (l & 63)) & 1); lw[l] = 0; el += ok[l]; }
        for (int s = 0; s < T; s++) {
          int tilt = s >= T - G;
          if (tilt) for (int j = 0; j < 2; j++) set_coin(4 + j, q[j]);
          noise_full();
          if (tilt) { for (int j = 0; j < 2; j++) set_coin(4 + j, p[j]);
            for (int j = 0; j < 2; j++) for (int w = 0; w < W; w++) { u64 one[64] = {0};
              /* count live coins of depth 4 + j per lane of word w */
              int cnt[64] = {0}; for (int k = 0; k < ncd[j]; k++) { u64 x = a[(size_t)cd[j][k] * W + w]; while (x) { int b = __builtin_ctzll(x); cnt[b]++; x &= x - 1; } }
              (void)one; for (int b = 0; b < 64; b++) { int l = 64 * w + b; lw[l] += cnt[b] * a1[j] + (ncd[j] - cnt[b]) * a0[j]; } } }
          step(); observe();
          for (int l = 0; l < NL; l++) { if (!ok[l]) continue; int odl = (int)((od[l >> 6] >> (l & 63)) & 1);
            if (pop[l] > 0 && odl) ok[l] = 0; else if (s < T - 1 && pop[l] == 0) ok[l] = 0; else if (s == T - 1 && pop[l] > 0) ok[l] = 0; }
        }
        for (int l = 0; l < NL; l++) if (ok[l]) { double w_ = exp(lw[l]); sw += w_; sw2 += w_ * w_; nsc++; }
        nel += el;
        memcpy(a, save, (size_t)(n + 1) * W * 8); observe();
      }
      noise_full(); step(); observe();
      for (int l = 0; l < NL; l++) { age[l]++; int p_ = pop[l], odl = (int)((od[l >> 6] >> (l & 63)) & 1);
        if (age[l] > 200) { E += 1; if (p_ == 0) nd++; }
        if (p_ == 0 || odl) { lane_soup(l); age[l] = 0; } }
    }
    printf("RESULT seed %llu eligible %.0f scores %ld est %.6e s2 %.6e basin_deaths %ld basin_exposure %.6e sec %.1f\n", (unsigned long long)seed, nel, nsc, sw / nel, sw2 / nel, nd, E,
           (double)(clock() - c0) / CLOCKS_PER_SEC);
    fflush(stdout);
  }
  return 0;
}
