/* sw (research/audit/blastsweep): gump on a slab tube, the "skin chain" on it, and the front of an empty band.
 * Written for an outside review of research/blast/b2drift/SWEEP.md from docs/AUTOMATON.md and the prose of
 * research/blast/ffsw/README.md ("The chain"); not from the reviewed session's programs.  The bit-sliced rule
 * (full-adder network) and the coin generator are those of research/audit/blastskin/sk.c (an earlier reviewer's).
 *
 * Vessel: the 8 {111} layers l = i+j+k = 0..7 of the cubic honeycomb's faces (cell = the +a face of cube (i,j,k),
 *   doubled coordinates 2(i,j,k)+e_a), periodic under the cube translations (x, y, -x-y), (x,y) in the lattice
 *   spanned by (H,K) and (0,D); everything outside the 8 layers is dead.  3HD cells a layer.
 *   cell id = ((l*H + i')*D + j')*3 + a,  i' = i mod H, j' = (j - floor(i/H)*K) mod D.
 *   Axial coordinate of a cell: s = SGN*(j*H - i*K)/gcd(H,K) mod NS, NS = D*H/gcd(H,K) units, 3*gcd(H,K) face cells
 *   a unit.  (H,K)=(2,2): s = j-i, 6 cells a unit.  (4,0): s = j, 12 cells a unit.
 * Chain with L real layers (L = 8: gump itself): one generation =
 *   (1) every cell of layers 0..L-1 takes B45/S345 from the previous state (which holds the previous coins);
 *   (2) every cell of layer L takes a fresh coin of bias T1/4096, of layer L+1 (if <= 7) one of bias T2/4096;
 *       coin = (U < T), U = 12 fresh bits; layers >= L+2 stay dead;
 *   (3) face cells (layer 0) with s < WALL are set dead (the wall), if WALL > 0.
 * 512 lanes, bit-sliced.
 *
 * Modes (all numbers decimal):
 *  sw trace H K D L T1 T2 WALL CUT BURN REC SEED SGN     text; one cycle of the protocol below; for lanes 0,77,300,511
 *        and every generation g = 0..BURN+REC a line "S g lane front bits" (bits: all 24HD cells, id order).
 *  sw front H K D L T1 T2 WALL CUT BURN REC NCYC SEED SGN RESOUP OUT
 *        Protocol, one cycle: [soup: every real cell a coin of bias 1434/4096 = 0.350; BURN generations] ;
 *        cut: every face cell with s >= CUT set dead; then REC generations.  Record r_t for t = 0..REC (t = 0 is the
 *        state just after the cut): r = the largest s in [WALL, NS-1] carrying a live face cell (WALL-1 if none).
 *        RESOUP = 0: the soup and the burn only in the first cycle; later cycles cut the tube as it stands.
 *        OUT: binary, int32 header {magic 0x53570001, H,K,D,L,T1,T2,WALL,CUT,BURN,REC,NCYC,SEED,SGN,RESOUP,NS},
 *        then NCYC blocks of (REC+1)*512 bytes, r[t][lane].
 *        env SW_PROF=file: accumulate over all recorded generations t >= 20 the face population of the unit at
 *        r-k (k = 0..11) and write the sums (profile of the front); see prof().
 *  sw band H K D L T1 T2 C W BURN REC NCYC SEED OUT
 *        No wall.  Soup, BURN generations, then the face is emptied on the W units s = C-W/2 .. C-W/2+W-1 and REC
 *        generations follow.  Record for t = 0..REC: A_t = the largest s < C with a live face cell (scanning down
 *        from C-1; 255 if none down to 0), B_t = the smallest s >= C with one (255 if none up to NS-1).
 *        OUT: header as above with WALL := C, CUT := W, magic 0x53570002; NCYC blocks of (REC+1)*2*512 bytes,
 *        [t][A or B][lane].
 *        env SW_WAKE=file: per recorded generation and lane one byte, the face population of the 4 units r-4..r-1.
 *  sw drop H K D L T1 T2 M BURN REC NCYC SEED
 *        No wall.  Soup, BURN generations, then the face is emptied everywhere except on the M units
 *        s = (NS-M)/2 .. (NS-M)/2+M-1, and REC generations follow.  Prints one line: trials, how many faces are
 *        empty at REC ("dead"), how many live ones hold fewer than 3g(M+8)/2 cells ("alive_small": not decided),
 *        the mean population of the live ones, and the histogram of the generation of death.
 *  sw btrace H K D L T1 T2 C W BURN REC SEED       text; the band protocol traced: lines "B g lane A B bits".
 *  env SW_BREAK=1 (negative control): one neighbour of one cell of layer L-1 (and one of layer 0) is replaced.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
typedef u64 v8 __attribute__((vector_size(64), aligned(64)));
#define NLANE 512
#define G1 0x9e3779b97f4a7c15ULL
#define G2 0x632be59bd9b4e019ULL

static inline u64 mix64(u64 z) { z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31); }
static v8 xs0, xs1, xs2, xs3;
static inline v8 rotl(v8 x, int k) { return (x << k) | (x >> (64 - k)); }
static inline v8 vrand(void) {
  v8 r = rotl(xs0 + xs3, 23) + xs0, t = xs1 << 17;
  xs2 ^= xs0; xs3 ^= xs1; xs1 ^= xs2; xs0 ^= xs3; xs2 ^= t; xs3 = rotl(xs3, 45);
  return r;
}
static void seed_all(u64 seed) {
  u64 c = mix64(~seed + G2);
  v8 *st[4] = {&xs0, &xs1, &xs2, &xs3};
  for (int k = 0; k < 4; k++) for (int w = 0; w < 8; w++) (*st[k])[w] = mix64(c += G1);
  for (int k = 0; k < 64; k++) vrand();
}
/* coin of bias T/4096 in every lane: (U < T), U = 12 fresh bits, most significant first */
static inline v8 coin(int T) {
  v8 und = ~(v8){0}, res = (v8){0};
  for (int j = 11; j >= 0; j--) {
    v8 r = vrand();
    if ((T >> j) & 1) { res |= und & ~r; und &= r; } else und &= ~r;
  }
  return res;
}
static inline v8 rule(const v8 *x, v8 me) {
#define FA(s, c, p, q, r) do { v8 t_ = (p) ^ (q); s = t_ ^ (r); c = ((p) & (q)) | (t_ & (r)); } while (0)
  v8 s1, c1, s2, c2, s3, c3, s4, c4, S, C5, b0, C6, t1, d1, t2, d2, b1, e, b2, b3;
  FA(s1, c1, x[0], x[1], x[2]); FA(s2, c2, x[3], x[4], x[5]); FA(s3, c3, x[6], x[7], x[8]); FA(s4, c4, x[9], x[10], x[11]);
  FA(S, C5, s1, s2, s3); b0 = S ^ s4; C6 = S & s4;
  FA(t1, d1, c1, c2, c3); FA(t2, d2, c4, C5, C6); b1 = t1 ^ t2; e = t1 & t2;
  FA(b2, b3, d1, d2, e);
  return ~b3 & ((b2 & ~b1) | (me & ~b2 & b1 & b0));
}

static int H, K, D, L, T1, T2, WALL, CUT, SGN = 1, HD, NS, g, CPU, ncell, nreal;
static int *nb;          /* ncell * 12, dead = ncell */
static int *scell;       /* axial coordinate of every cell */
static int **unit;       /* unit[s][0..CPU-1]: the face cells of unit s */
static v8 *cur, *nxt;

static int imod(int a, int m) { int r = a % m; return r < 0 ? r + m : r; }
static int fdiv(int a, int m) { return (a - imod(a, m)) / m; }
static int gcd(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a < 0 ? -a : a; }
static int cid(int l, int i, int j, int a) {   /* cube (i, j, l-i-j), orientation a */
  int q = fdiv(i, H), ip = imod(i, H), jp = imod(j - q * K, D);
  return ((l * H + ip) * D + jp) * 3 + a;
}
static int axial(int i, int j) { return imod(SGN * ((j * H - i * K) / g), NS); }

static void geometry(void) {
  HD = H * D; g = gcd(H, K); NS = D * H / g; CPU = 3 * g;
  ncell = 8 * HD * 3; nreal = L * HD * 3;
  nb = malloc(sizeof(int) * ncell * 12); scell = malloc(sizeof(int) * ncell);
  for (int l = 0; l < 8; l++) for (int i = 0; i < H; i++) for (int j = 0; j < D; j++) for (int a = 0; a < 3; a++) {
    int id = cid(l, i, j, a), p[3] = {2 * i, 2 * j, 2 * (l - i - j)}, b = (a + 1) % 3, c = (a + 2) % 3, no = 0, off[12][3];
    p[a] += 1;
    scell[id] = axial(i, j);
    memset(off, 0, sizeof off);
    for (int sb = -2; sb <= 2; sb += 4) for (int sc = -2; sc <= 2; sc += 4) { off[no][b] = sb; off[no][c] = sc; no++; }
    for (int sa = -1; sa <= 1; sa += 2) for (int t = 0; t < 2; t++) for (int st = -1; st <= 1; st += 2) {
      off[no][a] = sa; off[no][t ? c : b] = st; no++; }
    for (int k = 0; k < 12; k++) {
      int q[3] = {p[0] + off[k][0], p[1] + off[k][1], p[2] + off[k][2]}, a2 = -1, nodd = 0;
      for (int d = 0; d < 3; d++) if (q[d] & 1) { a2 = d; nodd++; }
      if (nodd != 1) { fprintf(stderr, "geometry: bad neighbour\n"); exit(1); }
      q[a2] -= 1;
      int ci = q[0] / 2, cj = q[1] / 2, ck = q[2] / 2;      /* exact: all even */
      if (q[0] % 2 || q[1] % 2 || q[2] % 2) { fprintf(stderr, "geometry: odd\n"); exit(1); }
      int l2 = ci + cj + ck;
      nb[id * 12 + k] = (l2 < 0 || l2 > 7) ? ncell : cid(l2, ci, cj, a2);
    }
  }
  unit = malloc(sizeof(int *) * NS);
  int *cnt = calloc(NS, sizeof(int));
  for (int s = 0; s < NS; s++) unit[s] = malloc(sizeof(int) * CPU);
  for (int id = 0; id < HD * 3; id++) {
    int s = scell[id];
    if (cnt[s] >= CPU) { fprintf(stderr, "geometry: unit overflow\n"); exit(1); }
    unit[s][cnt[s]++] = id;
  }
  for (int s = 0; s < NS; s++) if (cnt[s] != CPU) { fprintf(stderr, "geometry: unit size\n"); exit(1); }
  free(cnt);
  if (getenv("SW_BREAK")) {
    int id = cid(L - 1, 0, 1, 1); nb[id * 12 + 5] = cid(L - 1, H - 1, D / 2, 2);
    id = cid(0, 0, 2, 0); nb[id * 12 + 2] = cid(0, 0, D / 2 + 1, 0);
  }
  cur = aligned_alloc(64, sizeof(v8) * (ncell + 1)); nxt = aligned_alloc(64, sizeof(v8) * (ncell + 1));
  memset(cur, 0, sizeof(v8) * (ncell + 1)); memset(nxt, 0, sizeof(v8) * (ncell + 1));
}

static void draw_coins(v8 *x) {
  int per = HD * 3;
  if (L <= 7) for (int i = L * per; i < (L + 1) * per; i++) x[i] = coin(T1);
  if (L + 1 <= 7) for (int i = (L + 1) * per; i < (L + 2) * per; i++) x[i] = coin(T2);
}
static void wall(v8 *x) {
  for (int s = 0; s < WALL; s++) for (int c = 0; c < CPU; c++) x[unit[s][c]] = (v8){0};
}
static void step(void) {
  for (int i = 0; i < nreal; i++) {
    const int *q = nb + i * 12; v8 x[12];
    for (int k = 0; k < 12; k++) x[k] = cur[q[k]];
    nxt[i] = rule(x, cur[i]);
  }
  draw_coins(nxt);
  wall(nxt);
  v8 *t = cur; cur = nxt; nxt = t;
}
static void soup(void) {
  for (int i = 0; i < nreal; i++) cur[i] = coin(1434);
  for (int i = nreal; i <= ncell; i++) cur[i] = (v8){0};
  draw_coins(cur);
  wall(cur);
}
static inline v8 occ(const v8 *x, int s) {
  v8 o = x[unit[s][0]];
  for (int c = 1; c < CPU; c++) o |= x[unit[s][c]];
  return o;
}
static inline int allset(v8 f) { for (int w = 0; w < 8; w++) if (~f[w]) return 0; return 1; }
/* r[lane] = the largest s in [lo, hi] with a live face cell, none = (lo-1) & 255 */
static void scan_down(const v8 *x, int hi, int lo, uint8_t *r) {
  v8 found = (v8){0};
  memset(r, (lo - 1) & 255, NLANE);
  for (int s = hi; s >= lo; s--) {
    v8 o = occ(x, s), nw = o & ~found;
    for (int w = 0; w < 8; w++) { u64 m = nw[w]; while (m) { int b = __builtin_ctzll(m); m &= m - 1; r[w * 64 + b] = (uint8_t)s; } }
    found |= o;
    if (allset(found)) break;
  }
}
static void scan_up(const v8 *x, int lo, int hi, uint8_t *r) {
  v8 found = (v8){0};
  memset(r, 255, NLANE);
  for (int s = lo; s <= hi; s++) {
    v8 o = occ(x, s), nw = o & ~found;
    for (int w = 0; w < 8; w++) { u64 m = nw[w]; while (m) { int b = __builtin_ctzll(m); m &= m - 1; r[w * 64 + b] = (uint8_t)s; } }
    found |= o;
    if (allset(found)) break;
  }
}
static inline int bitof(const v8 *s, int cell, int r) { return (int)((s[cell][r >> 6] >> (r & 63)) & 1); }
static inline int pc(v8 x) { int s = 0; for (int w = 0; w < 8; w++) s += __builtin_popcountll(x[w]); return s; }

/* profile of the front: for k = 0..PK-1 the face population of the unit r-k, and of the layer-1 cells of the same
 * cubes' unit (layer 1, same s), summed over lanes; n = lanes counted */
#define PK 12
static double pf_face[PK], pf_l1[PK], pf_n;
static void prof(const uint8_t *r) {
  int per = HD * 3;
  for (int lane = 0; lane < NLANE; lane++) {
    int rr = r[lane];
    if (rr - PK + 1 < WALL || rr > NS - 4) continue;
    pf_n += 1;
    for (int k = 0; k < PK; k++) for (int c = 0; c < CPU; c++) {
      pf_face[k] += bitof(cur, unit[rr - k][c], lane);
      pf_l1[k] += bitof(cur, unit[rr - k][c] + per, lane);   /* id + 3HD: the cell of the same (i', j', a) in layer 1 */
    }
  }
}

int main(int argc, char **argv) {
  if (argc < 2) { fprintf(stderr, "usage: see the head of sw.c\n"); return 1; }
  const char *mode = argv[1];
  if (!strcmp(mode, "trace") && argc == 14) {
    H = atoi(argv[2]); K = atoi(argv[3]); D = atoi(argv[4]); L = atoi(argv[5]); T1 = atoi(argv[6]); T2 = atoi(argv[7]);
    WALL = atoi(argv[8]); CUT = atoi(argv[9]); int BURN = atoi(argv[10]), REC = atoi(argv[11]); u64 seed = strtoull(argv[12], 0, 10);
    SGN = atoi(argv[13]);
    geometry(); seed_all(seed);
    static const int TR[4] = {0, 77, 300, 511};
    uint8_t r[NLANE];
    char *buf = malloc(ncell + 1); buf[ncell] = 0;
    printf("GEOM H %d K %d D %d L %d T1 %d T2 %d WALL %d CUT %d BURN %d REC %d NS %d CPU %d ncell %d SGN %d\n", H, K, D, L, T1, T2, WALL, CUT, BURN, REC, NS, CPU, ncell, SGN);
    soup();
    for (int gen = 0; gen <= BURN + REC; gen++) {
      if (gen > 0) step();
      if (gen == BURN) for (int s = CUT; s < NS; s++) for (int c = 0; c < CPU; c++) cur[unit[s][c]] = (v8){0};
      scan_down(cur, NS - 1, WALL, r);
      for (int q = 0; q < 4; q++) {
        for (int i = 0; i < ncell; i++) buf[i] = '0' + bitof(cur, i, TR[q]);
        printf("S %d %d %d %s\n", gen, TR[q], r[TR[q]], buf);
      }
    }
    return 0;
  }
  if (!strcmp(mode, "front") && argc == 17) {
    H = atoi(argv[2]); K = atoi(argv[3]); D = atoi(argv[4]); L = atoi(argv[5]); T1 = atoi(argv[6]); T2 = atoi(argv[7]);
    WALL = atoi(argv[8]); CUT = atoi(argv[9]); int BURN = atoi(argv[10]), REC = atoi(argv[11]), NCYC = atoi(argv[12]);
    u64 seed = strtoull(argv[13], 0, 10); SGN = atoi(argv[14]); int RESOUP = atoi(argv[15]);
    geometry(); seed_all(seed);
    if (NS > 250) { fprintf(stderr, "NS too large for a byte\n"); return 1; }
    FILE *f = fopen(argv[16], "wb"); if (!f) { perror(argv[16]); return 1; }
    int32_t hdr[16] = {0x53570001, H, K, D, L, T1, T2, WALL, CUT, BURN, REC, NCYC, (int32_t)seed, SGN, RESOUP, NS};
    fwrite(hdr, sizeof hdr, 1, f);
    uint8_t *rec = malloc((size_t)(REC + 1) * NLANE);
    const char *pfn = getenv("SW_PROF");
    FILE *wk = getenv("SW_WAKE") ? fopen(getenv("SW_WAKE"), "wb") : NULL; uint8_t wkb[NLANE];
    long nend = 0;
    for (int cyc = 0; cyc < NCYC; cyc++) {
      if (cyc == 0 || RESOUP) { soup(); for (int t = 0; t < BURN; t++) step(); }
      for (int s = CUT; s < NS; s++) for (int c = 0; c < CPU; c++) cur[unit[s][c]] = (v8){0};
      for (int t = 0; t <= REC; t++) {
        if (t > 0) step();
        scan_down(cur, NS - 1, WALL, rec + (size_t)t * NLANE);
        if (pfn && t >= 20) prof(rec + (size_t)t * NLANE);
        if (wk) {                                   /* face population of the 4 units r-4 .. r-1, one byte a lane */
          const uint8_t *r = rec + (size_t)t * NLANE;
          for (int lane = 0; lane < NLANE; lane++) {
            int p = 0, rr = r[lane];
            for (int k = 1; k <= 4; k++) { int s = rr - k; if (s < 0) s = 0; for (int c = 0; c < CPU; c++) p += bitof(cur, unit[s][c], lane); }
            wkb[lane] = (uint8_t)p;
          }
          fwrite(wkb, NLANE, 1, wk);
        }
      }
      for (int lane = 0; lane < NLANE; lane++) if (rec[(size_t)REC * NLANE + lane] >= NS - 3) nend++;
      fwrite(rec, (size_t)(REC + 1) * NLANE, 1, f);
    }
    fclose(f);
    if (pfn) {
      FILE *p = fopen(pfn, "w");
      fprintf(p, "PROFN %.0f CPU %d\n", pf_n, CPU);
      for (int k = 0; k < PK; k++) fprintf(p, "PROF %d %.0f %.0f\n", k, pf_face[k], pf_l1[k]);
      fclose(p);
    }
    if (wk) fclose(wk);
    fprintf(stderr, "front: done, lanes at the far end at the last generation: %ld\n", nend);
    return 0;
  }
  if (!strcmp(mode, "band") && argc == 15) {
    H = atoi(argv[2]); K = atoi(argv[3]); D = atoi(argv[4]); L = atoi(argv[5]); T1 = atoi(argv[6]); T2 = atoi(argv[7]);
    int C = atoi(argv[8]), W = atoi(argv[9]), BURN = atoi(argv[10]), REC = atoi(argv[11]), NCYC = atoi(argv[12]);
    u64 seed = strtoull(argv[13], 0, 10);
    WALL = 0; CUT = 0;
    geometry(); seed_all(seed);
    if (NS > 250) { fprintf(stderr, "NS too large for a byte\n"); return 1; }
    FILE *f = fopen(argv[14], "wb"); if (!f) { perror(argv[14]); return 1; }
    int32_t hdr[16] = {0x53570002, H, K, D, L, T1, T2, C, W, BURN, REC, NCYC, (int32_t)seed, 1, 1, NS};
    fwrite(hdr, sizeof hdr, 1, f);
    uint8_t *rec = malloc((size_t)(REC + 1) * 2 * NLANE);
    for (int cyc = 0; cyc < NCYC; cyc++) {
      soup(); for (int t = 0; t < BURN; t++) step();
      for (int s = C - W / 2; s < C - W / 2 + W; s++) for (int c = 0; c < CPU; c++) cur[unit[s][c]] = (v8){0};
      for (int t = 0; t <= REC; t++) {
        if (t > 0) step();
        scan_down(cur, C - 1, 0, rec + (size_t)t * 2 * NLANE);
        scan_up(cur, C, NS - 1, rec + (size_t)t * 2 * NLANE + NLANE);
      }
      fwrite(rec, (size_t)(REC + 1) * 2 * NLANE, 1, f);
    }
    fclose(f);
    return 0;
  }
  if (!strcmp(mode, "btrace") && argc == 13) {  /* sw btrace H K D L T1 T2 C W BURN REC SEED: the band protocol, traced */
    H = atoi(argv[2]); K = atoi(argv[3]); D = atoi(argv[4]); L = atoi(argv[5]); T1 = atoi(argv[6]); T2 = atoi(argv[7]);
    int C = atoi(argv[8]), W = atoi(argv[9]), BURN = atoi(argv[10]), REC = atoi(argv[11]); u64 seed = strtoull(argv[12], 0, 10);
    WALL = 0; CUT = 0;
    geometry(); seed_all(seed);
    static const int TR[4] = {0, 77, 300, 511};
    uint8_t ra[NLANE], rb[NLANE];
    char *buf = malloc(ncell + 1); buf[ncell] = 0;
    soup();
    for (int gen = 0; gen <= BURN + REC; gen++) {
      if (gen > 0) step();
      if (gen == BURN) for (int s = C - W / 2; s < C - W / 2 + W; s++) for (int c = 0; c < CPU; c++) cur[unit[s][c]] = (v8){0};
      scan_down(cur, C - 1, 0, ra); scan_up(cur, C, NS - 1, rb);
      for (int q = 0; q < 4; q++) {
        for (int i = 0; i < ncell; i++) buf[i] = '0' + bitof(cur, i, TR[q]);
        printf("B %d %d %d %d %s\n", gen, TR[q], ra[TR[q]], rb[TR[q]], buf);
      }
    }
    return 0;
  }
  if (!strcmp(mode, "drop") && argc == 13) {  /* sw drop H K D L T1 T2 M BURN REC NCYC SEED: a living stretch of M units */
    H = atoi(argv[2]); K = atoi(argv[3]); D = atoi(argv[4]); L = atoi(argv[5]); T1 = atoi(argv[6]); T2 = atoi(argv[7]);
    int M = atoi(argv[8]), BURN = atoi(argv[9]), REC = atoi(argv[10]), NCYC = atoi(argv[11]); u64 seed = strtoull(argv[12], 0, 10);
    WALL = 0; CUT = 0;
    geometry(); seed_all(seed);
    int s0 = (NS - M) / 2, per = HD * 3;
    double ntr = 0, ndead = 0, nsmall = 0, tdead[512] = {0}, popsum = 0;
    int *pop = malloc(sizeof(int) * NLANE);
    for (int cyc = 0; cyc < NCYC; cyc++) {
      soup(); for (int t = 0; t < BURN; t++) step();
      for (int s = 0; s < NS; s++) if (s < s0 || s >= s0 + M) for (int c = 0; c < CPU; c++) cur[unit[s][c]] = (v8){0};
      v8 dead = (v8){0};
      for (int t = 0; t <= REC; t++) {
        if (t > 0) step();
        v8 any = (v8){0}; for (int i = 0; i < per; i++) any |= cur[i];
        v8 nw = ~any & ~dead; dead |= ~any;
        tdead[t] += pc(nw);
      }
      memset(pop, 0, sizeof(int) * NLANE);
      for (int i = 0; i < per; i++) for (int w = 0; w < 8; w++) { u64 m = cur[i][w]; while (m) { int b = __builtin_ctzll(m); m &= m - 1; pop[w * 64 + b]++; } }
      for (int lane = 0; lane < NLANE; lane++) {
        ntr++;
        if (pop[lane] == 0) ndead++; else { popsum += pop[lane]; if (pop[lane] < CPU * (M + 8) / 2) nsmall++; }
      }
    }
    printf("DROP H %d K %d D %d L %d M %d cells %d BURN %d REC %d seed %llu trials %.0f dead %.0f alive_small %.0f mean_pop_alive %.1f tdead:", H, K, D, L, M, M * CPU, BURN, REC, (unsigned long long)seed, ntr, ndead, nsmall, popsum / (ntr - ndead > 0 ? ntr - ndead : 1));
    for (int t = 0; t <= REC; t++) printf(" %.0f", tdead[t]);
    printf("\n");
    return 0;
  }
  if (!strcmp(mode, "speed") && argc == 9) {    /* sw speed H K D L T1 T2 GENS : timing only */
    H = atoi(argv[2]); K = atoi(argv[3]); D = atoi(argv[4]); L = atoi(argv[5]); T1 = atoi(argv[6]); T2 = atoi(argv[7]);
    int G = atoi(argv[8]);
    geometry(); seed_all(1); soup();
    for (int t = 0; t < G; t++) step();
    long p = 0; for (int i = 0; i < HD * 3; i++) p += pc(cur[i]);
    printf("face density after %d generations: %.4f\n", G, (double)p / (HD * 3.0 * NLANE));
    return 0;
  }
  fprintf(stderr, "bad arguments; see the head of sw.c\n");
  return 1;
}
