/* rf.c -- ref-four: an independent stepper for the octahedral hull with one-layer coins and reader images.
 *
 * Written from reference/oracle.py (neighbourhood, rule) and from research/blast/ref-density/rd.c (an earlier
 * referee's code, itself written from the oracle alone): geometry, RNG, bit-sliced step, life protocol and the
 * full replacement are rd.c's, unchanged, so that with no option rf is rd.c's gump run bit for bit.
 * No code from ec.c or nzd.c.
 *
 * Vessel: every doubled-coordinate cell p (exactly one odd coordinate) with |x|+|y|+|z| <= R; the oracle's 12
 * neighbours; a neighbour outside the hull is dead; rule B45/S345. Face 0 = (+,+,+) is watched. Depth of p under
 * face f = (R - d_f.p)/2. CORE(k) = cells at depth k under face 0 and >= 3 under each of the other 7 faces.
 * 512 independent hulls (lanes), bit-sliced.
 *
 * Life protocol (rd.c's): lanes start as soups (P(alive) = round(0.35 2^32)/2^32), age 0. Generation: [fill images];
 * step all lanes; age += 1; lane-generation is exposure iff age > 200; if any face is empty the life ends (a death
 * of the watched face iff face 0 is empty, counted iff age > 200) and the lane is re-seeded at age 0; then [full
 * replacement]; then [push the image cells' states into the history ring]. ln tau = ln(exposure/deaths) +- 1/sqrt(deaths).
 *
 * Options (environment):
 *   RF_BIAS="1:p1,2:p2,...,*:p"   coin bias by depth under face 0 (default: 0.5 everywhere).
 *   RF_FULL="j-k"                 FULL replacement: after every generation every cell of CORE(j..k), in every lane not
 *                                 just re-seeded, is a fresh coin of its depth's bias (rd.c's RD_FULL with a depth
 *                                 mask: one 32-bit half of a fresh xoshiro word per cell and lane). Every reader,
 *                                 the cell itself included, then reads the coin.
 *   RF_IMG="a-b:c-d"              READER IMAGES: every cell at depth a..b under face 0 reads, in place of each neighbour
 *                                 q in CORE(c..d), the image of q; q itself goes on being stepped and every other
 *                                 reader reads its real state. One image per cell q per generation, shared by all
 *                                 readers of q that read the image.
 *   RF_SRC="coin" | "del:G"       the image: a fresh coin of q's depth bias drawn each generation (independent over
 *                                 cells, lanes, generations; same loop and draw order as the full replacement), or
 *                                 q's own real state G generations before the state the step would read (G = 0 is
 *                                 gump). Lanes re-seeded less than G generations ago read the ring (their earlier
 *                                 life); this touches only the first G <= 128 generations of a life, never exposure.
 *                                 In "coin" mode the first step reads real states (as the full replacement does).
 *   RF_SRC="rnd:G:SPAN"           the image is the real state g generations back, g = G + U[0, SPAN) drawn afresh each
 *                                 generation, the same g for every cell and lane (gump's spatial law, no continuity).
 *   RF_SRC="cell:G:SPAN"          image cell number i (index order) is its own real state G + (37 i mod SPAN) back
 *                                 (each cell's own history, the cells shifted against one another; no spatial law).
 *   RF_JT=1                       joint law diagnostic on links (reader c at depth a <= 5, neighbour q in CORE): over
 *                                 exposure lane-generations, counts of (x_c, S, x_q), S = live count among the other
 *                                 11 neighbours of c as c reads them. Printed per link instance.
 *   RF_DMG="klo-khi:EVERY:T"      the face's answer to one cell (gump only; the run itself is not disturbed and draws
 *                                 no random number): every EVERY generations (from generation 400 on) the next core cell
 *                                 of depth klo..khi in a fixed cycle is flipped in every lane, the hull stepped T
 *                                 generations, restored, stepped T generations unflipped, restored. Booked per cell and
 *                                 t = 1..T over lanes older than 200: (flipped − unflipped) watched-face population,
 *                                 times +1 where the flip made the cell alive, −1 where it made it dead; all lanes and
 *                                 lanes whose face had <= 15 live cells at the flip.
 *   RF_CORE="lo-hi"               CORE(k) = cells at depth k whose smallest depth under the other 7 faces is in lo..hi
 *                                 (default 3 and up: the definition above). Applies to RF_FULL, RF_IMG, RF_JT, DENS.
 *   RF_NEGCTL=1                   one neighbour of axis-0 cells replaced by the edge-sharing coplanar face.
 *
 * Usage:
 *   rf R validate SEED GENS         no re-seeding; prints lanes 0..2 (hex, cell order) after each generation's
 *                                   replacement (the state the next step reads) and, with RF_IMG, the image each
 *                                   step read ("I g lane hex" over the image cells in index order).
 *   rf R imgcells                   prints the image cells and the edges that read them
 *   rf R run SEED GENS [CKPT]
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

typedef uint64_t u64;
#define W 8
#define LANES (64 * W)
#define MAXC 6000
#define MAXSH 400
#define MAXG 130

/* ---------- RNG: xoshiro256** seeded with splitmix64 (rd.c's) ---------- */
static u64 rs[4];
static inline u64 rotl(u64 x, int k) { return (x << k) | (x >> (64 - k)); }
static inline u64 rnd(void) {
    u64 r = rotl(rs[1] * 5, 7) * 9, t = rs[1] << 17;
    rs[2] ^= rs[0]; rs[3] ^= rs[1]; rs[1] ^= rs[2]; rs[0] ^= rs[3]; rs[2] ^= t; rs[3] = rotl(rs[3], 45);
    return r;
}
static void seedrng(u64 s) {
    for (int i = 0; i < 4; i++) {
        s += 0x9e3779b97f4a7c15ULL; u64 z = s;
        z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
        rs[i] = z ^ (z >> 31);
    }
}

/* ---------- geometry (rd.c's) ---------- */
static int R, NC, OFF, DIM;
static int CX[MAXC], CY[MAXC], CZ[MAXC], AX[MAXC];
static int *lut;
static int nbr[MAXC * 12], nbr0[MAXC * 12];
static int sg[8][3];
static int dep[8][MAXC];
static int face[8][400], nface[8];
static int L(int x, int y, int z) {
    if (abs(x) + abs(y) + abs(z) > R) return -1;
    return lut[((x + OFF) * DIM + (y + OFF)) * DIM + (z + OFF)];
}
static void geometry(int negctl) {
    OFF = R + 4; DIM = 2 * R + 9;
    lut = malloc(sizeof(int) * DIM * DIM * DIM);
    for (int i = 0; i < DIM * DIM * DIM; i++) lut[i] = -1;
    NC = 0;
    for (int x = -R; x <= R; x++) for (int y = -R; y <= R; y++) for (int z = -R; z <= R; z++) {
        int odd = (x & 1) + (y & 1) + (z & 1);
        if (odd != 1 || abs(x) + abs(y) + abs(z) > R) continue;
        CX[NC] = x; CY[NC] = y; CZ[NC] = z; AX[NC] = (x & 1) ? 0 : (y & 1) ? 1 : 2;
        lut[((x + OFF) * DIM + (y + OFF)) * DIM + (z + OFF)] = NC; NC++;
    }
    for (int c = 0; c < NC; c++) {
        int a = AX[c], b = (a + 1) % 3, cc = (a + 2) % 3; if (b > cc) { int t = b; b = cc; cc = t; }
        int offs[12][3], k = 0;
        for (int sb = 2; sb >= -2; sb -= 4) for (int sc = 2; sc >= -2; sc -= 4) {
            int o[3] = {0, 0, 0}; o[b] = sb; o[cc] = sc; memcpy(offs[k++], o, sizeof o);
        }
        for (int sa = 1; sa >= -1; sa -= 2) for (int ti = 0; ti < 2; ti++) for (int st = 1; st >= -1; st -= 2) {
            int t = ti ? cc : b; int o[3] = {0, 0, 0}; o[a] = sa; o[t] = st; memcpy(offs[k++], o, sizeof o);
        }
        if (negctl && a == 0) { offs[0][1] = 2; offs[0][2] = 0; }
        int p[3] = {CX[c], CY[c], CZ[c]};
        for (int j = 0; j < 12; j++) {
            int q = L(p[0] + offs[j][0], p[1] + offs[j][1], p[2] + offs[j][2]);
            nbr[12 * c + j] = q < 0 ? NC : q;
        }
    }
    memcpy(nbr0, nbr, sizeof(int) * 12 * NC);
    int f = 0;
    for (int s0 = 1; s0 >= -1; s0 -= 2) for (int s1 = 1; s1 >= -1; s1 -= 2) for (int s2 = 1; s2 >= -1; s2 -= 2) {
        sg[f][0] = s0; sg[f][1] = s1; sg[f][2] = s2; nface[f] = 0;
        for (int c = 0; c < NC; c++) {
            int s = s0 * CX[c] + s1 * CY[c] + s2 * CZ[c];
            dep[f][c] = (R - s) / 2;
            if (dep[f][c] == 0) face[f][nface[f]++] = c;
        }
        f++;
    }
}

/* ---------- state and step (rd.c's; the state array also holds the always-dead cell NC and the images) ---------- */
static u64 *S, *T;
#define FA(a, b, c, s, cy) do { u64 _t = (a) ^ (b); s = _t ^ (c); cy = ((a) & (b)) | (_t & (c)); } while (0)
static void step(void) {
    for (int c = 0; c < NC; c++) {
        const int *nb = nbr + 12 * c;
        const u64 *p0 = S + W * nb[0], *p1 = S + W * nb[1], *p2 = S + W * nb[2], *p3 = S + W * nb[3];
        const u64 *p4 = S + W * nb[4], *p5 = S + W * nb[5], *p6 = S + W * nb[6], *p7 = S + W * nb[7];
        const u64 *p8 = S + W * nb[8], *p9 = S + W * nb[9], *p10 = S + W * nb[10], *p11 = S + W * nb[11];
        const u64 *xs = S + W * c; u64 *o = T + W * c;
        for (int w = 0; w < W; w++) {
            u64 s1, c1, s2, c2, s3, c3, s4, c4, t1, d1, b0, d2, u1, e1, u2, e2, b1, e3, b2, b3;
            FA(p0[w], p1[w], p2[w], s1, c1); FA(p3[w], p4[w], p5[w], s2, c2);
            FA(p6[w], p7[w], p8[w], s3, c3); FA(p9[w], p10[w], p11[w], s4, c4);
            FA(s1, s2, s3, t1, d1); b0 = t1 ^ s4; d2 = t1 & s4;
            FA(c1, c2, c3, u1, e1); FA(c4, d1, d2, u2, e2); b1 = u1 ^ u2; e3 = u1 & u2;
            FA(e1, e2, e3, b2, b3);
            u64 x = xs[w];
            o[w] = ~b3 & ((b2 & ~b1) | (x & ~b2 & b1 & b0));
        }
    }
    u64 *t = S; S = T; T = t;
}
static inline int getb(int c, int l) { return (S[W * c + (l >> 6)] >> (l & 63)) & 1; }
static inline void setb(int c, int l, int v) {
    u64 bit = 1ULL << (l & 63);
    if (v) S[W * c + (l >> 6)] |= bit; else S[W * c + (l >> 6)] &= ~bit;
}
static void lanecount(const int *cells, int n, int *out) {
    for (int w = 0; w < W; w++) {
        u64 b[8] = {0};
        for (int i = 0; i < n; i++) {
            u64 cy = S[W * cells[i] + w];
            for (int j = 0; j < 8 && cy; j++) { u64 t = b[j] & cy; b[j] ^= cy; cy = t; }
        }
        for (int l = 0; l < 64; l++) {
            int v = 0; for (int j = 0; j < 8; j++) v |= (int)((b[j] >> l) & 1) << j;
            out[w * 64 + l] = v;
        }
    }
}
static const uint64_t SOUP = 1503238554ULL; /* round(0.35 * 2^32) */
static void soup(int l) { for (int c = 0; c < NC; c++) setb(c, l, (rnd() >> 32) < SOUP); }

/* ---------- groups ---------- */
static int core[40][MAXC], ncore[40], incore[MAXC];
static int NFULL, fullc[MAXC];
static int NSH, shc[MAXSH], shidx[MAXC];       /* image cells (ascending cell index) and their slot */
static u64 thr[MAXC];
static int srcmode = -1, DEL = 0, SPAN = 1;     /* 0 coin, 1 delay (also 2 rnd, 3 cell: srcdel) */
static int srckind = 0;                         /* 0 fixed delay, 2 one random delay per generation, 3 per-cell delay */
static u64 ring[MAXG][MAXSH][W];

static void coins_into(int c, u64 *dst, const u64 *keep, const u64 *real) {
    u64 t = thr[c];
    for (int w = 0; w < W; w++) {
        u64 x = 0;
        for (int b = 0; b < 64; b += 2) { u64 r = rnd(); x |= (u64)((r & 0xffffffffULL) < t) << b; x |= (u64)((r >> 32) < t) << (b + 1); }
        dst[w] = (real[w] & keep[w]) | (x & ~keep[w]);
    }
}
static int parse_range(const char *s, int *lo, int *hi) { return sscanf(s, "%d-%d", lo, hi) == 2; }

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "see header\n"); return 1; }
    R = atoi(argv[1]); const char *mode = argv[2];
    geometry(getenv("RF_NEGCTL") != NULL);
    int clo = 3, chi = 1 << 20;   /* RF_CORE="lo-hi": CORE = min depth under the other 7 faces in lo..hi (default 3-) */
    if (getenv("RF_CORE") && !parse_range(getenv("RF_CORE"), &clo, &chi)) { fprintf(stderr, "bad RF_CORE\n"); return 1; }
    for (int c = 0; c < NC; c++) {
        int ok = 1, mo = 1 << 20; for (int f = 1; f < 8; f++) if (dep[f][c] < mo) mo = dep[f][c];
        if (mo < clo || mo > chi) ok = 0;
        incore[c] = ok; if (ok) { int k = dep[0][c]; core[k][ncore[k]++] = c; }
    }
    /* bias */
    double pk[40]; for (int k = 0; k < 40; k++) pk[k] = 0.5;
    if (getenv("RF_BIAS")) {
        char buf[512]; strncpy(buf, getenv("RF_BIAS"), 511); buf[511] = 0; double deep = -1; int set[40] = {0};
        for (char *tok = strtok(buf, ","); tok; tok = strtok(0, ",")) {
            char *colon = strchr(tok, ':'); *colon = 0; double p = atof(colon + 1);
            if (tok[0] == '*') deep = p; else { int k = atoi(tok); pk[k] = p; set[k] = 1; }
        }
        for (int k = 0; k < 40; k++) if (!set[k] && deep >= 0) pk[k] = deep;
    }
    for (int c = 0; c < NC; c++) thr[c] = (u64)llround(pk[dep[0][c]] * 4294967296.0);
    /* full replacement */
    NFULL = 0;
    if (getenv("RF_FULL")) {
        int lo, hi; if (!parse_range(getenv("RF_FULL"), &lo, &hi)) { fprintf(stderr, "bad RF_FULL\n"); return 1; }
        for (int c = 0; c < NC; c++) if (incore[c] && dep[0][c] >= lo && dep[0][c] <= hi) fullc[NFULL++] = c;
    }
    /* images */
    NSH = 0; for (int c = 0; c < NC; c++) shidx[c] = -1;
    int nedges = 0;
    if (getenv("RF_IMG")) {
        int a, b, cc, d;
        if (sscanf(getenv("RF_IMG"), "%d-%d:%d-%d", &a, &b, &cc, &d) != 4) { fprintf(stderr, "bad RF_IMG\n"); return 1; }
        const char *src = getenv("RF_SRC"); if (!src) { fprintf(stderr, "RF_IMG needs RF_SRC\n"); return 1; }
        if (!strcmp(src, "coin")) srcmode = 0;
        else if (!strncmp(src, "del:", 4)) { srcmode = 1; DEL = atoi(src + 4); if (DEL < 0 || DEL >= MAXG - 1) { fprintf(stderr, "bad delay\n"); return 1; } }
        else if (!strncmp(src, "rnd:", 4) || !strncmp(src, "cell:", 5)) {
            srcmode = 1; srckind = src[0] == 'r' ? 2 : 3;
            if (sscanf(strchr(src, ':') + 1, "%d:%d", &DEL, &SPAN) != 2 || DEL < 0 || SPAN < 1 || DEL + SPAN > MAXG - 1) { fprintf(stderr, "bad rnd/cell delay\n"); return 1; } }
        else { fprintf(stderr, "bad RF_SRC\n"); return 1; }
        for (int c = 0; c < NC; c++) if (incore[c] && dep[0][c] >= cc && dep[0][c] <= d) {
            /* q = c is an image cell iff some reader at depth a..b reads it */
            int used = 0;
            for (int r = 0; r < NC; r++) if (dep[0][r] >= a && dep[0][r] <= b) for (int j = 0; j < 12; j++) if (nbr0[12 * r + j] == c) used = 1;
            if (used) { shidx[c] = NSH; shc[NSH++] = c; if (NSH >= MAXSH) { fprintf(stderr, "too many images\n"); return 1; } }
        }
        for (int r = 0; r < NC; r++) if (dep[0][r] >= a && dep[0][r] <= b) for (int j = 0; j < 12; j++) {
            int q = nbr0[12 * r + j];
            if (q < NC && shidx[q] >= 0) { nbr[12 * r + j] = NC + 1 + shidx[q]; nedges++; }
        }
    }
    S = calloc((size_t)W * (NC + 1 + NSH), 8); T = calloc((size_t)W * (NC + 1 + NSH), 8);
    if (!strcmp(mode, "imgcells")) {
        printf("NC %d NSH %d edges %d NFULL %d\n", NC, NSH, nedges, NFULL);
        for (int i = 0; i < NSH; i++) printf("IMG %d %d %d %d depth %d\n", i, CX[shc[i]], CY[shc[i]], CZ[shc[i]], dep[0][shc[i]]);
        for (int r = 0; r < NC; r++) for (int j = 0; j < 12; j++) if (nbr[12 * r + j] > NC)
            printf("EDGE reader %d %d %d depth %d slot %d reads image %d\n", CX[r], CY[r], CZ[r], dep[0][r], j, nbr[12 * r + j] - NC - 1);
        for (int i = 0; i < NFULL; i++) printf("FULL %d %d %d depth %d\n", CX[fullc[i]], CY[fullc[i]], CZ[fullc[i]], dep[0][fullc[i]]);
        return 0;
    }
    int validate = !strcmp(mode, "validate");
    if (!validate && strcmp(mode, "run")) { fprintf(stderr, "unknown mode\n"); return 1; }
    u64 seed = strtoull(argv[3], 0, 10); long gens = atol(argv[4]); long ckpt = argc > 5 ? atol(argv[5]) : 1000000;
    seedrng(seed);
    int jt = getenv("RF_JT") != NULL;
    int dk0 = -1, dk1 = -1, devery = 0, dT = 0, ndc = 0; static int dcell[200]; long dev = 0;
    static double dsum[200][8][2], dsq[200][8][2], dn[200][2];
    if (getenv("RF_DMG")) {
        if (sscanf(getenv("RF_DMG"), "%d-%d:%d:%d", &dk0, &dk1, &devery, &dT) != 4 || dT < 1 || dT > 8 || devery < 1 || NSH || NFULL) { fprintf(stderr, "bad RF_DMG (gump only)\n"); return 1; }
        for (int c = 0; c < NC; c++) if (incore[c] && dep[0][c] >= dk0 && dep[0][c] <= dk1) dcell[ndc++] = c;
    }
    u64 *dsave = calloc((size_t)W * (NC + 1 + NSH), 8);
    static int dpf[8][LANES], dp0[LANES];
    printf("SETUP R %d NC %d face %d seed %llu gens %ld FULL %s (%d cells) IMG %s SRC %s (%d image cells, %d edges) JT %d\n", R, NC, nface[0],
           (unsigned long long)seed, gens, getenv("RF_FULL") ? getenv("RF_FULL") : "-", NFULL, getenv("RF_IMG") ? getenv("RF_IMG") : "-",
           getenv("RF_SRC") ? getenv("RF_SRC") : "-", NSH, nedges, jt);
    printf("GROUPS core:"); for (int k = 0; k <= R; k++) printf(" %d", ncore[k]); printf("\n");
    printf("BIAS"); for (int k = 0; k <= 8; k++) printf(" %d:%.6f", k, llround(pk[k] * 4294967296.0) / 4294967296.0); printf("\n");
    /* link instances for JT: reader r at depth <= 5 (any cell), q = neighbour in CORE; slot j */
    static int jtr[4000], jtj[4000]; int njt = 0;
    static double (*jth)[2][12][2];
    if (jt) {
        for (int r = 0; r < NC; r++) if (dep[0][r] <= 5) for (int j = 0; j < 12; j++) { int q = nbr0[12 * r + j]; if (q < NC && incore[q]) { jtr[njt] = r; jtj[njt] = j; njt++; } }
        jth = calloc(njt, sizeof *jth);
    }
    static int age[LANES], F[LANES];
    for (int l = 0; l < LANES; l++) { soup(l); age[l] = 0; }
    if (validate) { printf("NC %d\n", NC); for (int c = 0; c < NC; c++) printf("C %d %d %d\n", CX[c], CY[c], CZ[c]); }
    double expo = 0, deaths = 0, deaths_any = 0, dens_core[40] = {0}, fsum = 0, fsum2 = 0, fn = 0;
    long maxage = 0;
    u64 keep[W]; for (int w = 0; w < W; w++) keep[w] = ~0ULL;   /* first step: images read real states */
    /* history ring: slot t % MAXG holds the image cells' states at generation t (after replacement) */
    if (NSH) for (int i = 0; i < NSH; i++) memcpy(ring[0][i], S + W * shc[i], sizeof(u64) * W);
    if (validate) {
        for (int l = 0; l < 3; l++) { printf("G 0 %d ", l); for (int c = 0; c < NC; c += 4) { int v = 0; for (int j = 0; j < 4 && c + j < NC; j++) v |= getb(c + j, l) << j; putchar("0123456789abcdef"[v]); } putchar('\n'); }
    }
    for (long g = 1; g <= gens; g++) {
        if (ndc && !validate && g >= 400 && g % devery == 0) {
            int ci = (int)(dev % ndc), c = dcell[ci]; dev++; size_t nb_ = sizeof(u64) * W * (NC + 1 + NSH);
            u64 xc[W]; memcpy(xc, S + W * c, sizeof xc);
            lanecount(face[0], nface[0], dp0);
            memcpy(dsave, S, nb_);
            for (int w = 0; w < W; w++) S[W * c + w] ^= ~0ULL;
            for (int t = 0; t < dT; t++) { step(); lanecount(face[0], nface[0], dpf[t]); }
            memcpy(S, dsave, nb_);
            for (int t = 0; t < dT; t++) { step(); int pu[LANES]; lanecount(face[0], nface[0], pu);
                for (int l = 0; l < LANES; l++) { if (age[l] <= 200) continue;
                    /* flipped minus unflipped, signed so that + means "the cell alive raises the face" */
                    double d = ((xc[l >> 6] >> (l & 63)) & 1) ? (double)(pu[l] - dpf[t][l]) : (double)(dpf[t][l] - pu[l]);
                    dsum[ci][t][0] += d; dsq[ci][t][0] += d * d;
                    if (dp0[l] <= 15) { dsum[ci][t][1] += d; dsq[ci][t][1] += d * d; } } }
            for (int l = 0; l < LANES; l++) if (age[l] > 200) { dn[ci][0] += 1; if (dp0[l] <= 15) dn[ci][1] += 1; }
            memcpy(S, dsave, nb_);
        }
        /* fill the images the step will read */
        int gdraw = 0;   /* RF_SRC=rnd:G:SPAN: one delay G + U[0, SPAN) per generation, the same for every cell and lane */
        if (NSH && srckind == 2) gdraw = DEL + (int)(((rnd() >> 32) * (u64)SPAN) >> 32);
        if (NSH) {
            for (int i = 0; i < NSH; i++) {
                int c = shc[i]; u64 *dst = S + W * (NC + 1 + i);
                if (srcmode == 0) { if (g == 1) memcpy(dst, S + W * c, sizeof(u64) * W); else coins_into(c, dst, keep, S + W * c); }
                else { long t0 = (g - 1) - (srckind == 2 ? gdraw : srckind == 3 ? DEL + (int)(((long)i * 37) % SPAN) : DEL);
                       const u64 *src = t0 >= 0 ? ring[t0 % MAXG][i] : S + W * c; memcpy(dst, src, sizeof(u64) * W); }
            }
            if (validate && srckind) printf("D %ld %d\n", g, gdraw);
            if (validate) for (int l = 0; l < 3; l++) { printf("I %ld %d ", g, l); for (int i = 0; i < NSH; i++) putchar('0' + ((S[W * (NC + 1 + i) + (l >> 6)] >> (l & 63)) & 1)); putchar('\n'); }
            if (validate && getenv("RF_IWORDS")) for (int i = 0; i < NSH; i++) { printf("IW %ld %d", g, i); for (int w = 0; w < W; w++) printf(" %016llx", (unsigned long long)S[W * (NC + 1 + i) + w]); putchar('\n'); }
        }
        if (jt) {   /* joint law of (x_c, S_other, x_q) as c reads them, on the state the step reads */
            u64 cntm[W]; for (int w = 0; w < W; w++) cntm[w] = 0;
            for (int l = 0; l < LANES; l++) if (age[l] > 200) cntm[l >> 6] |= 1ULL << (l & 63);
            for (int i = 0; i < njt; i++) {
                int r = jtr[i], jq = jtj[i]; const int *nb = nbr + 12 * r;
                for (int w = 0; w < W; w++) {
                    if (!cntm[w]) continue;
                    u64 b[4] = {0, 0, 0, 0};
                    for (int j = 0; j < 12; j++) if (j != jq) { u64 cy = S[W * nb[j] + w]; for (int k = 0; k < 4 && cy; k++) { u64 t = b[k] & cy; b[k] ^= cy; cy = t; } }
                    u64 xc = S[W * r + w], xq = S[W * nb[jq] + w];
                    for (int s = 0; s <= 11; s++) {
                        u64 m = cntm[w];
                        for (int k = 0; k < 4; k++) m &= ((s >> k) & 1) ? b[k] : ~b[k];
                        if (!m) continue;
                        jth[i][0][s][0] += __builtin_popcountll(m & ~xc & ~xq); jth[i][0][s][1] += __builtin_popcountll(m & ~xc & xq);
                        jth[i][1][s][0] += __builtin_popcountll(m & xc & ~xq);  jth[i][1][s][1] += __builtin_popcountll(m & xc & xq);
                    }
                }
            }
        }
        step();
        u64 cnt[W], emp[W], wdead[W];
        for (int w = 0; w < W; w++) { cnt[w] = 0; emp[w] = 0; }
        for (int l = 0; l < LANES; l++) { age[l]++; if (age[l] > 200) cnt[l >> 6] |= 1ULL << (l & 63); if (age[l] > maxage) maxage = age[l]; }
        for (int f = 0; f < 8; f++) for (int w = 0; w < W; w++) {
            u64 o = 0; for (int i = 0; i < nface[f]; i++) o |= S[W * face[f][i] + w];
            if (f == 0) wdead[w] = ~o;
            emp[w] |= ~o;
        }
        for (int w = 0; w < W; w++) {
            expo += __builtin_popcountll(cnt[w]);
            deaths += __builtin_popcountll(wdead[w] & cnt[w]);
            deaths_any += __builtin_popcountll(emp[w] & cnt[w]);
        }
        for (int k = 1; k <= 8 && k <= R; k++) for (int i = 0; i < ncore[k]; i++) for (int w = 0; w < W; w++) dens_core[k] += __builtin_popcountll(S[W * core[k][i] + w] & cnt[w]);
        if (!validate) {
            lanecount(face[0], nface[0], F);
            for (int l = 0; l < LANES; l++) {
                if (age[l] > 200) { fsum += F[l]; fsum2 += (double)F[l] * F[l]; fn += 1; }
                if ((emp[l >> 6] >> (l & 63)) & 1) { soup(l); age[l] = 0; }
            }
        }
        for (int w = 0; w < W; w++) keep[w] = 0;
        if (!validate) for (int l = 0; l < LANES; l++) if (age[l] == 0) keep[l >> 6] |= 1ULL << (l & 63);
        if (NFULL) for (int i = 0; i < NFULL; i++) { int c = fullc[i]; u64 tmp[W]; coins_into(c, tmp, keep, S + W * c); memcpy(S + W * c, tmp, sizeof tmp); }
        if (NSH && srcmode == 1) for (int i = 0; i < NSH; i++) memcpy(ring[g % MAXG][i], S + W * shc[i], sizeof(u64) * W);
        if (validate) {
            for (int l = 0; l < 3; l++) { printf("G %ld %d ", g, l); for (int c = 0; c < NC; c += 4) { int v = 0; for (int j = 0; j < 4 && c + j < NC; j++) v |= getb(c + j, l) << j; putchar("0123456789abcdef"[v]); } putchar('\n'); }
            continue;
        }
        if (g % ckpt == 0 || g == gens) {
            printf("RESULT R %d seed %llu gens %ld expo %.0f deaths %.0f lntau %.5f err %.5f deaths_any8 %.0f maxage %ld\n",
                   R, (unsigned long long)seed, g, expo, deaths, log(expo / deaths), 1 / sqrt(deaths), deaths_any, maxage);
            printf("FACE mean %.4f sd %.4f\n", fsum / fn, sqrt(fsum2 / fn - (fsum / fn) * (fsum / fn)));
            for (int k = 1; k <= 6 && k <= R; k++) printf("DENS core %d n %d %.5f\n", k, ncore[k], ncore[k] ? dens_core[k] / (expo * ncore[k]) : 0);
            if (ndc) for (int i = 0; i < ndc; i++) for (int z = 0; z < 2; z++) {
                int c = dcell[i], mo = 99; for (int f = 1; f < 8; f++) if (dep[f][c] < mo) mo = dep[f][c];
                printf("DMG %d %d %d depth %d dmin %d %s n %.0f :", CX[c], CY[c], CZ[c], dep[0][c], mo, z ? "low" : "all", dn[i][z]);
                for (int t = 0; t < dT; t++) { double n = dn[i][z], m = n ? dsum[i][t][z] / n : 0, v = n ? dsq[i][t][z] / n - m * m : 0; printf(" %d:%+.5f(%.5f)", t + 1, m, n ? sqrt(v / n) : 0); }
                printf("\n");
            }
            if (jt && g == gens) for (int i = 0; i < njt; i++) {
                int r = jtr[i], q = nbr0[12 * r + jtj[i]];
                printf("JT %d %d %d %d %d %d %d %d %d %d", CX[r], CY[r], CZ[r], CX[q], CY[q], CZ[q], dep[0][r], dep[0][q], incore[r], jtj[i]);
                for (int x = 0; x < 2; x++) for (int s = 0; s < 12; s++) for (int y = 0; y < 2; y++) printf(" %.0f", jth[i][x][s][y]);
                printf("\n");
            }
            fflush(stdout);
        }
    }
    return 0;
}
