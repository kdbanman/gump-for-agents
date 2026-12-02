#!/usr/bin/env python3
"""ana.py (ref-price): the population chain of a hull face, evaluated from hp.c's pair laws (own code, own rows).

    python3 research/blast/ref-price/ana.py ident NAME [NAME ...]     own-size chain against the run's own lifetime;
                                                                     the exact boundary identity (REVIEW, claim 1)
    python3 research/blast/ref-price/ana.py ruleP BASE TARGET PC [BASE5]   rule P re-implemented: rows >= PC from TARGET,
                                                                     rows <= 5 from BASE5 (default BASE) at equal
                                                                     population, rows 6..PC-1 from BASE at equal density
    python3 research/blast/ref-price/ana.py vee LAW[|SMALL] B1 B2 ... the law carried to B cells (rows <= 5 from SMALL at
                                                                     equal population, rows >= 6 Cramer-scaled), ln tau
                                                                     and slopes; Cramer-root sums (ladder price)
    python3 research/blast/ref-price/ana.py floors NAME [NAME ...]   ln tau of face 0, settled-lane statistics
NAME = a prefix under research/scratch/blast/ref-price (hp.c output: NAME.txt, NAME_H.txt; else data/ here), or theirs:H2_xxx (a
research/blast/price/data/H2_xxx.txt pair histogram; then no header). Pooled 8-face law unless NAME ends in /0.

Chain: K(p'|p) = H[p][p'] / sum_p' H[p][p'] (no fill; a row never visited is absorbing at 0, counted and printed).
Q = K restricted to p, p' >= 1; lambda = the smallest eigenvalue of I - Q (the quasi-stationary death rate), ln tau =
-ln lambda. Cramer scaling (rule P's map, re-implemented from its prose): target row p of a face of B cells from base
row pb = round(max(p A/B, 6)), r = p/pb: K_B(p'|p) proportional to exp(r ln K_A(pb + (p' - p)/r | pb)), ln K_A linear
between integer columns, zero outside [0, A].
"""
import math, os, sys
import numpy as np

SC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scratch', 'blast', 'ref-price')
FLOORP = int(os.environ.get('FLOORP', '6')); SMALLMAX = int(os.environ.get('SMALLMAX', '5'))  # rule P's map: floor 6, rows <= 5 kept
PD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'price', 'data')


def load(name):
    if '+' in name:
        parts = [load(x) for x in name.split('+')]; D = parts[0]; D['H'] = sum(x['H'] for x in parts); D['name'] = name; return D
    if name.startswith('theirs:'):
        H = np.loadtxt(os.path.join(PD, name[7:] + '.txt')); return dict(H=H, A=H.shape[0] - 1, hdr={}, name=name)
    face0 = name.endswith('/0'); nm = name[:-2] if face0 else name
    sc = SC if os.path.exists(os.path.join(SC, nm + '.txt')) else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
    txt = open(os.path.join(sc, nm + '.txt')).read().split('\n')
    t = txt[0].split(); hdr = {t[i]: t[i + 1] for i in range(0, len(t) - 1, 2)}
    rows = {l.split()[0]: np.array([float(v) for v in l.split()[1:]]) for l in txt[1:] if l and l.split()[0] in
            ('DEATHS', 'START', 'CENS', 'START0', 'CENS0')}
    fh = os.path.join(sc, nm + ('_H0.txt' if face0 else '_H.txt')); H = np.loadtxt(fh) if os.path.exists(fh) else None
    return dict(H=H, A=H.shape[0] - 1 if H is not None else int(hdr['A']), hdr=hdr, rows=rows, face0=face0, name=name)


def kernel(H):
    A = H.shape[0] - 1; rs = H.sum(1); K = np.zeros_like(H); empty = 0
    for p in range(1, A + 1):
        if rs[p] > 0: K[p] = H[p] / rs[p]
        else: K[p, 0] = 1.0; empty += 1
    K[0, 0] = 1.0
    return K, empty


def qs(K):
    """quasi-stationary death rate lambda, left (pi) and right (h) eigenvectors of Q = K[1:,1:]."""
    Q = K[1:, 1:]; M = np.eye(len(Q)) - Q
    w, vl = np.linalg.eig(M.T); i = int(np.argmin(w.real)); lam = float(w[i].real)
    pi = np.abs(vl[:, i].real); pi /= pi.sum()
    w2, vr = np.linalg.eig(M); j = int(np.argmin(w2.real)); h = np.abs(vr[:, j].real); h /= h.max()
    lam2 = float(pi @ K[1:, 0])
    return lam, pi, h, lam2


def ident(names):
    for nm in names:
        D = load(nm); H = D['H']; A = D['A']; K, empty = kernel(H)
        lam, pi, h, lam2 = qs(K)
        N = H[1:].sum(); Dd = H[1:, 0].sum(); row = H[1:, 1:].sum(1); col = H[1:, 1:].sum(0)
        piE = row / N if False else H[1:].sum(1) / N
        delta = (col - H[1:].sum(1)) / N                       # pi_emp Q - pi_emp, on p >= 1
        lam_formula = -float(delta @ h) / float(piE @ h)
        hd = D['hdr']; f0 = D.get('face0')
        expo = float(hd['expo']); dth = float(hd['deaths0'] if f0 else hd['deathsall']); nf = 1 if f0 else 8
        emp = math.log(nf * expo / dth)
        st = D['rows']['START0' if f0 else 'START']; ce = D['rows']['CENS0' if f0 else 'CENS']
        resid = (col - H[1:].sum(1)) - (ce[1:] - st[1:])        # run-end states (lanes alive at the end), p >= 1
        hb = float(piE @ h)
        print(f'{nm}: A {A}, pairs N {N:.0f}, deaths in pairs {Dd:.0f}, empty rows {empty}; '
              f'empirical ln(nf*expo/deaths) {emp:.4f} +- {1 / math.sqrt(dth):.4f}; -ln(D/N) {-math.log(Dd / N):.4f}; '
              f'chain -ln(lambda) {-math.log(lam):.4f} (pi.K(0) check {-math.log(lam2):.4f}); '
              f'chain - (-ln D/N) = {-math.log(lam) + math.log(Dd / N):+.4f}; boundary formula lambda {lam_formula:.6e} vs '
              f'eig {lam:.6e} (rel {lam_formula / lam - 1:+.1e}); col-row vs CENS-START residual: total {resid.sum():.0f}, '
              f'max |.| {np.abs(resid).max():.0f}; h on thin rows p=1..8: ' + ' '.join(f'{x:.3f}' for x in h[:8] / hb) +
              f'; start law vs pi_emp: mean p {np.arange(A + 1) @ st / st.sum():.2f} vs {np.arange(1, A + 1) @ piE:.2f}, '
              f'censor mean p {np.arange(A + 1) @ ce / max(ce.sum(), 1):.2f}; '
              f'<h>_start/<h>_pi {float(st[1:] @ h) / st[1:].sum() / hb:.5f}, <h>_cens/<h>_pi {float(ce[1:] @ h) / max(ce[1:].sum(), 1) / hb:.5f}',
              flush=True)


def interp_log(Lrow, w):
    Ab = len(Lrow) - 1; out = np.full(len(w), -np.inf)
    ok = (w >= 0) & (w <= Ab)
    j = np.minimum(np.floor(w[ok]).astype(int), Ab - 1); g = w[ok] - j
    a = Lrow[j]; b = Lrow[j + 1]
    with np.errstate(invalid='ignore'):
        v = np.where(g == 0, a, np.where(g == 1, b, (1 - g) * a + g * b))
    v[np.isnan(v)] = -np.inf
    out[ok] = v
    return out


def scaled(Kb, B, p):
    A = Kb.shape[0] - 1; pb = int(round(max(p * A / B, FLOORP))); r = p / pb
    with np.errstate(divide='ignore'):
        L = np.log(Kb[pb])
    w = pb + (np.arange(B + 1) - p) / r
    v = interp_log(L, w) * r
    if not np.isfinite(v).any(): z = np.zeros(B + 1); z[0] = 1; return z
    v -= v[np.isfinite(v)].max(); out = np.exp(v); return out / out.sum()


def small(K5, B, p):
    A5 = K5.shape[0] - 1; row = np.zeros(B + 1); n = min(A5, B); row[:n + 1] = K5[p, :n + 1]; return row / row.sum()


def ruleP(base, target, pc, base5=None):
    Kb, _ = kernel(load(base)['H']); Kt, _ = kernel(load(target)['H']); B = Kt.shape[0] - 1
    K5 = kernel(load(base5)['H'])[0] if base5 else Kb
    K = np.zeros((B + 1, B + 1)); K[0, 0] = 1
    for p in range(1, B + 1):
        K[p] = Kt[p] if p >= pc else small(K5, B, p) if p <= 5 else scaled(Kb, B, p)
    lam = qs(K)[0]
    return -math.log(lam), K


def carried(Kb, B, K5=None):
    K5 = Kb if K5 is None else K5
    K = np.zeros((B + 1, B + 1)); K[0, 0] = 1
    for p in range(1, B + 1): K[p] = small(K5, B, p) if p <= SMALLMAX else scaled(Kb, B, p)
    return K


def croot(row, p):
    d = np.arange(len(row)) - p
    if (row * d).sum() <= 0: return 0.0
    f = lambda t: (row * np.exp(-t * d)).sum() - 1
    lo, hi = 1e-9, 0.1
    while f(hi) < 0 and hi < 50: hi *= 2
    for _ in range(100):
        m = 0.5 * (lo + hi)
        if f(m) < 0: lo = m
        else: hi = m
    return 0.5 * (lo + hi)


def vee(spec, Bs):
    if '|' in spec: lg, sm = spec.split('|'); Kb = kernel(load(lg)['H'])[0]; K5 = kernel(load(sm)['H'])[0]
    else: Kb = kernel(load(spec)['H'])[0]; K5 = None
    out = []
    for B in Bs:
        K = carried(Kb, B, K5); lt = -math.log(qs(K)[0]); th = sum(croot(K[p], p) for p in range(1, B + 1))
        out.append((B, lt, th))
    s = '; '.join(f'{B}: ln tau {lt:.4f}, sum theta {th:.3f}' for B, lt, th in out)
    sl = '; '.join(f'{out[i][0]}-{out[i + 1][0]}: V {(out[i + 1][1] - out[i][1]) / (out[i + 1][0] - out[i][0]):.4f}, '
                   f'ladder {(out[i + 1][2] - out[i][2]) / (out[i + 1][0] - out[i][0]):.4f}' for i in range(len(out) - 1))
    print(f'law {spec}: {s}\n   slopes {sl}', flush=True)
    return out


def floors(names):
    for nm in names:
        D = load(nm); h = D['hdr']; expo = float(h['expo']); d0 = float(h['deaths0']); se = float(h['setexpo'])
        lt = math.log(expo / d0); ltx = math.log((expo - se) / d0) if expo > se else float('nan')
        print(f"{nm}: floor {h['floor']} nfloor {h['nfloor']} gens {h['gens']} deaths0 {d0:.0f} ln tau0 {lt:.4f} +- {1 / math.sqrt(d0):.4f} "
              f"(settled lives excluded: {ltx:.4f}); settled {h['settled']} of lives {h['lives']}; repeats(coins/noguard) {h['repeats']} "
              f"twice {h['repeat2']}; maxage {h['maxage']}", flush=True)


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'ident': ident(sys.argv[2:])
    elif c == 'ruleP':
        a = sys.argv[2:]; v, K = ruleP(a[0], a[1], int(a[2]), a[3] if len(a) > 3 else None)
        print(f'rule P base {a[0]} target {a[1]} p_c {a[2]} rows<=5 from {a[3] if len(a) > 3 else a[0]}: ln tau {v:.4f}')
    elif c == 'vee': vee(sys.argv[2], [int(x) for x in sys.argv[3:]])
    elif c == 'floors': floors(sys.argv[2:])
