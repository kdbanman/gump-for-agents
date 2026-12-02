/* hp.c -- ref-price: an independent hull stepper for refereeing research/blast/price and research/blast/ffs2 (A7).
 *
 * Written from reference/oracle.py (offsets(), the rule) and docs/AUTOMATON.md only.
 *
 * Vessel: doubled-coordinate cells p (exactly one odd coordinate) with |x|+|y|+|z| <= R, R odd. A neighbour outside
 * the vessel is dead (by T2 the free dynamics never leaves it). Rule B45/S345 on the oracle's 12 neighbours.
 * Faces: f = 0..7 <-> sign vectors d_f (f = 0 is (+,+,+)); face cells d_f.p = R; depth under f = (R - d_f.p)/2.
 * 512 lanes, bit-sliced: S[c*W + w] bit b = lane 64 w + b.
 *
 * Floor (the cells replaced; the same set as ffs2/rs.c's N and ref-density/rd.c's N): cells at depth >= D0 under
 * face 0 AND depth >= DO under each of the other seven faces (env HP_D0, default 4; HP_DO, default 3). With
 * HP_DO=D0 the floor is "D0 real layers under every face". Every other cell is "real". Before every step every floor
 * cell is set: gump (no floor), dead (0), full (1), or p:X (fresh independent coin, P(alive) = round(X 2^32)/2^32).
 *
 * Life protocol (that of the anchors' codes, as written in rd.c's header): lane starts as a soup (every real cell alive
 * w.p. 0.35), age 0. Per generation: set the floor; step; age += 1; observe the 8 faces. A lane-generation is exposure
 * iff age > 200. If any face is empty the life ends; a face that is empty at an exposure generation is a death of that
 * face (ties: every empty face dies). The lane is re-seeded at age 0.
 *
 * Pair law (every face, pooled over the 8 by symmetry, and face 0 alone): H[p][p'] += 1 for consecutive exposure
 * generations t, t+1 of one life with populations p, p' (p' = 0 is a death). Also START[p] (population at the first
 * exposure generation of a life) and CENS[p] (population of a face at the generation its life ended by another face's
 * death, p >= 1), so the boundary identity of a chain built from H can be checked exactly.
 *
 * Settled-lane guard: every CHK = 2048 generations (env HP_CHK) each lane's real cells are hashed (64 independent random
 * parities) at t0 and compared with the hashes at t0+1 .. t0+PER, PER = 256 (env HP_PER). A match = the real cells repeat
 * with period <= PER. SETTLEDEXPO: counted exposure of settled lanes since t0 (the lane was on its cycle by then) and
 * since the previous check (it was not on it before), so LNTAU0 with only the cycling exposure removed is bracketed. For gump, dead
 * and full floors the system is deterministic, so a match means periodic forever: the lane is counted as SETTLED,
 * its exposure since age 200 is reported (SETEXPO) and the lane is re-seeded (not counted as a death). For coin floors
 * a match is only reported (REPEAT), the lane is left alone. env HP_NOGUARD=1: never re-seed (as rs.c), only report.
 * OUT_age.txt: exposure lane-generations and deaths (face 0; all faces) by age in bins of 1,000 generations
 * (age >= 3,000,000 in the last bin), so any truncation of long lives can be applied afterwards.
 * env HP_WATCH0=1: a life ends only when face 0 is empty (the other faces may die; only LNTAU0 is meaningful).
 *
 * Usage:
 *   hp R validate SEED GENS FLOOR      lanes 0..2: per generation "R g l <hex>" (state the step reads) and
 *                                      "A g l <hex>" (state after the step); cells in the order of "hp R cells"
 *   hp R cells                         the cell table "x y z floorflag"
 *   hp R run SEED GENS FLOOR OUT       OUT.txt (summary), OUT_H.txt (pooled pair law), OUT_H0.txt (face 0)
 * env HP_NEG=1: negative control: one neighbour of axis-0 cells replaced by an edge-sharing coplanar face.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

typedef uint64_t u64;
#define W 8
#define NL (64 * W)
#define MAXC 8000
#define MAXA 200

static u64 sm_state;
static inline u64 rng(void) {           /* splitmix64 */
    u64 z = (sm_state += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31);
}

static int R, NC, OFS, DM;
static int cx[MAXC], cy[MAXC], cz[MAXC];
static int *idx;
static int nb[MAXC][12];
static int isfloor[MAXC];
static int fcell[8][MAXA], fn[8];
static int D0 = 4, DO = 3;

static int at(int x, int y, int z) {
    if (abs(x) + abs(y) + abs(z) > R) return NC;  /* NC: the dead sentinel */
    return idx[((x + OFS) * DM + (y + OFS)) * DM + (z + OFS)];
}
static void build(int neg) {
    OFS = R + 3; DM = 2 * R + 7; idx = malloc(sizeof(int) * DM * DM * DM);
    NC = 0;
    for (int x = -R; x <= R; x++) for (int y = -R; y <= R; y++) for (int z = -R; z <= R; z++) {
        int nodd = (x & 1) + (y & 1) + (z & 1);
        if (nodd != 1 || abs(x) + abs(y) + abs(z) > R) continue;
        cx[NC] = x; cy[NC] = y; cz[NC] = z; idx[((x + OFS) * DM + (y + OFS)) * DM + (z + OFS)] = NC++;
    }
    for (int c = 0; c < NC; c++) {
        int p[3] = {cx[c], cy[c], cz[c]};
        int a = (p[0] & 1) ? 0 : (p[1] & 1) ? 1 : 2;
        int o[12][3]; int k = 0;
        int bc[2]; { int j = 0; for (int i = 0; i < 3; i++) if (i != a) bc[j++] = i; }
        for (int sb = 2; sb >= -2; sb -= 4) for (int sc = 2; sc >= -2; sc -= 4) {          /* corner-touching coplanar */
            memset(o[k], 0, sizeof o[k]); o[k][bc[0]] = sb; o[k][bc[1]] = sc; k++;
        }
        for (int sa = 1; sa >= -1; sa -= 2) for (int t = 0; t < 2; t++) for (int st = 1; st >= -1; st -= 2) {
            memset(o[k], 0, sizeof o[k]); o[k][a] = sa; o[k][bc[t]] = st; k++;               /* edge-sharing perpendicular */
        }
        if (neg && a == 0) { o[0][bc[0]] = 2; o[0][bc[1]] = 0; }                             /* edge-sharing coplanar */
        for (int j = 0; j < 12; j++) nb[c][j] = at(p[0] + o[j][0], p[1] + o[j][1], p[2] + o[j][2]);
    }
    for (int f = 0; f < 8; f++) {
        int s[3] = {(f & 4) ? -1 : 1, (f & 2) ? -1 : 1, (f & 1) ? -1 : 1}; fn[f] = 0;
        for (int c = 0; c < NC; c++) if (s[0] * cx[c] + s[1] * cy[c] + s[2] * cz[c] == R) fcell[f][fn[f]++] = c;
    }
    for (int c = 0; c < NC; c++) {
        int ok = 1;
        for (int f = 0; f < 8; f++) {
            int s[3] = {(f & 4) ? -1 : 1, (f & 2) ? -1 : 1, (f & 1) ? -1 : 1};
            int dep = (R - (s[0] * cx[c] + s[1] * cy[c] + s[2] * cz[c])) / 2;
            if (dep < (f == 0 ? D0 : DO)) ok = 0;
        }
        isfloor[c] = ok;
    }
}

static u64 *S, *T;
static void step(void) {
    for (int c = 0; c < NC; c++) {
        const int *n = nb[c];
        for (int w = 0; w < W; w++) {
            /* 4-bit counter (c0,c1,c2,c3) of the 12 neighbours by bit-sliced increments, pairs first */
            u64 v[12]; for (int j = 0; j < 12; j++) v[j] = S[n[j] * W + w];
            /* six half-adders on pairs -> six 2-bit numbers */
            u64 s0[6], s1[6];
            for (int j = 0; j < 6; j++) { s0[j] = v[2 * j] ^ v[2 * j + 1]; s1[j] = v[2 * j] & v[2 * j + 1]; }
            /* add three pairs of 2-bit numbers -> three 3-bit numbers */
            u64 t0[3], t1[3], t2[3];
            for (int j = 0; j < 3; j++) {
                u64 a0 = s0[2 * j], a1 = s1[2 * j], b0 = s0[2 * j + 1], b1 = s1[2 * j + 1];
                u64 cr = a0 & b0; t0[j] = a0 ^ b0;
                t1[j] = a1 ^ b1 ^ cr; t2[j] = (a1 & b1) | (cr & (a1 ^ b1));
            }
            /* add the three 3-bit numbers (max 4+4+4 = 12) */
            u64 u0 = t0[0] ^ t0[1], k0 = t0[0] & t0[1];
            u64 u1 = t1[0] ^ t1[1] ^ k0, k1 = (t1[0] & t1[1]) | (k0 & (t1[0] ^ t1[1]));
            u64 u2 = t2[0] ^ t2[1] ^ k1, u3 = (t2[0] & t2[1]) | (k1 & (t2[0] ^ t2[1]));
            u64 r0 = u0 ^ t0[2], m0 = u0 & t0[2];
            u64 r1 = u1 ^ t1[2] ^ m0, m1 = (u1 & t1[2]) | (m0 & (u1 ^ t1[2]));
            u64 r2 = u2 ^ t2[2] ^ m1, m2 = (u2 & t2[2]) | (m1 & (u2 ^ t2[2]));
            u64 r3 = u3 ^ m2;
            u64 x = S[c * W + w];
            u64 n4 = ~r3 & r2 & ~r1 & ~r0, n5 = ~r3 & r2 & ~r1 & r0, n3 = ~r3 & ~r2 & r1 & r0;
            T[c * W + w] = n4 | n5 | (x & n3);
        }
    }
    u64 *t = S; S = T; T = t;
}

static int getb(int c, int l) { return (S[c * W + (l >> 6)] >> (l & 63)) & 1; }
static void setb(int c, int l, int v) { u64 m = 1ULL << (l & 63); if (v) S[c * W + (l >> 6)] |= m; else S[c * W + (l >> 6)] &= ~m; }

static int fmode; static uint32_t fthr;   /* 0 gump, 1 dead, 2 full, 3 coins */
static u64 coinword(void) {               /* 64 independent bits, P(1) = fthr / 2^32 */
    u64 lt = 0, eq = ~0ULL;
    for (int k = 31; k >= 0 && eq; k--) {
        u64 r = rng(), tb = ((fthr >> k) & 1) ? ~0ULL : 0;
        lt |= eq & ~r & tb; eq &= ~(r ^ tb);
    }
    return lt;
}
static void setfloor(void) {
    if (fmode == 0) return;
    for (int c = 0; c < NC; c++) if (isfloor[c])
        for (int w = 0; w < W; w++) S[c * W + w] = fmode == 1 ? 0 : fmode == 2 ? ~0ULL : coinword();
}
static void soup(int l) {
    for (int c = 0; c < NC; c++) setb(c, l, (uint32_t)(rng() >> 32) < 1503238554u && (fmode == 0 || !isfloor[c]));
}
static void counts(const int *cells, int n, int *out) {   /* per-lane live counts of a cell set */
    for (int w = 0; w < W; w++) {
        u64 b[8] = {0};
        for (int i = 0; i < n; i++) { u64 cr = S[cells[i] * W + w]; for (int j = 0; j < 8 && cr; j++) { u64 t = b[j] & cr; b[j] ^= cr; cr = t; } }
        for (int l = 0; l < 64; l++) { int v = 0; for (int j = 0; j < 8; j++) v |= (int)((b[j] >> l) & 1) << j; out[w * 64 + l] = v; }
    }
}
static u64 hmask[64][MAXC / 64 + 1];
static void hashes(u64 *out) {             /* per-lane 64-bit hash of the real cells */
    u64 hs[64][W]; memset(hs, 0, sizeof hs);
    for (int c = 0; c < NC; c++) if (!isfloor[c])
        for (int j = 0; j < 64; j++) if ((hmask[j][c >> 6] >> (c & 63)) & 1)
            for (int w = 0; w < W; w++) hs[j][w] ^= S[c * W + w];
    for (int l = 0; l < NL; l++) { u64 h = 0; for (int j = 0; j < 64; j++) h |= ((hs[j][l >> 6] >> (l & 63)) & 1) << j; out[l] = h; }
}

static int parsefloor(const char *s) {
    if (!strcmp(s, "gump")) fmode = 0; else if (!strcmp(s, "dead")) fmode = 1; else if (!strcmp(s, "full")) fmode = 2;
    else if (!strncmp(s, "p:", 2)) { fmode = 3; fthr = (uint32_t)llround(atof(s + 2) * 4294967296.0); }
    else return -1;
    return 0;
}
static void hexdump(char tag, long g, int l) {
    printf("%c %ld %d ", tag, g, l);
    for (int c = 0; c < NC; c += 4) { int v = 0; for (int j = 0; j < 4 && c + j < NC; j++) v |= getb(c + j, l) << j; putchar("0123456789abcdef"[v]); }
    putchar('\n');
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "see header\n"); return 1; }
    R = atoi(argv[1]); const char *mode = argv[2];
    if (getenv("HP_D0")) D0 = atoi(getenv("HP_D0"));
    if (getenv("HP_DO")) DO = atoi(getenv("HP_DO"));
    build(getenv("HP_NEG") != NULL);
    S = calloc((size_t)(NC + 1) * W, 8); T = calloc((size_t)(NC + 1) * W, 8);
    if (!strcmp(mode, "cells")) { printf("NC %d\n", NC); for (int c = 0; c < NC; c++) printf("%d %d %d %d\n", cx[c], cy[c], cz[c], isfloor[c]); return 0; }
    sm_state = strtoull(argv[3], 0, 10) * 0x2545F4914F6CDD1DULL + 17; long G = atol(argv[4]);
    if (parsefloor(argv[5])) { fprintf(stderr, "bad floor\n"); return 1; }
    if (!strcmp(mode, "validate")) {
        for (int l = 0; l < NL; l++) soup(l);
        printf("NC %d\n", NC);
        for (long g = 0; g < G; g++) {
            setfloor(); for (int l = 0; l < 3; l++) hexdump('R', g, l);
            step(); for (int l = 0; l < 3; l++) hexdump('A', g, l);
        }
        return 0;
    }
    if (strcmp(mode, "run") || argc < 7) { fprintf(stderr, "bad mode\n"); return 1; }
    const char *out = argv[6];
    int A = fn[0], nfloor = 0; for (int c = 0; c < NC; c++) nfloor += isfloor[c];
    for (int j = 0; j < 64; j++) for (int i = 0; i <= MAXC / 64; i++) hmask[j][i] = rng();
    static double H[MAXA][MAXA], H0[MAXA][MAXA], START[MAXA], CENS[MAXA], START0[MAXA], CENS0[MAXA];
    static int age[NL], F[8][NL], prevF[8][NL];
    static u64 h0[NL]; static int rep[NL];
    double expo = 0, deaths[8] = {0}, deathsall = 0, ties = 0, lives = 0, settled = 0, setexpo = 0, repeats = 0, repeat2 = 0, setlo = 0, sethi = 0;
    long CHK = getenv("HP_CHK") ? atol(getenv("HP_CHK")) : 2048, PER = getenv("HP_PER") ? atol(getenv("HP_PER")) : 256;
    double setface0 = 0;
    static int lastrep[NL];
#define NBA 3000
    static double EXA[NBA], DA0[NBA], DA8[NBA];
    long maxage = 0; int noguard = getenv("HP_NOGUARD") != NULL, watch0 = getenv("HP_WATCH0") != NULL;
    for (int l = 0; l < NL; l++) { soup(l); age[l] = 0; lastrep[l] = 0; }
    for (long g = 1; g <= G; g++) {
        setfloor(); step();
        for (int f = 0; f < 8; f++) counts(fcell[f], fn[f], F[f]);
        long ph = g % CHK;
        if (ph == 0) { hashes(h0); memset(rep, 0, sizeof rep); }
        else if (ph <= PER) {
            static u64 hc[NL]; hashes(hc);
            for (int l = 0; l < NL; l++) if (!rep[l] && hc[l] == h0[l] && age[l] > ph) rep[l] = (int)ph;
        }
        for (int l = 0; l < NL; l++) {
            age[l]++; if (age[l] > maxage) maxage = age[l];
            int cnt = age[l] > 200, any = 0, n0 = 0;
            for (int f = 0; f < 8; f++) if (F[f][l] == 0) { if (!watch0 || f == 0) any = 1; n0++; }
            if (cnt) {
                expo += 1; { int b = age[l] / 1000; if (b >= NBA) b = NBA - 1; EXA[b] += 1; if (F[0][l] == 0) DA0[b] += 1; for (int f = 0; f < 8; f++) if (F[f][l] == 0) DA8[b] += 1; }
                for (int f = 0; f < 8; f++) {
                    int p = F[f][l];
                    if (age[l] == 201) { START[p] += 1; if (f == 0) START0[p] += 1; }
                    else { H[prevF[f][l]][p] += 1; if (f == 0) H0[prevF[f][l]][p] += 1; }
                    if (p == 0) { deaths[f] += 1; deathsall += 1; }
                    else if (any) { CENS[p] += 1; if (f == 0) CENS0[p] += 1; }
                    prevF[f][l] = p;
                }
                if (n0 > 1) ties += 1;
            }
            int settle = 0;
            if (!any && ph == PER && rep[l]) {
                if (fmode == 3 || noguard) { repeats += 1; if (lastrep[l] == (int)(g / CHK)) repeat2 += 1; lastrep[l] = (int)(g / CHK) + 1; }
                else settle = 1;
            }
            if (settle) {
                settled += 1; if (age[l] > 200) setexpo += age[l] - 200;
                { long a0 = age[l] - PER, a1 = age[l] - PER - CHK;          /* age at t0, at the previous check */
                  setlo += age[l] - (a0 > 200 ? a0 : 200) > 0 ? age[l] - (a0 > 200 ? a0 : 200) : 0;
                  sethi += age[l] - (a1 > 200 ? a1 : 200) > 0 ? age[l] - (a1 > 200 ? a1 : 200) : 0; }
                setface0 += F[0][l];
                if (cnt) for (int f = 0; f < 8; f++) { int p = F[f][l]; CENS[p] += 1; if (f == 0) CENS0[p] += 1; }
            }
            if (any || settle) { lives += 1; soup(l); age[l] = 0; lastrep[l] = 0; }
        }
        if (g % 100000 == 0 || g == G) {
            char fn1[512]; snprintf(fn1, sizeof fn1, "%s.txt", out); FILE *fo = fopen(fn1, "w");
            double d0 = deaths[0];
            fprintf(fo, "R %d A %d NC %d nfloor %d D0 %d DO %d floor %s seed %s gens %ld expo %.0f deaths0 %.0f deathsall %.0f ties %.0f lives %.0f settled %.0f setexpo %.0f setface0sum %.0f repeats %.0f repeat2 %.0f maxage %ld\n",
                    R, A, NC, nfloor, D0, DO, argv[5], argv[3], g, expo, d0, deathsall, ties, lives, settled, setexpo, setface0, repeats, repeat2, maxage);
            fprintf(fo, "SETTLEDEXPO since_cycle_seen %.0f since_previous_check %.0f  LNTAU0_cycles_removed %.5f .. %.5f\n", setlo, sethi, log((expo - setlo) / d0), log((expo - sethi) / d0));
            fprintf(fo, "LNTAU0 %.5f err %.5f  LNTAU8 %.5f err %.5f  LNTAU8_settledexcluded(already) \n", log(expo / d0), 1 / sqrt(d0), log(8 * expo / deathsall), 1 / sqrt(deathsall));
            fprintf(fo, "DEATHS"); for (int f = 0; f < 8; f++) fprintf(fo, " %.0f", deaths[f]); fprintf(fo, "\n");
            fprintf(fo, "START"); for (int p = 0; p <= A; p++) fprintf(fo, " %.0f", START[p]); fprintf(fo, "\n");
            fprintf(fo, "CENS"); for (int p = 0; p <= A; p++) fprintf(fo, " %.0f", CENS[p]); fprintf(fo, "\n");
            fprintf(fo, "START0"); for (int p = 0; p <= A; p++) fprintf(fo, " %.0f", START0[p]); fprintf(fo, "\n");
            fprintf(fo, "CENS0"); for (int p = 0; p <= A; p++) fprintf(fo, " %.0f", CENS0[p]); fprintf(fo, "\n");
            fclose(fo);
            snprintf(fn1, sizeof fn1, "%s_H.txt", out); fo = fopen(fn1, "w");
            for (int p = 0; p <= A; p++) { for (int q = 0; q <= A; q++) fprintf(fo, "%.0f ", H[p][q]); fprintf(fo, "\n"); } fclose(fo);
            snprintf(fn1, sizeof fn1, "%s_age.txt", out); fo = fopen(fn1, "w");
            for (int b = 0; b < NBA; b++) if (EXA[b] > 0) fprintf(fo, "%d %.0f %.0f %.0f\n", b * 1000, EXA[b], DA0[b], DA8[b]);
            fclose(fo);
            snprintf(fn1, sizeof fn1, "%s_H0.txt", out); fo = fopen(fn1, "w");
            for (int p = 0; p <= A; p++) { for (int q = 0; q <= A; q++) fprintf(fo, "%.0f ", H0[p][q]); fprintf(fo, "\n"); } fclose(fo);
        }
    }
    return 0;
}
