/* gamecup.c: the engine of gamec.c in INTEGER arithmetic with upward rounding (generated from gamec.c by a mechanical
 * translation, double -> int64 with upward rounding; same walk, same caches).  A number v in [0, 1] is carried as an int64
 * V >= v * 2^28; p = a(s,k) and q = 1 - a(s,k) are given as ceil(p 2^28), ceil(q 2^28); every product of two
 * carried numbers is rounded UP after the shift; sums are exact (__int128 accumulators where more than two terms
 * are added); the max over actions is exact; values above 2^28 are cut to 2^28.  Every operation is monotone and
 * maps upper bounds to upper bounds, so the output bounds the true one-step value from above (as gameup.py).
 *
 *   V'(x) = max over (left action aL, right action aR) of  sum_y P_{aL,aR}(x -> y) V(y),
 *   P(x -> y) = prod over cells i of a(x_i, k_i)^{y_i} (1 - a(x_i, k_i))^{1 - y_i},  k_i = in-segment count + increment
 *   of the action on that cell (exposed cells only).
 *
 * Layout: V is indexed by the natural code x = sum_i x_i 2^i.  Internally V is permuted to Vp[c], c = (left exposed
 * bits) | (right exposed bits) << nL | (interior bits) << (nL + nR).  The interior cells are summed out one at a
 * time from the highest bit; states x are visited in the order of the vector of (state, count) codes of their
 * interior cells, so that each partial sum is computed once for all x that share it (a depth-first walk of the
 * prefix tree).  At a leaf W[yR][yL] is shared by the x's there; for each x the max over actions is the bilinear
 * form  max_{aR, aL} sum_{yR, yL} Rvec[aR][yR] W[yR][yL] Lvec[aL][yL].  States whose full code vector (interior, right,
 * left) equals the previous one's get the previous value (the transition law depends on x only through it).
 *
 *   cc -O3 -march=native -shared -fPIC -o gamecup.so gamecup.c
 */
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef struct { uint64_t k1, k2; int64_t x; } item;

static int cmp(const void *a, const void *b) {
    const item *p = a, *q = b;
    if (p->k1 != q->k1) return p->k1 < q->k1 ? -1 : 1;
    if (p->k2 != q->k2) return p->k2 < q->k2 ? -1 : 1;
    return p->x < q->x ? -1 : (p->x > q->x);
}

static int n, nL, nR, nI, nAL, nAR;
static const int *Lc, *Rc, *Ic, *inn, *incL, *incR;
static const int64_t *tabP, *tabQ;
#define SH 28
#define ONE ((int64_t)1 << SH)
static inline int64_t up(__int128 v) { return (int64_t)((v + (ONE - 1)) >> SH); }
static int64_t **buf;
static item *its;
static unsigned char *codes;   /* codes[x * n + i] = 7 * x_i + k_i (in-segment count) */
static int64_t *Vout;
static int64_t *Lvec, *Rvec, *T1;

static uint64_t pow14L;
static void leaf(int64_t lo, int64_t hi) {
    const int64_t *W = buf[nI];
    int SL = 1 << nL, SR = 1 << nR;
    uint64_t prevk2 = ~(uint64_t)0, prevR = ~(uint64_t)0; int64_t prevv = 0;
    for (int64_t t = lo; t < hi; t++) {
        int64_t x = its[t].x;
        if (its[t].k2 == prevk2) { Vout[x] = prevv; continue; }
        const unsigned char *cx = codes + x * n;
        for (int a = 0; a < nAL; a++) {
            int64_t *v = Lvec + a * SL;
            for (int y = 0; y < SL; y++) v[y] = ONE;
            for (int j = 0; j < nL; j++) {
                int c = cx[Lc[j]] + incL[a * nL + j]; int64_t p = tabP[c], q = tabQ[c];
                for (int y = 0; y < SL; y++) v[y] = up((__int128)v[y] * (((y >> j) & 1) ? p : q));
            }
        }
        uint64_t rk = its[t].k2 / pow14L;          /* the right exposed cells' codes */
        if (rk != prevR) {
            for (int a = 0; a < nAR; a++) {
                int64_t *v = Rvec + a * SR;
                for (int y = 0; y < SR; y++) v[y] = ONE;
                for (int j = 0; j < nR; j++) {
                    int c = cx[Rc[j]] + incR[a * nR + j]; int64_t p = tabP[c], q = tabQ[c];
                    for (int y = 0; y < SR; y++) v[y] = up((__int128)v[y] * (((y >> j) & 1) ? p : q));
                }
            }
            /* T1[aR][yL] = sum_yR Rvec[aR][yR] W[yL + (yR << nL)] */
            for (int a = 0; a < nAR; a++) {
                int64_t *t1 = T1 + a * SL;
                for (int y = 0; y < SL; y++) {
                    __int128 acc = 0;
                    for (int yr = 0; yr < SR; yr++) acc += (__int128)Rvec[a * SR + yr] * W[(yr << nL) + y];
                    t1[y] = up(acc);
                }
            }
            prevR = rk;
        }
        int64_t best = 0;
        for (int ar = 0; ar < nAR; ar++)
            for (int al = 0; al < nAL; al++) {
                __int128 acc = 0; const int64_t *t1 = T1 + ar * SL, *l = Lvec + al * SL;
                for (int y = 0; y < SL; y++) acc += (__int128)t1[y] * l[y];
                int64_t v = up(acc);
                if (v > best) best = v;
            }
        if (best > ONE) best = ONE;
        Vout[x] = best; prevk2 = its[t].k2; prevv = best;
    }
}

/* level l: buf[l] holds the partial sum over interior cells nI-1 .. nI-l; items lo..hi share those cells' codes */
static void walk(int l, int64_t lo, int64_t hi) {
    if (l == nI) { leaf(lo, hi); return; }
    int cell = Ic[nI - 1 - l];
    int64_t half = (int64_t)1 << (n - l - 1);
    int64_t t = lo;
    while (t < hi) {
        int c = codes[its[t].x * n + cell];
        int64_t u = t;
        while (u < hi && codes[its[u].x * n + cell] == c) u++;
        int64_t p = tabP[c], q = tabQ[c];
        const int64_t *s = buf[l]; int64_t *d = buf[l + 1];
        for (int64_t j = 0; j < half; j++) d[j] = up((__int128)q * s[j] + (__int128)p * s[j + half]);
        walk(l + 1, t, u);
        t = u;
    }
}

/* P14[7 s + k] = ceil(a(s,k) 2^28), Q14 = ceil((1 - a(s,k)) 2^28); increments never push k above 6 */
int step(int n_, int nL_, int nR_, int nI_, const int *Lc_, const int *Rc_, const int *Ic_, const int *inn_,
         int nAL_, const int *incL_, int nAR_, const int *incR_, const int64_t *P14, const int64_t *Q14,
         const int64_t *V, int64_t *Vo) {
    n = n_; nL = nL_; nR = nR_; nI = nI_; Lc = Lc_; Rc = Rc_; Ic = Ic_; inn = inn_;
    nAL = nAL_; incL = incL_; nAR = nAR_; incR = incR_; tabP = P14; tabQ = Q14; Vout = Vo;
    int64_t N = (int64_t)1 << n;
    codes = malloc(N * n);
    its = malloc(N * sizeof(item));
    if (!codes || !its) return -1;
    for (int64_t x = 0; x < N; x++) {
        for (int i = 0; i < n; i++) {
            int k = 0;
            for (int m = 0; m < 6; m++) { int j = inn[i * 6 + m]; if (j >= 0) k += (x >> j) & 1; }
            codes[x * n + i] = (unsigned char)(7 * ((x >> i) & 1) + k);
        }
        uint64_t k1 = 0, k2 = 0;
        for (int t = nI - 1; t >= 0; t--) k1 = k1 * 14 + codes[x * n + Ic[t]];
        for (int j = 0; j < nR; j++) k2 = k2 * 14 + codes[x * n + Rc[j]];
        for (int j = 0; j < nL; j++) k2 = k2 * 14 + codes[x * n + Lc[j]];
        its[x].k1 = k1; its[x].k2 = k2; its[x].x = x;
    }
    qsort(its, N, sizeof(item), cmp);
    /* note: the walk needs items grouped by interior codes from the top cell down: k1's most significant digit is
       the code of Ic[nI-1], so lexicographic order of k1 is exactly that grouping */
    buf = malloc((nI + 1) * sizeof(int64_t *));
    for (int l = 0; l <= nI; l++) buf[l] = malloc(sizeof(int64_t) * ((int64_t)1 << (n - l)));
    for (int64_t x = 0; x < N; x++) {
        int64_t c = 0;
        for (int j = 0; j < nL; j++) c |= ((x >> Lc[j]) & 1) << j;
        for (int j = 0; j < nR; j++) c |= ((x >> Rc[j]) & 1) << (nL + j);
        for (int t = 0; t < nI; t++) c |= ((x >> Ic[t]) & 1) << (nL + nR + t);
        buf[0][c] = V[x];
    }
    Lvec = malloc(sizeof(int64_t) * nAL << nL); Rvec = malloc(sizeof(int64_t) * nAR << nR);
    T1 = malloc(sizeof(int64_t) * nAR << nL);
    pow14L = 1; for (int j = 0; j < nL; j++) pow14L *= 14;
    walk(0, 0, N);
    for (int l = 0; l <= nI; l++) free(buf[l]);
    free(buf); free(codes); free(its); free(Lvec); free(Rvec); free(T1);
    return 0;
}
