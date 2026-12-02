#!/usr/bin/env python3
"""Writes research/audit/REVIEW-blast-skin.md from review.tmpl.md, filling every {X:tag} with the number that
collect.py computes from rows.txt, so that the review's numbers are the rows'.  A tag without a row gives "(not run)".

  python3 research/audit/blastskin/fill.py

  {L:tag} {L8:tag}     ln tau of the watched face / of all faces, +- its counting error
  {N:tag} {N8:tag}     the deaths behind it
  {D:tag} {D8:tag}     ln tau minus gump's on the same vessel (84 cells: minus the anchor), errors in quadrature
  {DI:tag} {DI8:tag}   84 cells: minus the independent control only (this directory's gump rows and the lead's)
  {P1:tag} {P1C:tag}   death from one cell (cut descents kept / left out);  {DIPS:tag} {DEADL:tag} d ln against gump
  {Z:tag} {Z8:tag}     Delta over its error;  {CHIF:tag} chi2 of the faces' death counts about their mean
  {DQ:tag} {DQ8:tag}   63 cells: ln tau minus the project's 13.633 +- 0.001;  {CUT:tag} {OTH:tag} see the code
  {POP:tag} {CHI:tag} {CHI8:tag} {GEN:tag} {FRZ:tag} {SET:tag} {HAZ:tag}
  {DX:tag|ctl}         ln tau of tag's watched face minus ln tau of ctl over all its faces
  {ANCHOR} {ANCHORI} {HULLEXP}
  {DD:a|b}             ln tau of a's watched face minus ln tau of b's watched face
  {DD8:a|b}            the same over all faces of each (no control enters)
  {RAT8:a|b}           Delta of a over Delta of b (all faces of each);  {PC8:a|} Delta of a per replaced cell, 10^-4
"""
import math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import collect as C  # noqa: E402
tags, pool = C.load()


def merge(name, parts):
    """A pooled pseudo-row: the exposures and deaths of several tags summed (for {..:name} tokens)."""
    ps = [pool[t] for t in parts if t in pool]
    if len(ps) != len(parts):
        return
    p = dict(ps[0])
    for k in ('E', 'ties', 'young', 'settled', 'frozen', 'dips', 'cdip', 'hit1', 'chit1', 'popsum', 'gens', 'n'):
        p[k] = sum(q[k] for q in ps)
    p['d'] = [sum(q['d'][f] for q in ps) for f in range(8)]
    p['rs'] = [r for q in ps for r in q['rs']]
    ages = {}
    for q in ps:
        for a, x in q['age'].items():
            y = ages.setdefault(a, [0, 0, 0])
            for i in range(3):
                y[i] += x[i]
    p['age'] = ages
    pool[name] = p


merge('B13_d56', ['B13_d5', 'B13_d6'])      # 84 cells: five and six real layers under every face, pooled
merge('B13_d456', ['B13_d4', 'B13_d5', 'B13_d6'])


def pm(v, e, sign=False):
    nd = 4 if e < 0.00995 else 3
    return f'{v:{"+" if sign else ""}.{nd}f} ± {e:.{nd}f}'


def tok(m):
    x, t = m.group(1), m.group(2)
    p = pool.get(t)
    if p is None:
        return '(not run)'
    a8 = x.endswith('8')
    if x in ('L', 'L8'):
        v, e, dd = C.lt(p, a8); return pm(v, e)
    if x in ('N', 'N8'):
        return f'{C.lt(p, a8)[2]:,}'
    if x in ('D', 'D8', 'DI', 'DI8'):
        d = C.delta(pool, p, a8, x.startswith('DI'))
        return pm(d[0], d[1], True) if d else '(no control)'
    if x == 'CHIF':                       # the faces' death counts against their mean, chi2 on (faces - 1)
        d = p['d'][:p['nf']]; mu = sum(d) / len(d)
        return f'{sum((v - mu) ** 2 / mu for v in d):.1f}'
    if x in ('Z', 'Z8'):                  # Delta over its error
        d = C.delta(pool, p, a8); return f'{d[0] / d[1]:.1f}'
    if x in ('DQ', 'DQ8'):                # 63 cells only: against the project's 13.633 +- 0.001 instead of this directory's control
        v, e, dd = C.lt(p, a8); return pm(v - 13.633, math.hypot(e, 0.001), True)
    if x == 'CUT':                        # share of the watched face's descents to <= 1 cell cut short by another face's death
        return f'{100 * p["chit1"] / p["hit1"]:.2f}%'
    if x == 'OTH':                        # deaths of each of the other seven faces per death of the watched face
        return f'{sum(p["d"][1:]) / 7 / p["d"][0]:.3f}'
    if x in ('P1', 'P1C'):
        h = p['hit1'] - (p['chit1'] if x == 'P1C' else 0)
        q = p['d'][0] / h
        return f'{q:.4f} ± {math.sqrt(q * (1 - q) / h):.4f}'
    if x in ('DIPS', 'DEADL'):
        g = pool.get('gump_R' + p['R'])
        if x == 'DIPS':
            return f'{math.log(p["dips"] / p["E"] / (g["dips"] / g["E"])):+.4f}'
        return f'{math.log(p["d"][0] / p["dips"] / (g["d"][0] / g["dips"])):+.4f}'
    if x == 'POP':
        return f'{p["popsum"] / p["E"]:.2f}'
    if x in ('CHI', 'CHI8'):
        return f'{C.chi2(p, a8):.1f} on {p["n"] - 1}'
    if x == 'GEN':
        return f'{p["gens"] / 1e6:.0f} M'
    if x == 'FRZ':
        return f'{p["frozen"]:,}'
    if x == 'SET':
        return f'{p["settled"]:,}'
    if x in ('HAZ', 'HAZ4'):
        s = C.sym(p); tot = (sum(p['d'][:p['nf']]) if s else p['d'][0]) / p['E']; out = []
        for a in sorted(p['age']):
            E, d0, da = p['age'][a]; dd = da if s else d0
            if dd >= 20:
                out.append(f'{dd / E / tot:.3f} ± {1 / math.sqrt(dd):.3f}')
        return ', '.join(out[:4] if x == 'HAZ4' else out)
    return m.group(0)


def glob(m):
    k = m.group(1)
    if k == 'ANCHOR':
        return pm(*C.control(pool, '13'))
    if k == 'ANCHORI':
        return pm(*C.control(pool, '13', True))
    if k == 'HULLEXP':
        E = sum(p['E'] for p in pool.values() if not p['R'].startswith('s'))
        return f'{E / 1e11:.1f} × 10¹¹'
    return m.group(0)


def dx(m):
    a, b = pool.get(m.group(1)), pool.get(m.group(2))
    if a is None or b is None:
        return '(not run)'
    v, e, _ = C.lt(a, False); w, f, _ = C.lt(b, True)
    return pm(v - w, math.hypot(e, f), True)


def rat(m):
    """{RAT8:a|b}: Delta of a over Delta of b (all faces of each), with the error of the quotient;
    {PC8:a|x}: Delta of a per replaced cell, in units of 10^-4 (x is ignored)."""
    k, a, b = m.group(1), pool.get(m.group(2)), pool.get(m.group(3))
    if a is None or (b is None and k == 'RAT8'):
        return '(not run)'
    da = C.delta(pool, a, True)
    if k == 'PC8':
        return f'{1e4 * da[0] / a["nN"]:.1f} ± {1e4 * da[1] / a["nN"]:.1f}'
    db = C.delta(pool, b, True)
    q = da[0] / db[0]
    e = abs(q) * math.hypot(da[1] / da[0], db[1] / db[0])
    return f'{q:.0f} ± {e:.0f}' if e >= 0.95 else f'{q:.1f} ± {e:.1f}'


def dd(m):
    """{DD:a|b}: ln tau of a's watched face minus ln tau of b's watched face."""
    a, b = pool.get(m.group(1)), pool.get(m.group(2))
    if a is None or b is None:
        return '(not run)'
    v, e, _ = C.lt(a, False); w, f, _ = C.lt(b, False)
    return pm(v - w, math.hypot(e, f), True)


def dd8(m):
    """{DD8:a|b}: ln tau over all faces of a minus the same of b (no control enters)."""
    a, b = pool.get(m.group(1)), pool.get(m.group(2))
    if a is None or b is None:
        return '(not run)'
    v, e, _ = C.lt(a, True); w, f, _ = C.lt(b, True)
    return pm(v - w, math.hypot(e, f), True)


s = open(os.path.join(HERE, 'review.tmpl.md')).read()
s = re.sub(r'\{DD:([A-Za-z0-9_\-]+)\|([A-Za-z0-9_\-]+)\}', dd, s)
s = re.sub(r'\{DD8:([A-Za-z0-9_\-]+)\|([A-Za-z0-9_\-]+)\}', dd8, s)
s = re.sub(r'\{(RAT8|PC8):([A-Za-z0-9_\-]+)\|([A-Za-z0-9_\-]*)\}', rat, s)
s = re.sub(r'\{DX:([A-Za-z0-9_\-]+)\|([A-Za-z0-9_\-]+)\}', dx, s)
s = re.sub(r'\{([A-Z0-9]+):([A-Za-z0-9_\-]+)\}', tok, s)
s = re.sub(r'\{(ANCHOR|ANCHORI|HULLEXP)\}', glob, s)
out = os.path.join(HERE, '..', 'REVIEW-blast-skin.md')
open(out, 'w').write(s)
left = re.findall(r'\(not run\)', s)
print(f'wrote {os.path.normpath(out)}: {len(s.splitlines())} lines, {len(left)} numbers not run yet')
