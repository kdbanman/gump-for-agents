# blast/b2tube, second part: exact block games at every coin density and on two tubes, and a sharper percolation lemma

Agent: successor of `b2tube`, 2026-12-02 (from 05:43 UTC). Builds on `PROOF.md` (whose sections are not changed
here; the referee `ref-b2/REVIEW.md` found Lemma A, Claims 1–2, Theorem B, Theorem R, Lemma P and the Corollary
correct as stated). Labels: **[proved]** = complete argument written here or in `PROOF.md`; **[computed]** = an
exact recursion carried out in float64 (relative rounding error below 1e-11; not a proof unless said otherwise);
**[measured]** = Monte Carlo; **[conjectured]**.

## 0. Status

**The target (an unconditional theorem: S certified by an exact game at some coin density, then Theorem R) is not
reached, and the exact-game route fails at every size tried (12 and 18 cells on the tube (1,1); 12, 18 and 24
cells on the girth-one tube (1,0), the last at one density and one T).** What this part establishes:

1. **[computed] No coin density makes a 12-cell block (u = 2) or an 18-cell block (u = 3) of the tube (1,1)
   satisfy S with any useful ε.** The necessary value nec (§2, Lemma M (d)) is ≥ 0.328 on 128 densities of
   [0,1]² for T ≤ 8 (≥ 0.497 for T ≥ 2), and the least ε for which ANY good set exists, ε*, exceeds 0.8 at the
   three best (density, T) pairs at 12 cells, and is 0.856 at the best 18-cell pair. At 18 cells nec ≥ 0.218
   at the four densities tried (0.218 at (0.8, 0.3), T = 1; 0.233 at (0.6, 0.5), T = 4). The girth-one tube (1,0),
   the cheapest to compute and the hardest for the outside to kill, does better but not nearly enough: nec ≥ 0.419
   at 12 cells, ≥ 0.184 at 18 cells (121 densities), ε* = 0.49 at its best (T = 14), and at 24 cells (the largest
   exact game, 2²⁴ states) the deletion at ε = 0.135, T = 14 empties H in two passes although nec is already 0.078
   there: what fails is not survival but the closure of any good set under the game. Tables in §4.
2. **[proved] Lemma M**: S is monotone in the terminal function, good sets are closed under union, the largest good
   set is found by deletion, and nec ≤ ε* — so the scan's negative answer covers every good set H, not only the
   ones tried.
3. **[proved] Theorem B*** (§3): Theorem B of `PROOF.md` with the eroded-set constraint kept in the count. Its
   threshold is **1/9 = 0.1111** instead of φ⁻⁵ = 0.0902, with a better rate at every ε (x(0.09) = 4.53 instead
   of 2.78). Hence **Theorem R holds with ε ≤ 1/9** (Theorem R*). A computer-assisted certificate for the same
   count (Theorem B**, §3a) reaches **ε ≤ 27/200 = 0.135**, the end of this union bound (the count itself diverges
   at 0.1375). Consequence for the Monte Carlo evidence: the predecessor's worst measured failure at u = 12
   (72 cells), 0.103 ± 0.007, which the referee (T-R1) noted refutes S at u = 12 under φ⁻⁵, is below 0.135; u = 12
   is no longer excluded by the measurement, and stays below 0.135 against the 18-cell optimal players (0.1225 ±
   0.0073; u = 11: 0.131 ± 0.0075) [measured lower bounds only; u = 10 is refuted at 0.185].
4. **[proved, given a literature value] The ceiling of the method.** Any lemma that turns Claim 1's product bounds
   into an exponential lifetime needs ε < ε_c ≈ 0.2945 (independent closures satisfy the hypothesis and are
   subcritical above it); 12-cell blocks (nec ≥ 0.328 on the whole grid) and the 18-cell pairs tried (ε* > 0.7) are
   excluded for every such lemma, not only for Theorem B.

For T ≥ 2 the densities closest to working are near (0.5–0.6, 0.5–0.6) (12 cells) and (0.6, 0.5)–(0.5, 0.7)
(18 cells), not far from gump's (0.44, 0.42); the four deterministic corners are worst (nec = 1 at every T: the
adversary empties a half for certain).

## 1. Tools (all in this directory)

- `game2.py`: the game of `PROOF.md` §2 at any densities (ρ1, ρ2) and on any tube (H,K),(0,L) of range ≤ 2, in
  numpy. **Check:** at gump's densities it equals `game.py` to 3·10⁻¹⁶ for T ≤ 10 (both from the 12-cell
  segment); `python3 certify.py --brute 4 1 1 11/25 21/50 30` recomputes V_1 for f = 1[some half empty] at 30
  random states by brute force over all 1024 outside patterns in exact Fractions, with the neighbour counts read
  directly from `rigour/geom.py`'s ring: largest difference 4.4·10⁻¹⁶; the same on the tube (1,0)
  (`--brute 4 0 1 9/10 1/2 40`, `--brute 2 0 1 9/10 1/2 40`): ≤ 6.7·10⁻¹⁶.
- `gamec.c` + `game18.py`: the same recursion in C (ctypes), for segments up to 21–24 cells: the interior cells
  are summed out along a prefix tree of their (state, count) codes, so each partial sum is computed once for all
  states sharing it; 18 cells take 8–10 s per generation on the loaded machine. **Check:** `python3 game18.py
  check` equals `game2.py` to 7.8·10⁻¹⁶ (12 cells, tubes (1,1) and (1,0), three densities, six generations); and
  at the largest size used, `python3 check24.py 3` recomputes one step of the 24-cell girth-one game for a random V
  at three random states by a direct sum over all 2²⁴ next states and all 32 outside patterns, neighbour counts
  read from `geom.py`'s ring: largest difference 5.6·10⁻¹⁶ (`data/check24.txt`).
- `gamecup.c` (`game18.CGameUp`, `game18.certify_S`): the C engine in integer arithmetic with every rounding
  upward (as `gameup.py`): the rigorous version for 18–24-cell games. **Check:** `python3 game18.py checkup`: after
  8 generations its values minus the float ones lie in [0, 8.9·10⁻⁷], the same range as `certify.py`'s. And
  `game18.step_onesided` (one side fixed, the other maximising, argmax kept) equals `game2.py`'s table to 3·10⁻¹⁶.
  (A trap for whoever extends `gamec.c`: an internal call to a function named `step` binds to glibc's legacy
  regexp `step()`; internal calls go to `step_impl`.)
- `game18.py Hup w K T ε ρ1 ρ2 file`: the deletion of Lemma M (c) on the integer engine. Values are upper bounds,
  so if it stops at a non-empty H its last pass *is* a proof of S for that H (tested: `data/cert18_K0.txt`).
  `train18.py`: one-sided optimal players of the 18-cell game, used as outsides `tr18:…` in `blockmc2.py`.
- `certify.py`: the integer upper-bound recursion of `gameup.py`, generalised (any densities as Fractions, any
  tube, any H; every rounding upward); it would turn a float result into a proof. Not needed: nothing qualified.
- `verifyBstar.py`: exact checks of Theorem B* (§3).

## 2. Lemma M (the largest good set; the necessary value) [proved]

Fix u, T and the R-game of `PROOF.md` §2 on 2u units with halves P, P′; for a set H of non-empty half-states,
f_H = 1[x|_P ∉ H or x|_{P′} ∉ H], and for a half-state h, m_H(h) = max over half-states h′ of
max(V^{f_H}_T(h, h′), V^{f_H}_T(h′, h)). S(u, T, H, ε) says exactly: m_H(h) ≤ ε for every h ∈ H.

- (a) f ≤ f′ pointwise ⟹ V^f_s ≤ V^{f′}_s for every s (induction: expectation and max are monotone).
- (b) If S holds for H_1 and for H_2 (same u, T, ε), it holds for H_1 ∪ H_2: f_{H_1∪H_2} ≤ f_{H_i}, so for
  h ∈ H_i, m_{H_1∪H_2}(h) ≤ m_{H_i}(h) ≤ ε. Hence there is a largest good set H*(u, T, ε) (possibly empty).
- (c) Deletion: H_0 = all non-empty half-states, H_{j+1} = {h ∈ H_j : m_{H_j}(h) ≤ ε}. Then H* ⊂ H_j for all j
  (if H* ⊂ H_j then f_{H_j} ≤ f_{H*}, so m_{H_j}(h) ≤ m_{H*}(h) ≤ ε on H*), and when the sequence stops, H_j
  satisfies S, so H_j = H*. As ε decreases H* decreases, so ε*(u, T) := inf{ε : H*(u, T, ε) ≠ ∅} is found by
  bisection, each run started from the previous H*.
- (d) f_H ≥ f_0 := 1[some half empty] for every H (H has no empty state). So if S(u, T, H, ε) holds with H ≠ ∅,
  then **nec(u, T) := min_{h ≠ ∅} m_0(h) ≤ m_H(h) ≤ ε** for h ∈ H, where m_0 is computed with f_0. nec ≤ ε*.

Consequences used below: "a wider good set" cannot help beyond H_0 = all non-empty half-states (that is f_0);
and the computed nec bounds every H at once.

## 3. Theorem B*: the same percolation lemma with threshold 1/9 [proved]

Setting, hypothesis and Steps 1–2 exactly as Theorem B (`PROOF.md` §4). Change Step 3 to count only what Step 3
already sums over: in w_{s+1}(D′) the sets D ⊂ par_s(D′) are **eroded**, so their runs are pairwise separated by
at least two sites. Define G′^{(0)}_ℓ = 0 and

    G′^{(s+1)}_ℓ = Σ_{D ⊂ {1,…,ℓ+1}, runs of D pairwise ≥ 2 apart} ε^{ℓ+1−|D|} Π_{J run of D} G′^{(s)}_{|J|}.

*Claim:* w_s(D) ≤ Π_{I run of D} G′^{(s)}_{|I|} for eroded D. As in `PROOF.md`: the parents par_s(I) of the runs of
an eroded D′ are disjoint, non-adjacent lines; a site next to par_s(I) and outside it lies in no parent, hence not
in D; so the runs of D ∩ par_s(I) in the line are runs of D, hence ≥ 2 apart; D ↦ (D ∩ par_s(I))_I is injective
and each term of w_{s+1}(D′) is a term of the expanded Π_I G′^{(s+1)}_{|I|} (with the induction hypothesis for
w_s(D)). ∎

*Step 4′.* Fix y with a := εy < 1 and put c = a/(1−a) (gap blocks of length ≥ 1), ĉ = 1/(1−a) (end gaps, length
≥ 0), c₂ = a²/(1−a) (interior gaps, length ≥ 2), g_s = Σ_ℓ G′^{(s)}_ℓ y^ℓ. A subset of a line of m ≥ 1 sites with
runs ≥ 2 apart is a word: all gap (Σ_m (εy)^m = c), or end gap, run, (gap ≥ 2, run)*, end gap; so the sum of
y^m·weight over all of them is Ψ(g) = c + ĉ²g/(1 − c₂g), and as in `PROOF.md` (the m = 1 terms are extra)
y·g_{s+1} ≤ Ψ(g_s) while c₂g_s < 1. Ψ is non-decreasing on [0, 1/c₂). Ψ(g) ≤ yg reads
yc₂g² − βg + c ≤ 0 with β = y + cc₂ − ĉ² = y − (1 + a + a²)/(1 − a); it has a root g* ≥ 0 iff β > 0 and
β² ≥ 4ycc₂, i.e. (multiplying by (1 − a))

    **(C*)   y(1 − a) − (1 + a + a²) ≥ 2a·√(a y),   a = εy < 1,**

and then g_s ≤ g* = (β − √(β² − 4ycc₂))/(2yc₂) for all s by induction from g_0 = 0, with c₂g* ≤ β/(2y) < 1/2
(because cc₂ = a³/(1−a)² < ĉ², so β < y).

*Step 5′.* As in `PROOF.md`, with gaps ≥ 2 on the ring: Σ_{D eroded, ∅≠D≠ℤ_n} ε^{n−|D|} Π G′ ≤
n·[yⁿ] Σ_{r≥1} (g c₂)^r ≤ n x⁻ⁿ c₂g*/(1 − c₂g*) ≤ n x⁻ⁿ at y = x.

> **Theorem B* [proved].** Under the hypothesis of Theorem B, if x > 1 satisfies (C*) with y = x, then
> P(D_t = ℤ_n, D_{t−1} ≠ ℤ_n) ≤ εⁿ + n x⁻ⁿ ≤ (n+1)x⁻ⁿ (as εx < 1), hence P(D_t = ℤ_n) ≤ t(n+1)x⁻ⁿ.
> (C*) has a solution x > 1 iff ε ≤ 1/9; at ε = 1/9 it holds with equality at x = 9/4 (a = 1/4:
> 27/16 − 21/16 = 3/8 = 2·¼·¾).

The best x at given ε (`python3 verifyBstar.py`, grid 0.001): ε = 0.035: 18.47 (Theorem B: 17.5); 0.05: 11.53
(10.6); 1/12: 5.25 (4.0); 0.09: 4.53 (2.78); 0.1: 3.58 (—); 1/9: 2.25 (—).

**Theorem R* [proved].** Theorem R and its Corollary (`PROOF.md` §5) hold verbatim with "ε ≤ (v−1)/(v²(v+1)),
x = v²" replaced by "ε ≤ 1/9 and x > 1 satisfying (C*)": their proofs use Theorem B only through its conclusion.

**Checks** (`python3 verifyBstar.py`, 2 min, `data/verifyBstar.txt`, prints `ALL CHECKS PASSED`): G′ ≤ G
coefficientwise (s ≤ 4); on every ring of `verifyB.py` ((n, t) up to (7, 2), (6, 3), (4, 4); Lemma B2 (a)–(e)
re-asserted on every minimal history) Σ_M ε^{|M|} ≤ Σ_D ε^{n−|D|} Π G′ coefficientwise as polynomials in ε, and
both ≤ εⁿ + n x⁻ⁿ exactly at (1/9, 9/4) and at (1/12, 5.246); the truncated g_s(x) stays below g* for s ≤ 6 at
three points; the threshold 1/9 by bisection over x ∈ (1, 21). (At (1/9, 9/4) the truncated g_s are ≤ 0.076
against g* = 4/3: the fixed-point bound is loose; §3a uses this.) **Refereed:** `ref-b2/REVIEW.md` re-derived
Theorem B*, R* and Lemma M and found them correct as stated (independent G′ recursion, all minimal histories of
eight rings; equality with the minimal-history count at the two lowest orders).

### 3a. Theorem B**: the same union bound pushed to ε = 27/200 (computer-assisted) [proved, with a certificate]

Step 4′ loses only the words of length 1 (a single gap, weight εy, and a single run of length 1, weight G′^{(s)}_1 y),
which Ψ counts and no G′^{(s+1)}_ℓ contains. So, exactly (while c₂g_s < 1),

    y·g_{s+1} = Ψ(g_s) − εy − y·G′^{(s)}_1,      Ψ(g) − εy = c₂ + ĉ²g/(1 − c₂g).                         (∗)

G′^{(s)} is non-decreasing in s (G′^{(0)} = 0 ≤ G′^{(1)} and the recursion is monotone), and G′^{(s)}_1 is a finite
computation (it depends on lengths ≤ s + 1 only; truncating longer lengths can only lower it). **Certificate for
(ε, x)**, y = x: (1) lower bounds lb_s ≤ G′^{(s)}_1, s ≤ s₀; (2) h_0 = 0, h_{s+1} = (Ψ(h_s) − εx − x·lb_s)/x rounded
up, so g_s ≤ h_s for s ≤ s₀ (by (∗) and monotonicity of Ψ), hence g_s ≤ g_{s₀} ≤ h_{s₀} for s ≤ s₀ (g_s is
non-decreasing in s); (3) a point
g′ ≥ h_{s₀} with Ψ(g′) − εx − x·lb_{s₀} ≤ x·g′ and c₂g′ < 1. Then for s ≥ s₀, g_s ≤ g′ ⟹ x·g_{s+1} ≤
Ψ(g′) − εx − x·lb_{s₀} ≤ x·g′ (as G′^{(s)}_1 ≥ G′^{(s₀)}_1 ≥ lb_{s₀}), so g_s ≤ g′ for all s, and Step 5′ gives

> **Theorem B** [proved, given the certificate].** Under Theorem B's hypothesis, with (ε, x) =
> (27/200, 2), (13/100, 12/5), (1/10, 3) or (1/9, 9/4): P(D_t = ℤ_n, D_{t−1} ≠ ℤ_n) ≤ εⁿ + n·K·x⁻ⁿ with
> K = c₂g′/(1 − c₂g′) = 0.0270, 0.0461, 0.0115, 0.0068 respectively; so P(D_t = ℤ_n) ≤ t(n+1)x⁻ⁿ.
> **Theorem R holds for every ε ≤ 27/200 = 0.135** (with x = 2 there; the Corollary's rate is ln 2/2u per unit).

`python3 verifyB2.py 27/200 2 200` etc. and `python3 verifyB2.py scan 200` (`data/verifyB2.txt`; certified on
the grid up to ε = 0.135; largest x on a 0.05 grid: 4.40 at 0.10, 3.05 at 0.12, 2.00 at 0.135). Rigour: the
scalar part (h_s, g′, the inequality at g′) is exact rational arithmetic with h rounded up to 2⁻⁴⁰; lb_s is
float64 at a float ε′ ≤ ε (G′ increases with ε), multiplied by 1 − 10⁻⁶: every operation is a sum or product of
non-negative numbers, at most ~2·10⁵ roundings deep (s₀ = 200 levels of a dynamic programme over ≤ 205 sites), so
the relative error is below 3·10⁻¹¹. **And with no floating point at all:** `python3 verifyB2.py exact ε x s₀`
computes lb_s by the same dynamic programme in Python integers at scale 2⁻⁶⁴ with every product rounded down (each
value a lower bound by induction, all operations monotone); the four certificates above pass with these bounds
(`data/verifyB2_exact.txt`; e.g. G′^{(200)}_1 ≥ 0.040348742 at ε = 27/200). (With s₀ = 400, ε = 0.1355 still
certifies, with x = 1.95; 0.136 does not.) `python3 verifyB2.py check` (same file): the dynamic programme equals
`verifyBstar.py`'s brute-force subset sums to 4·10⁻¹⁸; G′^{(s)} is non-decreasing in s (s < 60); and (∗) holds
to 12 digits at ε = 0.12, y = 1.5 and 2.5, s = 5, 20, 59. **[computed]** The recursion G′ itself converges at ε = 0.135
(G′^{(s)}_1 = 0.04032, 0.04035, 0.04035 at s = 100, 200, 400) and diverges at 0.1375 (G′^{(400)}_1 overflows):
0.135–0.1375 is the end of this union bound; going further needs a different count, and nothing with Theorem B's
hypothesis can pass ε_c ≈ 0.2945 (below).

**Where a better lemma could come from [conjectured].** The union bound counts blocking histories as if the
closures that hold a run of D could be paid for separately at every run and every stage. Under the hypothesis, the
adversary's power per run is no larger than independence gives: for a run of D with end sites a, b, its length
changes by +1, 0, −1 with E[change] = P(a closed) + P(b closed) − 1 ≤ 2ε − 1 whatever the joint law, and a new run
needs two adjacent closures (probability ≤ ε²) — the same first moments as independent closures, which survive up
to ε_c ≈ 0.2945. A supermartingale over run lengths (rather than a sum over histories) might therefore reach well
beyond 0.1375; what it must control is merging, where the adversary may correlate neighbouring runs. Not attempted.

**The ceiling of any such lemma [proved, given the value of p_c].** Independent closures of density ε satisfy the
hypothesis with equality, and then D_t is the complement of oriented site percolation on the brick lattice (a site
of row t+1 is reached iff one of its two parents is reached and open), which on a ring of n started full dies in
time O(log n) when 1 − ε < p_c^{site} ≈ 0.7055 (series estimate, Jensen 1999; not a rigorous bound). So no lemma
with Theorem B's hypothesis gives an exponential bound for ε > ε_c ≈ 0.2945, and nothing below changes if Theorem
B* is improved further: the 12-cell values (nec ≥ 0.328) and the 18-cell ε* (> 0.7) are above ε_c.

## 4. The exact games at every density

All values [computed, float64]; outputs in `data/`.

**12 cells, tube (1,1) (u = 2): the necessary value nec(2, T)** (`python3 game2.py scan 4 1 Tmax ρ1s ρ2s`;
`data/scan12_K1.txt`: ρ1 ∈ {0, 0.1, …, 0.9, 1} with gump's 0.44, ρ2 ∈ {0, 0.1, …, 1} with 0.42, 128 densities; T ≤ 8
everywhere, T ≤ 24–30 on the rows ρ1 ∈ {0, 0.1, 0.9, 1}). Minimum over densities, per T:

| T | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| min nec | 0.328 | 0.497 | 0.521 | 0.579 | 0.634 | 0.677 | 0.714 | 0.747 |
| at (ρ1, ρ2) | (0.1, 0.6) | (0.5, 0.5) | (0.6, 0.5) | (0.6, 0.5) | (0.6, 0.5) | (0.6, 0.5) | (0.6, 0.6) | (0.6, 0.6) |

At gump's (0.44, 0.42): 0.442, 0.521, 0.606, 0.664, …, 0.835 (T = 1…8). At the four deterministic corners nec = 1
at every T, and at 18 cells too (`data/nec18.txt`: nec = 1 for T ≤ 6 at all four corners; at (1, 0) and (0, 1)
the outside empties a half from every state within five generations; (1, 0.5) and (0.95, 0.95) give nec ≥ 0.50
and ≥ 0.86). From T = 2 on the minimum over densities only grows: the optimal outside empties a 12-cell segment at
about 0.16 per generation (`PROOF.md` §6) while a half needs one or two generations to be refilled.

**ε* at 12 cells** (`python3 game18.py star 4 1 T lo hi iters ρ1 ρ2`; `data/star.txt`): at (0.1, 0.6), T = 1 no
good set exists for ε = 0.8; at (0.6, 0.5), T = 2 and at (0.44, 0.42), T = 1 none for ε = 0.9. The deletion of
Lemma M (c) empties H_0 completely: every candidate set contains half-states from which some outside makes a half
leave the set with probability > 0.9 within T. So ε*(2, T) > 0.8 where nec is smallest; nec is a weak bound.

**Girth one, tube (1,0) (range 1, a Z cell is its own neighbour twice; `python3 game2.py scan 4 0 16 …` for
ρ1 ≥ 0.7, completed with the C engine `python3 game18.py scan 4 0 16 …` for ρ1 ≤ 0.6; `data/scan12_K0.txt`, the
whole grid):** min nec 0.419 at (0.6, 0.7), T = 5 (0.420 at (0.7, 0.6), T = 4). Only five cells are exposed, but a
half is refilled slowly (range 1: the far unit of the other half is two generations away).

**12 cells, girth-one tube**: ε*(2, T) at (0.6, 0.7) = 0.795 (T = 5), 0.747 (T = 8) (`python3 game18.py star 4 0 T
0.2 0.99 7 0.6 0.7`; `data/star18_K0.txt`). So on this tube ε* goes 0.75 → 0.49 → (> 0.135) at 12 → 18 → 24 cells.

**18 cells, girth-one tube (1,0) (u = 3)**: the cheapest large game (five exposed cells, under 1 s per generation
with `gamec.c`). nec at 18 cells, 121 densities (`python3 game18.py scan 6 0 16 …`, `data/scan18_K0.txt`): min
**0.184 at (0.6, 0.7), T = 8** (0.184 at (0.7, 0.6); 12 cells: 0.419). From the best start the optimal outside
empties some half within T with probability lo = 0.075, 0.156, 0.182 at T = 4, 8, 14, rising by about 0.004 per
generation after T = 8 (on (1,1) about 0.03): the girth-one block is much harder to kill. But the least ε with a
good set (`python3 game18.py star 6 0 T lo hi 7 0.6 0.7`, `data/star18_K0.txt`) is

| T | 6 | 8 | 11 | 14 | 18 | 24 | 32 |
|---|---|---|---|---|---|---|---|
| ε*(3, T) | 0.739 | 0.594 | 0.525 | **0.492** | 0.497 | 0.507 | 0.521 |

with H* of 481–493 of the 511 non-empty half-states; at (0.7, 0.6), T = 14: ε* = 0.479; at gump's (0.44, 0.42),
T = 14: no good set even at ε = 0.9 (`data/star18_K0_more.txt`: on this tube life spreads too slowly at gump's
densities, as the predecessor measured). What binds (`data/diag18_K0.txt`, T = 14, ε = 0.4925):
H* excludes 30 crowded halves only, and its worst members are **a lone live cell at the outer end of a half whose
partner half is empty** (failure 0.492, of which 0.403 is "some half empty at T") and crowded halves next to a
full partner (0.477). Deleting the lone cells makes "some half is a lone cell at T" a failure for everything else,
and the deletion then empties H: every good set must contain states that die. 0.49 > ε_c: excluded for every
lemma.

**24 cells, girth-one tube (u = 4): the largest exact game, run as a certificate** (`python3 game18.py Hup 8 0 14
27/200 3/5 7/10 …`, `data/H24_K0.txt`; about 55 min per pass of T = 14 generations on the loaded machine). The
deletion of Lemma M (c) carried out in integer arithmetic rounded up (`gamecup.c`): if it stopped at a non-empty H,
the last pass would itself prove S(4, 14, H, 0.135), hence (Theorem R on the girth-one tube, Theorem B**) an
exponential lifetime on (1,0),(0,8n) at ρ = (3/5, 7/10). Pass 1 (H = all 4095 non-empty half-states): 609 deleted
(the float run deleted the same 609). **Pass 2: every one of the remaining 3486 half-states fails (upper bounds up to
0.648, none ≤ 0.135); H is empty.** So no good set exists at ε = 0.135, T = 14 on the largest exact game of the
most favourable tube [computed: the deletion ran on upper bounds, which agree with floats to 10⁻⁶; a rigorous
"no" would need lower bounds, but the margin is huge]: with pass 1's 609 deletions counted as failures, **every**
remaining half-state has failure between 0.594 and 0.648 (float re-evaluation, median 0.609; `data/H24_K0.txt`). Yet the necessary value is small there: nec(4, T) = 0.423, 0.237, 0.169, 0.134, 0.117,
0.102, 0.093, 0.087, 0.083, 0.080, 0.078 at T = 2…12 (`python3 game18.py nec 8 0 12 0.6 0.7`, `data/nec24_K0.txt`;
lo = 0.066 at T = 12). On this tube nec goes 0.42 → 0.18 → 0.08 at 12 → 18 → 24 cells while ε* goes 0.75 → 0.49 →
> 0.135: the obstruction is not that halves get emptied but that no set of half-states is closed under the game —
from any candidate set, some member with some partner leaves it too often.

**18 cells, tube (1,1) (u = 3)** (`python3 game18.py nec 6 1 12 ρ1 ρ2`; `data/nec18.txt`):

| (ρ1, ρ2) | nec at T = 1 … 6 | min |
|---|---|---|
| (0.6, 0.5) | 0.276 0.338 0.247 0.233 0.246 0.260 | 0.233 (T = 4) |
| (0.5, 0.7) | 0.279 0.345 0.260 0.244 0.258 0.273 | 0.244 (T = 4) |
| (0.8, 0.3) | 0.218 0.534 0.400 0.364 0.388 0.424 | 0.218 (T = 1) |
| (0.44, 0.42) | 0.281 0.299 0.350 0.334 0.337 0.345 | 0.281 (T = 1) |

and from the best start the optimal outside empties some half within T with probability lo = 0.053, 0.115, 0.165,
0.199 at T = 3, 4, 5, 6 ((0.6, 0.5)): even the best 18-cell state cannot be kept for four generations with
probability 0.9. **ε* at 18 cells** (`data/star.txt`): no good set for ε = 0.7 at (0.6, 0.5), T = 4, nor for
ε = 0.8 at (0.44, 0.42), T = 2; bisection above 0.7 gives **ε*(3, 4) = 0.856** at (0.6, 0.5) (H of 462 states).
So **ε*(3, T) > 0.7** where nec is smallest: an 18-cell block is as far from S as a
12-cell one. (Sanity check of the deletion, same file: for a rule in which nothing dies and any live neighbour
gives birth, it keeps 52, 63, 63 of the 63 non-empty half-states at ε = 10⁻⁹, T = 1, 2, 3, as it must.)

**Other girths.** The 120° rotation of the face lattice maps E1 ↦ E2 − E1, E2 ↦ −E1, so (a, b) ↦ (−a−b, a): it sends
the circumference (1,1) to (−2, 1), so (2,−1),(0,L) is the tube (1,1),(0,2L) with units paired (its 12-cell game
is the one above: `python3 game18.py nec 2 -1 6 0.6 0.5 2` and `python3 game18.py nec 4 1 6 0.6 0.5` print the same
lo, nec, hi to all digits, `data/iso_2m1.txt`), and (1,−1) ↦ (0,1) ~ (1,0) is the girth-one tube. Every other tube of `geom.torus` has at least
6 cells per unit; at the smallest admissible block (u = range) its blocks have ≥ 12 cells with ≥ 5 exposed on each
side ((2,1): range 2, so u ≥ 2 and blocks of 24 cells; (3,0), (3,−1): 18-cell blocks with 15 exposed cells).
Nothing smaller than (1,1) exposes fewer cells per block of a given size except the girth-one tube.

**Where the Monte Carlo now puts the block size [measured; lower bounds on the game value only].** With the
threshold 0.135 of Theorem B** and the predecessor's score-based H and four outsides (dead, greedy, two trained
12-cell players; `blockmc2.py`, worst start re-measured with 2000 fresh replicas): u = 8 (48 cells, T = 40, θ = 4):
0.31 ± 0.01 (`data/mc_u8_trained.txt`); u = 10 (60 cells, T = 50, θ = 5): **0.185 ± 0.009**
(`data/mc_u10_trained.txt`); u = 12: 0.103 ± 0.007 (`data/mc_u12_trained.txt`). So S with these H is refuted at
u ≤ 10 and not excluded at u = 12; the target block size for any certificate is u ≈ 12 (72 cells), not 14–16.
Against stronger players — the one-sided optimal adversaries of the 18-cell game (`train18.py`, through
`game18.step_onesided`; from the best 18-cell start they empty the segment within 12 generations with probability
0.065) — the worst re-measured failure at u = 12 rises to **0.1225 ± 0.0073** (`data/mc_u12_tr18.txt`): below 0.135
by 1.7σ (a second seed, 61: 0.111 ± 0.007, `data/mc_u12_tr18_seed61.txt`; the 120 most fragile of 2400 starts,
seed 71: 0.1175 ± 0.0072, `data/mc_u12_tr18_weak.txt`). At u = 11 (66 cells, T = 55,
θ = 5.5, same six outsides, seed 51): **0.131 ± 0.0075**
(`data/mc_u11_tr18.txt`). The margin at u = 11–12 is thin (0.12 against 0.135) and shrinks as the adversary gets stronger;
the true optimal adversary of the 66–72-cell game is stronger still. With the predecessor's 12-cell players u = 14
gave 0.069: a certificate would be safer aimed at u = 14 (84 cells) than at u = 12.

**The reduction on the girth-one tube [proved].** `PROOF.md` §5 uses the graph only through translation invariance
and its range (Remark (1) there). On (1,0),(0,L) the range is 1 (N(X_b) = X_{b±1}, Y_b twice, Z_b, Z_{b+1};
N(Y_b) = Y_{b±1}, X_b twice, Z_b, Z_{b+1}; N(Z_b) = Z_b twice, X_{b−1}, Y_{b−1}, X_b, Y_b; read off `geom.torus(1, 0, L)`),
so Lemma A holds for segments of ≤ L − 2 units and Theorem R (with B**) holds for every u ≥ 1, L = 2un, n ≥ 2: S on
the (1,0) segment game with ε ≤ 0.135 would give P(T_ext ≤ tT) ≤ t(n+1)x⁻ⁿ there. Lemma P's path works verbatim
for L ≥ 3 with "all X alive" as the hub (there every X has k = 2, every Y has k = 2 from X_b twice, every Z has
k = 2 from X_{b−1}, X_b; a lone Y_b or Z_b gives X_b a count of 2 or 1; a run of X cells grows by one at each end
per generation), so the Corollary on τ follows as well. `python3 verifyP0.py 3 4 5` (`data/verifyP0.txt`): exhaustive
over 2⁹, 2¹², 2¹⁵ states, "all X" is reached from every state with a living successor within 2, 3, 3 generations.

## 5. The alternatives named in the brief

- **b2free's Corollary 7** needs a block event O(J, n) of probability ≥ 124/125 that makes J good whenever a
  neighbour was good, *whatever the rest of the state*, independent across residue classes: with the dice as the
  randomness this is a block statement of the same kind as S against an outside that also sees the future coins,
  with failure allowed 1/125 instead of 1/9. Stronger hypothesis, smaller threshold; not tried.
- **A wider good set:** none can beat f_0 (Lemma M (d)); the computed nec is over all good sets at once.
- **T larger:** nec grows with T beyond T = 1–2 (12 cells) and T = 4 (18 cells) at every density scanned.
- **Another small girth:** §4: the girth-one tube does better than (1,1) (ε* = 0.49 against > 0.7 at 18 cells) but
  fails at 12, 18 and 24 cells; (2,−1) is (1,1); wider tubes expose more cells per block.
- **Separate failure probabilities** (persistence δ and spreading σ, closures of one child or both): the
  comparison process then dies only through one-sided closures at the edges of the occupied set, whose cost is σ
  per step as in Theorem B; the threshold is governed by σ ≈ the spreading failure, which at 18 cells is ≥ nec.
  Not pursued.

## 6. Route 2 (a potential certificate) at gump's densities: where it stands

The certificate itself was not attempted; two structural facts decide its shape, and one experiment (below) probes it:
- **A global additive potential cannot give an exponential bound** (b2free reached the same conclusion): for
  Φ = Σ_b φ(window_b) and the Hölder split into non-overlapping window classes, "E[e^{−θΦ(X′)} | x] ≤ e^{−θΦ(x)}
  + κe^{−θcL} for all x" reduces to "no cyclic configuration has both Σψ_b > 0 and Σχ_b > 0" for two local weights,
  i.e. (by convexity of the cycle means) one weight λψ + (1−λ)χ with non-positive maximum cycle mean; the empty
  configuration forces λ = 1, and then a healthy window (φ at its maximum, ψ > 0 unless healthy windows never
  change) makes a long healthy stretch inside an empty tube violate it. [a sketch, not a written proof]
- **Inside a block** the condition is needed only for 0 < Φ < cap, but a configuration x that the outside can
  empty with probability p in one step needs Φ(x) ≤ θ⁻¹ ln(1/p) (the empty state contributes p·e⁰ to
  E[e^{−θΦ(X′)}]); from §4, the optimal outside empties a
  half of 18 cells from the best start with probability 0.115 in four generations, so Φ must vanish on everything
  within a few units of the block's ends, and H (which must contain the block's halves after T) has to be defined
  by a core several units from each end. That pushes the block size up to where the Monte Carlo already puts it
  (u ≈ 11–12 under 0.135, §4), and the certificate becomes a joint-spectral-radius computation on windows of 6–8 units with an
  adversary at both ends. This is the remaining route; I did not start it.

**The predecessor's first route-2 experiment [computed]** (`python3 additive.py 10 0.44 0.42`, `data/additive.txt`):
on 18 cells of (1,1) at gump's densities, with f = 1[segment empty] and the optimal two-sided adversary over
T = 10, for a left clump a (units 0–1) and a right clump b (units 4–5) with two empty units between them,
r = ln V(a ∪ b)/ln(V(a)V(b)) has median 0.93 and 10–90% range 0.60–1.13 over the 3969 pairs (extremes 0.36 and
2.51); with the clumps adjacent (units 1–2 and 3–4) median 0.72, range 0.45–1.37. So −ln V, the adversarial
"reproductive value", is additive over separated clumps to within a factor of about 1.5 for most pairs, but not
uniformly: a window-sum potential would have to absorb factors of 2–3 at the extremes. A potential is not ruled
out, nor made easy.

## 7. Distance to gump

The best 12- and 18-cell values sit at ρ ≈ (0.5–0.6, 0.5–0.7), 0.1–0.2 above gump's (0.44, 0.42), and are only
5–30% better there than at gump's densities: no density is special for small blocks. What makes small blocks fail
is geometric (5 of the 6 cells of a 2-unit half, 5 of the 9 of a 3-unit half, are next to the outside) and holds at
every density. The girth-one tube, where only five cells touch the outside, does better (ε* = 0.49 at 18 cells)
but needs blocks beyond 24 cells too.

## 8. Not checked

- The scans are on grids (step 0.1, with gump's values added), not on all densities; nec could dip between grid
  points, by an amount bounded by the Lipschitz constant of a T-step polynomial, which I did not compute.
- ε* only at a few (density, T) pairs: (1,1): three at 12 cells, two at 18; (1,0): two T at 12 cells and seven at
  18 cells at (0.6, 0.7) (plus the runs in `data/star18_K0_more.txt`), one (density, T) at 24 cells. Floats
  throughout, and the 24-cell deletion ran on upper bounds, so its "no good set" is not a proof (margin: every
  remaining state at 0.594 or more against 0.135).
- The Monte Carlo numbers (u = 8–12) are lower bounds on the game value against particular outsides, one seed
  each (u = 12 has two).
- p_c^{site} ≈ 0.7055 is a numerical literature value, not a rigorous bound; the ceiling statement depends on it.
- Theorem B*'s checks are on the same small rings as `verifyB.py` (n ≤ 7); Steps 4′–5′ are algebra, checked at
  three points on series truncated at ℓ ≤ 14. Theorem B** rests on one program, `verifyB2.py` (its `exact` mode
  uses integers and rationals only). The referee read §3 (B*), not §3a (B**).
- Route 2's first bullet is a sketch, not a written proof.
- No stepper here was compared with `reference/oracle.py`: the object is the dice surrogate; its kernel comes from
  `rigour/geom.py` (the referee rebuilt the tube's neighbour lists from `oracle.offsets` and found them identical).
