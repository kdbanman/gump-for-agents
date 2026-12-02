/* pkr2.c (research/blast/price, successor): pkr.c plus, for every thin-face generation, the next population p' by
 * (p, r) = (population, live RIM cells): n, sum p', sum p'^2 (table "Q p r n mean var"). Everything else as pkr.c:
 * thin hull faces split into rim cells and inner cells.
 * Stepper and life protocol as pk.c (nzd.c included with -DLIB; gump itself; all 8 faces).
 * A face cell is INNER if all 6 of its in-layer neighbours (the neighbours that lie in the same face) exist, RIM
 * otherwise. For every counted generation t whose face has 1 <= p_t <= PT live cells (PT = round(0.30 A)):
 *   with X = (rim live cells, inner live cells) at t and Y = the same at t+1, accumulate by p_t:
 *   n, sum X, sum Y, sum of p'^2, and over 5 <= p <= 12 the 2x2 sums X X^T and Y X^T (regression Y = M X without intercept).
 *   pkr2 R SEED GENS
 * Output: per p: n, mean rim share of the live cells, E[p'|p]/p, and offspring per parent by a fit inside the row;
 * then M for 5 <= p <= 12, its row/column sums and largest eigenvalue. Self-check: rim + inner = observe()'s count.
 */
#define LIB 1
#include "nzd.c"
static int *sub[8][2], nsub[8][2], cnt[8][2][NL];
static void count_sub(void) {
  for (int f = 0; f < 8; f++) for (int s = 0; s < 2; s++) {
    vec cc[NB]; for (int k = 0; k < NB; k++) cc[k] = (vec){0};
    for (int i = 0; i < nsub[f][s]; i++) { vec x; memcpy(&x, a + (size_t)sub[f][s][i] * W, 64); for (int k = 0; k < NB; k++) { vec t = cc[k] & x; cc[k] ^= x; x = t; } }
    u64 c[NB][W]; for (int k = 0; k < NB; k++) memcpy(c[k], &cc[k], 64);
    for (int l = 0; l < NL; l++) { int p = 0; for (int k = 0; k < NB; k++) p |= (int)((c[k][l >> 6] >> (l & 63)) & 1) << k; cnt[f][s][l] = p; }
  }
}
int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage: pkr2 R SEED GENS\n"); return 2; }
  u64 seed0 = strtoull(argv[2], 0, 10); long gens = atol(argv[3]);
  geom_init(atoi(argv[1]), 6, 3);
  sm = seed0 * 0x2545F4914F6CDD1DULL + 7; sm2 = stream2_start(seed0);
  char *inface = malloc(n);
  for (int f = 0; f < 8; f++) {
    memset(inface, 0, n); for (int i = 0; i < nf[f]; i++) inface[fcell[f][i]] = 1;
    for (int s = 0; s < 2; s++) { sub[f][s] = malloc(sizeof(int) * A); nsub[f][s] = 0; }
    for (int i = 0; i < nf[f]; i++) { int c = fcell[f][i], k = 0; for (int j = 0; j < 12; j++) { int q = nb[12 * c + j]; if (q < n && inface[q]) k++; }
      int s = (k == 6); sub[f][s][nsub[f][s]++] = c; }
  }
  int PT = (int)floor(0.30 * A + 0.5);
  static long age[NL]; static int prev[8][NL][2], nv[NL];
  double *N = calloc(A + 1, 8), (*SX)[2] = calloc(A + 1, 16), (*SY)[2] = calloc(A + 1, 16), *SPP = calloc(A + 1, 8);
  double XX[2][2] = {{0}}, YX[2][2] = {{0}}; double E = 0, deaths = 0;
  double *QN = calloc((size_t)(A + 1) * (A + 1), 8), *Q1 = calloc((size_t)(A + 1) * (A + 1), 8), *Q2 = calloc((size_t)(A + 1) * (A + 1), 8);
  for (int l = 0; l < NL; l++) { lane_soup(l); age[l] = 0; nv[l] = 0; }
  for (long g = 0; g < gens + T0; g++) {
    step(); observe(); count_sub();
    for (int l = 0; l < NL; l++) if (cnt[0][0][l] + cnt[0][1][l] != pop[l]) { fprintf(stderr, "count mismatch\n"); return 4; }
    for (int l = 0; l < NL; l++) {
      age[l]++; int counted = (g >= T0 && age[l] > T0), anydead = 0;
      for (int f = 0; f < 8; f++) {
        int ye = cnt[f][0][l], yi = cnt[f][1][l], p = ye + yi; if (p == 0) anydead = 1;
        if (!counted) continue;
        E += 1; if (p == 0) deaths += 1;
        if (nv[l] >= 1) { int xe = prev[f][l][0], xi = prev[f][l][1], p0 = xe + xi;
          if (p0 >= 1 && p0 <= PT) { size_t q = (size_t)p0 * (A + 1) + xe; QN[q] += 1; Q1[q] += p; Q2[q] += (double)p * p; N[p0] += 1; SX[p0][0] += xe; SX[p0][1] += xi; SY[p0][0] += ye; SY[p0][1] += yi; SPP[p0] += (double)p * p;
            if (p0 >= 5 && p0 <= 12) { XX[0][0] += xe * xe; XX[0][1] += xe * xi; XX[1][1] += xi * xi; YX[0][0] += ye * xe; YX[0][1] += ye * xi; YX[1][0] += yi * xe; YX[1][1] += yi * xi; } } }
        prev[f][l][0] = ye; prev[f][l][1] = yi;
      }
      if (counted) nv[l]++;
      if (anydead || settled(l)) { lane_soup(l); age[l] = 0; nv[l] = 0; }
    }
    rpos = (rpos + 1) % 12;
  }
  printf("PKR R %d A %d rim cells %d inner cells %d (rim share %.4f) PT %d exposure %.4e deaths %.0f lntau %.4f\n", R, A, nsub[0][0], nsub[0][1], (double)nsub[0][0] / A, PT, E, deaths, deaths > 0 ? log(E / deaths) : 0.0);
  printf("# p  n  rim share of live cells  E[p']/p  E[rim']/p  E[inner']/p  Var[p']/p\n");
  for (int p = 1; p <= PT; p++) if (N[p] > 0) { double m = (SY[p][0] + SY[p][1]) / N[p];
    printf("P %d %.0f %.4f %.4f %.4f %.4f %.4f\n", p, N[p], SX[p][0] / (SX[p][0] + SX[p][1]), m / p, SY[p][0] / N[p] / p, SY[p][1] / N[p] / p, (SPP[p] / N[p] - m * m) / p); }
  for (int p = 1; p <= PT; p++) for (int r = 0; r <= p; r++) { size_t q = (size_t)p * (A + 1) + r; if (QN[q] > 0) { double m = Q1[q] / QN[q];
    printf("Q %d %d %.0f %.5f %.5f\n", p, r, QN[q], m, Q2[q] / QN[q] - m * m); } }
  XX[1][0] = XX[0][1]; double det = XX[0][0] * XX[1][1] - XX[0][1] * XX[1][0], M[2][2];
  for (int r = 0; r < 2; r++) { M[r][0] = (YX[r][0] * XX[1][1] - YX[r][1] * XX[1][0]) / det; M[r][1] = (YX[r][1] * XX[0][0] - YX[r][0] * XX[0][1]) / det; }
  double tr = M[0][0] + M[1][1], dt = M[0][0] * M[1][1] - M[0][1] * M[1][0], ev = tr / 2 + sqrt(tr * tr / 4 - dt);
  printf("M (5 <= p <= 12; rows = rim', inner'; columns = per rim parent, per inner parent): %.4f %.4f / %.4f %.4f ; offspring per rim parent %.4f, per inner parent %.4f ; largest eigenvalue %.4f\n",
         M[0][0], M[0][1], M[1][0], M[1][1], M[0][0] + M[1][0], M[0][1] + M[1][1], ev);
  return 0;
}
