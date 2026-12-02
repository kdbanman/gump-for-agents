#!/usr/bin/env python3
"""front: a second proof of part (b), by induction on TIME, with its finite base checked by cp.py.

    python3 front.py            (about 10 s)

Claim F.  On the infinite wire, for every k >= 1 and n >= 2, V_k(28 + 2n) = the hex word VW k n (lean_front.py: pulses
b at c + 3 - n, c + 5 - n, .., then f b 9 at c + n - 2 .. c + n, then d on c + n + 1 .. c + k and f on c + k + 1; the end
words for n = k + 1, k + 2; for n >= k + 3 the k pulses).  For n >= k + 3 this is part (b).

Proof.  Two generations move information two units (a cell's neighbours lie in its own unit and the two next to
it), so the slab of unit u at generation t + 2 is a function D of the five slabs u-2..u+2 at generation t.
 (i)   n = 2.  V_k(32) differs from the standing store only on units c-3..c+3 (E1 is in unit c at 29), and there it
       is a function of the store's letters on units c-7..c+7, which are 7^8 d^7 for every k >= 7.   [check 1]
 (ii)  n -> n + 1.  For every k and n the runs of five letters of VW k n, each with the letter VW k (n+1) has at the
       middle unit, form a finite list that no longer grows after k = 12 (the word is made of five pieces: plain
       wire, pulses two apart, the front, the stretch, the edge; a run of five sees at most two adjacent pieces once
       n >= 6 and k - n >= 5, and then it occurs for smaller k and n too).  D maps every run on the list to its
       letter.                                                                                       [checks 2, 3]
No seam path, no tape theorem and no induction on k are used; (b) follows at n >= k + 3 because VW k n is then the
train.  This is the decomposition of Gump/CallProof.lean (not built here), redone with cp.py.
"""
import sys, itertools
import cp
from cp import C, E1, T0
import base
from lean_front import VW

T = cp.Tally()

# check 1: the start, k = 1..40 (whole state), and the store's letters near the crossing
bad = []
for k in range(1, 41):
    out, collar, first, last = base.vrun(k, 32, nL=16, nR=10)
    word = ''.join('%x' % VW(k, 2, u - C) for u in range(first, last + 1))
    if out[32] != cp.wire(word, first) or not collar:
        bad.append(k)
    st = out[0]
    if any(abs(cp.unit(q) - C) > 3 for q in out[32] ^ st):
        bad.append((k, 'outside c-3..c+3'))
T.say(not bad, f'1  V_k(32) = VW k 2 (whole state, capped wire), and it differs from the standing store only on units c-3..c+3, '
      f'k = 1..40 (k >= 7: the same letters on c-7..c+7, so the same V_k(32) there); failures {bad[:4]}')


# check 2: the double-step function D on runs of five, computed by cp with two different surroundings
def D(run5):
    res = []
    for pad in ('7', 'd', 'b'):
        word = pad * 4 + ''.join('%x' % h for h in run5) + pad * 4
        s = cp.step(cp.step(cp.wire(word, -6, caps=False)))
        res.append(cp.slab(s, 0))
    assert res[0] == res[1] == res[2], 'the middle unit after two generations depends on more than five units'
    return res[0]


pairs_by_k = {}
for k in range(1, 41):
    P = set()
    for n in range(2, k + 9):
        for u in range(-n - 6, k + 9):
            P.add((tuple(VW(k, n, u + i) for i in range(-2, 3)), VW(k, n + 1, u)))
    pairs_by_k[k] = P
allp = set().union(*pairs_by_k.values())
upto = {K: set().union(*(pairs_by_k[k] for k in range(1, K + 1))) for K in range(1, 41)}
stable = min(K for K in upto if upto[K] == allp)
funct = len({p[0] for p in allp}) == len(allp)
wrong = [p for p in sorted(allp) if D(p[0]) != cp.letter_cells('%x' % p[1])]
T.say(not wrong and funct, f'2  the {len(allp)} (run of five letters of VW k n, letter of VW k (n+1) at the middle unit), k = 1..40, n = 2..k + 8: '
      f'two generations turn the middle unit of every run into exactly the cells of its letter, whatever stands beyond the five units '
      f'(three surroundings tried); exceptions {wrong[:3]}')
T.say(stable <= 12, f'3  the list is complete at k <= {stable}: no new run for k = {stable + 1}..40 ({[len(upto[K]) for K in (1, 2, 4, 6, 8, 10, 12, 20, 40)]} runs for k <= 1, 2, 4, 6, 8, 10, 12, 20, 40)')
sys.exit(T.end())
