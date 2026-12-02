#!/usr/bin/env python3
"""lean_front: what the Lean proof of the call law rests on that the paper proof does not, checked with cp.py.

    python3 lean_front.py            (about 15 s)

The Lean files (read-only checkout research/scratch/blast-wt3/research/blast/lean/, read as text, nothing built):
1  Gump/CallData.lean: `line`, `callCells`, `cross` are call9.json's run 0 `extra`, `ops[3]` and 4 + crossings[0].
2  Gump/CallProof.lean proves (b) by an induction on TIME: V_k at generation 28 + 2n (n >= 2) is the hex word `VW k n`
   (pulses, then the front `f b 9` at units c + n - 2 .. c + n, then what is left of the stretch; three end words).
   VW is transcribed below from the definitions Vg, Ve1, Ve2, Vf (crossing at unit 0) and compared with cp's run of
   V_k, whole state on the capped wire, k = 1..40, n = 2..k + 8.  The paper proof never uses this closed form.
3  consequences of the closed form that the paper proof gets otherwise: the train first at n = k + 3 (t = 2k + 34);
   W(k) (letters 7 or b on every unit <= c + 5 at t >= 44) for n >= 8.
"""
import os, re, sys, json
import cp
from cp import C, W, E1, T0, LINE, CALL
import base

# 2 -- VW k n u, transcribed from Gump/CallProof.lean lines 21-45 (crossing at unit 0; letters as numbers)
def Vg(k, n, u):
    if u <= n - 3: return 11 if (3 - n <= u and (u - (3 - n)) % 2 == 0) else 7
    if u == n - 2: return 15
    if u == n - 1: return 11
    if u == n: return 9
    if u <= k: return 13
    if u == k + 1: return 15
    return 7


def Ve1(k, u):
    if u <= k - 2: return 11 if (2 - k <= u and (u - (2 - k)) % 2 == 0) else 7
    if u == k - 1: return 15
    if u == k: return 11
    return 7


def Ve2(k, u):
    if u <= k - 1: return 11 if (1 - k <= u and (u - (1 - k)) % 2 == 0) else 7
    if u == k: return 15
    return 7


def Vf(k, n, u):
    return 11 if (3 - n <= u < 3 - n + 2 * k and (u - (3 - n)) % 2 == 0) else 7


def VW(k, n, u):
    return Vg(k, n, u) if n <= k else Ve1(k, u) if n == k + 1 else Ve2(k, u) if n == k + 2 else Vf(k, n, u)



if __name__ == '__main__':
    T = cp.Tally()
    LEAN = os.path.join(cp.ROOT, 'research', 'scratch', 'blast-wt3', 'research', 'blast', 'lean', 'Gump')

    # 1 -- the data
    src = open(os.path.join(LEAN, 'CallData.lean'), encoding='utf-8').read()


    def pts(name):
        m = re.search(r'def %s : List Pt := \[(.*?)\]\n' % name, src, re.S)
        return [tuple(int(v) for v in t) for t in re.findall(r'⟨(-?\d+), (-?\d+), (-?\d+)⟩', m.group(1))]


    cross = int(re.search(r'def cross : Int := (\d+)', src).group(1))
    T.say(frozenset(pts('line')) == LINE and len(pts('line')) == 162 and pts('callCells') == CALL and cross == C,
          f'1  CallData.lean: line = the 162 cells of call9.json run 0 extra; callCells = {pts("callCells")} = its ops[3]; cross = {cross}')


    bad = []; first_train = {}; wbad = []
    for k in range(1, 41):
        nmax = k + 8
        tend = 28 + 2 * nmax
        out, collar, first, last = base.vrun(k, tend, nL=nmax + 12, nR=10)
        assert collar
        for n in range(2, nmax + 1):
            word = ''.join('%x' % VW(k, n, u - C) for u in range(first, last + 1))
            if out[28 + 2 * n] != cp.wire(word, first):
                bad.append((k, n))
            if set(word) <= set('7b') and k not in first_train:
                first_train[k] = n
            if n >= 8 and not all(VW(k, n, u) in (7, 11) for u in range(-60, 6)):
                wbad.append((k, n))
        # the standing store before the event (Lean: V k t = run (storeAt k) t for t < 29)
        if any(out[t] != out[t % 2] for t in range(29)):
            bad.append((k, 'standing'))
    T.say(not bad, f'2  V_k(28 + 2n) is the hex word VW k n of Gump/CallProof.lean, whole state on the capped wire, k = 1..40, n = 2..k + 8 '
          f'(cp stepper); failures {bad[:5]}')
    T.say(all(first_train[k] == k + 3 for k in first_train) and len(first_train) == 40 and not wbad,
          f'3  in the closed form the first n at which VW k n is a word over {{7, b}} is k + 3 (t = 2k + 34) for every k = 1..40; '
          f'for n >= 8 (t >= 44) every unit <= c + 5 holds 7 or b (the review\'s W(k)); failures {wbad[:5]}')
    sys.exit(T.end())
