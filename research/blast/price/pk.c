/* pk.c (research/blast/price): gump itself on the hull of radius R, plain running, all EIGHT faces observed.
 *
 * Stepper, geometry, soups, life protocol: nzd.c (a verbatim copy of research/blast/density/nzd.c in this directory,
 * included with -DLIB; validated by validate_nzd.py). No coins are used (pure gump).
 *
 *   pk R SEED GENS OUT [LAMA] [ORDER]
 *
 * 512 lanes; a lane starts from a soup of density 0.35, is restarted when any of the 8 faces is empty (or the lane has
 * settled, nzd.c's test), and is counted from age 201. For every face f and counted generation t (the three
 * generations before t counted too, same life) the tuple (p_{t-3}, p_{t-2}, p_{t-1}, p_t) of that face's populations
 * is added to a histogram H4 (ORDER 4; uint32, (A+1)^4 entries, index ((p0 (A+1) + p1)(A+1) + p2)(A+1) + p3), or the
 * triple (p_{t-2}, p_{t-1}, p_t) to H3 (ORDER 3). A face's death is a tuple ending in 0.
 * Excursions: a face is armed when its population is >= LAMA (default round(0.496 A)) at a counted generation; while
 * armed, N[k] counts first entries into {population <= k} since it was last >= LAMA, and LAND[k][p] the population p
 * at that first entry. N[0] = deaths.  q(k) = N[0] / N[k];  nu(k) = N[k] / exposure.
 *
 * Output: text to stdout (EXPO, deaths, ln tau, N[k]); OUT = binary histogram; OUT.land = text LAND table.
 * Self-checks (abort on failure): face 0's bit-sliced count equals nzd.c's observe() every generation; all faces'
 * counts equal a direct cell-by-cell count for the first 40 generations.
 */
#define LIB 1
#include "nzd.c"

static int fp[8][NL];
static void count_faces(void) {
  for (int f = 0; f < 8; f++) {
    vec cc[NB]; for (int k = 0; k < NB; k++) cc[k] = (vec){0};
    for (int i = 0; i < nf[f]; i++) { vec x; memcpy(&x, a + (size_t)fcell[f][i] * W, 64); for (int k = 0; k < NB; k++) { vec t = cc[k] & x; cc[k] ^= x; x = t; } }
    u64 c[NB][W]; for (int k = 0; k < NB; k++) memcpy(c[k], &cc[k], 64);
    for (int l = 0; l < NL; l++) { int p = 0; for (int k = 0; k < NB; k++) p |= (int)((c[k][l >> 6] >> (l & 63)) & 1) << k; fp[f][l] = p; }
  }
}
int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage: pk R SEED GENS OUT [LAMA] [ORDER]\n"); return 2; }
  u64 seed0 = strtoull(argv[2], 0, 10); long gens = atol(argv[3]);
  geom_init(atoi(argv[1]), 6, 3);
  int lamA = argc > 5 && atoi(argv[5]) > 0 ? atoi(argv[5]) : (int)floor(0.496 * A + 0.5);
  int order = argc > 6 ? atoi(argv[6]) : 4;
  for (int f = 0; f < 8; f++) if (nf[f] != A) { fprintf(stderr, "face %d has %d cells\n", f, nf[f]); return 3; }
  sm = seed0 * 0x2545F4914F6CDD1DULL + 7; sm2 = stream2_start(seed0);
  int A1 = A + 1; size_t nh = 1; for (int i = 0; i < order; i++) nh *= A1;
  uint32_t *H = calloc(nh, sizeof(uint32_t));
  static long age[NL]; static int hist[8][NL][3], nv[NL], low[8][NL];
  double *Nk = calloc(A1, sizeof(double)), *Land = calloc((size_t)A1 * A1, sizeof(double));
  double E = 0, deaths = 0, sp = 0, spp = 0; long lives = 0, nsettled = 0;
  for (int l = 0; l < NL; l++) { lane_soup(l); age[l] = 0; nv[l] = 0; for (int f = 0; f < 8; f++) low[f][l] = 0; }
  for (long g = 0; g < gens + T0; g++) {
    step(); observe(); count_faces();
    for (int l = 0; l < NL; l++) if (fp[0][l] != pop[l]) { fprintf(stderr, "face 0 count mismatch\n"); return 4; }
    if (g < 40) for (int f = 0; f < 8; f++) for (int l = 0; l < NL; l += 37) { int p = 0;
      for (int i = 0; i < A; i++) p += (int)((a[(size_t)fcell[f][i] * W + (l >> 6)] >> (l & 63)) & 1);
      if (p != fp[f][l]) { fprintf(stderr, "face %d count mismatch\n", f); return 4; } }
    for (int l = 0; l < NL; l++) {
      age[l]++;
      int counted = (g >= T0 && age[l] > T0), anydead = 0;
      for (int f = 0; f < 8; f++) {
        int p = fp[f][l]; if (p == 0) anydead = 1;
        if (!counted) continue;
        E += 1; sp += p; spp += (double)p * p; if (p == 0) deaths += 1;
        int *h = hist[f][l];
        if (nv[l] >= order - 1) {
          size_t ix = order == 4 ? (((size_t)h[0] * A1 + h[1]) * A1 + h[2]) * A1 + p : ((size_t)h[1] * A1 + h[2]) * A1 + p;
          H[ix]++;
        }
        h[0] = h[1]; h[1] = h[2]; h[2] = p;
        if (p >= lamA) low[f][l] = lamA;
        else if (p < low[f][l]) { for (int k = p; k < low[f][l]; k++) { Nk[k] += 1; Land[(size_t)k * A1 + p] += 1; } low[f][l] = p; }
      }
      if (counted) nv[l]++;
      if (anydead) { lives++; lane_soup(l); age[l] = 0; nv[l] = 0; for (int f = 0; f < 8; f++) low[f][l] = 0; }
      else if (settled(l)) { nsettled++; lane_soup(l); age[l] = 0; nv[l] = 0; for (int f = 0; f < 8; f++) low[f][l] = 0; }
    }
    rpos = (rpos + 1) % 12;
  }
  double pb = sp / E;
  printf("PK R %d A %d n %d seed %llu gens %ld order %d lamA %d exposure_facegens %.6e deaths %.0f lntau %.4f +- %.4f Pbar %.4f sigP %.4f lives %ld settled %ld\n",
         R, A, n, (unsigned long long)seed0, gens, order, lamA, E, deaths, deaths > 0 ? log(E / deaths) : 0.0, deaths > 0 ? 1 / sqrt(deaths) : 0.0, pb, sqrt(spp / E - pb * pb), lives, nsettled);
  printf("NK"); for (int k = 0; k < lamA; k++) printf(" %d:%.0f", k, Nk[k]); printf("\n");
  FILE *fo = fopen(argv[4], "wb"); fwrite(H, sizeof(uint32_t), nh, fo); fclose(fo);
  char nm[1024]; snprintf(nm, sizeof nm, "%s.land", argv[4]); fo = fopen(nm, "w");
  for (int k = 0; k < lamA; k++) { for (int p = 0; p <= k; p++) fprintf(fo, "%.0f ", Land[(size_t)k * A1 + p]); fprintf(fo, "\n"); }
  fclose(fo);
  return 0;
}
