/* One step of the adversarial recursion of PROOF.md section 2 (float64), for segments up to ~21 cells; called from
 * game18.py through ctypes.  [computed, float64; not a proof]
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
 *   cc -O3 -march=native -shared -fPIC -o gamec.so gamec.c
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
static const double *tab;
static double **buf;
static item *its;
static unsigned char *codes;   /* codes[x * n + i] = 7 * x_i + k_i (in-segment count) */
static double *Vout;
static double *Lvec, *Rvec, *T1;

static uint64_t pow14L;
static int fixL = -1, fixR = -1;     /* >= 0: that side's action is fixed (one-sided play) */
static int *argOut = NULL;           /* if set: the maximising action of the free side, per x */
static void leaf(int64_t lo, int64_t hi) {
    const double *W = buf[nI];
    int SL = 1 << nL, SR = 1 << nR;
    uint64_t prevk2 = ~(uint64_t)0, prevR = ~(uint64_t)0; double prevv = 0; int prevarg = 0;
    for (int64_t t = lo; t < hi; t++) {
        int64_t x = its[t].x;
        if (its[t].k2 == prevk2) { Vout[x] = prevv; if (argOut) argOut[x] = prevarg; continue; }
        const unsigned char *cx = codes + x * n;
        for (int a = 0; a < nAL; a++) {
            double *v = Lvec + a * SL;
            for (int y = 0; y < SL; y++) v[y] = 1.0;
            for (int j = 0; j < nL; j++) {
                int c = cx[Lc[j]]; double p = tab[c + incL[a * nL + j]];
                for (int y = 0; y < SL; y++) v[y] *= ((y >> j) & 1) ? p : 1.0 - p;
            }
        }
        uint64_t rk = its[t].k2 / pow14L;          /* the right exposed cells' codes */
        if (rk != prevR) {
            for (int a = 0; a < nAR; a++) {
                double *v = Rvec + a * SR;
                for (int y = 0; y < SR; y++) v[y] = 1.0;
                for (int j = 0; j < nR; j++) {
                    int c = cx[Rc[j]]; double p = tab[c + incR[a * nR + j]];
                    for (int y = 0; y < SR; y++) v[y] *= ((y >> j) & 1) ? p : 1.0 - p;
                }
            }
            /* T1[aR][yL] = sum_yR Rvec[aR][yR] W[yL + (yR << nL)] */
            for (int a = 0; a < nAR; a++) {
                double *t1 = T1 + a * SL;
                for (int y = 0; y < SL; y++) t1[y] = 0;
                for (int yr = 0; yr < SR; yr++) {
                    double r = Rvec[a * SR + yr]; const double *w = W + (yr << nL);
                    for (int y = 0; y < SL; y++) t1[y] += r * w[y];
                }
            }
            prevR = rk;
        }
        double best = -1; int barg = 0;
        for (int ar = (fixR >= 0 ? fixR : 0); ar < (fixR >= 0 ? fixR + 1 : nAR); ar++)
            for (int al = (fixL >= 0 ? fixL : 0); al < (fixL >= 0 ? fixL + 1 : nAL); al++) {
                double s = 0; const double *t1 = T1 + ar * SL, *l = Lvec + al * SL;
                for (int y = 0; y < SL; y++) s += t1[y] * l[y];
                if (s > best) { best = s; barg = (fixL >= 0) ? ar : al; }
            }
        Vout[x] = best; prevk2 = its[t].k2; prevv = best; prevarg = barg;
        if (argOut) argOut[x] = barg;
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
        double p = tab[c], q = 1.0 - p;
        const double *s = buf[l]; double *d = buf[l + 1];
        for (int64_t j = 0; j < half; j++) d[j] = q * s[j] + p * s[j + half];
        walk(l + 1, t, u);
        t = u;
    }
}

/* one-sided play: fL, fR >= 0 fix that side's action index; arg (or NULL) receives the free side's maximiser */
static int step_impl(int n_, int nL_, int nR_, int nI_, const int *Lc_, const int *Rc_, const int *Ic_, const int *inn_,
         int nAL_, const int *incL_, int nAR_, const int *incR_, const double *tab14, const double *V, double *Vo);
/* (internal calls go to step_impl: a call to "step" would bind to glibc's legacy regexp step()) */
int step1(int n_, int nL_, int nR_, int nI_, const int *Lc_, const int *Rc_, const int *Ic_, const int *inn_,
          int nAL_, const int *incL_, int nAR_, const int *incR_, const double *tab14, const double *V, double *Vo,
          int fL, int fR, int *arg) {
    fixL = fL; fixR = fR; argOut = arg;
    int r = step_impl(n_, nL_, nR_, nI_, Lc_, Rc_, Ic_, inn_, nAL_, incL_, nAR_, incR_, tab14, V, Vo);
    fixL = -1; fixR = -1; argOut = NULL;
    return r;
}

int step(int n_, int nL_, int nR_, int nI_, const int *Lc_, const int *Rc_, const int *Ic_, const int *inn_,
         int nAL_, const int *incL_, int nAR_, const int *incR_, const double *tab14, const double *V, double *Vo) {
    return step_impl(n_, nL_, nR_, nI_, Lc_, Rc_, Ic_, inn_, nAL_, incL_, nAR_, incR_, tab14, V, Vo);
}

/* tab14[7 s + k] = a(s, k) for k = 0..6; increments never push k above 6 (asserted in Python) */
static int step_impl(int n_, int nL_, int nR_, int nI_, const int *Lc_, const int *Rc_, const int *Ic_, const int *inn_,
         int nAL_, const int *incL_, int nAR_, const int *incR_, const double *tab14, const double *V, double *Vo) {
    n = n_; nL = nL_; nR = nR_; nI = nI_; Lc = Lc_; Rc = Rc_; Ic = Ic_; inn = inn_;
    nAL = nAL_; incL = incL_; nAR = nAR_; incR = incR_; tab = tab14; Vout = Vo;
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
    buf = malloc((nI + 1) * sizeof(double *));
    for (int l = 0; l <= nI; l++) buf[l] = malloc(sizeof(double) * ((int64_t)1 << (n - l)));
    for (int64_t x = 0; x < N; x++) {
        int64_t c = 0;
        for (int j = 0; j < nL; j++) c |= ((x >> Lc[j]) & 1) << j;
        for (int j = 0; j < nR; j++) c |= ((x >> Rc[j]) & 1) << (nL + j);
        for (int t = 0; t < nI; t++) c |= ((x >> Ic[t]) & 1) << (nL + nR + t);
        buf[0][c] = V[x];
    }
    Lvec = malloc(sizeof(double) * nAL << nL); Rvec = malloc(sizeof(double) * nAR << nR);
    T1 = malloc(sizeof(double) * nAR << nL);
    pow14L = 1; for (int j = 0; j < nL; j++) pow14L *= 14;
    walk(0, 0, N);
    for (int l = 0; l <= nI; l++) free(buf[l]);
    free(buf); free(codes); free(its); free(Lvec); free(Rvec); free(T1);
    return 0;
}
