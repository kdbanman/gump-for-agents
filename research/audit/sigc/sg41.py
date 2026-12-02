#!/usr/bin/env python3
"""SG41 re-derived with the audit's sparse stepper (sparse.py): push 8b's reader and push 9's call line on one store.

    python3 sg41.py orc        the review's three scenarios: my stepper against reference/oracle.py at EVERY generation
                               (a box where nothing wraps), then the same statements the review prints
    python3 sg41.py inside [k j [pad]]
                               an inside placement in which the line's cells outlive the CALL (default d^5 f, reader
                               on the last d), on the oracle at every generation to 402
    python3 sg41.py reader | stand | seq | write | lineread
                               the review's five tables with my stepper, printed in the format of
                               research/audit/signals9/out/coexist_*.txt so that `diff` is the comparison

Read from committed files, cells only: research/signals/push9/objects/call9.json (the two caps, the stators and
sites of the wire family, the 162 cells of the call line, the two cells of the CALL, the crossing unit) and
research/signals/push8b/objects/read-echo-B-small.json (the 169 cells of the reader, the 4 cells of its probe).
Reused from the review's a9.py / coexist9.py as definitions of the experiment, rewritten here: how a word of hex
letters is laid as a capped wire (unit u = stators + the sites of the letter's bits, moved (2u, 0, -2u)); the store
of N = 70 units from unit 4 with the stretch d^k f at w = crossing + 1; R@u / L@u = the stator (0,1,2) / (0,1,4) of
unit u removed; the times of set, add, CALL; a read = the probe flipped, classed by the cells in which the probed run
differs from the unprobed one 30 generations on (2: echo, 0: nothing); the line's frame (x,y,z) -> (x,-z,-y) + (28,-34,-72).
"""
import sys, os, json, time, itertools
import numpy as np
import tube as T, sparse as S

_D = json.load(open(os.path.join(T.ROOT, 'research', 'signals', 'push9', 'objects', 'call9.json')))
CAPL = [tuple(c) for c in _D['capL']]; CAPR = [tuple(c) for c in _D['capR']]
STATORS = [tuple(c) for c in _D['stators']]; SITES = [tuple(c) for c in _D['sites']]
LINE_C = [tuple(c) for c in _D['runs'][0]['extra']]; CALL_C = [tuple(c) for c in _D['runs'][0]['ops'][3][2]]
CROSS = 4 + _D['runs'][0]['crossings'][0]
_R = json.load(open(os.path.join(T.ROOT, 'research', 'signals', 'push8b', 'objects', 'read-echo-B-small.json')))
READER0 = [tuple(q) for q in _R['cases'][0]['reader']]; PROBE0 = [tuple(q) for q in _R['cases'][0]['probe']]
assert len(set(LINE_C)) == 162 and len(CALL_C) == 2 and len(set(READER0)) == 169 and len(PROBE0) == 4
assert STATORS == [(0, 1, 2), (0, 1, 4)] and len(SITES) == 4

N, FIRST = 70, 4
c = CROSS; w = c + 1
tr = T.tr
LINE = S.enc(LINE_C); CALL = S.enc(CALL_C)
reader = lambda U: S.enc([tr(q, U) for q in READER0])
probe = lambda U: S.enc([tr(q, U) for q in PROBE0])
RST = lambda u: S.enc([tr(STATORS[0], u)]); LST = lambda u: S.enc([tr(STATORS[1], u)])


def unit_cells(h, u):
    return [tr(q, u) for q in STATORS] + [tr(SITES[j], u) for j in range(4) if h >> j & 1]


def wire_cells(word, first=FIRST):
    cells = [q for i, ch in enumerate(word) for q in unit_cells(int(ch, 16), first + i)]
    return cells + [tr(q, first - 4) for q in CAPL] + [tr(q, first + len(word)) for q in CAPR]


def wire(word):
    return S.enc(wire_cells(word))


def W(k, o=0):
    wd = ['7'] * N
    for j in range(k):
        wd[w + o + j - FIRST] = 'd'
    if k:
        wd[w + o + k - FIRST] = 'f'
    return ''.join(wd)


def letters(K, n=N, first=FIRST):
    """The word read from the cells in the store wire's widened tube; '?' where a unit is not a family unit."""
    by = {}
    for q in S.dec(K):
        if -3 <= q[0] + q[1] + q[2] <= 9 and -3 <= q[0] - q[1] + q[2] <= 9:
            by.setdefault(q[0] >> 1, set()).add(tr(q, -(q[0] >> 1)))
    out = []
    for u in range(first, first + n):
        loc = by.get(u, set())
        out.append('%x' % sum(1 << j for j in range(4) if SITES[j] in loc) if set(STATORS) <= loc and loc - set(STATORS) <= set(SITES) else '?')
    return ''.join(out)


def rle(wd):
    out = []
    for ch, g in itertools.groupby(wd):
        n = len(list(g)); out.append(ch if n == 1 else f'{ch}^{n}' if n > 3 else ch * n)
    return ' '.join(out)


def run(K, gens, cap=None):
    return S.step(K, gens, cap=cap or max(4 * len(K) + 4096, 20000))


def stands(K, gens=40):
    return S.same(run(K, gens), K) and S.same(run(K, 2), K)


def read(K, U):
    A, Bq = K, S.xor(K, probe(U))
    A, Bq = run(A, 30), run(Bq, 30)
    if A is None or Bq is None:
        return 'burn', None
    d30 = len(S.xor(A, Bq)); res = None
    for g in range(30, 161, 2):
        if S.same(A, Bq):
            res = g; break
        A, Bq = run(A, 2), run(Bq, 2)
        if Bq is None or len(Bq) > 3000:
            return 'burn', None
    return {2: 'echo', 0: 'nothing'}.get(d30, f'other({d30})'), res


def describe(K, U, fixed):
    if K is None:
        return 'burn'
    if S.has(K, fixed):
        lw = letters(S.minus(K, fixed))
        if '?' not in lw and S.same(K, S.union(wire(lw), fixed)):
            return rle(lw)
    return f'{len(K)} cells; line {"ok" if S.has(K, LINE) else "changed"}; reader {"ok" if S.has(K, reader(U)) else "changed"}'


def disjoint_union(*parts):
    K = parts[0]
    for p in parts[1:]:
        K = S.union(K, p)
    return K, len(K) == sum(len(p) for p in parts)


def cmd_reader():
    for k, U, want in ((0, w + 6, 'echo'), (6, w + 2, 'nothing'), (6, w + 3, 'nothing'), (6, w + 9, 'echo'), (6, w - 5, 'echo')):
        K, _ = disjoint_union(wire(W(k)), reader(U))
        st = stands(K); cls, res = read(K, U) if st else ('-', None)
        print(f'{"PASS" if st and cls == want else "FAIL"}  store {rle(W(k))} + reader at w{U - w:+d} (no line): stands {st}; read: {cls}, '
              f'identical to the unprobed run from {res} generations after the probe')
    print('# which units the reader stands at, beside d^k f (first d at w), no line: j = U - w from -8 to 12')
    for k in (0, 1, 2, 3, 5):
        print(f'  k = {k}: ' + ''.join('.' if stands(disjoint_union(wire(W(k)), reader(w + j))[0]) else 'x' for j in range(-8, 13)))


def cmd_stand():
    print('# store d^k f armed (first d at w = CROSS + 1) + call line + reader at w + j.  "." stands (40 generations, period 2), "x" not,')
    print('# "L" the line and the reader alone (no store) do not stand together.   j = -12 .. 16')
    pair = {j: stands(S.union(LINE, reader(w + j))) for j in range(-12, 17)}
    for k in range(0, 8):
        row = ''
        for j in range(-12, 17):
            K, dis = disjoint_union(wire(W(k)), LINE, reader(w + j))
            row += 'L' if not pair[j] else '.' if dis and stands(K) else 'x'
        print(f'  k = {k}: {row}')


def cmd_seq():
    print('# for every standing arrangement: read; CALL; 400 generations; read again')
    for k in range(0, 8):
        for j in range(-12, 17):
            U = w + j
            fixed = S.union(LINE, reader(U))
            K, dis = disjoint_union(wire(W(k)), LINE, reader(U))
            if not dis or not stands(K):
                continue
            r1, res1 = read(K, U)
            K2 = run(S.union(K, CALL), 400, cap=80000)
            d = describe(K2, U, fixed)
            r2 = read(K2, U) if K2 is not None and S.has(K2, fixed) and stands(K2) else ('-', None)
            print(f"k = {k} reader at w{j:+d}: read {r1} (restored +{res1}); CALL -> {d}; read {r2[0]}", flush=True)


def cmd_write():
    print('# empty wire + line + reader at w + j, everything in place; then by signals only:')
    print('#   t=0 set (R@c-10, L@c+13)   t=120 read   t=300 add (L@c+12)   t=420 add (L@c+12)   t=540 read   t=720 CALL   t=1100 read')
    for j in range(-12, 31):
        U = w + j
        fixed = S.union(LINE, reader(U))
        K, dis = disjoint_union(wire(W(0)), LINE, reader(U))
        if not dis or not stands(K):
            print(f'reader at w{j:+d}: does not stand with the empty wire and the line'); continue
        log = []

        def do(K, rem=(), mk=None, gens=120):
            for q in rem:
                if not S.has(K, q):
                    return None
                K = S.minus(K, q)
            if mk is not None:
                K = S.union(K, mk)
            return run(K, gens, cap=80000)
        K1 = do(K, rem=[RST(c - 10), LST(c + 13)]); log.append('set -> ' + describe(K1, U, fixed))
        ok = K1 is not None and S.has(K1, fixed) and stands(K1)
        if ok:
            log.append('read ' + read(K1, U)[0])
            K2 = do(run(K1, 60), rem=[LST(c + 12)]); log.append('add -> ' + describe(K2, U, fixed))
            ok = K2 is not None and S.has(K2, fixed) and stands(K2)
        if ok:
            K3 = do(K2, rem=[LST(c + 12)]); log.append('add -> ' + describe(K3, U, fixed))
            ok = K3 is not None and S.has(K3, fixed) and stands(K3)
        if ok:
            log.append('read ' + read(K3, U)[0])
            K4 = do(K3, mk=CALL, gens=400); log.append('CALL -> ' + describe(K4, U, fixed))
            ok = K4 is not None and S.has(K4, fixed) and stands(K4)
        if ok:
            log.append('read ' + read(K4, U)[0])
        print(f'reader at w{j:+d}: ' + '; '.join(log), flush=True)


LT = (28, -34, -72)
lcell = lambda q, u=0: (lambda p: (p[0] + LT[0], -p[2] + LT[1], -p[1] + LT[2]))(tr(q, u))


def with_lword(K, word, first):
    new = S.enc([lcell(q) for i, ch in enumerate(word) for q in unit_cells(int(ch, 16), first + i)])
    old = S.enc([lcell(q) for i in range(len(word)) for q in unit_cells(0xb, first + i)])
    assert S.has(K, old)
    return S.union(S.minus(K, old), new)


def cmd_lineread():
    print('# the call line as a reader: a word of the line, the stretch d^k f with its first unit at CROSS + 1 + o.')
    print('# kept: rows where store and line are exactly restored 300 generations on; sig = cells in which the line differs from the')
    print('# free line with the same word, 34 and 44 generations after a launch at line unit 6 (the crossing is passed at about 30)')
    rg = ['9f', '9df', '9ddf', '9dddf', '9f9f', '9fb9f', '9fbb9f', '9fbbb9f', '9df9f', '9f9df', '9df9df']
    lg = ['7', '77', '777', '7b7', '7bb7', '7bbb7']
    table = {}; nrest = 0; nz = 0
    for wd, first in [(x, 6) for x in rg] + [(x, 25 - len(x)) for x in lg]:
        free = with_lword(LINE, wd, first)
        f34, f44 = run(free, 34), run(free, 44)
        for k in (0, 3):
            for o in (range(-8, 9) if k else (0,)):
                st = wire(W(k, o))
                K0 = S.union(st, LINE)
                K = with_lword(K0, wd, first)
                a34 = run(K, 34); a44 = run(a34, 10); fin = run(a44, 256, cap=80000)
                restored = S.same(fin, K0)
                sig = (len(S.xor(S.minus(a34, st), f34)), len(S.xor(S.minus(a44, st), f44))) if restored else None
                table[(wd, k, o)] = sig
                nrest += restored; nz += sig == (0, 0)
    for wd in rg + lg:
        row = []
        for k in (0, 3):
            for o in (range(-8, 9) if k else (0,)):
                s = table[(wd, k, o)]
                row.append(('k0' if not k else f'{o:+d}') + ':' + ('x' if s is None else f'{s[0]}/{s[1]}'))
        print(f'{wd:>10}  ' + ' '.join(row))
    print(f'# {len(table)} runs ({len(rg) + len(lg)} words x (the empty wire + 17 offsets of d^3 f)); store and line restored in {nrest}; the line differs from the free line in 0/0 cells in {nz} of those')


def play_both(name, start, ops, T_, pad=12):
    """My stepper and oracle.step in lockstep, compared at every generation; ops {t: (keys removed, keys made)}."""
    t0 = time.time()
    reach = [q for r, m in ops.values() for q in list(S.dec(r)) + list(S.dec(m))]
    bx = S.Box(list(S.dec(start)), reach=reach, pad=pad); K = start; out = {}; same = True
    for g in range(T_ + 1):
        if g in ops:
            r, m = ops[g]
            assert S.has(K, r) and len(np.intersect1d(K, m)) == 0
            K = S.union(S.minus(K, r), m)
            for q in list(S.dec(r)) + list(S.dec(m)):
                bx.flip(q)
        same &= np.array_equal(bx.keys(), K)
        out[g] = K
        if g < T_:
            K = S.step(K); bx.step()
    print(f'{name}: my stepper = oracle.step at every generation 0..{T_}: {same}; array {bx.shape}; {time.time() - t0:.0f} s', flush=True)
    return out


def oracle_read(base, U, label):
    cells = list(S.dec(base)); pr = list(S.dec(probe(U)))
    oa = S.Box(cells, reach=pr); ob = S.Box(cells, reach=pr)
    for q in pr:
        ob.flip(q)
    A, Bq = base, S.xor(base, probe(U))
    oa.step(30); ob.step(30); A = S.step(A, 30); Bq = S.step(Bq, 30)
    d30 = len(S.xor(oa.keys(), ob.keys())); ok = np.array_equal(oa.keys(), A) and np.array_equal(ob.keys(), Bq)
    oa.step(30); ob.step(30); A = S.step(A, 30); Bq = S.step(Bq, 30)
    ok &= np.array_equal(oa.keys(), A) and np.array_equal(ob.keys(), Bq)
    print(f'      {label} (oracle; my stepper equal at 30 and 60: {ok}): the probed run differs from the unprobed one in {d30} cells 30 generations on '
          f'and in {len(S.xor(oa.keys(), ob.keys()))} cells 60 generations on')


def cmd_orc():
    e = S.enc([])
    U = w + 14; fixed = S.union(LINE, reader(U))
    K, dis = disjoint_union(wire(W(0)), LINE, reader(U)); assert dis
    ops = {0: (S.union(RST(c - 10), LST(c + 13)), e), 180: (LST(c + 12), e), 300: (LST(c + 12), e), 420: (e, CALL)}
    st = play_both('(a) reader at w+14, line, empty wire: set at 0, add at 180 and 300, CALL at 420', K, ops, 620)
    for t, want in ((120, W(1)), (298, W(2)), (418, W(3)), (620, W(0))):
        print(f'      t = {t}: whole state = {rle(want)} + line + reader: {S.same(st[t], S.union(wire(want), fixed))}')
    for t in (120, 360, 620):
        oracle_read(st[t], U, f'read launched at t = {t}')
    U = w + 3; fixed = S.union(LINE, reader(U)); K, dis = disjoint_union(wire(W(5)), LINE, reader(U)); assert dis
    print(f'(b) d^5 f armed, reader at w+3 (inside the stretch): stands {stands(K)}')
    oracle_read(K, U, 'read')
    st = play_both('(b) then a CALL', K, {0: (e, CALL)}, 90)
    print(f'      t = 90: {len(st[90])} cells (start {len(K)}); line {"ok" if S.has(st[90], LINE) else "changed"}; reader {"ok" if S.has(st[90], reader(U)) else "changed"}; '
          f'the store wire\'s letters: {rle(letters(st[90]))}')
    U = w - 6; fixed = S.union(LINE, reader(U)); K, dis = disjoint_union(wire(W(4)), LINE, reader(U)); assert dis
    st = play_both('(c) d^4 f armed, reader at w-6 (left of the line): a CALL', K, {0: (e, CALL)}, 120)
    print(f'      t = 120: {len(st[120])} cells (start {len(K)}); line {"ok" if S.has(st[120], LINE) else "changed"}; reader {"ok" if S.has(st[120], reader(U)) else "changed"}')


def cmd_inside():
    """One of the three inside placements in which the line outlives the CALL, on the oracle: d^5 f, the reader on the
    last d (w + 4), CALL at 0; my stepper against oracle.step at every generation to 402."""
    e = S.enc([]); k, j = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (5, 4)
    U = w + j; K, dis = disjoint_union(wire(W(k)), LINE, reader(U)); assert dis and stands(K)
    st = play_both(f'd^{k} f armed, reader at w+{j}, a CALL', K, {0: (e, CALL)}, 402, pad=int(sys.argv[4]) if len(sys.argv) > 4 else 30)
    for t in (400, 402):
        print(f'      t = {t}: {len(st[t])} cells (start {len(K)}); all 162 cells of the line present: {S.has(st[t], LINE)}; reader present: {S.has(st[t], reader(U))}; '
              f'store wire\'s letters: {rle(letters(st[t]))}')


if __name__ == '__main__':
    t0 = time.time()
    globals()['cmd_' + sys.argv[1]]()
    print(f'# {time.time() - t0:.0f} s')
