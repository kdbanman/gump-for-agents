/* toy4.c (research/blast/four): the 2D relative of gump (research/toy2d: rule B34/S234 on the range-2 cross
 * (+-1,0), (+-2,0), (0,+-1), (0,+-2)) on a strip of X columns, periodic in x, and Y rows; rows outside 0 .. Y-1 are dead
 * for ever. Row 0 is the watched edge. Chosen rows can be COINS: after every step each cell of a coin row is set, in
 * every lane, to a fresh independent coin of that row's bias (full replacement, as NZD_FULL in nzd.c).
 *
 *   toy4 X Y SEED GENS ROWS [BIAS]
 *     ROWS: "-" (none: the relative itself) | "d+" (every row >= d) | "j" (row j alone) | "j,k,..." (those rows)
 *     BIAS: "r:p,r:p,...,*:p" (default 0.5)
 * Life protocol (the hull programs'): a lane starts from a soup of density 0.4; a lane-generation counts as exposure
 * iff the lane's age exceeds T0 = 300 after the step; a life ends, and the lane is re-seeded, when
 *   - row 0 is empty (the watched death),
 *   - the last row is empty and it is not a coin row (the other edge's death),
 *   - three adjacent columns are empty in all rows (a transverse cut; cannot happen with a coin row),
 *   - the watched row's population has repeated with period 2 or 12 for 4096 generations (settled).
 * ln tau of the watched edge = ln(exposure / watched deaths).
 * Output: TOY line (counts), ROW lines (density of each row over the counted lane-generations), POP (the watched
 * row's population histogram), REC (descents of the watched row from >= H to <= k and how many end in its death).
 * Env TOY_JT=1: also, for the cells c of rows 0 .. 7 and each kind of link (row+-1, row+-2, up1, up2, down1, down2; "down" =
 * away from the watched edge), the joint law of (x_c, S, x_q), S = c's live neighbours other than q, as TJT lines: A = the
 * rule's mean answer of c to one more live neighbour, delta = the change in c's chance to be alive next generation if q
 * were an independent coin of its density, self = P(c has exactly 2 live neighbours).
 * -DLIB: the stepper and the coins for validate_toy.py.
 */
#define _GNU_SOURCE
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef uint64_t u64;
#define W 8
#define NL (64 * W)
#define T0 300
#define SOUP 0.4
#define MAXY 64
typedef u64 vec __attribute__((vector_size(64), aligned(8)));

static int X, Y, negctl = 0;
static u64 *a, *b;               /* (Y + 4) rows of X cells of W words; rows 0, 1 and Y + 2, Y + 3 are zero */
static int iscoin[MAXY]; static u64 cthr[MAXY];
static u64 sm, sm2;
static inline u64 mix(u64 z) { z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31); }
static inline u64 rnd(void) { return mix(sm += 0x9e3779b97f4a7c15ULL); }
static inline u64 rnd2(void) { return mix(sm2 += 0x9e3779b97f4a7c15ULL); }
static u64 bword(u64 thr) { if (thr >= 65536) return ~0ULL; u64 r = 0; for (int i = 0; i < 16; i++) { u64 z = rnd2(); r = ((thr >> i) & 1) ? (z | r) : (z & r); } return r; }
#define CELL(p, x, y) ((p) + ((size_t)((y) + 2) * X + (size_t)(x)) * W)
#define FA(s, c, p, q, r) do { vec t_ = (p) ^ (q); s = t_ ^ (r); c = ((p) & (q)) | (t_ & (r)); } while (0)

void toy_init(int x_, int y_) {
  X = x_; Y = y_; size_t sz = (size_t)(Y + 4) * X * W * 8;
  a = aligned_alloc(64, sz); b = aligned_alloc(64, sz); memset(a, 0, sz); memset(b, 0, sz);
  for (int r = 0; r < MAXY; r++) { iscoin[r] = 0; cthr[r] = 32768; }
}
static void step(void) {
  for (int y = 0; y < Y; y++) for (int x = 0; x < X; x++) {
    vec v[8], me, s0, c0, s1, c1, s2, c2, b0, c3, t, d0, b1, d1, b2, b3;
    int xl1 = (x + X - 1) % X, xl2 = (x + X - 2) % X, xr1 = (x + 1) % X, xr2 = (x + (negctl ? 3 : 2)) % X;
    memcpy(&v[0], CELL(a, xl1, y), 64); memcpy(&v[1], CELL(a, xl2, y), 64); memcpy(&v[2], CELL(a, xr1, y), 64); memcpy(&v[3], CELL(a, xr2, y), 64);
    memcpy(&v[4], CELL(a, x, y - 1), 64); memcpy(&v[5], CELL(a, x, y - 2), 64); memcpy(&v[6], CELL(a, x, y + 1), 64); memcpy(&v[7], CELL(a, x, y + 2), 64);
    memcpy(&me, CELL(a, x, y), 64);
    FA(s0, c0, v[0], v[1], v[2]); FA(s1, c1, v[3], v[4], v[5]); s2 = v[6] ^ v[7]; c2 = v[6] & v[7];
    FA(b0, c3, s0, s1, s2); FA(t, d0, c0, c1, c2); b1 = t ^ c3; d1 = t & c3; b2 = d0 ^ d1; b3 = d0 & d1;
    vec n2 = ~b3 & ~b2 & b1 & ~b0, n3 = ~b3 & ~b2 & b1 & b0, n4 = ~b3 & b2 & ~b1 & ~b0;
    vec o = n3 | n4 | (me & n2);            /* B34/S234 */
    memcpy(CELL(b, x, y), &o, 64);
  }
  u64 *t_ = a; a = b; b = t_;
}
static void coins(void) {
  for (int y = 0; y < Y; y++) if (iscoin[y]) for (int x = 0; x < X; x++) { u64 *c = CELL(a, x, y); for (int w = 0; w < W; w++) c[w] = bword(cthr[y]); }
}
static void lane_soup(int lane) { int w = lane >> 6; u64 bit = 1ULL << (lane & 63), thr = (u64)(SOUP * 18446744073709551616.0);
  for (int y = 0; y < Y; y++) for (int x = 0; x < X; x++) { u64 *c = CELL(a, x, y) + w; if (rnd() < thr) *c |= bit; else *c &= ~bit; } }

#ifdef LIB
void v_seed(unsigned long long s) { sm = s * 0x2545F4914F6CDD1DULL + 7; sm2 = mix(mix(s + 0x632BE59BD9B4E019ULL) ^ 0xD1B54A32D192ED03ULL); }
void v_clear(void) { memset(a, 0, (size_t)(Y + 4) * X * W * 8); }
void v_set(int lane, const uint8_t *cells) { for (int y = 0; y < Y; y++) for (int x = 0; x < X; x++) { u64 *c = CELL(a, x, y) + (lane >> 6);
  *c = (*c & ~(1ULL << (lane & 63))) | ((u64)(cells[y * X + x] & 1) << (lane & 63)); } }
void v_get(int lane, uint8_t *cells) { for (int y = 0; y < Y; y++) for (int x = 0; x < X; x++) cells[y * X + x] = (CELL(a, x, y)[lane >> 6] >> (lane & 63)) & 1; }
void v_step(void) { step(); }
void v_coins(void) { coins(); }
void v_setcoin(int row, int on, double p) { iscoin[row] = on; cthr[row] = (u64)floor(p * 65536.0 + 0.5); }
void v_negctl(int v) { negctl = v; }
#else
int main(int argc, char **argv) {
  if (argc < 6) { fprintf(stderr, "usage: toy4 X Y SEED GENS ROWS [BIAS]\n"); return 2; }
  toy_init(atoi(argv[1]), atoi(argv[2])); u64 seed = strtoull(argv[3], 0, 10); long gens = atol(argv[4]);
  if (Y > MAXY || X > 64) { fprintf(stderr, "X <= 64, Y <= %d\n", MAXY); return 2; }
  { const char *r = argv[5];
    if (strcmp(r, "-")) { if (r[strlen(r) - 1] == '+') { for (int y = atoi(r); y < Y; y++) iscoin[y] = 1; }
      else { char buf[256]; strncpy(buf, r, 255); buf[255] = 0; for (char *t = strtok(buf, ","); t; t = strtok(0, ",")) iscoin[atoi(t)] = 1; } } }
  if (argc > 6) { char buf[2048]; strncpy(buf, argv[6], 2047); buf[2047] = 0; double star = 0.5; int have[MAXY] = {0}; double val[MAXY];
    for (char *t = strtok(buf, ","); t; t = strtok(0, ",")) { char *c = strchr(t, ':'); if (!c) return 2; *c = 0;
      if (!strcmp(t, "*")) star = atof(c + 1); else { int r = atoi(t); if (r >= 0 && r < MAXY) { have[r] = 1; val[r] = atof(c + 1); } } }
    for (int r = 0; r < MAXY; r++) cthr[r] = (u64)floor((have[r] ? val[r] : star) * 65536.0 + 0.5); }
  if (iscoin[0]) { fprintf(stderr, "row 0 is the watched edge\n"); return 2; }
  sm = seed * 0x2545F4914F6CDD1DULL + 7; sm2 = mix(mix(seed + 0x632BE59BD9B4E019ULL) ^ 0xD1B54A32D192ED03ULL);
  int H = (int)floor(X / 4.0 + 0.5);
  static long age[NL]; static short ring[NL][12]; static int run2[NL], run12[NL]; int rpos = 0;
  #define KR 12
  static uint32_t arm[NL], pend[NL]; long NK[KR] = {0}, DK[KR] = {0};
  double E = 0, rowsum[MAXY] = {0}, pophist[65] = {0}, ncmrows = 0; long dtop = 0, dbot = 0, cuts = 0, settled = 0, maxage = 0;
  int jt = getenv("TOY_JT") ? atoi(getenv("TOY_JT")) : 0;      /* joint law of (x_c, S, x_q) per row of c and link type, every 4th generation */
  static double JT[8][6][2][8][2];
  for (int l = 0; l < NL; l++) { lane_soup(l); age[l] = 0; }
  for (long g = 0; g < gens + T0; g++) {
    step(); coins();
    /* observe: population of row 0 per lane; emptiness of row 0, of the last row; three adjacent empty columns */
    vec cc[7]; for (int k = 0; k < 7; k++) cc[k] = (vec){0};
    for (int x = 0; x < X; x++) { vec v; memcpy(&v, CELL(a, x, 0), 64); for (int k = 0; k < 7; k++) { vec t = cc[k] & v; cc[k] ^= v; v = t; } }
    u64 c[7][W]; for (int k = 0; k < 7; k++) memcpy(c[k], &cc[k], 64);
    u64 bot[W] = {0}, cut[W] = {0}; static u64 col[64][W];
    for (int x = 0; x < X; x++) { for (int w = 0; w < W; w++) col[x][w] = 0; for (int y = 0; y < Y; y++) { const u64 *p = CELL(a, x, y); for (int w = 0; w < W; w++) col[x][w] |= p[w]; } }
    for (int x = 0; x < X; x++) { const u64 *p = CELL(a, x, Y - 1); for (int w = 0; w < W; w++) { bot[w] |= p[w]; cut[w] |= ~col[x][w] & ~col[(x + 1) % X][w] & ~col[(x + 2) % X][w]; } }
    u64 cm[W] = {0};
    for (int l = 0; l < NL; l++) {
      age[l]++; int counted = (g >= T0 && age[l] > T0), w = l >> 6; u64 bit = 1ULL << (l & 63);
      int p = 0; for (int k = 0; k < 7; k++) p |= (int)((c[k][w] >> (l & 63)) & 1) << k;
      int dead0 = (p == 0), deadb = !iscoin[Y - 1] && !(bot[w] & bit), iscut = (cut[w] & bit) != 0;
      if (counted) { E += 1; cm[w] |= bit; if (!dead0) pophist[p] += 1; }
      /* excursions of the watched row */
      if (p >= H) { pend[l] = 0; arm[l] = (1u << KR) - 1; }
      else { uint32_t m = arm[l] & ((p < KR) ? ~((1u << p) - 1) : 0) & ((1u << KR) - 1);
        if (m) { arm[l] &= ~m; if (counted) { pend[l] |= m; uint32_t mm = m; while (mm) { NK[__builtin_ctz(mm)]++; mm &= mm - 1; } } } }
      short ps = (short)p; int i2 = (rpos + 10) % 12;
      run2[l] = (ring[l][i2] == ps) ? run2[l] + 1 : 0; run12[l] = (ring[l][rpos] == ps) ? run12[l] + 1 : 0; ring[l][rpos] = ps;
      int set = (run2[l] >= 4096 || run12[l] >= 4096);
      if (dead0 || deadb || iscut || set) {
        if (dead0) { uint32_t m = pend[l]; while (m) { DK[__builtin_ctz(m)]++; m &= m - 1; } }
        if (counted) { if (dead0) dtop++; else if (deadb) dbot++; else if (iscut) cuts++; else settled++; }
        if (age[l] > maxage) maxage = age[l];
        lane_soup(l); age[l] = 0; run2[l] = run12[l] = 0; pend[l] = arm[l] = 0; cm[w] &= ~bit;
      }
    }
    for (int w = 0; w < W; w++) ncmrows += __builtin_popcountll(cm[w]);
    for (int y = 0; y < Y; y++) { double s = 0; for (int x = 0; x < X; x++) { const u64 *p = CELL(a, x, y); for (int w = 0; w < W; w++) s += __builtin_popcountll(p[w] & cm[w]); } rowsum[y] += s; }
    rpos = (rpos + 1) % 12;
    if (jt && (g & 3) == 0) for (int y = 0; y < 8 && y < Y; y++) for (int x = 0; x < X; x++) {
      vec v[8], me; static const int typ[8] = {0, 1, 0, 1, 2, 3, 4, 5};
      memcpy(&v[0], CELL(a, (x + X - 1) % X, y), 64); memcpy(&v[1], CELL(a, (x + X - 2) % X, y), 64); memcpy(&v[2], CELL(a, (x + 1) % X, y), 64); memcpy(&v[3], CELL(a, (x + 2) % X, y), 64);
      memcpy(&v[4], CELL(a, x, y - 1), 64); memcpy(&v[5], CELL(a, x, y - 2), 64); memcpy(&v[6], CELL(a, x, y + 1), 64); memcpy(&v[7], CELL(a, x, y + 2), 64);
      memcpy(&me, CELL(a, x, y), 64); u64 M[W]; memcpy(M, &me, 64);
      for (int t = 0; t < 8; t++) { if ((t == 4 && y < 1) || (t == 5 && y < 2)) continue;
        vec u[8], s0, c0, s1, c1, s2, c2, b0, c3, tt, d0, b1, d1, b2; for (int k = 0; k < 8; k++) u[k] = v[k]; u[t] = (vec){0};
        FA(s0, c0, u[0], u[1], u[2]); FA(s1, c1, u[3], u[4], u[5]); s2 = u[6] ^ u[7]; c2 = u[6] & u[7];
        FA(b0, c3, s0, s1, s2); FA(tt, d0, c0, c1, c2); b1 = tt ^ c3; d1 = tt & c3; b2 = d0 ^ d1;
        u64 B0[W], B1[W], B2[W], Q[W]; memcpy(B0, &b0, 64); memcpy(B1, &b1, 64); memcpy(B2, &b2, 64); memcpy(Q, &v[t], 64);
        for (int S = 0; S <= 7; S++) for (int w = 0; w < W; w++) { u64 m = cm[w] & ((S & 1) ? B0[w] : ~B0[w]) & ((S & 2) ? B1[w] : ~B1[w]) & ((S & 4) ? B2[w] : ~B2[w]);
          if (!m) continue;
          JT[y][typ[t]][0][S][0] += __builtin_popcountll(m & ~M[w] & ~Q[w]); JT[y][typ[t]][0][S][1] += __builtin_popcountll(m & ~M[w] & Q[w]);
          JT[y][typ[t]][1][S][0] += __builtin_popcountll(m & M[w] & ~Q[w]); JT[y][typ[t]][1][S][1] += __builtin_popcountll(m & M[w] & Q[w]); } } }
  }
  double ncm = 0; for (int p = 1; p <= 64; p++) ncm += pophist[p];
  printf("TOY X %d Y %d seed %llu gens %ld rows %s exposure %.6e watched %ld other_edge %ld cuts %ld settled %ld longest_life %ld", X, Y, (unsigned long long)seed, gens, argv[5], E, dtop, dbot, cuts, settled, maxage);
  if (dtop) printf(" lntau_watched %.4f +- %.4f", log(E / dtop), 1 / sqrt((double)dtop));
  printf("\nROW density (over %.4e counted lane-generations in which no life ended):", ncmrows);
  for (int y = 0; y < Y; y++) printf(" %d:%.5f%s", y, rowsum[y] / (ncmrows * X), iscoin[y] ? "c" : "");
  printf("\nCOIN bias:"); for (int y = 0; y < Y; y++) if (iscoin[y]) printf(" %d:%.5f", y, cthr[y] / 65536.0);
  double mp = 0; for (int p = 1; p <= 64; p++) mp += p * pophist[p];
  printf("\nPOP mean %.4f :", mp / ncm); for (int p = 1; p <= X; p++) printf(" %d:%.3e", p, pophist[p] / ncm);
  if (jt) { static const char *tn[6] = {"row+-1", "row+-2", "up1", "up2", "down1", "down2"};
    /* B34/S234: one more live neighbour gives a birth at S = 2 (c dead), lets c survive at S = 1, kills at S = 4; c's own state matters iff it has exactly 2 live neighbours */
    for (int y = 0; y < 8 && y < Y; y++) for (int t = 0; t < 6; t++) { double (*J)[8][2] = JT[y][t]; double N_ = 0, nq = 0;
      for (int x = 0; x < 2; x++) for (int S = 0; S < 8; S++) { N_ += J[x][S][0] + J[x][S][1]; nq += J[x][S][1]; }
      if (!N_) continue; double rho = nq / N_;
      double A = (J[0][2][0] + J[0][2][1] + J[1][1][0] + J[1][1][1] - J[0][4][0] - J[0][4][1] - J[1][4][0] - J[1][4][1]) / N_;
      double dl = ((rho * (J[0][2][0] + J[0][2][1]) - J[0][2][1]) + (rho * (J[1][1][0] + J[1][1][1]) - J[1][1][1]) - (rho * (J[0][4][0] + J[0][4][1] + J[1][4][0] + J[1][4][1]) - J[0][4][1] - J[1][4][1])) / N_;
      double sp = (J[0][2][0] + J[0][1][1] + J[1][2][0] + J[1][1][1]) / N_;
      printf("\nTJT row %d link %s samples %.3e dens_q %.5f A %+.5f delta %+.5f self %.5f", y, tn[t], N_, rho, A, dl, sp); } }
  printf("\nREC H %d :", H); for (int k = 0; k < KR; k++) printf(" %d:%ld/%ld", k, NK[k], DK[k]); printf("\n");
  return 0;
}
#endif
