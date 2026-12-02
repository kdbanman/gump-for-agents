#!/usr/bin/env python3
"""Audit of CLAIMS row Z13: the 37 settled states of research/audit/shape3/zombie_states.txt.

    python3 research/audit/zooq/z13.py            # ~1-2 min; writes research/audit/zooq/z13_out.json

Data: research/audit/shape3/zombie_states.txt; each non-comment line is 'source Z period censor_age detect_age cells...',
source 'z_a_k_b_seed' names the twisted torus (a, k, b); cells are indices into the enumeration of an 8-layer slab
(X in [0, 2a), Y in [0, 2b), layer t in [0, 8) with s = 2t + 1, Z = s - X - Y, kept when exactly one coordinate is odd),
which is the file format documented in research/audit/shape3/geom.py (decoded here, nothing imported).

Per state, with lat.py (validated against reference/oracle.py by validate.py):
 1. period: orbit on the slab torus with dead walls outside s in [1, 15]; minimal period vs the file's period.
 2. oracle: the slab, stacked along e1 every H (H even >= 22 with H(e1 - e2), H(e1 - e3) in the torus lattice, so
    the stack is a configuration of the cubic H-torus with >= 3 dead layers between copies), stepped with oracle.step
    for one period and compared with lat.py's orbit at every generation (no walls in the oracle run).
 3. walls: the same orbit without walls (s unbounded) for two periods.
 4. topology: components of the lifted (Z^2-periodic) spacetime union under 'neighbours or share a neighbour';
    stabiliser lattice of each component (rank 0 finite, 1 wire, 2 sheet) and its index in the torus lattice.
    Finite components: exact free-space orbit (step of each phase restricted to the component = next phase), own
    period.  Wires: exact orbit of the single infinite line (strip periodic along v only, other copies FAR away),
    own period, v.  Sheets: index of the stabiliser.
 5. the mirror twist of the period-48 state 27.
"""
import json, math, os, sys, time
from collections import deque
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'reference')); sys.path.insert(0, HERE)
import oracle  # noqa: E402
from lat import Space, torus_gens, FAR, FREE, OFFS, axis  # noqa: E402

ZF = os.path.join(ROOT, 'research', 'audit', 'shape3', 'zombie_states.txt')
M = 8


def decode(L):
    a, k, b = L; cells = []
    for X in range(2 * a):
        for Y in range(2 * b):
            for t in range(M):
                Z = 2 * t + 1 - X - Y
                if (X & 1) + (Y & 1) + (Z & 1) == 1:
                    cells.append((X, Y, Z))
    return cells


def load():
    out = []
    for line in open(ZF):
        if line.startswith('#') or not line.strip():
            continue
        w = line.split(); L = tuple(map(int, w[0].split('_')[1:4]))
        cells = decode(L)
        out.append(dict(src=w[0], L=L, P=int(w[2]), cells=[cells[int(i)] for i in w[5:]]))
    return out


def in_lattice(v, L):
    """v doubled in-plane vector (s = 0): is v/2 = (x, y, -x-y) in the lattice of (a, k, b)?"""
    a, k, b = L; x, y = v[0] // 2, v[1] // 2
    return v[0] % 2 == 0 and v[1] % 2 == 0 and x % a == 0 and (y - (x // a) * k) % b == 0


def stack_H(L):
    H = 22
    while not (in_lattice((H, -H, 0), L) and in_lattice((H, 0, -H), L)):
        H += 2
    return H


def oracle_check(st, T, orbit):
    L = st['L']; H = stack_H(L); m = oracle.masks(H)
    idx = {}
    for p in np.argwhere(m[0] | m[1] | m[2]):
        p = tuple(int(c) for c in p); s = sum(p)
        for n in range(3):
            if 1 <= s - n * H <= 2 * M - 1:
                idx.setdefault(T.canon((p[0] - n * H, p[1], p[2])), []).append(p)

    def arr(state):
        h = np.zeros((H, H, H), np.int8)
        for c in state:
            for p in idx[c]:
                h[p] = 1
        return h
    h = arr(orbit[0]); P = st['P']
    for g in range(1, P + 1):
        h = oracle.step(h, m)
        if not (h == arr(orbit[g % P])).all():
            return H, g
    return H, None


def components(U, T):
    """Components of the lift of the torus set U; returns [(lift dict torus-cell -> doubled point, stabiliser gens)]."""
    # p + o has axis determined by the axis of o's odd coordinate when p's axis is a: compute per a explicitly
    PO = {}
    for a in range(3):
        s = set()
        for o in OFFS[a]:
            s.add(o)
            q_axis = [t for t in range(3) if (o[t] + (1 if t == a else 0)) % 2][0]
            for o2 in OFFS[q_axis]:
                s.add(tuple(o[i] + o2[i] for i in range(3)))
        s.discard((0, 0, 0)); PO[a] = sorted(s)
    seen = {}; comps = []
    for c in sorted(U):
        if c in seen:
            continue
        lift = {c: c}; diffs = set(); dq = deque([c]); seen[c] = len(comps)
        while dq:
            p = lift[dq.popleft()]
            for o in PO[axis(p)]:
                r = (p[0] + o[0], p[1] + o[1], p[2] + o[2]); key = T.canon(r)
                if key not in U:
                    continue
                if key not in lift:
                    lift[key] = r; seen[key] = len(comps); dq.append(key)
                else:
                    d = tuple(r[i] - lift[key][i] for i in range(3))
                    if any(d):
                        diffs.add(d)
        comps.append((lift, sorted(diffs)))
    return comps


def st_components(ph, T):
    """Components of the lifted spacetime orbit under direct links only: live cells that are neighbours at the same
    time, or the same cell or neighbours at consecutive times (cyclically).  Returns [(lift {(cell, t): point}, diffs)]."""
    P = len(ph); seen = set(); comps = []
    for t0 in range(P):
        for c in sorted(ph[t0]):
            if (c, t0) in seen:
                continue
            lift = {(c, t0): c}; diffs = set(); dq = deque([(c, t0)]); seen.add((c, t0))
            while dq:
                node = dq.popleft(); p = lift[node]; t = node[1]
                links = [(o, t) for o in OFFS[axis(p)]] + [(o, (t + dt) % P) for dt in (1, -1)
                                                           for o in [(0, 0, 0)] + OFFS[axis(p)]]
                for o, u in links:
                    r = (p[0] + o[0], p[1] + o[1], p[2] + o[2]); key = (T.canon(r), u)
                    if key[0] not in ph[u]:
                        continue
                    if key not in lift:
                        lift[key] = r; seen.add(key); dq.append(key)
                    else:
                        d = tuple(r[i] - lift[key][i] for i in range(3))
                        if any(d):
                            diffs.add(d)
            comps.append((lift, sorted(diffs)))
    return comps


def window_lift(ph, T, R0, free, cap=400):
    """Smallest closed window found by growth: R a finite set of lifted positions, X_t = {r in R : canon(r) live at t}.
    Grow R by the live (at t) neighbours of every cell where free.step(X_t) differs from X_{t+1}, until exact,
    until two positions of R project to the same torus cell (no one-to-one lift by windows), or |R| > cap.
    Returns (status, R, X)."""
    P = len(ph); R = set(R0)
    while True:
        keys = {}
        for r in R:
            k = T.canon(r)
            if k in keys and keys[k] != r:
                return 'not-one-to-one', R, None
            keys[k] = r
        if len(R) > cap:
            return 'cap', R, None
        X = [frozenset(r for r in R if T.canon(r) in ph[t]) for t in range(P)]
        bad = set()
        for t in range(P):
            bad |= free.step(free.state(X[t])) ^ free.state(X[(t + 1) % P])
        if not bad:
            return 'exact', R, X
        add = set()
        for t in range(P):
            for q in bad:
                for o in OFFS[axis(q)]:
                    r = (q[0] + o[0], q[1] + o[1], q[2] + o[2])
                    if T.canon(r) in ph[t] and r not in R:
                        add.add(r)
        if not add:
            return 'stuck', R, None
        R |= add


def placement_search(ph, T, comps, start, free, max_comps=8, max_nodes=4000):
    """Finite lift by placing whole rank-0 link components (rigid pieces of the spacetime orbit) at lattice translates.
    Start from component `start` at its own lift; while the union is not an exact free orbit, branch on the pieces
    (component j, translate) that contribute a live neighbour to a failing cell; reject a placement whose union does
    not project one-to-one.  Depth-first, at most max_comps pieces.  Returns (placements, X) or None."""
    P = len(ph)
    where = {}                                      # (torus cell, t) -> (component index, its lifted point)
    for j, (lift, diffs) in enumerate(comps):
        if diffs:
            continue
        for (c, t), p in lift.items():
            where[(c, t)] = (j, p)

    def union(pl):
        X = [set() for _ in range(P)]
        for j, lam in pl:
            for (c, t), p in comps[j][0].items():
                X[t].add((p[0] + lam[0], p[1] + lam[1], p[2] + lam[2]))
        return [frozenset(x) for x in X]

    def injective(X):
        seen = {}
        for t in range(P):
            for r in X[t]:
                k = T.canon(r)
                if seen.setdefault(k, r) != r:
                    return False
        return True
    nodes = [0]; tried = set()

    def dfs(pl):
        nodes[0] += 1
        if nodes[0] > max_nodes:
            return None
        X = union(pl)
        if not injective(X):
            return None
        bad = []
        for t in range(P):
            for q in free.step(free.state(X[t])) ^ free.state(X[(t + 1) % P]):
                bad.append((q, t))
        if not bad:
            return pl, X
        if len(pl) >= max_comps:
            return None
        cands = []
        placed = {j for j, _ in pl}
        for q, t in bad[:6]:
            for o in OFFS[axis(q)]:
                r = (q[0] + o[0], q[1] + o[1], q[2] + o[2]); key = (T.canon(r), t)
                if key in where and r not in X[t]:
                    j, p = where[key]
                    lam = (r[0] - p[0], r[1] - p[1], r[2] - p[2])
                    cands.append((j, lam))
        for cand in dict.fromkeys(cands):
            pl2 = tuple(sorted(pl + (cand,)))
            if pl2 in tried:
                continue
            tried.add(pl2)
            res = dfs(pl2)
            if res:
                return res
        return None
    return dfs(((start, (0, 0, 0)),)), nodes[0]


def rank2d(vs):
    """Rank, primitive basis (as doubled vectors) and determinant-in-cube-units of the lattice generated by in-plane
    doubled vectors vs (all with s = 0), via 2D Hermite form on (x, y) = v/2's first two coordinates."""
    rows = [[v[0] // 2, v[1] // 2] for v in vs if any(v)]
    basis = []
    for col in range(2):
        live = [r for r in rows if r[col] != 0]; rest = [r for r in rows if r[col] == 0]
        while len(live) > 1:
            live.sort(key=lambda r: abs(r[col])); piv = live[0]; new = [piv]
            for r in live[1:]:
                q = r[col] // piv[col]; r2 = [r[0] - q * piv[0], r[1] - q * piv[1]]
                (new if r2[col] else rest).append(r2)
            live = new
        if live:
            basis.append(live[0])
        rows = [r for r in rest if any(r)]
    cube = [(x, y, -x - y) for x, y in basis]
    det = abs(basis[0][0] * basis[1][1] - basis[0][1] * basis[1][0]) if len(basis) == 2 else None
    return len(basis), cube, det


def own_period(seq):
    n = len(seq)
    return next(p for p in range(1, n + 1) if n % p == 0 and all(seq[(t + p) % n] == seq[t] for t in range(n)))


def far_partner(v):
    """A far in-plane doubled vector not parallel to v (cube vector v)."""
    for w in [(1, -1, 0), (0, 1, -1), (1, 0, -1)]:
        if v[0] * w[1] - v[1] * w[0] != 0:
            return tuple(FAR * c for c in w)


def analyse(n, st):
    T = Space(torus_gens(*st['L']), walls=(1, 2 * M - 1)); Tn = Space(torus_gens(*st['L']))
    x0 = T.state(st['cells']); P = st['P']
    orbit = T.run(x0, 2 * P)
    per = next((p for p in range(1, 2 * P + 1) if orbit[p] == x0), None)
    rec = dict(n=n, src=st['src'], torus=st['L'], file_period=P, period=per, pop=len(x0))
    ph = orbit[:P]
    rec['walls_irrelevant'] = Tn.run(x0, 2 * P) == orbit
    rec['oracle_H'], rec['oracle_mismatch_gen'] = oracle_check(st, T, ph)
    U = frozenset().union(*ph)
    rec['union'] = len(U); rec['parts'] = []
    free = Space(FREE)
    comps = st_components(ph, T)
    for ci, (lift, diffs) in enumerate(comps):
        r, cube, det = rank2d(diffs)
        q = [frozenset(p for (c, u), p in lift.items() if u == t) for t in range(P)]      # lifted restricted orbit
        part = dict(cells=len(set().union(*q)), rank=r, own_period=own_period(q))
        cp = [own_period([c in x for x in q]) for c in sorted(set().union(*q))]
        part['cell_periods'] = {str(k): cp.count(k) for k in sorted(set(cp))}
        if r == 0:
            st_, R, X = window_lift(ph, T, set().union(*q), free)
            part['window'] = st_
            if X:
                part['window_cells'] = len(R)
                part['window_projection'] = sorted(set().union(*[T.state(x) for x in X]))
                part['window_period'] = own_period(X)
            part['kind'] = 'finite'
            if part['own_period'] > 1:
                res, nn = placement_search(ph, T, comps, ci, free)
                part['placement_nodes'] = nn
                if res:
                    pl, X = res
                    part['placement'] = dict(pieces=len(pl), cells=len(set().union(*X)), period=own_period(X),
                                             projection=sorted(set().union(*[T.state(x) for x in X])))
                    cov_extra = part['placement']['projection']
            part['exact_free_orbit'] = all(free.step(free.state(q[t])) == free.state(q[(t + 1) % P]) for t in range(P))
            part['projection_one_to_one'] = all(len(T.state(x)) == len(x) for x in q)
        elif r == 1:
            v = cube[0]; part['kind'] = 'wire'; part['v'] = v
            S = Space([tuple(2 * c for c in v), far_partner(v), (FAR, 0, 0)])
            qs = [S.state(x) for x in q]
            part['exact_line_orbit'] = all(S.step(qs[t]) == qs[(t + 1) % P] for t in range(P))
            part['line_own_period'] = own_period(qs)
        else:
            a, k, b = st['L']
            part['kind'] = 'sheet'; part['index_in_torus_lattice'] = det // (a * b); part['basis'] = cube
        rec['parts'].append(part)
    cov = set()
    for p in rec['parts']:
        cov |= set(map(tuple, p.pop('window_projection', [])))
        if 'placement' in p:
            cov |= set(map(tuple, p['placement'].pop('projection')))
    rec['window_cover'] = len(cov)
    moving = [p for p in rec['parts'] if p['own_period'] > 1]
    kinds = {p['kind'] for p in moving}
    rec['class'] = 'sheet' if 'sheet' in kinds else 'wire' if 'wire' in kinds else 'finite'
    return rec, ph, T


def mirror_check(ph, T, L):
    """Symmetries g(p) = m(p) + tau of the torus orbit with m the mirror (x, y, z) -> (z, y, x) and tau one of the
    a*b in-plane cube translations of the torus: shifts k with g(phase t) = phase t+k for all t.  Reports whether g is
    an involution of the torus (m(tau) + tau in the lattice: a mirror, possibly about a shifted plane) and which cells
    it fixes."""
    a, k_, b = L; P = len(ph); res = []
    U = frozenset().union(*ph)
    cp = {c: own_period([c in x for x in ph]) for c in U}
    lat_ok = all(T.canon((g[2], g[1], g[0])) == T.canon((0, 0, 0)) for g in torus_gens(*L)[:2])
    for x in range(a):
        for y in range(b):
            tau = (2 * x, 2 * y, -2 * x - 2 * y)
            g = lambda p: T.canon((p[2] + tau[0], p[1] + tau[1], p[0] + tau[2]))
            shifts = [k for k in range(P) if all(frozenset(map(g, ph[t])) == ph[(t + k) % P] for t in range(P))]
            if shifts:
                inv = T.canon((tau[2] + tau[0], 2 * tau[1], tau[0] + tau[2])) == T.canon((0, 0, 0))
                fixed = sorted(c for c in U if g(c) == c)
                res.append(dict(tau_cube=(x, y, -x - y), shifts=shifts, involution=inv, fixed_cells=len(fixed),
                                fixed_cell_periods=sorted(cp[c] for c in fixed)))
    return dict(mirror_preserves_lattice=lat_ok, symmetries=res,
                cell_periods={str(p): list(cp.values()).count(p) for p in sorted(set(cp.values()))})


def main():
    t0 = time.time(); states = load(); out = []
    print(f'{len(states)} states; tori {sorted(set(s["L"] for s in states))}')
    for n, st in enumerate(states):
        rec, ph, T = analyse(n, st)
        if n == 27:
            rec['mirror'] = mirror_check(ph, T, st['L'])
        out.append(rec)
        print('%2d %-16s P%-3d per %-3s walls-irrel %s oracle(H=%d) %s | ' % (
            n, rec['src'], rec['file_period'], rec['period'], rec['walls_irrelevant'], rec['oracle_H'],
            'ok' if rec['oracle_mismatch_gen'] is None else 'MISMATCH@%d' % rec['oracle_mismatch_gen']) + rec['class'] + ' cover %d/%d : ' % (rec['window_cover'], rec['union']) +
            '  '.join('%s P%d u%d%s' % (p['kind'], p['own_period'], p['cells'],
                                        ((' window:%s%s' % (p['window'], ('(%d cells,P%d)' % (p['window_cells'], p['window_period'])) if p['window'] == 'exact' else '')) if p['kind'] == 'finite' else '') + ((' PLACED(%d pieces,%d cells,P%d)' % (p['placement']['pieces'], p['placement']['cells'], p['placement']['period'])) if 'placement' in p else (' noplace(%d)' % p['placement_nodes'] if 'placement_nodes' in p else '')) + (' exact' if p.get('exact_free_orbit') or p.get('exact_line_orbit') else (' NOT-EXACT' if p['kind'] != 'sheet' else ' idx%d' % p['index_in_torus_lattice']))
                                        + (' v=%s' % (p['v'],) if p['kind'] == 'wire' else ''))
                      for p in rec['parts'] if p['own_period'] > 1 or p['kind'] != 'finite'), flush=True)
    json.dump(out, open(os.path.join(HERE, 'z13_out.json'), 'w'), indent=0)
    cls = {}
    for r in out:
        cls.setdefault(r['class'], []).append(r['n'])
    print({k: (len(v), v) for k, v in cls.items()})
    print('mirror (state 27):', out[27].get('mirror'))
    print(f'done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
