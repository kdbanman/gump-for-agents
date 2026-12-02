# blast/b2drift (2026-12-02): the lower bound ln τ ≥ c·A on wrapped faces of the dice surrogate

Angle given: prove ln τ ≥ c·A on faces growing in both directions by "concentration plus a deterministic drift of
local statistics" (a set G of states with P(X′ ∉ G | x) ≤ e^(−cA) on G). **Outcome: the bound is not proved; the
route is proved impossible, in three forms; the area law is reduced to one finite statement S, which is measured
but far from certifiable.** Everything is in `PROOF.md`; this file lists results, commands and what was not checked.

## Results

1. **[proved] N1, the path obstruction** (`PROOF.md` §2). For every set G of non-empty states of the face
   (H,K),(0,D) and every T ≥ 1: max_{x∈G} P_x(X_T ∉ G) ≥ d*^(3D(2T+1)+3)/(HD), d* = 2541/31250. A return set G with
   look-ahead T therefore certifies at most ln τ ≤ 2.5095·(3D(2T+1)+3) + ln(HDT): O(T√A) on faces with H ≥ D
   (13.1·√A + ln A at T = 1), O(ln length) on tubes. An area law needs T ≥ cH/5.02 − 1/2. The proof kills the face
   one unit cell at a time: every stage costs only the cells next to what is already dead, and somewhere on the way
   the forced chain leaves G.
   Test: `python3 n1check.py 1 0 2`, `python3 n1check.py 1 1 3` (exact, dense kernel; bound 5.5e-05 and 1.7e-05
   against the smallest exit over ALL sets, 0.2786 and 0.3393; no violation among 2000 random sets either).
2. **[measured, exact] how much the best set loses on small faces.** `python3 peel.py 1 1 3 6`,
   `python3 peel.py 2 0 2 6` (2.5 min): the best one-step invariant set certifies ln τ ≥ 1.081 of 2.6946 (9 cells)
   and 1.546 of 3.9818 (12 cells), 40% and 39%; with T = 6 steps 79% and 76%. (Peeling is exactly optimal: docstring.)
3. **[proved] N2, frequency sets have no margin** (§3). For any window, any set K of pattern-frequency vectors, any
   δ > 0 and fixed T: if "ν(x) ∈ K ⟹ the δ-ball about E[ν(X_T)|x] is in K" held on all large covers
   (nH,nK),(0,nD) of a face carrying one state with ν ∈ K, then K would contain the empty state. Half-empty typical
   states are fixed points of every frequency statistic up to boundary terms. The LP of the brief is infeasible.
   Illustration: `python3 checks.py n2 80` (the 14-vector of (s,k) frequencies of a half-emptied typical state moves
   by 0.033 in ℓ¹ in one step, a full typical state by 0.028; the first is at 1.02 from the empty state, Σa_i/A = 0.28).
4. **[proved] N3, products over blocks** (§4). For w = 1 − ∏_B φ_B(x_B) (periodic blocks and factors), P w is
   explicit by the product kernel, and P w ≥ μ w forces −ln(1 − μ) ≤ C·√A along (nH,nK),(0,nD), n ∈ n_1ℕ: Jensen's
   gap is a loss per block per step in the living bulk, the gain is only at the seams.
   Tests: `python3 checks.py n3` (identity to 2.4e-15 on the 12-cell torus; Lemma J on 20000 random laws).
5. **[proved, given the standard planar fact (PF)] R, the reduction** (§6). If S(L,T,H,ε) holds (a good block makes
   itself and its four neighbours good T steps later with probability ≥ 1 − ε, whatever the rest of the layer is)
   with ε ≤ 10^(−9(4m+1)²), m = 1 + ⌈T/L⌉, then ln τ ≥ (1.28/(3L²))·A + ln T − 1 on every face (LH′,LK′),(0,LD′) with
   block systole > 2m. Lemma P (sparse closures on a path, by a Peierls count) is proved in §6; its deterministic
   part was tested by enumeration: `sh -c 'for n in 4 5 6 7 8 10; do for q in 0.10 0.20 0.30 0.40; do python3
   percheck.py $n $q 3000 $n; done; done; for n in 4 6 8 10; do for q in 0.05 0.15 0.3; do python3 percheck.py $n $q
   1500 7 0.97; done; done'` (`data_percheck.txt`: 29,000 bad instances, 0 failures; largest circuit length per
   closed site 6.0 against the 14 used).
6. **[measured] evidence for S** (`sh run_drop.sh`, 4 min; `python3 droptab.py`; `data_drop_final.txt`,
   `data_drop_raw.txt`). Block of L × L unit cells, good := at least a quarter of its 3L² cells alive, T = 8L.

   | L (cells) | start | outside | P(all dead) | P(block or a neighbour block not good at T) | runs |
   |---|---|---|---|---|---|
   | 2 (12) | density ½ | empty | 0.131 | 0.386 | 20000 |
   | 3 (27) | density ½ | empty | 0.0032 | 0.045 | 20000 |
   | 4 (48) | density ½ | empty | 0 | 0.00117 ± 0.00017 | 40000 |
   | 5 (75) | density ½ | empty | 0 | 1.7e-05 (1 event) | 60000 |
   | 6 (108) | density ½ | empty | 0 | 0 | 60000 |
   | 4 | density ½ | full | 0 | 0.0009 | 20000 |
   | 4 | density ½ | product 0.15, 0.3, 0.5, 0.7, 0.85 | 0 | 0.0003, 0.0005, 0.0004, 0.0005, 0.0003 | 20000 each |
   | 4 | density ½ | all X and Y alive | 0 | 0.0007 | 20000 |
   | 4 | cut from a living face | empty, product 0.5, full | 0 | 0.0007, 0.0002, 0.0016 | 10000 each |
   | 4 | all X and Y alive | empty, product 0.5, full | 0 | 0.0003, 0.0003, 0.0010 | 10000 each |
   | 4 | full | empty, product 0.5 | 0 | 0.0019, 0.0007 | 10000 each |

   ln of the last column for the empty outside: −0.95, −3.09, −6.75, −11.0 at L = 2…5, about 1.5 − 0.5·L² from L = 3.
   Front of the living phase into the empty layer: 0.24 unit cells per generation
   (`python3 front.py speed 80 12 6 100 200 1`: occupied columns 12.8 → 56.3 between t = 10 and 100, two fronts).
   A full block in a full layer is dead in one step (last row of the raw file): S needs a good set, not a density.

## What stands between S and a certificate (PROOF.md §7)

S quantifies over all 2^(3L²((2m+1)²−1)) outsides and over every block state called good; the chain is not attractive,
so no extreme outside exists; "a quarter alive" is not a valid good set; the Peierls threshold of R is 10^(−12321)
at T = 8L. By N1 any set-based certificate needs T ∝ L, and bounded-difference concentration over T steps loses T⁵
in the exponent: the concentration route cannot deliver S. A proof needs either an analytic handle on the motion
of the boundary between the living and the empty phase in the worst case, or a comparison in which the outside
enters only through a quantity that can be bounded (none found).

## Bearing on the owner's journal and on the other arms

- For tubes (`b2tube`): N1 says no return set with bounded look-ahead certifies more than C + ln(length); a block
  argument must look ahead a time proportional to the block, as percolation comparisons do.
- The measured front speed 0.24 and the droplet table say the surrogate's living phase invades the empty one from
  12 cells up (87% of 12-cell droplets, 99.7% of 27-cell ones): the "point of no return" of the surrogate is a
  handful of cells, as on gump.

## Files

`kern.py` (exact table, graph, stepper; `python3 kern.py check` prints ALL OK: graph = `rigour/geom.py` on 8 tori,
stepper counts = graph with a negative control, dense kernel = `rigour/dense.py` to 1e-15, ln τ = 2.6946266059 and
3.9818365883), `peel.py`, `n1check.py`, `checks.py`, `percheck.py`, `front.py`, `run_drop.sh`, `droptab.py`,
`PROOF.md`, `PREDICTIONS.md`, `data_*.txt`.

## Not checked

- (PF) (one boundary circuit for a 4-connected set with \*-connected complement; at most 2·3^ℓ circuits) is quoted.
  `percheck.py` tests that the components have no holes and the inequalities of Lemma P, not the count of circuits.
- N2 and N3 only for the covers (nH,nK),(0,nD); constants of R not optimised; nothing in Lean.
- The Monte Carlo used numpy's generator, one seed per row; errors are binomial; no adversarial search over
  outsides or block states was run, so the table is not evidence about the worst case.
- The stepper is validated against `rigour/geom.py` and `rigour/dense.py` (the surrogate's own references), not
  against `reference/oracle.py`: the surrogate is not gump.
