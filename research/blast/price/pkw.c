/* pkw.c (research/blast/price): gump itself on the slab of 8 {111} layers wrapped by the lattice (H,K),(0,D);
 * both faces (layers 0 and 7) observed; the same histograms and excursion counts as pk.c (see its header).
 * Stepper, geometry, soup: ffsw.c (a verbatim copy of research/blast/ffsw/ffsw.c in this directory, included with
 * -DLIB; validated by validate_ffsw.py). Life protocol = ffsw.c's "dens" mode: 512 lanes, soup 0.35, a lane is
 * restarted when either face is empty or when its whole state repeats after 840 generations; counted from age 201.
 *
 *   pkw H K D SEED GENS OUT [LAMA] [ORDER]
 */
#define LIB 1
#include "ffsw.c"
#define GUARDW 840
int main(int argc, char **argv) {
  if (argc < 7) { fprintf(stderr, "usage: pkw H K D SEED GENS OUT [LAMA] [ORDER]\n"); return 2; }
  geom(atoi(argv[1]), atoi(argv[2]), atoi(argv[3])); u64 seed0 = strtoull(argv[4], 0, 10); long gens = atol(argv[5]);
  Lr = 8; seed_all(seed0);
  int lamA = argc > 7 && atoi(argv[7]) > 0 ? atoi(argv[7]) : (int)floor(0.518 * A + 0.5);
  int order = argc > 8 ? atoi(argv[8]) : 4;
  int A1 = A + 1; size_t nh = 1; for (int i = 0; i < order; i++) nh *= A1;
  uint32_t *H = calloc(nh, sizeof(uint32_t));
  static long age[NL]; static int hist[2][NL][3], nv[NL], low[2][NL], fp[2][NL];
  double *Nk = calloc(A1, sizeof(double)), *Land = calloc((size_t)A1 * A1, sizeof(double));
  double E = 0, deaths = 0, sp = 0, spp = 0; long lives = 0, nfroz = 0; vec *snp = aligned_alloc(64, (size_t)n * 64); memset(snp, 0, (size_t)n * 64);
  for (int l = 0; l < NL; l++) { soup(l); age[l] = 0; nv[l] = 0; low[0][l] = low[1][l] = 0; }
  for (long g = 0; g < gens + T0; g++) {
    step();
    if (g % GUARDW == 0) { vec df = (vec){0}; for (int i = 0; i < n; i++) { df |= a[i] ^ snp[i]; snp[i] = a[i]; }
      if (g > 0) for (int l = 0; l < NL; l++) if (!((df[l >> 6] >> (l & 63)) & 1) && age[l] > GUARDW) { nfroz++; soup(l); age[l] = 0; nv[l] = 0; low[0][l] = low[1][l] = 0; } }
    popcount(7); for (int l = 0; l < NL; l++) fp[1][l] = lanepop(l);
    popcount(0); for (int l = 0; l < NL; l++) fp[0][l] = lanepop(l);
    for (int l = 0; l < NL; l++) {
      age[l]++;
      int counted = age[l] > T0, anydead = 0;
      for (int f = 0; f < 2; f++) {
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
      if (anydead) { lives++; soup(l); age[l] = 0; nv[l] = 0; low[0][l] = low[1][l] = 0; }
    }
  }
  double pb = sp / E;
  printf("PK R %d A %d n %d seed %llu gens %ld order %d lamA %d exposure_facegens %.6e deaths %.0f lntau %.4f +- %.4f Pbar %.4f sigP %.4f lives %ld settled %ld lattice %d,%d,%d\n",
         A, A, n, (unsigned long long)seed0, gens, order, lamA, E, deaths, deaths > 0 ? log(E / deaths) : 0.0, deaths > 0 ? 1 / sqrt(deaths) : 0.0, pb, sqrt(spp / E - pb * pb), lives, nfroz, H_, K_, D_);
  printf("NK"); for (int k = 0; k < lamA; k++) printf(" %d:%.0f", k, Nk[k]); printf("\n");
  FILE *fo = fopen(argv[6], "wb"); fwrite(H, sizeof(uint32_t), nh, fo); fclose(fo);
  char nm[1024]; snprintf(nm, sizeof nm, "%s.land", argv[6]); fo = fopen(nm, "w");
  for (int k = 0; k < lamA; k++) { for (int p = 0; p <= k; p++) fprintf(fo, "%.0f ", Land[(size_t)k * A1 + p]); fprintf(fo, "\n"); }
  fclose(fo);
  return 0;
}
