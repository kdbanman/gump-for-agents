/* rs.c -- ffs2: RESTART splitting on the skin chain of a hull face (second, independent code).
 *
 * Written from reference/oracle.py (neighbourhood, rule), from research/blast/ref-density/rd.c (geometry and
 * bit-sliced stepper, themselves written from the oracle) and from the prose of research/blast/density/README.md
 * (third task, section 2: column A). No code from nzd.c, research/blast/noisy/ or research/blast/ffs/.
 *
 * Vessel: every doubled-coordinate cell p (exactly one odd coordinate) with |x|+|y|+|z| <= R, R odd; the oracle's
 * 12 neighbours; outside the hull is dead; rule B45/S345. Face f = sign vector d_f; depth of p under f =
 * (R - d_f.p)/2; face cells = depth 0. Face 0 = (+,+,+) is watched.
 *
 * Skin chain (column A, depth d): N = cells at depth >= d under face 0 and >= 3 under each of the other seven.
 * Every generation every cell of N is a fresh independent coin, alive with probability P16/65536 where
 * P16 = round(65536 * bias(depth under face 0)); every other cell ("real") is updated by the rule, reading real
 * cells and coins. Only coins with at least one real neighbour are drawn (the others are never read by a real
 * cell; they are left dead). Order per generation: draw coins -> step real cells -> observe. d >= 90: no coins (gump).
 *
 * Life protocol (as rd.c): a lane starts as a soup (real cells alive w.p. 0.35), age 0. Each generation age += 1;
 * a lane-generation is exposure iff age > 200; if any of the 8 faces is empty the life ends (a death of the
 * watched face iff face 0 is empty, alone or tied; counted iff age > 200) and the lane is re-seeded.
 *
 * RESTART (Villen-Altamirano) on top of 512 such "main" lanes, importance = watched face population F:
 * thresholds T_1 > T_2 > ... > T_m >= 1, depth(F) = #{j : F <= T_j}, factors r_j >= 1 (real; a split makes
 * floor(r_j) + Bernoulli(frac r_j) paths, the carrier included). Whenever a path (main lane with age >= 200, or
 * retrial) moves in one generation from depth a to depth b > a, then for j = a+1..b, K_j - 1 retrials of level j
 * are started from its state (real cells; their coins are fresh); a retrial of level j started at depth b > j
 * at once starts retrials of levels j+1..b in the same way. A retrial of level j is killed when its depth falls
 * below j, or when its life ends. At age 200 a main lane is treated as arriving from depth 0. A path at depth a
 * has weight w_a = 1/prod_{i<=a} r_i; a watched-face death reached from depth a scores w_a (the path is not
 * split at the fatal step). Estimator: 1/tau = (sum of scores) / (exposure of the main lanes).
 * With no thresholds this is plain brute force. The main lanes alone are a brute-force run in any case
 * (deaths_main / exposure).
 *
 * Usage:
 *   rs R validate SEED GENS                       gump, lanes 0..2 dumped every generation (for validate.py)
 *   rs R skinval SEED GENS D BIAS                 skin chain, lanes 0..2: the state each step reads, dumped
 *   rs R cointest SEED REPS D BIAS                bias, independence of the coins; real cells untouched
 *   rs R dens SEED GENS                           gump: density by depth under face 0 of the cells at depth >= 3
 *                                                 under the other seven (exposure only), two halves
 *   rs R run SEED GENS REPS D BIAS TLIST RLIST    REPS independent replications of GENS main generations
 *   rs R pilot SEED GENS ROUNDS D BIAS TLIST [RLIST]  adapts r_j (balanced growth) and prints them
 * BIAS: k:p,k:p,...,*:p (depth under face 0; * = every depth not listed); "-" for none.
 * TLIST: T_1,T_2,... descending, or "-" (brute force). RLIST: r_1,r_2,...
 * env RS_NEGCTL=1: one neighbour of axis-0 cells replaced by the edge-sharing coplanar face (negative control).
 * env RS_COIN32=1: coins by 32-bit comparison from the scalar generator (second coin code, for cross-checks).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>

typedef uint64_t u64;
#define W 8
#define LANES (64 * W)
#define MAXC 6000
#define MAXT 100
#define MAXF 256
#define STK 65536

/* ---------- RNG: scalar xoshiro256** and 8 parallel xoshiro256++ streams, seeded by splitmix64 ---------- */
static u64 rs[4], vs[4][8];
static inline u64 rotl(u64 x, int k) { return (x << k) | (x >> (64 - k)); }
static inline u64 rnd(void) {
    u64 r = rotl(rs[1] * 5, 7) * 9, t = rs[1] << 17;
    rs[2] ^= rs[0]; rs[3] ^= rs[1]; rs[1] ^= rs[2]; rs[0] ^= rs[3]; rs[2] ^= t; rs[3] = rotl(rs[3], 45);
    return r;
}
static inline u64 mix64(u64 z) { z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL; z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL; return z ^ (z >> 31); }
static void seedrng(u64 seed, u64 rep) {
    u64 s = mix64(mix64(seed * 0x9e3779b97f4a7c15ULL + 0x1234567ULL) ^ mix64(rep + 0xabcdef12345ULL));
    for (int i = 0; i < 4; i++) { s += 0x9e3779b97f4a7c15ULL; rs[i] = mix64(s); }
    for (int j = 0; j < 8; j++) for (int i = 0; i < 4; i++) { s += 0x9e3779b97f4a7c15ULL; vs[i][j] = mix64(s); }
}
static inline void vnext(u64 *out) {
    for (int i = 0; i < 8; i++) {
        u64 s0 = vs[0][i], s1 = vs[1][i], s2 = vs[2][i], s3 = vs[3][i];
        out[i] = rotl(s0 + s3, 23) + s0;
        u64 t = s1 << 17; s2 ^= s0; s3 ^= s1; s1 ^= s2; s0 ^= s3; s2 ^= t; s3 = rotl(s3, 45);
        vs[0][i] = s0; vs[1][i] = s1; vs[2][i] = s2; vs[3][i] = s3;
    }
}
static inline double u01(void) { return (rnd() >> 11) * 0x1.0p-53; }

/* ---------- geometry (as rd.c) ---------- */
static int R, NC, OFF, DIM;
static int CX[MAXC], CY[MAXC], CZ[MAXC], AX[MAXC];
static int *lut;
static int nbr[MAXC * 12];
static int dep[8][MAXC];
static int face[8][200], nface[8];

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
        if (NC >= MAXC) { fprintf(stderr, "MAXC\n"); exit(2); }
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
    int f = 0;
    for (int s0 = 1; s0 >= -1; s0 -= 2) for (int s1 = 1; s1 >= -1; s1 -= 2) for (int s2 = 1; s2 >= -1; s2 -= 2) {
        nface[f] = 0;
        for (int c = 0; c < NC; c++) {
            int s = s0 * CX[c] + s1 * CY[c] + s2 * CZ[c];
            dep[f][c] = (R - s) / 2;
            if (dep[f][c] == 0) face[f][nface[f]++] = c;
        }
        f++;
    }
}

/* ---------- skin region ---------- */
static int D;                       /* skin depth; >= 90: gump */
static int cls[MAXC];               /* 0 real, 1 coin read by a real cell, 2 coin never read */
static int realc[MAXC], NR, coinc[MAXC], NCO, NRW;
static unsigned P16[MAXC];
static u64 thr32[MAXC];
static double pk[64];
static int coin32;
static void region(const char *bias) {
    for (int k = 0; k < 64; k++) pk[k] = 0.5;
    if (bias && strcmp(bias, "-")) {
        char buf[1024]; strncpy(buf, bias, 1023); buf[1023] = 0; double deep = -1; int set[64] = {0};
        for (char *tok = strtok(buf, ","); tok; tok = strtok(0, ",")) {
            char *colon = strchr(tok, ':'); if (!colon) { fprintf(stderr, "bad bias\n"); exit(2); }
            *colon = 0; double p = atof(colon + 1);
            if (tok[0] == '*') deep = p; else { int k = atoi(tok); pk[k] = p; set[k] = 1; }
        }
        for (int k = 0; k < 64; k++) if (!set[k] && deep >= 0) pk[k] = deep;
    }
    NR = NCO = 0;
    for (int c = 0; c < NC; c++) {
        int inN = dep[0][c] >= D; for (int f = 1; f < 8; f++) if (dep[f][c] < 3) inN = 0;
        cls[c] = inN ? 2 : 0;
    }
    for (int c = 0; c < NC; c++) if (cls[c] == 0) for (int j = 0; j < 12; j++) { int q = nbr[12 * c + j]; if (q < NC && cls[q] == 2) cls[q] = 1; }
    for (int c = 0; c < NC; c++) {
        if (cls[c] == 0) realc[NR++] = c; else if (cls[c] == 1) coinc[NCO++] = c;
        P16[c] = (unsigned)llround(pk[dep[0][c]] * 65536.0);
        thr32[c] = (u64)P16[c] << 16;
    }
    NRW = (NR + 63) / 64;
}

/* ---------- state, coins, step ---------- */
#define FA(a, b, c, s, cy) do { u64 _t = (a) ^ (b); s = _t ^ (c); cy = ((a) & (b)) | (_t & (c)); } while (0)
static void coins(u64 *S) {
    if (coin32) {
        for (int j = 0; j < NCO; j++) { int c = coinc[j]; u64 t = thr32[c];
            for (int w = 0; w < W; w++) { u64 x = 0;
                for (int b = 0; b < 64; b += 2) { u64 r = rnd(); x |= (u64)((r & 0xffffffffULL) < t) << b; x |= (u64)((r >> 32) < t) << (b + 1); }
                S[W * c + w] = x; } }
        return;
    }
    for (int j = 0; j < NCO; j++) {
        int c = coinc[j]; unsigned p = P16[c]; u64 x[8] = {0, 0, 0, 0, 0, 0, 0, 0}, r[8];
        if (p >= 65536) { for (int w = 0; w < 8; w++) x[w] = ~0ULL; }
        else if (p) {
            for (int i = __builtin_ctz(p); i < 16; i++) {
                vnext(r);
                if ((p >> i) & 1) for (int w = 0; w < 8; w++) x[w] |= r[w]; else for (int w = 0; w < 8; w++) x[w] &= r[w];
            }
        }
        memcpy(S + W * c, x, sizeof x);
    }
}
static void stepcells(const u64 *S, u64 *T, const int *cells, int n) {
    for (int j = 0; j < n; j++) {
        int c = cells[j];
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
}
static void step(const u64 *S, u64 *T) { stepcells(S, T, realc, NR); }
typedef struct { u64 *S, *T; } Batch;
static void binit(Batch *b) { b->S = calloc((size_t)W * (NC + 1), 8); b->T = calloc((size_t)W * (NC + 1), 8); }
static void gen(Batch *b) { coins(b->S); step(b->S, b->T); u64 *t = b->S; b->S = b->T; b->T = t; }
static inline int getb(const u64 *S, int c, int l) { return (S[W * c + (l >> 6)] >> (l & 63)) & 1; }
static inline void setb(u64 *S, int c, int l, int v) {
    u64 bit = 1ULL << (l & 63);
    if (v) S[W * c + (l >> 6)] |= bit; else S[W * c + (l >> 6)] &= ~bit;
}
static void lanecount(const u64 *S, const int *cells, int n, int *out) {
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
static void faces(const u64 *S, u64 *emp, u64 *wdead) {
    for (int w = 0; w < W; w++) emp[w] = 0;
    for (int f = 0; f < 8; f++) for (int w = 0; w < W; w++) {
        u64 o = 0; for (int i = 0; i < nface[f]; i++) o |= S[W * face[f][i] + w];
        if (f == 0) wdead[w] = ~o;
        emp[w] |= ~o;
    }
}
static const u64 SOUP = 1503238554ULL; /* round(0.35 * 2^32) */
static void soup(u64 *S, int l) { for (int j = 0; j < NR; j++) setb(S, realc[j], l, (rnd() >> 32) < SOUP); }
static void extract(const u64 *S, int l, u64 *st) {
    int w = l >> 6, b = l & 63; memset(st, 0, 8 * NRW);
    for (int j = 0; j < NR; j++) st[j >> 6] |= ((S[W * realc[j] + w] >> b) & 1ULL) << (j & 63);
}
static void load(u64 *S, int l, const u64 *st) {
    int w = l >> 6, b = l & 63; u64 m = ~(1ULL << b);
    for (int j = 0; j < NR; j++) { u64 *p = S + W * realc[j] + w; *p = (*p & m) | (((st[j >> 6] >> (j & 63)) & 1ULL) << b); }
}
static void dumplane(const u64 *S, int l) {
    for (int c = 0; c < NC; c += 4) { int v = 0; for (int j = 0; j < 4 && c + j < NC; j++) v |= getb(S, c + j, l) << j; putchar("0123456789abcdef"[v]); }
}

/* ---------- importance: the watched population itself, or its forecast LK generations ahead ---------- */
/* Z(x) = watched face population after LK steps of the rule from the real cells x, with the coin cells set,
   at lookahead step i, to a FIXED field ref[i] (one bit per coin cell, the same in every lane and at every
   time, drawn once from a hash at the cell's bias). Z is a deterministic function of the Markov state. Only
   the cells that can reach the face in the steps that remain are updated (depth <= 2 * steps left). */
static int LK, LMIN, LDEP;
static unsigned char *refbit;
static int *lkcell[32], nlk[32];
static u64 *LS, *LT;
static void lookinit(void) {
    refbit = malloc((size_t)(LK > 0 ? LK : 1) * (NCO + 1));
    for (int i = 0; i < LK; i++) for (int j = 0; j < NCO; j++) {
        u64 h = mix64(mix64(0x5eedULL + 1000003ULL * i) ^ (0x9e3779b97f4a7c15ULL * (u64)(coinc[j] + 1)));
        refbit[(size_t)i * NCO + j] = (h >> 48) < P16[coinc[j]];
    }
    for (int i = 0; i < LK; i++) { lkcell[i] = malloc(sizeof(int) * (NR + 1)); nlk[i] = 0;
        int dmax = 2 * (LK - 1 - i); if (dmax > LDEP) dmax = LDEP;
        for (int j = 0; j < NR; j++) if (dep[0][realc[j]] <= dmax) lkcell[i][nlk[i]++] = realc[j]; }
    LS = calloc((size_t)W * (NC + 1), 8); LT = calloc((size_t)W * (NC + 1), 8);
}
static void stepcells(const u64 *S, u64 *T, const int *cells, int n);
static void lanecount(const u64 *S, const int *cells, int n, int *out);
/* Z = min over i = LMIN..LK of the forecast watched population i generations ahead. Real cells deeper than LDEP
   under the watched face are held at their present values during the forecast (both scratch buffers start as
   copies of the state); a cell is updated at forecast step i (1-based) iff its depth <= min(2 (LK - i), LDEP). */
static void importance(const u64 *S, const int *F, int *Z) {
    if (LK == 0) { memcpy(Z, F, sizeof(int) * LANES); return; }
    static int Zi[LANES];
    memcpy(LS, S, (size_t)W * NC * 8);
    if (LDEP < 90) memcpy(LT, S, (size_t)W * NC * 8);
    u64 *rd = LS, *dst = LT;
    for (int i = 0; i < LK; i++) {
        for (int j = 0; j < NCO; j++) { u64 v = refbit[(size_t)i * NCO + j] ? ~0ULL : 0ULL; u64 *q = rd + W * coinc[j]; for (int w = 0; w < W; w++) q[w] = v; }
        stepcells(rd, dst, lkcell[i], nlk[i]);
        if (i + 1 >= LMIN) {
            lanecount(dst, face[0], nface[0], Zi);
            if (i + 1 == LMIN) memcpy(Z, Zi, sizeof(int) * LANES); else for (int l = 0; l < LANES; l++) if (Zi[l] < Z[l]) Z[l] = Zi[l];
        }
        u64 *t = rd; rd = dst; dst = t;
    }
}

/* ---------- RESTART ---------- */
static int m, Tl[MAXT + 2], depthOf[MAXF];
static double rj[MAXT + 2], wt[MAXT + 2];
static int *tl, *tc, *tF, sp; static u64 *tst;
static double Cx[MAXT + 2];        /* down-crossings of level j by all paths */
static double retr[MAXT + 2];      /* retrials started at level j */
static long maxsp;
static void setweights(void) { wt[0] = 1; for (int j = 1; j <= m; j++) wt[j] = wt[j - 1] / rj[j]; }
static void spawn(const u64 *st, int a, int b, int F) {
    for (int j = a + 1; j <= b; j++) {
        Cx[j] += 1;
        int k = (int)floor(rj[j]); double fr = rj[j] - k; if (fr > 0 && u01() < fr) k++;
        if (k <= 1) continue;
        if (sp >= STK) { fprintf(stderr, "task stack overflow\n"); exit(3); }
        tl[sp] = j; tc[sp] = k - 1; tF[sp] = F; memcpy(tst + (size_t)sp * NRW, st, 8 * NRW); sp++;
        retr[j] += k - 1;
        if (sp > maxsp) maxsp = sp;
    }
}

/* ---------- falls: brute-force main lanes with a short history; redraw, replay and fate tests on falls ----------
   rs R falls SEED GENS D BIAS FHI FLO LFATE FREC NRD
   Main lanes: the plain chain, life protocol as `run`. X(t) = real cells after t generations, C(t) = the coins
   drawn at generation t (read by the step X(t) -> X(t+1)), F(t) = watched population of X(t).
   A fall at t: F(t-1) >= FHI and F(t) <= FLO, with age(t) > 200 + KM + 1 (every state used below is exposure).
   For the first NRD falls: REDRAW k (k = 1..KM): 64 copies of X(t-k), k generations with fresh coins; a copy
   reproduces the fall iff F'(t-1) >= FHI and F'(t) <= FLO (no face emptied on the way). REPLAY: 64 independent living
   states (other main lanes at generation t, age > 200) run KM generations with the fall lane's own coins
   C(t-KM..t-1) (the same coin field in all 64 lanes); CONTROL: the same 64 states with fresh coins; SELF (first
   20 falls): X(t-KM) with the recorded coins, which must reproduce F(t-KM+1..t) exactly in all 64 copies.
   Live coins by depth under face 0 at lags 1..KM (C(t-lag)) are printed per fall.
   FATE: every generation t (age > 200 + KM + 1) at which F(t) <= LFATE is a new minimum of F since the lane was
   last at F >= FREC (or born): 64 copies of X(t), fresh coins, until each copy dies (watched face empty, or
   another face) or recovers (F >= FREC), at most 400 generations; the main lane's own outcome (NAT) is reported
   too. "min" = the previous minimum (999 if none): the event is the first passage to <= L for F(t) <= L < min.
   DEATH lines: F over the 40 generations before each counted watched death of a main lane (age > 241). DFALL: the
   death's largest one-generation drop F(s-1) - F(s) in the 25 generations before death, with the real layers'
   populations at lags 0..KM before s, and REDRAW jobs (ids >= 2000000) from X(s-k), k = 1..KM, evaluated at s.
   HIST2: counts of (F(t-1), F(t)) over counted pairs of main generations. */
#define HB 32
#define KM 6
typedef struct { int type, k, fid, Fa, Fb, fresh; u64 *st; int nst; int *Fst; u64 *cn; } Job;
enum { J_REDRAW = 1, J_REPLAY, J_CONTROL, J_SELF, J_FATE };
static Job *jq; static long nj, qh, jcap;
static void pushjob(Job j) { if (nj >= jcap) { jcap = jcap ? 2 * jcap : 1024; jq = realloc(jq, sizeof(Job) * jcap); } jq[nj++] = j; }
static void loadword(u64 *S, int w, const u64 *st) {
    for (int j = 0; j < NR; j++) S[W * realc[j] + w] = ((st[j >> 6] >> (j & 63)) & 1ULL) ? ~0ULL : 0ULL;
}
static int fallsmode(int argc, char **argv) {
    if (argc < 12) { fprintf(stderr, "rs R falls SEED GENS D BIAS FHI FLO LFATE FREC NRD\n"); return 1; }
    seedrng(strtoull(argv[3], 0, 10), 0); long gens = atol(argv[4]); D = atoi(argv[5]); region(argv[6]);
    int FHI = atoi(argv[7]), FLO = atoi(argv[8]), LFATE = atoi(argv[9]), FREC = atoi(argv[10]); long NRD = atol(argv[11]);
    size_t SW = (size_t)W * (NC + 1);
    Batch M, Wk; binit(&M); binit(&Wk);
    u64 *sring = malloc(8 * SW * HB), *cring = malloc(8 * (size_t)W * (NCO + 1) * HB);
    static int hitk[LANES], armed[LANES];
    int ELF = -1, ELAMA = 0;   /* RS_ENTRY=LF,LAMA: a fall = first entry to F <= LF since F was last >= LAMA; a copy reproduces it at lag k iff its F first reaches <= LF at step k */
    if (getenv("RS_ENTRY")) { if (sscanf(getenv("RS_ENTRY"), "%d,%d", &ELF, &ELAMA) != 2) return 2; printf("ENTRY LF %d LAMA %d\n", ELF, ELAMA); }
    static int age[LANES], fresh[LANES], Fh[LANES][64], F[LANES], Fw[LANES], Fp[LANES], npend[LANES], pend[LANES][48], mprev[LANES];
    static double hist2[MAXF][MAXF];
    int kmax = 0; for (int j = 0; j < NCO; j++) if (dep[0][coinc[j]] > kmax) kmax = dep[0][coinc[j]];
    int ncd[64] = {0}; double ecd[64] = {0};
    for (int j = 0; j < NCO; j++) { ncd[dep[0][coinc[j]]]++; ecd[dep[0][coinc[j]]] += P16[coinc[j]] / 65536.0; }
    printf("FALLSETUP R %d NC %d face %d D %d real %d coins-read %d FHI %d FLO %d LFATE %d FREC %d NRD %ld KM %d\n", R, NC, nface[0], D, NR, NCO, FHI, FLO, LFATE, FREC, NRD, KM);
    printf("COINDEPTHS"); for (int k = 0; k <= kmax; k++) if (ncd[k]) printf(" %d:%d:%.3f", k, ncd[k], ecd[k]); printf("\n");
    int ndr = D < 99 ? D : 6; if (ndr > 8) ndr = 8; static int rdep[8][MAXC]; int nrd_[8] = {0}; double uacc[8] = {0}, uexp = 0;
    for (int j = 0; j < NR; j++) { int k = dep[0][realc[j]]; if (k < ndr) rdep[k][nrd_[k]++] = realc[j]; }
    printf("REALDEPTHS"); for (int k = 0; k < ndr; k++) printf(" %d:%d", k, nrd_[k]); printf("\n");
    for (int l = 0; l < LANES; l++) { soup(M.S, l); age[l] = 0; fresh[l] = 1; npend[l] = 0; mprev[l] = 999; }
    long t = 0, nfall = 0, nfate = 0, nrd = 0, ndeathf = 0; double expo = 0, dwatch = 0, dany = 0;
    int wjob[W], wstep[W]; u64 wdone[W], wdead[W]; for (int w = 0; w < W; w++) wjob[w] = -1;
    static Job wj[W];
    int resW[W], resO[W], resR[W], resWQ[W], resRQ[W];
    u64 *stb = malloc(8 * NRW + 8);
    memcpy(sring, M.S, 8 * SW);
    /* RS_FATETILT=k:q,...,*:q : in FATE jobs, copies 32..63 draw every coin from the tilted law (leverage test) */
    static unsigned FQ16[MAXC]; int fatetilt = 0;
    if (getenv("RS_FATETILT")) { double qk[64]; for (int k = 0; k < 64; k++) qk[k] = pk[k];
        char buf[1024]; strncpy(buf, getenv("RS_FATETILT"), 1023); buf[1023] = 0; double deep = -1; int set[64] = {0};
        for (char *tok = strtok(buf, ","); tok; tok = strtok(0, ",")) { char *c = strchr(tok, ':'); if (!c) return 2; *c = 0;
            if (tok[0] == '*') deep = atof(c + 1); else { int k = atoi(tok); qk[k] = atof(c + 1); set[k] = 1; } }
        for (int k = 0; k < 64; k++) if (!set[k] && deep >= 0) qk[k] = deep;
        for (int j = 0; j < NCO; j++) FQ16[coinc[j]] = (unsigned)llround(qk[dep[0][coinc[j]]] * 65536.0);
        fatetilt = 1; printf("FATETILT"); for (int k = 0; k <= R; k++) if (qk[k] != pk[k]) printf(" %d:%.4f->%.4f", k, pk[k], qk[k]); printf("\n"); }
    for (;;) {
        int maindone = t >= gens;
        /* worker: fill idle words, one generation */
        int busy = 0;
        for (int w = 0; w < W; w++) {
            if (wjob[w] < 0 && qh < nj) {
                wj[w] = jq[qh++]; Job *J = &wj[w]; wjob[w] = 1; wstep[w] = 0; wdone[w] = 0; wdead[w] = 0; resW[w] = resO[w] = resR[w] = resWQ[w] = resRQ[w] = 0;
                if (J->type == J_REPLAY || J->type == J_CONTROL) { for (int i = 0; i < 64; i++) load(Wk.S, 64 * w + i, J->st + (size_t)i * NRW); for (int i = 0; i < 64; i++) Fw[64 * w + i] = J->Fst[i]; }
                else { loadword(Wk.S, w, J->st); for (int i = 0; i < 64; i++) Fw[64 * w + i] = J->Fa; }
                for (int i = 0; i < 64; i++) hitk[64 * w + i] = 0;
            }
            if (wjob[w] >= 0) busy++;
        }
        if (busy && (maindone || nj - qh >= W || 1)) {
            coins(Wk.S);
            if (fatetilt) { u64 hm[W]; int anyf = 0;
                for (int w = 0; w < W; w++) { hm[w] = (wjob[w] >= 0 && wj[w].type == J_FATE) ? 0xffffffff00000000ULL : 0; anyf |= hm[w] != 0; }
                if (anyf) for (int j = 0; j < NCO; j++) { int c = coinc[j]; unsigned q = FQ16[c]; u64 xq[8] = {0}, r[8];
                    for (int i = __builtin_ctz(q); i < 16; i++) { vnext(r); if ((q >> i) & 1) for (int w = 0; w < 8; w++) xq[w] |= r[w]; else for (int w = 0; w < 8; w++) xq[w] &= r[w]; }
                    for (int w = 0; w < W; w++) Wk.S[W * c + w] = (Wk.S[W * c + w] & ~hm[w]) | (xq[w] & hm[w]); } }
            for (int w = 0; w < W; w++) if (wjob[w] >= 0) { Job *J = &wj[w];
                if (J->type == J_REPLAY || J->type == J_SELF) for (int j = 0; j < NCO; j++) {
                    int bit = (J->cn[(size_t)wstep[w] * ((NCO + 63) / 64) + (j >> 6)] >> (j & 63)) & 1;
                    Wk.S[W * coinc[j] + w] = bit ? ~0ULL : 0ULL; } }
            step(Wk.S, Wk.T); { u64 *tt = Wk.S; Wk.S = Wk.T; Wk.T = tt; }
            u64 emp[W], wd[W]; faces(Wk.S, emp, wd);
            for (int l = 0; l < LANES; l++) Fp[l] = Fw[l];
            lanecount(Wk.S, face[0], nface[0], Fw);
            for (int w = 0; w < W; w++) {
                if (wjob[w] < 0) continue;
                Job *J = &wj[w]; wstep[w]++;
                if (J->type == J_FATE) {
                    u64 open = ~wdone[w];
                    u64 e = emp[w] & open, ew = e & wd[w];
                    resWQ[w] += __builtin_popcountll(ew >> 32);
                    resW[w] += __builtin_popcountll(ew); resO[w] += __builtin_popcountll(e & ~wd[w]); wdone[w] |= e;
                    u64 rec = 0; for (int i = 0; i < 64; i++) if (((open & ~e) >> i) & 1) if (Fw[64 * w + i] >= FREC) rec |= 1ULL << i;
                    resR[w] += __builtin_popcountll(rec); resRQ[w] += __builtin_popcountll(rec >> 32); wdone[w] |= rec;
                    if (wdone[w] == ~0ULL || wstep[w] >= 400) {
                        printf("FATE %d prev %d now %d min %d watched %d other %d recovered %d open %d gens %d", J->fid, J->Fb, J->Fa, J->fresh, resW[w], resO[w], resR[w], 64 - resW[w] - resO[w] - resR[w], wstep[w]);
                        if (fatetilt) printf(" watchedHI %d recoveredHI %d", resWQ[w], resRQ[w]);
                        printf("\n");
                        free(J->st); wjob[w] = -1;
                    }
                    continue;
                }
                wdead[w] |= emp[w];
                if (ELF >= 0) for (int i = 0; i < 64; i++) { int l = 64 * w + i; if (!hitk[l] && Fw[l] <= ELF) hitk[l] = wstep[w]; }
                int need = J->type == J_REDRAW ? J->k : KM;
                if (J->type == J_SELF) {
                    int ok = 1; for (int i = 0; i < 64; i++) if (Fw[64 * w + i] != J->Fst[wstep[w]]) ok = 0;
                    if (!ok) { printf("SELFFAIL fall %d step %d\n", J->fid, wstep[w]); fflush(stdout); exit(4); }
                }
                if (wstep[w] == need) {
                    int nf = 0, nlow = 0; double fs = 0;
                    for (int i = 0; i < 64; i++) { int l = 64 * w + i; if ((wdead[w] >> i) & 1) continue;
                        if (ELF < 0 ? (Fp[l] >= FHI && Fw[l] <= FLO) : hitk[l] == need) nf++;
                        if (Fw[l] <= J->Fb) nlow++;
                        fs += Fw[l]; }
                    const char *nm[] = {"", "REDRAW", "REPLAY", "CONTROL", "SELF"};
                    printf("%s %d k %d fall %d low %d dead %d meanF %.2f", nm[J->type], J->fid, J->k, nf, nlow, __builtin_popcountll(wdead[w]), fs / 64);
                    if (ELF >= 0 && (J->type == J_CONTROL || J->type == J_REPLAY)) { printf(" firsthit(k:n)");
                        for (int k = 1; k <= KM; k++) { int c = 0; for (int i = 0; i < 64; i++) if (!((wdead[w] >> i) & 1) && hitk[64 * w + i] == k) c++; printf(" %d:%d", k, c); } }
                    printf("\n");
                    if (J->type != J_REPLAY) free(J->st);
                    if (J->type == J_CONTROL) { free(J->Fst); }
                    if (J->type == J_REPLAY) { free(J->cn); }
                    if (J->type == J_SELF) { free(J->cn); free(J->Fst); }
                    wjob[w] = -1;
                }
            }
        }
        if (maindone) { if (qh >= nj) { int any = 0; for (int w = 0; w < W; w++) if (wjob[w] >= 0) any = 1; if (!any) break; } continue; }
        if (nj - qh > 64) continue;          /* let the workers catch up */
        /* main: one generation, with coins and states kept */
        int hs = (int)(t % HB);
        coins(M.S);
        for (int j = 0; j < NCO; j++) memcpy(cring + ((size_t)hs * (NCO + 1) + j) * W, M.S + W * coinc[j], 8 * W);
        step(M.S, M.T); { u64 *tt = M.S; M.S = M.T; M.T = tt; }
        t++;
        int hn = (int)(t % HB);
        memcpy(sring + (size_t)hn * SW, M.S, 8 * SW);
        u64 emp[W], wd[W]; faces(M.S, emp, wd);
        lanecount(M.S, face[0], nface[0], F);
        { u64 cm[W] = {0}; for (int l = 0; l < LANES; l++) if (age[l] + 1 > 200 + KM + 1 && !((emp[l >> 6] >> (l & 63)) & 1)) cm[l >> 6] |= 1ULL << (l & 63);
          for (int w = 0; w < W; w++) uexp += __builtin_popcountll(cm[w]);
          for (int k = 0; k < ndr; k++) for (int i = 0; i < nrd_[k]; i++) for (int w = 0; w < W; w++) uacc[k] += __builtin_popcountll(M.S[W * rdep[k][i] + w] & cm[w]); }
        for (int l = 0; l < LANES; l++) {
            age[l]++; Fh[l][t & 63] = F[l];
            int counted = age[l] > 200; if (counted) expo += 1;
            int dead = (emp[l >> 6] >> (l & 63)) & 1, watched = (wd[l >> 6] >> (l & 63)) & 1;
            if (dead) {
                if (counted) { dany += 1; if (watched) dwatch += 1; }
                for (int i = 0; i < npend[l]; i++) printf("NAT %d %s\n", pend[l][i], watched ? "watched" : "other");
                npend[l] = 0;
                if (counted && watched && age[l] > 241) { printf("DEATH t %ld lane %d age %d F", t, l, age[l]); for (int i = 40; i >= 0; i--) printf(" %d", Fh[l][(t - i) & 63]); printf("\n");
                    /* the death's fall: the largest one-generation drop F(s-1) - F(s), s in [t-25, t-1] (latest on ties); redraw it */
                    long sb = t - 1; for (long s2 = t - 1; s2 >= t - 25; s2--) if (Fh[l][(s2 - 1) & 63] - Fh[l][s2 & 63] > Fh[l][(sb - 1) & 63] - Fh[l][sb & 63]) sb = s2;
                    printf("DCOINS t %ld (lag:depth:live; C(t-lag))", t);
                    for (int lag = 1; lag < HB; lag++) { int cnt[64] = {0}; const u64 *cr = cring + (size_t)((t - lag) % HB) * (NCO + 1) * W;
                        for (int j = 0; j < NCO; j++) cnt[dep[0][coinc[j]]] += (cr[(size_t)j * W + (l >> 6)] >> (l & 63)) & 1;
                        for (int k = 0; k <= kmax; k++) if (ncd[k]) printf(" %d:%d:%d", lag, k, cnt[k]); }
                    printf("\n");
                    int did = (int)(2000000 + ndeathf++);
                    printf("DFALL %d t %ld s %ld prev %d now %d isfall %d pop(lag:depth:live)", did, t, sb, Fh[l][(sb - 1) & 63], Fh[l][sb & 63], Fh[l][(sb - 1) & 63] >= FHI && Fh[l][sb & 63] <= FLO);
                    for (int lag = 0; lag <= KM; lag++) { const u64 *sr = sring + (size_t)((sb - lag) % HB) * SW;
                        for (int k = 0; k < ndr; k++) { int cc = 0; for (int i = 0; i < nrd_[k]; i++) cc += (sr[W * rdep[k][i] + (l >> 6)] >> (l & 63)) & 1; printf(" %d:%d:%d", lag, k, cc); } }
                    printf("\n");
                    for (int k = 1; k <= KM; k++) {
                        Job J = {0}; J.type = J_REDRAW; J.k = k; J.fid = did; J.Fa = Fh[l][(sb - k) & 63]; J.Fb = Fh[l][sb & 63];
                        J.st = malloc(8 * NRW + 8); extract(sring + (size_t)((sb - k) % HB) * SW, l, J.st); pushjob(J);
                    }
                }
                soup(M.S, l); age[l] = 0; fresh[l] = 1; mprev[l] = 999; armed[l] = 0; continue;
            }
            int Fprev = Fh[l][(t - 1) & 63];
            if (age[l] > 201) hist2[Fprev][F[l]] += 1;
            int wasarmed = armed[l];
            if (ELF >= 0) { if (F[l] >= ELAMA) armed[l] = 1; if (F[l] <= ELF) armed[l] = 0; }
            if (F[l] >= FREC) { fresh[l] = 1; mprev[l] = 999; for (int i = 0; i < npend[l]; i++) printf("NAT %d recovered\n", pend[l][i]); npend[l] = 0; }
            if (F[l] < mprev[l] && F[l] <= LFATE) {
                if (age[l] > 200 + KM + 1) {
                    int fid = (int)(1000000 + nfate++);
                    Job J = {0}; J.type = J_FATE; J.fid = fid; J.Fa = F[l]; J.Fb = Fprev; J.fresh = mprev[l];
                    J.st = malloc(8 * NRW + 8); extract(M.S, l, J.st); pushjob(J);
                    if (npend[l] < 48) pend[l][npend[l]++] = fid;
                }
                fresh[l] = 0; mprev[l] = F[l];
            }
            if (age[l] <= 200 + KM + 1) continue;
            int isfall;
            if (ELF < 0) isfall = Fprev >= FHI && F[l] <= FLO;
            else { isfall = wasarmed && F[l] <= ELF; }
            if (isfall) {
                nfall++;
                if (nrd < NRD) {
                    int fid = (int)nrd++;
                    printf("FALL %d t %ld lane %d age %d F", fid, t, l, age[l]); for (int i = 10; i >= 0; i--) printf(" %d", Fh[l][(t - i) & 63]);
                    printf(" coins(lag:depth:live)");
                    for (int lag = 1; lag <= KM; lag++) { int cnt[64] = {0}; const u64 *cr = cring + (size_t)((t - lag) % HB) * (NCO + 1) * W;
                        for (int j = 0; j < NCO; j++) cnt[dep[0][coinc[j]]] += (cr[(size_t)j * W + (l >> 6)] >> (l & 63)) & 1;
                        for (int k = 0; k <= kmax; k++) if (ncd[k]) printf(" %d:%d:%d", lag, k, cnt[k]); }
                    printf(" pop(lag:depth:live)");
                    for (int lag = 0; lag <= KM; lag++) { const u64 *sr = sring + (size_t)((t - lag) % HB) * SW;
                        for (int k = 0; k < ndr; k++) { int cc = 0; for (int i = 0; i < nrd_[k]; i++) cc += (sr[W * rdep[k][i] + (l >> 6)] >> (l & 63)) & 1; printf(" %d:%d:%d", lag, k, cc); } }
                    printf("\n");
                    for (int k = 1; k <= KM; k++) {
                        Job J = {0}; J.type = J_REDRAW; J.k = k; J.fid = fid; J.Fa = Fh[l][(t - k) & 63]; J.Fb = F[l];
                        J.st = malloc(8 * NRW + 8); extract(sring + (size_t)((t - k) % HB) * SW, l, J.st); pushjob(J);
                    }
                    /* the fall lane's coins C(t-KM..t-1), packed per step */
                    int CW = (NCO + 63) / 64; u64 *cn = calloc((size_t)KM * CW, 8);
                    for (int s = 0; s < KM; s++) { const u64 *cr = cring + (size_t)((t - KM + s) % HB) * (NCO + 1) * W;
                        for (int j = 0; j < NCO; j++) if ((cr[(size_t)j * W + (l >> 6)] >> (l & 63)) & 1) cn[(size_t)s * CW + (j >> 6)] |= 1ULL << (j & 63); }
                    Job JR = {0}; JR.type = J_REPLAY; JR.fid = fid; JR.k = KM; JR.Fb = F[l]; JR.cn = cn;
                    JR.st = malloc((size_t)64 * NRW * 8 + 8); JR.Fst = malloc(sizeof(int) * 64);
                    for (int i = 0; i < 64; i++) { int r; do r = (int)(rnd() % LANES); while (r == l || age[r] <= 200 || ((emp[r >> 6] >> (r & 63)) & 1));
                        extract(M.S, r, JR.st + (size_t)i * NRW); JR.Fst[i] = F[r]; }
                    pushjob(JR);
                    Job JC = JR; JC.type = J_CONTROL; JC.cn = NULL; pushjob(JC);
                    if (fid < 20) {
                        Job JS = {0}; JS.type = J_SELF; JS.fid = fid; JS.k = KM; JS.Fa = Fh[l][(t - KM) & 63]; JS.Fb = F[l];
                        JS.cn = malloc((size_t)KM * CW * 8); memcpy(JS.cn, cn, (size_t)KM * CW * 8);
                        JS.Fst = malloc(sizeof(int) * (KM + 1)); for (int s = 0; s <= KM; s++) JS.Fst[s] = Fh[l][(t - KM + s) & 63];
                        JS.st = malloc(8 * NRW + 8); extract(sring + (size_t)((t - KM) % HB) * SW, l, JS.st); pushjob(JS);
                    }
                }
            }
        }
        if (qh > 4096) { memmove(jq, jq + qh, sizeof(Job) * (nj - qh)); nj -= qh; qh = 0; }
    }
    (void)stb;
    printf("FALLSUM gens %ld expo %.0f watched_deaths %.0f any_deaths %.0f lntau_brute %.4f falls %ld (rate per counted lane-generation %.4e) fates %ld\n",
           t, expo, dwatch, dany, dwatch > 0 ? log(expo / dwatch) : 0.0, nfall, nfall / expo, nfate);
    printf("UNCOND live real cells by depth per exposure lane-generation:"); for (int k = 0; k < ndr; k++) printf(" %d:%.4f", k, uacc[k] / uexp); printf("\n");
    printf("HIST2 (Fprev Fnow count)");
    for (int a = 0; a <= nface[0]; a++) for (int b = 0; b <= nface[0]; b++) if (hist2[a][b] > 0) printf(" %d:%d:%.0f", a, b, hist2[a][b]);
    printf("\n");
    return 0;
}
/* ---------- importance sampling by selection among K candidate coin fields (state-dependent, exact weights) ----------
   rs R sel SEED REPS GENS D BIAS G NX K BETA LK WA WB
   Main lanes and starting states x as in `is`. A lineage starts at x; every generation its K lanes hold the same
   state X_t and draw K independent coin fields from the chain's own law (fresh coins in each lane), giving K
   children Y_1..Y_K, i.i.d. from the chain's transition. Potential: G(Y) = exp(-BETA Z(Y)) for a living child, Z the
   watched population forecast LK generations ahead with a fixed reference coin field (`importance`, as RESTART's
   RS_LOOK; LK = 0: Z = F); G = 1 for a child whose life ends at T in [WA, WB] with the watched face empty; G = 0 for
   any other child whose life ends (it can score nothing). One child J is chosen with probability G_J / sum G, copied
   to the lineage's other lanes, and the lineage's weight is multiplied by (sum G / K) / G_J. A lineage ends when the
   chosen child's life ends (scoring its weight if that is a watched death at T in [WA, WB]), when all G vanish, or at
   WB. Estimate: nu_hat = sum_T S_T (1 - nu_any)^-(T-1) / (N (WB - WA + 1)), N = lineages, as in `is`. */
static int selmode(int argc, char **argv) {
    if (argc < 15) { fprintf(stderr, "rs R sel SEED REPS GENS D BIAS G NX K BETA LK WA WB\n"); return 1; }
    u64 seed = strtoull(argv[3], 0, 10); int reps = atoi(argv[4]); long gens = atol(argv[5]); D = atoi(argv[6]);
    region(argv[7]);
    int G = atoi(argv[8]), NX = atoi(argv[9]), K = atoi(argv[10]); double beta = atof(argv[11]);
    LK = atoi(argv[12]); int WA = atoi(argv[13]), WB = atoi(argv[14]);
    if (K < 1 || LANES % K || WB > 250 || WA < 1 || WB < WA) { fprintf(stderr, "bad K or window\n"); return 2; }
    if (NCO == 0) LK = 0;
    LMIN = LK; LDEP = 99; lookinit();
    int NL = LANES / K;
    printf("SELSETUP R %d NC %d face %d D %d real %d coins-read %d seed %llu reps %d gens %ld G %d NX %d K %d beta %.4f lookahead %d score %d..%d lineages/batch %d\n",
           R, NC, nface[0], D, NR, NCO, (unsigned long long)seed, reps, gens, G, NX, K, beta, LK, WA, WB, NL);
    Batch M, Wk; binit(&M); binit(&Wk);
    static int age[LANES], F[LANES], Z[LANES];
    u64 *xst = NULL; long nxq = 0, xcap = 0, xh = 0;
    u64 *stb = malloc(8 * NRW + 8);
    double totS = 0, totN = 0;
    for (int rep = 0; rep < reps; rep++) {
        seedrng(seed, rep);
        for (int l = 0; l < LANES; l++) { soup(M.S, l); age[l] = 0; }
        double expo = 0, dmain = 0, anymain = 0, N = 0, ST[256] = {0}, S2 = 0, smax = 0, nscored = 0, ndeadend = 0, lwsum = 0;
        nxq = 0; xh = 0;
        clock_t t0 = clock();
        long g = 0;
        for (;;) {
            if (nxq - xh >= NL || (g >= gens && nxq > xh)) {
                int nl = (int)(nxq - xh < NL ? nxq - xh : NL);
                static double lw[LANES]; static int on[LANES];
                for (int i = 0; i < NL; i++) {
                    on[i] = i < nl; lw[i] = 0;
                    const u64 *st = i < nl ? xst + (size_t)(xh + i) * NRW : NULL;
                    for (int j = 0; j < K; j++) { int l = i * K + j; if (st) load(Wk.S, l, st); else { memset(stb, 0, 8 * NRW); load(Wk.S, l, stb); } }
                }
                xh += nl; N += nl;
                for (int gg = 0; gg < WB; gg++) {
                    int any = 0; for (int i = 0; i < nl; i++) any |= on[i]; if (!any) break;
                    coins(Wk.S); step(Wk.S, Wk.T); { u64 *tt = Wk.S; Wk.S = Wk.T; Wk.T = tt; }
                    int T = gg + 1;
                    u64 emp[W], wd[W]; faces(Wk.S, emp, wd);
                    lanecount(Wk.S, face[0], nface[0], F);
                    importance(Wk.S, F, Z);
                    for (int i = 0; i < nl; i++) {
                        if (!on[i]) continue;
                        double Gs[64], sum = 0;
                        for (int j = 0; j < K; j++) { int l = i * K + j;
                            int e = (emp[l >> 6] >> (l & 63)) & 1, w = (wd[l >> 6] >> (l & 63)) & 1;
                            Gs[j] = e ? ((w && T >= WA) ? 1.0 : 0.0) : exp(-beta * Z[l]); sum += Gs[j]; }
                        if (sum <= 0) { on[i] = 0; ndeadend += 1; continue; }
                        double u = u01() * sum; int J = 0; while (J < K - 1 && u >= Gs[J]) { u -= Gs[J]; J++; }
                        while (Gs[J] <= 0) J--;          /* guard against rounding at the end of the list */
                        lw[i] += log(sum / K) - log(Gs[J]);
                        int lJ = i * K + J;
                        if ((emp[lJ >> 6] >> (lJ & 63)) & 1) {   /* a watched death at T in [WA, WB] */
                            double v = exp(lw[i]); ST[T] += v; S2 += v * v; if (v > smax) smax = v; nscored += 1; lwsum += lw[i];
                            on[i] = 0; continue;
                        }
                        if (K > 1) { extract(Wk.S, lJ, stb); for (int j = 0; j < K; j++) if (j != J) load(Wk.S, i * K + j, stb); }
                    }
                }
                continue;
            }
            if (g >= gens) break;
            gen(&M); g++;
            u64 emp[W], wd[W]; faces(M.S, emp, wd);
            for (int l = 0; l < LANES; l++) {
                age[l]++; int counted = age[l] > 200; if (counted) expo += 1;
                if ((emp[l >> 6] >> (l & 63)) & 1) { if (counted) { anymain += 1; if ((wd[l >> 6] >> (l & 63)) & 1) dmain += 1; } soup(M.S, l); age[l] = 0; }
            }
            if (g % G == 0) {
                int cand[LANES], nc = 0; for (int l = 0; l < LANES; l++) if (age[l] > 200) cand[nc++] = l;
                if (nc) for (int i = 0; i < NX; i++) {
                    int l = cand[rnd() % nc];
                    if (nxq >= xcap) { xcap = xcap ? 2 * xcap : 4096; xst = realloc(xst, 8 * (size_t)xcap * NRW); }
                    extract(M.S, l, xst + (size_t)nxq * NRW); nxq++;
                }
            }
        }
        double secs = (double)(clock() - t0) / CLOCKS_PER_SEC;
        double nuany = anymain / expo, S = 0, Sraw = 0;
        for (int T = WA; T <= WB; T++) { S += ST[T] * pow(1 - nuany, -(T - 1)); Sraw += ST[T]; }
        double Wn = WB - WA + 1, nu = S / (N * Wn);
        printf("SELREP %d N %.0f lntau %.4f nu %.6e scored %.0f deadend %.0f maxshare %.4f sumW2 %.6e sumW %.6e meanlnW %.3f nuany %.4e main_expo %.0f main_deaths %.0f lntau_brute %.4f secs %.1f\n",
               rep, N, nu > 0 ? -log(nu) : 0.0, nu, nscored, ndeadend, Sraw > 0 ? smax / Sraw : 0.0, S2, Sraw, nscored > 0 ? lwsum / nscored : 0.0, nuany, expo, dmain, dmain > 0 ? log(expo / dmain) : 0.0, secs);
        printf("SELDT rep %d:", rep); for (int T = WA; T <= WB; T++) printf(" %d:%.4e", T, ST[T]); printf("\n");
        fflush(stdout);
        totS += S; totN += N * Wn;
    }
    printf("SELPOOLED lntau %.4f\n", totS > 0 ? -log(totS / totN) : 0.0);
    return 0;
}

/* ---------- importance sampling over the coins of a window (defensive mixture) ----------
   rs R is SEED REPS GENS D BIAS G NX T0 T1 WA WB ALPHA TILT [FHI FLO]
   Main lanes: the plain chain (life protocol as `run`), GENS generations per replication. Every G main generations
   NX lanes with age > 200 (uniform among them, with replacement) are taken as starting states x. Each x is copied
   into the 64 lanes of one worker word. Each copy draws, ONCE, a component: Q (probability ALPHA) or P. The coins of
   the copy's generations g = T0..T1-1 (g = 0 is the first generation from x) are drawn from the TILTED law (coin c
   alive w.p. Q16_c/65536, Q16_c from TILT by depth under face 0) if the copy chose Q, and from the chain's own law
   (P16_c/65536) if it chose P; all other generations use the chain's own law. With C the window's coins and
   L(C) = prod_c (q_c/p_c)^x (1-q_c/1-p_c)^(1-x), the copy's weight is LR = 1/(1 - ALPHA + ALPHA L(C)), the exact
   likelihood ratio of the chain's law to the mixture proposal. A copy runs until its life ends (any face empty)
   or WB generations; it scores LR if its life ends at generation T in [WA, WB] (WA >= T1) with the watched face
   empty. Fall events (F(T-1) >= FHI, F(T) <= FLO, T in [WA, WB], before the life ends) score LR each.
   Estimates: nu_hat = sum_T S_T (1 - nu_any)^-(T-1) / (N (WB - WA + 1)), S_T = summed LR of deaths at T, N =
   copies, nu_any = the main lanes' rate of life ends; fall rate = sum_T SF_T (1 - nu_any)^-T / (N (WB - WA + 1)),
   SF_T = summed LR of falls at T (a copy must be alive at T to fall there). */
static int ismode(int argc, char **argv) {
    if (argc < 16) { fprintf(stderr, "rs R is SEED REPS GENS D BIAS G NX T0 T1 WA WB ALPHA TILT [FHI FLO]\n"); return 1; }
    u64 seed = strtoull(argv[3], 0, 10); int reps = atoi(argv[4]); long gens = atol(argv[5]); D = atoi(argv[6]);
    region(argv[7]);
    int G = atoi(argv[8]), NX = atoi(argv[9]), T0 = atoi(argv[10]), T1 = atoi(argv[11]), WA = atoi(argv[12]), WB = atoi(argv[13]);
    double alpha = atof(argv[14]);
    int FHI = argc > 16 ? atoi(argv[16]) : 999, FLO = argc > 17 ? atoi(argv[17]) : -1;
    if (WA < T1 || WB < WA || WB > 200 || T0 < 0 || T1 < T0) { fprintf(stderr, "need 0 <= T0 <= T1 <= WA <= WB <= 200\n"); return 2; }
    /* tilted biases by depth */
    double qk[64]; for (int k = 0; k < 64; k++) qk[k] = pk[k];
    { char buf[1024]; strncpy(buf, argv[15], 1023); buf[1023] = 0; double deep = -1; int set[64] = {0};
      if (strcmp(buf, "-")) for (char *tok = strtok(buf, ","); tok; tok = strtok(0, ",")) { char *c = strchr(tok, ':'); if (!c) return 2; *c = 0;
          if (tok[0] == '*') deep = atof(c + 1); else { int k = atoi(tok); qk[k] = atof(c + 1); set[k] = 1; } }
      for (int k = 0; k < 64; k++) if (!set[k] && deep >= 0) qk[k] = deep; }
    static unsigned Q16[MAXC]; static double la[MAXC], lb[MAXC];
    /* classes of coin cells with equal (P16, Q16), split into chunks of <= 200 cells (8-bit lane counters) */
    static int ccls[MAXC][2]; int ncl = 0; static int clcell[MAXC]; static int clstart[MAXC + 1]; static double cla[MAXC], clb[MAXC]; static int cln[MAXC];
    for (int j = 0; j < NCO; j++) { int c = coinc[j]; Q16[c] = (unsigned)llround(qk[dep[0][c]] * 65536.0);
        if (Q16[c] == 0 || Q16[c] >= 65536) { fprintf(stderr, "tilt must be in (0,1)\n"); return 2; }
        la[c] = log((double)Q16[c] / P16[c]); lb[c] = log((65536.0 - Q16[c]) / (65536.0 - P16[c])); }
    { int used[MAXC] = {0}, pos = 0;
      for (int j = 0; j < NCO; j++) { if (used[j]) continue; int c = coinc[j]; int cnt = 0;
          clstart[ncl] = pos; cla[ncl] = la[c]; clb[ncl] = lb[c];
          for (int i = j; i < NCO; i++) if (!used[i] && P16[coinc[i]] == P16[c] && Q16[coinc[i]] == Q16[c]) {
              if (cnt == 200) { cln[ncl] = cnt; ncl++; clstart[ncl] = pos; cla[ncl] = la[c]; clb[ncl] = lb[c]; cnt = 0; }
              clcell[pos++] = coinc[i]; used[i] = 1; cnt++; }
          cln[ncl] = cnt; ncl++; }
      clstart[ncl] = pos; }
    (void)ccls;
    printf("ISSETUP R %d NC %d face %d D %d real %d coins-read %d seed %llu reps %d gens %ld G %d NX %d window %d..%d score %d..%d alpha %.4f classes %d FHI %d FLO %d\n",
           R, NC, nface[0], D, NR, NCO, (unsigned long long)seed, reps, gens, G, NX, T0, T1 - 1, WA, WB, alpha, ncl, FHI, FLO);
    printf("TILT"); for (int k = 0; k <= R; k++) if (qk[k] != pk[k]) printf(" %d:%.5f->%.5f", k, pk[k], qk[k]); printf("\n");
    Batch M, Wk; binit(&M); binit(&Wk);
    static int age[LANES], F[LANES], Fprv[LANES];
    u64 *xst = NULL; long nxq = 0, xcap = 0, xh = 0;
    u64 *stb = malloc(8 * NRW + 8);
    double totS = 0, totN = 0;
    for (int rep = 0; rep < reps; rep++) {
        seedrng(seed, rep);
        for (int l = 0; l < LANES; l++) { soup(M.S, l); age[l] = 0; }
        double expo = 0, dmain = 0, anymain = 0, N = 0, ST[256] = {0}, SFT[256] = {0}, SF = 0, nQ = 0, dQ = 0, dP = 0, smax = 0, s2 = 0, nfallraw = 0;
        nxq = 0; xh = 0;
        clock_t t0 = clock();
        long g = 0;
        for (;;) {
            /* worker: run a batch of up to 8 queued starting states */
            if (nxq - xh >= W || (g >= gens && nxq > xh)) {
                int nw = (int)(nxq - xh < W ? nxq - xh : W);
                for (int w = 0; w < nw; w++) { loadword(Wk.S, w, xst + (size_t)(xh + w) * NRW); }
                for (int w = nw; w < W; w++) for (int j = 0; j < NR; j++) Wk.S[W * realc[j] + w] = 0;
                xh += nw;
                u64 Mq[W], alive[W]; static double llr[LANES]; static int Fc[LANES], Fpc[LANES];
                for (int w = 0; w < W; w++) { u64 m = 0; for (int b = 0; b < 64; b++) if (u01() < alpha) m |= 1ULL << b; Mq[w] = w < nw ? m : 0; alive[w] = w < nw ? ~0ULL : 0; }
                for (int l = 0; l < LANES; l++) llr[l] = 0;
                lanecount(Wk.S, face[0], nface[0], Fc);
                for (int w = 0; w < nw; w++) for (int b = 0; b < 64; b++) nQ += (Mq[w] >> b) & 1;
                N += 64.0 * nw;
                for (int gg = 0; gg < WB; gg++) {
                    if (gg >= T0 && gg < T1) {
                        /* mixture coins: P coins for every lane, Q coins merged into the lanes that chose Q */
                        for (int j = 0; j < NCO; j++) {
                            int c = coinc[j]; u64 xp[8] = {0}, xq[8] = {0}, r[8];
                            unsigned p = P16[c], q = Q16[c];
                            for (int i = __builtin_ctz(p); i < 16; i++) { vnext(r); if ((p >> i) & 1) for (int w = 0; w < 8; w++) xp[w] |= r[w]; else for (int w = 0; w < 8; w++) xp[w] &= r[w]; }
                            for (int i = __builtin_ctz(q); i < 16; i++) { vnext(r); if ((q >> i) & 1) for (int w = 0; w < 8; w++) xq[w] |= r[w]; else for (int w = 0; w < 8; w++) xq[w] &= r[w]; }
                            for (int w = 0; w < W; w++) Wk.S[W * c + w] = (xp[w] & ~Mq[w]) | (xq[w] & Mq[w]);
                        }
                        /* log L(C) for every lane (the Q density over the P density of the coins actually drawn) */
                        static int cnt1[LANES];
                        for (int k = 0; k < ncl; k++) {
                            lanecount(Wk.S, clcell + clstart[k], cln[k], cnt1);
                            for (int l = 0; l < LANES; l++) llr[l] += cnt1[l] * cla[k] + (cln[k] - cnt1[l]) * clb[k];
                        }
                    } else coins(Wk.S);
                    step(Wk.S, Wk.T); { u64 *tt = Wk.S; Wk.S = Wk.T; Wk.T = tt; }
                    int T = gg + 1;
                    u64 emp[W], wd[W]; faces(Wk.S, emp, wd);
                    for (int l = 0; l < LANES; l++) Fpc[l] = Fc[l];
                    lanecount(Wk.S, face[0], nface[0], Fc);
                    for (int w = 0; w < nw; w++) {
                        if (!alive[w]) continue;
                        u64 e = emp[w] & alive[w];
                        for (int b = 0; b < 64; b++) {
                            if (!((alive[w] >> b) & 1)) continue;
                            int l = 64 * w + b;
                            double LR = -1;
                            if ((e >> b) & 1) {
                                if (((wd[w] >> b) & 1) && T >= WA) {
                                    LR = 1.0 / (1.0 - alpha + alpha * exp(llr[l]));
                                    ST[T] += LR; s2 += LR * LR; if (LR > smax) smax = LR;
                                    if ((Mq[w] >> b) & 1) dQ += 1; else dP += 1;
                                }
                                continue;
                            }
                            if (T >= WA && Fpc[l] >= FHI && Fc[l] <= FLO) { LR = 1.0 / (1.0 - alpha + alpha * exp(llr[l])); SF += LR; SFT[T] += LR; nfallraw += 1; }
                        }
                        alive[w] &= ~e;
                    }
                }
                continue;
            }
            if (g >= gens) break;
            gen(&M); g++;
            u64 emp[W], wd[W]; faces(M.S, emp, wd);
            lanecount(M.S, face[0], nface[0], F);
            for (int l = 0; l < LANES; l++) {
                age[l]++; int counted = age[l] > 200; if (counted) expo += 1;
                if ((emp[l >> 6] >> (l & 63)) & 1) { if (counted) { anymain += 1; if ((wd[l >> 6] >> (l & 63)) & 1) dmain += 1; } soup(M.S, l); age[l] = 0; }
                Fprv[l] = F[l];
            }
            if (g % G == 0) {
                int cand[LANES], nc = 0; for (int l = 0; l < LANES; l++) if (age[l] > 200) cand[nc++] = l;
                if (nc) for (int i = 0; i < NX; i++) {
                    int l = cand[rnd() % nc];
                    if (nxq >= xcap) { xcap = xcap ? 2 * xcap : 4096; xst = realloc(xst, 8 * (size_t)xcap * NRW); }
                    extract(M.S, l, xst + (size_t)nxq * NRW); nxq++;
                }
            }
        }
        double secs = (double)(clock() - t0) / CLOCKS_PER_SEC;
        double nuany = anymain / expo, S = 0, Sraw = 0;
        for (int T = WA; T <= WB; T++) { S += ST[T] * pow(1 - nuany, -(T - 1)); Sraw += ST[T]; }
        double SFc = 0; for (int T = WA; T <= WB; T++) SFc += SFT[T] * pow(1 - nuany, -T);
        double Wn = WB - WA + 1, nu = S / (N * Wn), fr = SFc / (N * Wn);
        printf("ISREP %d N %.0f lntau %.4f nu %.6e falls_rate %.6e fallsraw %.0f deathsQ %.0f deathsP %.0f maxshare %.4f sumLR2 %.6e sumLR %.6e nuany %.4e main_expo %.0f main_deaths %.0f lntau_brute %.4f secs %.1f nQ %.0f\n",
               rep, N, nu > 0 ? -log(nu) : 0.0, nu, fr, nfallraw, dQ, dP, Sraw > 0 ? smax / Sraw : 0.0, s2, Sraw, nuany, expo, dmain, dmain > 0 ? log(expo / dmain) : 0.0, secs, nQ);
        printf("ISDT rep %d:", rep); for (int T = WA; T <= WB; T++) printf(" %d:%.4e", T, ST[T]); printf("\n");
        fflush(stdout);
        totS += S; totN += N * Wn;
    }
    printf("ISPOOLED lntau %.4f\n", totS > 0 ? -log(totS / totN) : 0.0);
    (void)stb; (void)Fprv;
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "see header\n"); return 1; }
    R = atoi(argv[1]); const char *mode = argv[2];
    geometry(getenv("RS_NEGCTL") != NULL);
    coin32 = getenv("RS_COIN32") != NULL;
    if (!strcmp(mode, "validate")) {
        D = 99; region("-");
        seedrng(strtoull(argv[3], 0, 10), 0); int gens = atoi(argv[4]);
        Batch B; binit(&B);
        for (int l = 0; l < LANES; l++) soup(B.S, l);
        printf("NC %d\n", NC);
        for (int c = 0; c < NC; c++) printf("C %d %d %d 0 0\n", CX[c], CY[c], CZ[c]);
        int F[LANES]; u64 emp[W], wd[W];
        for (int g = 0; g <= gens; g++) {
            if (g) gen(&B);
            lanecount(B.S, face[0], nface[0], F);
            for (int l = 0; l < 3; l++) {
                printf("G %d %d %d ", g, l, F[l]);
                for (int f = 0; f < 8; f++) { int e = 1; for (int i = 0; i < nface[f]; i++) if (getb(B.S, face[f][i], l)) { e = 0; break; } putchar('0' + e); }
                putchar(' '); dumplane(B.S, l); putchar('\n');
            }
        }
        (void)emp; (void)wd;
        return 0;
    }
    if (!strcmp(mode, "skinval")) {
        seedrng(strtoull(argv[3], 0, 10), 0); int gens = atoi(argv[4]); D = atoi(argv[5]); region(argv[6]);
        Batch B; binit(&B);
        for (int l = 0; l < LANES; l++) soup(B.S, l);
        printf("NC %d\n", NC);
        for (int c = 0; c < NC; c++) printf("C %d %d %d %d %u\n", CX[c], CY[c], CZ[c], cls[c], P16[c]);
        int F[LANES];
        for (int g = 0; g <= gens; g++) {
            coins(B.S);                                   /* the state the step reads */
            lanecount(B.S, face[0], nface[0], F);
            for (int l = 0; l < 3; l++) { printf("G %d %d %d ", g, l, F[l]);
                for (int f = 0; f < 8; f++) { int e = 1; for (int i = 0; i < nface[f]; i++) if (getb(B.S, face[f][i], l)) { e = 0; break; } putchar('0' + e); }
                putchar(' '); dumplane(B.S, l); putchar('\n'); }
            step(B.S, B.T); u64 *t = B.S; B.S = B.T; B.T = t;
            /* the coin cells of the new S hold stale words; wipe them so that a missing redraw would show */
            for (int j = 0; j < NCO; j++) memset(B.S + W * coinc[j], 0xff, 8 * W);
        }
        return 0;
    }
    if (!strcmp(mode, "cointest")) {
        seedrng(strtoull(argv[3], 0, 10), 0); int reps = atoi(argv[4]); D = atoi(argv[5]); region(argv[6]);
        Batch B; binit(&B);
        u64 *pre = malloc(sizeof(u64) * W * (NC + 1));
        double n[64] = {0}, a[64] = {0}, outside = 0, pn = 0, p11 = 0, p1a = 0, p1b = 0, ln_ = 0, l11 = 0, l1a = 0, l1b = 0, tn = 0, t11 = 0, t1a = 0, t1b = 0;
        for (int r = 0; r < reps; r++) {
            for (int c = 0; c < NC; c++) for (int w = 0; w < W; w++) B.S[W * c + w] = (r & 1) ? 0x5555555555555555ULL : ~0ULL;
            memcpy(pre, B.S, sizeof(u64) * W * (NC + 1));
            coins(B.S);
            for (int c = 0; c < NC; c++) if (cls[c] != 1) for (int w = 0; w < W; w++) if (B.S[W * c + w] != pre[W * c + w]) outside += 1;
            for (int j = 0; j < NCO; j++) { int c = coinc[j], k = dep[0][c]; n[k] += LANES; for (int w = 0; w < W; w++) a[k] += __builtin_popcountll(B.S[W * c + w]); }
            /* covariances about each cell's own bias q = P16/65536: sum of (x - qx)(y - qy) */
#define COV(x, y, qx, qy) (__builtin_popcountll((x) & (y)) - (qy) * __builtin_popcountll(x) - (qx) * __builtin_popcountll(y) + 64 * (qx) * (qy))
            for (int j = 0; j + 1 < NCO; j++) for (int w = 0; w < W; w++) { u64 x = B.S[W * coinc[j] + w], y = B.S[W * coinc[j + 1] + w]; double qx = P16[coinc[j]] / 65536.0, qy = P16[coinc[j + 1]] / 65536.0; pn += 64; p11 += COV(x, y, qx, qy); }
            for (int j = 0; j < NCO; j++) for (int w = 0; w < W; w++) { u64 x = B.S[W * coinc[j] + w], y = (x >> 1) | (B.S[W * coinc[j] + (w + 1) % W] << 63); double q = P16[coinc[j]] / 65536.0; ln_ += 64; l11 += COV(x, y, q, q); }
            memcpy(pre, B.S, sizeof(u64) * W * (NC + 1));
            coins(B.S);
            for (int j = 0; j < NCO; j++) for (int w = 0; w < W; w++) { u64 x = pre[W * coinc[j] + w], y = B.S[W * coinc[j] + w]; double q = P16[coinc[j]] / 65536.0; tn += 64; t11 += COV(x, y, q, q); }
        }
        printf("COINTEST R %d D %d NC %d real %d coins-read %d coins-unread %d reps %d coin32 %d: words changed outside the read coins: %.0f\n", R, D, NC, NR, NCO, NC - NR - NCO, reps, coin32, outside);
        for (int k = 0; k < 64; k++) if (n[k] > 0) { double p = pk[k], q = (double)llround(p * 65536.0) / 65536.0, f = a[k] / n[k], s = sqrt(p * (1 - p) / n[k]);
            printf("COINTEST depth %d bias %.5f (P16/65536 %.6f) n %.0f freq %.6f z %+.2f; against bias+0.002: z %+.1f\n", k, p, q, n[k], f, (f - q) / s, (f - q - 0.002) / s); }
        double cv;
        cv = p11 / pn; printf("COINTEST covariance (about each cell's bias), consecutive coin cells, same lane: %+.2e (z %+.2f)\n", cv, cv / (0.2433 / sqrt(pn)));
        cv = l11 / ln_; printf("COINTEST covariance, adjacent lanes, same cell: %+.2e (z %+.2f)\n", cv, cv / (0.2433 / sqrt(ln_)));
        cv = t11 / tn; printf("COINTEST covariance, one cell in two successive draws: %+.2e (z %+.2f)\n", cv, cv / (0.2433 / sqrt(tn)));
        (void)p1a; (void)p1b; (void)l1a; (void)l1b; (void)t1a; (void)t1b;
        return 0;
    }
    if (!strcmp(mode, "dens")) {
        D = 99; region("-");
        seedrng(strtoull(argv[3], 0, 10), 0); long gens = atol(argv[4]);
        Batch B; binit(&B);
        static int age[LANES]; int ncore[64] = {0}; static int core[64][MAXC];
        for (int c = 0; c < NC; c++) { int ok = 1; for (int f = 1; f < 8; f++) if (dep[f][c] < 3) ok = 0; if (ok) core[dep[0][c]][ncore[dep[0][c]]++] = c; }
        for (int l = 0; l < LANES; l++) { soup(B.S, l); age[l] = 0; }
        double acc[2][64] = {{0}}, expo[2] = {0}, deaths = 0, any = 0, fsum = 0;
        for (long g = 1; g <= gens; g++) {
            gen(&B);
            u64 cnt[W], emp[W], wd[W]; for (int w = 0; w < W; w++) cnt[w] = 0;
            for (int l = 0; l < LANES; l++) { age[l]++; if (age[l] > 200) cnt[l >> 6] |= 1ULL << (l & 63); }
            faces(B.S, emp, wd);
            int h = g > gens / 2;
            for (int w = 0; w < W; w++) { expo[h] += __builtin_popcountll(cnt[w]); deaths += __builtin_popcountll(wd[w] & cnt[w]); any += __builtin_popcountll(emp[w] & cnt[w]); }
            for (int k = 0; k <= R; k++) for (int i = 0; i < ncore[k]; i++) for (int w = 0; w < W; w++) acc[h][k] += __builtin_popcountll(B.S[W * core[k][i] + w] & cnt[w]);
            for (int i = 0; i < nface[0]; i++) for (int w = 0; w < W; w++) fsum += __builtin_popcountll(B.S[W * face[0][i] + w] & cnt[w]);
            for (int l = 0; l < LANES; l++) if ((emp[l >> 6] >> (l & 63)) & 1) { soup(B.S, l); age[l] = 0; }
        }
        printf("DENSRUN R %d NC %d face %d seed %s gens %ld expo %.0f deaths %.0f any %.0f facemean %.4f\n", R, NC, nface[0], argv[3], gens, expo[0] + expo[1], deaths, any, fsum / (expo[0] + expo[1]));
        for (int k = 0; k <= R; k++) if (ncore[k]) printf("DENS %d n %d first %.5f second %.5f all %.5f\n", k, ncore[k], acc[0][k] / (expo[0] * ncore[k]), acc[1][k] / (expo[1] * ncore[k]), (acc[0][k] + acc[1][k]) / ((expo[0] + expo[1]) * ncore[k]));
        return 0;
    }
    if (!strcmp(mode, "diverge")) {
        /* rs R diverge SEED ROUNDS D BIAS: how fast do copies of one state separate? Every 40 generations lane 64w
           is copied into lanes 64w+1..64w+63 (real cells; coins are fresh); for k = 1..30 the variance of the
           watched population F among the 64 copies, averaged over the 8 families and the rounds, over the
           variance of F among unrelated lanes (lanes 64w of different words and rounds, same k). */
        seedrng(strtoull(argv[3], 0, 10), 0); int rounds = atoi(argv[4]); D = atoi(argv[5]); region(argv[6]);
        Batch B; binit(&B); int F[LANES]; u64 *st = malloc(8 * NRW + 8);
        for (int l = 0; l < LANES; l++) soup(B.S, l);
        for (int g = 0; g < 400; g++) gen(&B);
        double vin[31] = {0}, s1[31] = {0}, s2[31] = {0}, nn[31] = {0}, dead = 0;
        for (int r = 0; r < rounds; r++) {
            for (int w = 0; w < W; w++) { extract(B.S, 64 * w, st); for (int l = 1; l < 64; l++) load(B.S, 64 * w + l, st); }
            for (int k = 1; k <= 30; k++) {
                gen(&B); lanecount(B.S, face[0], nface[0], F);
                for (int w = 0; w < W; w++) { double a = 0, q = 0; for (int l = 0; l < 64; l++) { a += F[64 * w + l]; q += (double)F[64 * w + l] * F[64 * w + l]; }
                    vin[k] += (q - a * a / 64) / 63; s1[k] += F[64 * w]; s2[k] += (double)F[64 * w] * F[64 * w]; nn[k] += 1; if (F[64 * w] == 0) dead += 1; }
            }
            for (int g = 0; g < 10; g++) gen(&B);
        }
        printf("DIVERGE R %d D %d face %d coins-read %d rounds %d (a base lane was dead at %.0f samples)\n", R, D, nface[0], NCO, rounds, dead);
        for (int k = 1; k <= 30; k++) { double vt = s2[k] / nn[k] - (s1[k] / nn[k]) * (s1[k] / nn[k]); printf("DIVERGE k %d var_among_copies %.3f var_unrelated %.3f ratio %.3f\n", k, vin[k] / nn[k], vt, vin[k] / nn[k] / vt); }
        return 0;
    }
    if (!strcmp(mode, "falls")) return fallsmode(argc, argv);
    if (!strcmp(mode, "is")) return ismode(argc, argv);
    if (!strcmp(mode, "sel")) return selmode(argc, argv);
    int pilot = !strcmp(mode, "pilot");
    if (strcmp(mode, "run") && !pilot) { fprintf(stderr, "unknown mode\n"); return 1; }
    if (argc < 9) { fprintf(stderr, "see header\n"); return 1; }
    u64 seed = strtoull(argv[3], 0, 10); long gens = atol(argv[4]); int reps = atoi(argv[5]); D = atoi(argv[6]);
    region(argv[7]);
    m = 0;
    if (strcmp(argv[8], "-")) { char buf[2048]; strncpy(buf, argv[8], 2047); buf[2047] = 0; for (char *tok = strtok(buf, ","); tok; tok = strtok(0, ",")) { if (m >= MAXT) return 2; Tl[++m] = atoi(tok); } }
    for (int j = 1; j <= m; j++) rj[j] = 1;
    if (argc > 9) { char buf[4096]; strncpy(buf, argv[9], 4095); buf[4095] = 0; int j = 0; for (char *tok = strtok(buf, ","); tok; tok = strtok(0, ",")) { if (++j > m) break; rj[j] = atof(tok); if (rj[j] < 1) rj[j] = 1; } }
    for (int j = 2; j <= m; j++) if (Tl[j] >= Tl[j - 1]) { fprintf(stderr, "thresholds must descend\n"); return 2; }
    if (m && Tl[m] < 0) { fprintf(stderr, "T_m >= 0\n"); return 2; }
    for (int F = 0; F < MAXF; F++) { int dd = 0; for (int j = 1; j <= m; j++) if (F <= Tl[j]) dd = j; depthOf[F] = dd; }
    LK = getenv("RS_LOOK") ? atoi(getenv("RS_LOOK")) : 0; if (LK > 30) return 2; if (NCO == 0) LK = 0;
    LMIN = getenv("RS_LMIN") ? atoi(getenv("RS_LMIN")) : LK; if (LMIN < 1 || LMIN > LK) LMIN = LK;
    LDEP = getenv("RS_LDEP") ? atoi(getenv("RS_LDEP")) : 99;
    lookinit();
    setweights();
    tl = malloc(sizeof(int) * STK); tc = malloc(sizeof(int) * STK); tF = malloc(sizeof(int) * STK); tst = malloc((size_t)STK * NRW * 8);
    Batch M, Wk; binit(&M); binit(&Wk);
    printf("SETUP R %d NC %d face %d D %d real %d coins-read %d coins-unread %d seed %llu gens %ld reps %d coin32 %d lookahead %d lmin %d ldep %d\n", R, NC, nface[0], D, NR, NCO, NC - NR - NCO, (unsigned long long)seed, gens, reps, coin32, LK, LMIN, LDEP);
    printf("BIAS"); for (int k = 0; k <= R; k++) printf(" %d:%.5f", k, pk[k]); printf("\n");
    static int age[LANES], dcur[LANES], F[LANES], Z[LANES], wlvl[LANES], wdep[LANES];
    u64 *stbuf = malloc(8 * NRW + 8);
    const int LOW = 256, MINACT = 96;
    double totscore = 0, totexpo = 0;
    for (int rep = 0; rep < reps; rep++) {
        seedrng(seed, rep);
        if (!pilot || rep == 0) for (int l = 0; l < LANES; l++) { soup(M.S, l); age[l] = 0; dcur[l] = 0; }
        for (int l = 0; l < LANES; l++) wlvl[l] = 0;
        sp = 0; maxsp = 0; int nact = 0;
        double expo = 0, score = 0, dmain = 0, dwork = 0, anymain = 0, wgens = 0, wlg = 0, loads = 0, cutw = 0;
        double hist[MAXF] = {0}, whist[MAXF] = {0}, zhist[MAXF] = {0}, dfrom[MAXT + 2] = {0};
        for (int j = 0; j <= m + 1; j++) { Cx[j] = 0; retr[j] = 0; }
        clock_t t0 = clock();
        long g = 0;
        for (;;) {
            /* fill free worker lanes from the stack (LIFO) */
            if (sp > 0) for (int l = 0; l < LANES && sp > 0; l++) {
                if (wlvl[l]) continue;
                int j = sp - 1, lv = tl[j], Fs = tF[j];
                memcpy(stbuf, tst + (size_t)j * NRW, 8 * NRW);
                if (--tc[j] == 0) sp--;
                load(Wk.S, l, stbuf); loads += 1;
                wlvl[l] = lv; nact++;
                int b = depthOf[Fs];
                if (b > lv) spawn(stbuf, lv, b, Fs);
                wdep[l] = b;
            }
            int maindone = g >= gens;
            if (nact > 0 && (nact >= MINACT || sp >= LOW || maindone)) {
                gen(&Wk); wgens += 1;
                u64 emp[W], wd[W]; faces(Wk.S, emp, wd);
                lanecount(Wk.S, face[0], nface[0], F);
                importance(Wk.S, F, Z);
                for (int l = 0; l < LANES; l++) {
                    if (!wlvl[l]) continue;
                    wlg += 1;
                    if ((emp[l >> 6] >> (l & 63)) & 1) {
                        if ((wd[l >> 6] >> (l & 63)) & 1) { score += wt[wdep[l]]; dwork += 1; dfrom[wdep[l]] += 1; } else cutw += 1;
                        wlvl[l] = 0; nact--; continue;
                    }
                    int b = depthOf[Z[l]];
                    if (b < wlvl[l]) { wlvl[l] = 0; nact--; continue; }
                    whist[F[l]] += wt[b < wdep[l] ? b : wdep[l]];   /* at a down-crossing the carrier stands for all its copies */
                    if (b > wdep[l]) { extract(Wk.S, l, stbuf); spawn(stbuf, wdep[l], b, Z[l]); }
                    wdep[l] = b;
                }
            }
            if (!maindone && sp < LOW) {
                gen(&M); g++;
                u64 emp[W], wd[W]; faces(M.S, emp, wd);
                lanecount(M.S, face[0], nface[0], F);
                importance(M.S, F, Z);
                for (int l = 0; l < LANES; l++) {
                    age[l]++;
                    int counted = age[l] > 200;
                    if (counted) expo += 1;
                    if ((emp[l >> 6] >> (l & 63)) & 1) {
                        if (counted) { anymain += 1; if ((wd[l >> 6] >> (l & 63)) & 1) { score += wt[dcur[l]]; dmain += 1; dfrom[dcur[l]] += 1; } }
                        soup(M.S, l); age[l] = 0; dcur[l] = 0; continue;
                    }
                    if (age[l] < 200) continue;
                    if (age[l] == 200) dcur[l] = 0;
                    int b = depthOf[Z[l]];
                    if (counted) { hist[F[l]] += 1; whist[F[l]] += wt[b < dcur[l] ? b : dcur[l]]; zhist[Z[l]] += 1; }
                    if (b > dcur[l]) { extract(M.S, l, stbuf); spawn(stbuf, dcur[l], b, Z[l]); }
                    dcur[l] = b;
                }
            }
            if (maindone && sp == 0 && nact == 0) break;
        }
        double secs = (double)(clock() - t0) / CLOCKS_PER_SEC;
        double nu = score / expo;
        printf("REP %d expo %.0f score %.9e lntau %.4f deaths_main %.0f lntau_brute %.4f any_main %.0f deaths_work %.0f cut_work %.0f wgens %.0f worker_lanegens %.0f loads %.0f maxstack %ld secs %.1f\n",
               rep, expo, score, score > 0 ? -log(nu) : 0.0, dmain, dmain > 0 ? log(expo / dmain) : 0.0, anymain, dwork, cutw, wgens, wlg, loads, maxsp, secs);
        if (m) { printf("LEVELS rep %d:", rep); for (int j = 1; j <= m; j++) printf(" %d:%.0f", Tl[j], Cx[j]); printf("\n"); }
        if (m) { printf("DFROM rep %d (deaths by depth before the fatal step: count, share of the score):", rep); for (int j = 0; j <= m; j++) if (dfrom[j] > 0) printf(" %d:%.0f:%.4f", j, dfrom[j], dfrom[j] * wt[j] / score); printf("\n"); }
        if (getenv("RS_HIST")) { printf("ZHIST rep %d:", rep); for (int f = 0; f <= nface[0]; f++) printf(" %.0f", zhist[f]); printf("\n"); }
        if (getenv("RS_HIST")) { printf("HIST rep %d:", rep); for (int f = 0; f <= nface[0]; f++) printf(" %.0f", hist[f]); printf("\nWHIST rep %d:", rep); for (int f = 0; f <= nface[0]; f++) printf(" %.6e", whist[f]); printf("\n"); }
        fflush(stdout);
        totscore += score; totexpo += expo;
        if (pilot && m) {
            /* balanced growth: r_j = n_j / n_{j+1}, n_j = stationary rate of down-crossings of T_j, n_{m+1} = death rate */
            double nrate[MAXT + 3]; const double CMIN = 150;
            for (int j = 1; j <= m; j++) nrate[j] = Cx[j] * wt[j - 1] / expo;
            nrate[m + 1] = score / expo;
            for (int j = 1; j <= m; j++) {
                double cnext = j < m ? Cx[j + 1] : dmain + dwork;
                if (Cx[j] >= CMIN && cnext >= CMIN) { double r = nrate[j] / nrate[j + 1]; rj[j] = r < 1 ? 1 : r; }
            }
            setweights();
            printf("PILOT round %d T", rep); for (int j = 1; j <= m; j++) printf("%s%d", j > 1 ? "," : " ", Tl[j]);
            printf(" r"); for (int j = 1; j <= m; j++) printf("%s%.3f", j > 1 ? "," : " ", rj[j]); printf("\n"); fflush(stdout);
        }
    }
    if (!pilot) printf("POOLED expo %.0f score %.9e lntau %.4f\n", totexpo, totscore, totscore > 0 ? -log(totscore / totexpo) : 0.0);
    return 0;
}
