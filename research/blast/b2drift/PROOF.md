# blast/b2drift: what a proof of ln τ ≥ c·A cannot be, and the finite statement it reduces to

Agent `b2drift`, 2026-12-02. Labels: **[proved]** (complete argument below, for a referee to break), **[measured]**,
**[conjectured]**. Scripts are in this directory; every number names its command.

## 0. Verdict

**The lower bound ln τ ≥ c·A − C on wrapped faces is NOT proved here.** What is:

- **N1 [proved].** *No set G of states is invariant to within e^(−cA) in a bounded number of steps.* For every set G
  of non-empty states of the face (H,K),(0,D) and every T: max_{x∈G} P_x(X_T ∉ G) ≥ d*^(3D(2T+1)+3)/(HD),
  d* = 2541/31250. So the scheme of the brief ("a set G with P(X′ ∉ G | x) ≤ e^(−cA) for every x in G"), with any
  G whatever and any fixed number of steps, certifies at most ln τ ≤ 2.5095·(3D(2T+1)+3) + ln(HDT) = O(T·√A) on
  faces with H ≥ D, and O(ln length) on tubes. To certify c·A the look-ahead must be T ≥ cH/5.02 − 1/2.
- **N2 [proved].** *No set of local-pattern frequency vectors is mapped into itself with a margin.* For every window,
  every set K of frequency vectors (convex or not), every δ > 0 and every fixed T: "ν(x) ∈ K ⟹ the δ-ball about
  E[ν(X_T) | x] lies in K" fails on all large faces of a family growing in both directions, unless K contains the
  empty state. The linear programme of the brief is infeasible for every K, at every radius, in one step or T.
- **N3 [proved].** *Test functions that are products over blocks, w = 1 − ∏_B φ_B(x_B) (the natural use of the
  product kernel: P w is again explicit), certify at most ln τ ≤ C·√A.*
- **R [proved, given one standard planar fact stated in §6].** The area law follows from ONE finite statement
  S(L, T, H, ε) about a patch of (2m+1)² blocks, m = 1 + ⌈T/L⌉, with ε ≤ 10^(−9(4m+1)²). The threshold is that of a crude
  Peierls count and is absurdly small; S is supported by measurement only (§7) and is far from a certificate.

The common reason for N1–N3: the empty face is a second stable phase. A face that is half living, half empty is
neither repaired nor detected by anything local in one step: its statistics move by boundary terms only, while the
loss in the living bulk is proportional to its area. Any proof has to see the boundary between the phases move,
which takes a time proportional to the size of what is being repaired.

## 1. Setting

Cells V of the wrapped face Λ = (H,K),(0,D): (o,a,b), o ∈ {X,Y,Z}, (a,b) ∈ ℤ²/⟨(H,K),(0,D)⟩, A = |V| = 3HD, six
neighbours each (list in `kern.py`, equal to `rigour/geom.py` on 8 tori: `python3 kern.py check`). One neighbour step
changes a and b by at most 1 each. Kernel: P(x,y) = ∏_i a_i(x)^{y_i} (1 − a_i(x))^{1−y_i}, a_i(x) = a(x_i, k_i(x)),

    a(1,·) = 2541/31250, 6259/15625, 12783/15625, 28709/31250, 9366/15625, 2842/15625, 0      (k = 0…6)
    a(0,·) = 0, 2541/31250, 6259/15625, 921/1250, 9366/15625, 2842/15625, 0                  (`python3 kern.py table`)

Only three facts about the kernel are used in N1–N3:
(F1) every cell can die: 1 − a(s,k) ≥ d* := 2541/31250 = ρ1²ρ2 (−ln d* = 2.509462);
(F2) a dead cell with no live neighbour stays dead: a(0,0) = 0;
(F3) given x, the cells of the next state are independent.
Realisation: i.i.d. uniforms U_{i,t}; X_{t+1}(i) = 1[U_{i,t} < a_i(X_t)]. Light cone: X_T on a set S is a function of
X_0 on S^{+T} (cells within graph distance T of S) and of the U_{i,t} with i ∈ S^{+T}, t < T.
τ = 1/(1 − λ), λ the eigenvalue of the unique quasi-stationary law with λ > 0 (`wrapped_lemma0`; `decay_bounds`:
for x in the living class 𝓛, P_x(T_∅ > t+1) ≤ (M/m) λ^t).

**Lemma C (what a return set certifies) [proved].** Let G be a non-empty set of non-empty states, T ≥ 1,
β = min_{x∈G} P_x(X_T ∈ G). Then λ^T ≥ β, i.e. τ ≥ 1/(1 − β^{1/T}) ("the bound certified by G"); and this
certified bound is at most T/(1 − β).
*Proof.* If β = 0 nothing to show. If β > 0, G ⊂ 𝓛 (a non-empty state outside 𝓛 is empty one step later). By the
Markov property P_x(T_∅ > kT) ≥ P_x(X_T, X_2T, …, X_kT ∈ G) ≥ β^k, so β^k ≤ (M/m) λ^{kT−1} for all k, whence β ≤ λ^T.
(1 − y)^T ≥ 1 − Ty with y = (1−β)/T gives β^{1/T} ≤ 1 − (1−β)/T. ∎
The scheme of the brief is Lemma C with T = 1.

## 2. Theorem N1 (the path obstruction) [proved]

For R ⊂ V and T ≥ 1 let ∂_T R = {i ∈ R : dist(i, V∖R) ≤ T}.

**Theorem N1.** *Let ∅ = R_0 ⊂ R_1 ⊂ … ⊂ R_n = V and w_T = max_k (|R_k ∖ R_{k−1}| + |∂_T R_{k−1}|). For every set G of
states with G ≠ ∅ and ∅ ∉ G,*

    max_{x∈G} P_x(X_T ∉ G) ≥ d*^{w_T} / n.

*Hence the bound certified by G through Lemma C satisfies ln[1/(1 − β^{1/T})] ≤ ln(nT) + w_T·ln(1/d*).*

*Proof.* (i) *Killing is cheap near what is already dead.* Let y be dead on R_{k−1} and E_k = {X_T|_{R_k} = ∅}.
By (F2) and induction on s, under P_y the cells alive at time s lie within distance s of V∖R_{k−1} (a cell alive at
s+1 is alive, or has a live neighbour, at s). So at time T−1 every cell i ∈ R_{k−1} with dist(i, V∖R_{k−1}) > T is
dead with all neighbours dead, and a_i(X_{T−1}) = 0. By (F3) and (F1),
P_y(E_k) = E_y ∏_{i∈R_k} (1 − a_i(X_{T−1})) ≥ d*^{|R_k∖R_{k−1}| + |∂_T R_{k−1}|} ≥ d*^{w_T} =: κ.
(ii) *The forced chain.* Fix x_0 ∈ G. Let Y_0 = x_0 and, given Y_{k−1} = y (dead on R_{k−1} by induction), let Y_k
have the law of X_T under P_y conditioned on E_k. Then Y_n = ∅ ∉ G, so k* = min{k : Y_k ∉ G} ≤ n and some k has
P(k* = k) ≥ 1/n. For that k,
1/n ≤ P(Y_{k−1} ∈ G, Y_k ∉ G) = E[1{Y_{k−1} ∈ G} P_{Y_{k−1}}(X_T ∉ G | E_k)] ≤ max_{x∈G} P_x(X_T ∉ G) / κ. ∎

**Corollary (wrapped faces).** Order the HD unit cells lexicographically (a outer) and let R_k be the cells of the first
k. R_k∖R_{k−1} has 3 cells; V∖R_{k−1} lies in the unit-cell columns a ≥ a_k, and a step changes a by at most 1 (the
column H−1 neighbours the column 0), so ∂_T R_{k−1} lies in the columns [a_k − T, a_k] ∪ [0, T−1]: w_T ≤ 3D(2T+1) + 3,
n = HD. Therefore, for every G and T,

    certified ln τ ≤ 2.509462·(3D(2T+1) + 3) + ln(HDT).

With T = 1: ≤ 22.6·D + 7.6 + ln(HD), which is ≤ 13.1·√A + ln A when H ≥ D. To certify c·A = 3cHD one needs
T ≥ cH/5.02 − 1/2: **the look-ahead must grow in proportion to the long period.** On a tube (D fixed, H → ∞) no
return set with bounded T certifies more than C(D,T) + ln H. Nothing here limits certificates that are not
indicators: the Perron vector itself satisfies Pw = λw.

*Checks that could have failed* [measured, exact]: `python3 n1check.py 1 0 2`, `python3 n1check.py 1 1 3` compute
min_k min_y P_y(E_k) on the dense kernel and compare with the exact optimum over all G (below), 2000 random G and
the population-threshold sets: bound 5.5e-05 and 1.7e-05 against smallest exits 0.2786 and 0.3393. (Tiny faces: the
bound is far from tight there; the check is of the direction of the inequality only.)

**How much a set loses already at 9 and 12 cells** [measured, exact]. β_T = max_G min_{x∈G} P^T(x,G) is computed
exactly by peeling (`peel.py`; the docstring has the two-line optimality proof). `python3 peel.py 1 1 3 6` and
`python3 peel.py 2 0 2 6` (2.5 min):

| face | ln τ | certified by the best G, T = 1, 2, 3, 4, 5, 6 |
|---|---|---|
| (1,1),(0,3), 9 cells | 2.6946 | 1.081 (40%), 1.626, 1.791, 1.948, 2.052, 2.131 (79%) |
| (2,0),(0,2), 12 cells | 3.9818 | 1.546 (39%), 2.163, 2.488, 2.722, 2.901, 3.030 (76%) |

## 3. Theorem N2 (frequency sets have no margin) [proved]

*Frequencies.* W a finite set of cells of the infinite layer 𝕃 (a window). For a state x of a face,
ν_x(π) = (number of unit cells u with x(u + c) = π(c) for all c ∈ W) / (number of unit cells), π ∈ {0,1}^W; ν_x is a
probability vector, ν_∅ = e_0 (the unit mass on the empty pattern). For T ≥ 1, F(x) = E[ν_{X_T} | X_0 = x].
For K ⊂ ℝ^{{0,1}^W} and ρ > 0, K^{(ρ)} = {u : the ℓ¹ ball of radius ρ about u lies in K}.
*Family.* Λ_1 = (H,K),(0,D) any wrapped face, Λ_n = (nH,nK),(0,nD) (its n²-fold cover; both periods grow).

**Theorem N2.** *Fix W, T, a set K and δ > 0. Suppose ν_{x_0} ∈ K for some state x_0 of Λ_1, and that for all large n
and every state x of Λ_n:  ν_x ∈ K ⟹ F(x) ∈ K^{(δ)}.  Then e_0 ∈ K: the empty state belongs to the set
{x : ν_x ∈ K} on every face.* (So no such set can have Σ_i a_i(x) ≥ εA, or even exclude ∅.)

*Proof.* Let x^∞ be the periodic extension of x_0 to 𝕃 and run the chain on 𝕃 from x^∞ (product kernel, range 1:
well defined). Let u_t(π) be the average over the unit cells u of a fundamental domain of Λ_1 of
P(X_{tT}(u + ·)|_W = π); u_0 = ν_{x_0}. By the light cone, the chain on Λ_n from the lift x^{(n)} of x_0 has the same
window marginals at time tT as soon as n exceeds a bound n_0(t); in particular F(x^{(n)}) = u_1.
Write g_t(λ) = λ u_t + (1 − λ) e_0.

*Lemma A (half-empty typical states).* For t ≥ 0, λ ∈ [0,1], η > 0 and all large n there is a state y of Λ_n with
|ν_y − g_t(λ)|₁ ≤ η and |F(y) − g_{t+1}(λ)|₁ ≤ η.
*Proof of Lemma A.* Let Z have the law of X_{tT} on Λ_n from x^{(n)}, j = ⌊λn⌋, S = the unit cells with a < jH, and
y = Z on S, dead elsewhere. Let ρ bound the spread in a of the cells of W^{+T}. For the unit cells u with
ρ ≤ a(u) < jH − ρ ("inside"), y = Z on u + W^{+T}; so 1[y(u+·)|_W = π] = 1[Z(u+·)|_W = π] and, by the light cone,
P(X_T(u+·)|_W = π | X_0 = y) = P(X_T(u+·)|_W = π | X_0 = Z) =: g_π(Z|_{u+W^{+T}}). For u with jH + ρ ≤ a(u) < nH − ρ
("outside"), y is dead on u + W^{+T} and the window is empty now and, by (F2), at time T. The remaining unit cells
number at most 4ρ·nD of n²HD. Hence ν_y = N^{-1} Σ_{inside} 1[Z(u+·)|_W = ·] + (1 − j/n) e_0 + O(ρ/(nH)) and
F(y) = N^{-1} Σ_{inside} g_·(Z|_{u+W^{+T}}) + (1 − j/n) e_0 + O(ρ/(nH)), N = n²HD. The law of Z is invariant under the
period lattice of Λ_1 (x^{(n)} is), so for n ≥ n_0(t+1) the means of the two sums are (j/n) u_t and, by the Markov
property, (j/n) u_{t+1}, up to O(ρ/(nH)). Z is a function of independent uniforms and each summand depends on those
within a fixed distance (t+1)T + diam W of u, so each summand is independent of all but a bounded number C(t) of the
others: every coordinate of either sum has variance ≤ C(t) N^{-1}. Chebyshev over the 2·2^{|W|} coordinates gives a
realisation of Z with all of them within (4·2^{|W|} C(t)/N)^{1/2} of their means. ∎

*Proof of N2, continued.* Claim: for t ≥ 1 and λ ∈ [max(0, 1 − (t−1)δ/8), 1], g_t(λ) ∈ K^{(δ/2)}.
t = 1, λ = 1: ν_{x^{(n)}} = ν_{x_0} ∈ K, so u_1 = F(x^{(n)}) ∈ K^{(δ)}.
Step: let g_t(λ) ∈ K^{(δ/2)}. Take y from Lemma A with η = δ/8, n large: ν_y ∈ K, hence F(y) ∈ K^{(δ)}, hence
g_{t+1}(λ) ∈ K^{(7δ/8)}; and |g_{t+1}(λ′) − g_{t+1}(λ)|₁ ≤ 2|λ − λ′| ≤ δ/4 for λ − δ/8 ≤ λ′ ≤ λ, so
g_{t+1}(λ′) ∈ K^{(5δ/8)} ⊂ K^{(δ/2)}.
At t = 1 + ⌈8/δ⌉ the claim reaches λ = 0: e_0 = g_t(0) ∈ K. ∎

*Remarks.* (a) K is arbitrary: no convexity, no closedness; the window, the radius and T are arbitrary. Any linear
programme over a relaxation of the achievable frequencies (the local-consistency polytope) is infeasible a fortiori.
(b) The margin cannot be dispensed with in the scheme: McDiarmid needs a distance of order A between E[statistic]
and the boundary of G to give e^{−cA}. (c) A margin o(A) that the boundary terms could pay (the front does move:
0.24 unit cells a generation, §7) is of the order √A, the size of the fluctuations: it gives probabilities
bounded away from 1 and from 0, not small ones.

## 4. Theorem N3 (products over blocks) [proved]

*Setting.* A partition 𝔅 of the cells of 𝕃 into blocks of at most b cells and functions u_B : {0,1}^B → [0, u_max],
u_B(∅) = 0, both invariant under the period lattice of Λ_1 (so they live on every Λ_n = (nH,nK),(0,nD)), not all
zero. On Λ_n: U(x) = Σ_B u_B(x_B), w = 1 − e^{−U} = 1 − ∏_B φ_B, φ_B = e^{−u_B} (any product test function with
w(∅) = 0 and 0 < φ_B ≤ 1 is of this form).

**Identity (F3).** (P w)(x) = 1 − ∏_B E[φ_B(X′_B) | x] = 1 − e^{−U′(x)}, U′(x) = Σ_B u′_B(x),
u′_B(x) = −ln E[e^{−u_B(X′_B)} | x] ∈ [0, u_max], a function of x on B^{+1}. So "P w ≥ μ w" is the pointwise
inequality e^{−U′(x)} ≤ (1 − μ) + μ e^{−U(x)}, a statement about sums of local functions.

**Theorem N3.** *There are n_1 and C, depending on (𝔅, u) only, such that for every n ∈ n_1ℕ and every μ with
P w ≥ μ w on Λ_n: −ln(1 − μ) ≤ C·n = C·(A_n/A_1)^{1/2}.*

*Proof.* (1) If U(x) − U′(x) ≥ ln 2 then −ln(1 − μ) ≤ U(x): indeed e^{−U′} ≥ 2e^{−U}, so
1 − μ ≥ e^{−U′} − μe^{−U} ≥ e^{−U}.
(2) *Lemma J.* If 0 ≤ Y ≤ u_max and P(Y = 0) ≥ p_0 then E Y + ln E e^{−Y} ≥ c_1 (E Y)², c_1 = p_0 e^{−u_max}/(2 + u_max²).
Proof: with m = EY, e^{−y} ≥ e^{−m}(1 − (y − m)) + ½ e^{−u_max}(y − m)² on [0, u_max]; so
E e^{−Y} ≥ e^{−m}(1 + ½ e^{−u_max} Var Y), Var Y ≥ p_0 m², and ln(1 + z) ≥ z/(1 + z) with z ≤ u_max²/2. ∎
By (F1), Y = u_B(X′_B) given x has P(Y = 0) ≥ P(X′_B = ∅ | x) ≥ d*^b =: p_0.
(3) *Near the top of U the potential falls in proportion to the area.* Let N_n be the number of blocks of Λ_n and
ū = sup_{n,x} U(x)/N_n ∈ (0, u_max]. Put ϵ = ½ min(ū/4, c_1ū²/16). Choose n_1 (as large as we like: lifting keeps the
ratio) and x_1 on Λ_{n_1} with U(x_1) ≥ (ū − ϵ) N_{n_1}. With e_B = E[u_B(X′_B) | x_1] and g_B = e_B − u′_B(x_1) ≥ 0:
U(x_1) − U′(x_1) = U(x_1) − Σ e_B + Σ g_B, and Σ e_B = E[U(X′) | x_1] ≤ ū N. If Σ e_B ≤ U(x_1)/2 then
U − U′ ≥ (ū − ϵ)N/2. Otherwise U − U′ ≥ −ϵN + Σ g_B ≥ −ϵN + c_1 (Σ e_B)²/N ≥ (c_1(ū − ϵ)²/4 − ϵ) N. Either way
U(x_1) − U′(x_1) ≥ ℓ_0 N_{n_1}, ℓ_0 := ϵ > 0, and the same per block for every lift of x_1 (U and U′ are sums of
periodic local terms).
(4) *A strip of it.* On Λ_n, n = p n_1, let y be the lift of x_1 on the unit cells with a < j n_1 H and dead elsewhere.
Blocks B with B^{+1} inside the strip have the lift's terms; blocks with B^{+1} in the dead part have u = u′ = 0; the
others meet the unit-cell columns within a bounded distance of the two seams a = 0 and a = j n_1 H, so they number at
most c_s n with c_s depending on (𝔅, Λ_1) only, and have |u_B − u′_B| ≤ u_max.
So U(y) − U′(y) ≥ ℓ_0 (j/p) N_n − 2 c_s u_max n, and (j/p) N_n = j n (n_1 N_1) grows like j·n: for
j = j_0 := ⌈(2 c_s u_max + ln 2)/(ℓ_0 n_1 N_1)⌉ (not depending on n; take p ≥ j_0), U(y) − U′(y) ≥ ln 2, while
U(y) ≤ u_max (j_0 n_1 N_1 + c_s) n. Apply (1). ∎

*Reading.* In the living bulk a product potential cannot be stationary: Jensen's gap is a loss per block per step
(step 3), and a strip of living phase a bounded number of periods wide already loses ln 2 while it gains only at
its two seams. A larger "typical" value of U elsewhere does not help, because the inequality must hold at the strip.

## 5. What N1–N3 leave open

A certificate must be a test function w with (P^T w) ≥ μ w where either T is proportional to the size of the face,
or w is neither an indicator nor a product over blocks. The classical instance is w(x) = P_x(alive at time t_0),
controlled by comparison with oriented percolation: §6.

**The shape of the missing certificate [conjectured; one measured test in README, "The sweep price"].** N3 says w
must not move when the living bulk fluctuates; N1 that it must not be an indicator. What is left is
w = 1 − exp(−κ·(area of the living phase)), which changes only where the living and the empty phase meet. At a
boundary whose position (per unit of its length) is r_t, exp(−κ·area) is a supermartingale exactly when κ ≤ κ*,
the positive root of Λ(κ) = lim_t (1/t) ln E exp(−κ(r_t − r_0)): the Cramér–Lundberg exponent of the boundary.
Dying by a hole whose boundary is pushed back costs κ* per unit of area, and κ* is at most the price of any other
local route, because the boundary can retreat by that route. So the conjecture is: **ln τ / (area) → κ***, for a
tube the root of its own front, for wide faces the root of a long front (Λ = +∞ beyond the rate of the front's
die-back tail, so κ* is at most the "flash" price). Measured: cloned κ* = 0.699 ± 0.026 and 1.552 ± 0.042 per unit
of length on the tubes (1,1) and (2,0) against slopes of ln τ of 0.674–0.694 and 1.51–1.60; on (3,0) the price is
set by the die-back tail and the cloning sees no root (README). Nothing in this paragraph is proved;
the worst-case states (a "living" region that is not viable) are exactly what a proof must exclude, as in S.

## 6. Theorem R: the area law reduces to one finite statement [proved, given the planar fact (PF) below]

*Blocks.* L ≥ 1. On 𝕃 the block B_v, v ∈ ℤ², is the set of cells with (⌊a/L⌋, ⌊b/L⌋) = v (3L² cells). A *good set*
is a non-empty set H of states of B_0 that does not contain the dead block; v is good in x if x restricted to
B_v, translated to B_0, is in H.

**Statement S(L, T, H, ε).** *For every state x of 𝕃 in which the block 0 is good,*
*P_x(the blocks 0, ±(1,0), ±(0,1) are all good in X_T) ≥ 1 − ε.*
S is a finite statement: with m = 1 + ⌈T/L⌉, the event depends on x and on the coins only in the (2m+1)² blocks
|v|_∞ ≤ m (light cone, one step moves a, b by at most 1): 2^{3L²(2m+1)²} initial states, a T-step chain on that patch.

**Theorem R.** *Let S(L, T, H, ε) hold with ε ≤ ε_0 := q_0^χ, q_0 = 10^{−9}, χ = (4m+1)². Then for every wrapped face
Λ = (LH′, LK′),(0, LD′) whose block lattice Λ′ = ⟨(H′,K′),(0,D′)⟩ has no non-zero vector of ℓ^∞ norm ≤ 2m, with
n = H′D′ = A/(3L²) ≥ 4 blocks:*

    τ(Λ) ≥ T (0.0766)^{−n/2} − 8nT,   so   ln τ(Λ) ≥ (1.28/(3L²))·A + ln T − 1   (n ≥ 4).

*Proof.* *Snake.* The blocks of Λ are indexed by 𝕋′ = ℤ²/Λ′ = {(a,b) : 0 ≤ a < H′, b ∈ ℤ_{D′}}. The sequence
(0,0),(0,1),…,(0,D′−1), then +(1,0), then D′−1 steps +(0,1), and so on, visits every element once: v_1,…,v_n with
v_{j+1} − v_j ∈ {(1,0),(0,1)}.
*The process of good blocks.* W_s = {j : v_j good in X_{sT}}. For j ∈ W_s let E(j,s) = {v_j and its four neighbours are
good in X_{(s+1)T}} and C_s = {j ∈ W_s : E(j,s) fails} ("closed"). Then W_{s+1} ⊇ N[W_s ∖ C_s], N[S] = {j, j±1 : j ∈ S} ∩ [1,n].
*Sparseness.* For every finite set F of pairs (j,s): P(F ⊂ C | X_0) ≤ q^{|F|}, q = ε^{1/χ} ≤ q_0. Proof: let s be the
largest level of F and F_s its part at that level. Given the history up to time sT, E(j,s) is a function of X_{sT}
and of the uniforms U_{i,t}, sT ≤ t < (s+1)T, with i in the blocks within ℓ^∞ distance m of v_j (the hypothesis on Λ′
makes these patches copies of the patch on 𝕃, so S applies: P(E(j,s) fails | history) ≤ ε on {j ∈ W_s}). Patches of
blocks at torus distance ≥ 2m+1 are disjoint, so those events are conditionally independent. Choose greedily
F′ ⊂ F_s with pairwise distances ≥ 2m+1; each choice excludes at most (4m+1)² sites, so |F′| ≥ |F_s|/χ and
P(F_s ⊂ C | history) ≤ ε^{|F_s|/χ}. The events at lower levels are in the history; induct on the levels.
*Lemma P* (below) with s_1 = 8n: if |W_0| ≥ n/2 then P(|W_{8n}| < n/2 | X_0) ≤ 8n (16·3^{14} q)^{n/2} ≤ 8n·(0.0766)^{n/2} =: c_n.
*Certificate.* G = {x : at least n/2 blocks good in x} is non-empty (tile the face with one good block state) and
does not contain ∅ (the dead block is not good). c_n < 1 for n ≥ 4. By Lemma C with 8nT steps: λ^{8nT} ≥ 1 − c_n, so
τ = 1/(1 − λ) ≥ 8nT / (−ln(1 − c_n)) ≥ 8nT (1 − c_n)/c_n = T (0.0766)^{−n/2} − 8nT ≥ 0.81·T·e^{1.2846 n} (n ≥ 4). ∎

**Lemma P (sparse closures on a path) [proved, given (PF)].** *Let W_s ⊂ [1,n] and C_s ⊂ W_s be random with
W_{s+1} ⊇ N[W_s ∖ C_s] and P(F ⊂ C | W_0) ≤ q^{|F|} for all finite F. If |W_0| ≥ n/2 and n ≥ 4, then for s_1 = 8n*

    P(|W_{s_1}| < n/2 | W_0) ≤ 8n·(16·3^{14}·q)^{n/2}.

*Proof.* Let Ŵ_0 = W_0, Ŵ_{s+1} = N[Ŵ_s ∖ C_s]; Ŵ_s ⊂ W_s, so it suffices to treat Ŵ. For a set K of sites (j,r) let
W^K be the same recursion with K as closed set; it decreases in K, and Ŵ = W^𝒞, 𝒞 = {(j,r) : j ∈ C_r ∩ Ŵ_r}.
Call (j,r) *wet* if j ∈ W^K_r, *dry* otherwise; a wet site is closed or open. A dry site at level r ≥ 1 has its
(up to three) parents (j′, r−1), |j′−j| ≤ 1, dry or closed; a wet one has a wet open parent.
Suppose |Ŵ_{s_1}| < n/2. Let t = the first level with Ŵ_t = ∅ if there is one ≤ s_1 (case E), else t = s_1 (case N),
and D = [1,n]∖Ŵ_t, |D| > n/2. Take K′ ⊂ 𝒞 minimal with W^{K′}_t ∩ D = ∅ (then the dry set of level t is exactly D).
(c1) Every site of K′ is wet for K′ (a dry closed site could be dropped).
(c2) Every k ∈ K′ at level r is joined to D by z_0 = k, z_1, …, z_{t−r} ∈ D, z_i at level r+i in a column differing by
≤ 1 from that of z_{i−1}, with z_1, z_2, … dry for K′. (Open k: by minimality some site of D becomes wet; a newly wet
site has a newly wet parent, or k itself, because a parent already wet and open would have wetted it before.)
Let 𝒮 = K′ ∪ {dry sites of levels 0…t}, and 𝒪 = the wet open sites of levels < t and the wet sites of level t,
together with a ground row at level −1. 4-neighbours: left, right, up, down. If z is dry at level r+1 then
(j_z, r) and its two horizontal neighbours are in 𝒮; so the path of (c2) is 4-connected inside 𝒮, and every site of
K′ lies in a 4-connected component of 𝒮 that meets D. Let 𝒜 be the set of those components. For A ∈ 𝒜:
every 4-neighbour of A in levels −1…t outside A is in 𝒪 (were it in 𝒮 it would be in A), and 𝒪 is *-connected
(8 neighbours) to the ground through wet open parents, as is every other component of 𝒮 through its lowest site.
**(PF) Planar fact (standard; Kesten 1982, Percolation Theory for Mathematicians, ch. 2 and its appendix; used in
every Peierls argument):** *a finite 4-connected A ⊂ ℤ² whose complement is \*-connected has as edge boundary one
closed circuit of the dual lattice; the number of circuits of length ℓ through a given dual vertex that never
reverse is at most 2·3^ℓ.*
*Counting the circuit of A.* Top-facing edges: |A ∩ D| at level t, plus h_b edges with an 𝒪 site above. Bottom-facing:
h_a edges; the site of A above such an edge is a child of a wet open site, hence wet, hence in K′, or it is at
level 0 (in K′, or initially dry: d_0(A) such). Column by column, h_a = |A ∩ D| + h_b; so
k_A := |K′ ∩ A| ≥ |A ∩ D| − d_0(A). Side edges: two per horizontal run of A. A run end beside a wet open site o has
the site above it wet (a child of o): that site is in K′ ∩ A or carries a top-facing edge of the second kind; each
is charged at most twice. Runs with both ends at the walls are whole levels in 𝒮 and exist only in case E at level
t−1; the runs of level t number at most |A ∩ D|. So the length is
ℓ_A ≤ |A∩D| + h_a + h_b + 2(2k_A + 2h_b + |A∩D| + 1) = 6h_a − 2|A∩D| + 4k_A + 2 ≤ 10 k_A + 6 d_0(A) − 2|A∩D| + 2,
and d_0(A) ≤ n/2 (at most n/2 sites are dry at level 0).
Case E: level t−1 lies wholly in 𝒮, so there is one component, A ∩ D = [1,n]; k_A ≥ n − d_0 ≥ n/2 and
ℓ_A ≤ 10k_A + n + 2 ≤ 12k_A + 2 ≤ 14 k_A. Case N, A not reaching level 0: d_0(A) = 0, k_A ≥ |A ∩ D| ≥ 1, ℓ_A ≤ 10 k_A.
Case N, A reaching level 0: A spans the 8n+1 levels, so ℓ_A ≥ 16n + 2 (two side edges a level), hence
10k_A + 3n + 2 ≥ 16n + 2, k_A ≥ 1.3n ≥ |A ∩ D|, and ℓ_A ≤ 10k_A + 3n + 2 ≤ 14 k_A.
In all cases ℓ_A ≤ 14 k_A, k_A ≥ 1, and Σ_{A∈𝒜} k_A ≥ min(|D|, n/2) ≥ n/2.
Given W_0, the circuit determines A and K′ ∩ A (the sites of A with a parent outside A, and the wet sites of A at
level 0). *Union bound:* choose t (≤ 8n ways), the leftmost sites of the sets A ∩ D (a subset M of [1,n]), and for
each a circuit through its upper left corner; the sets K′ ∩ A are disjoint, so with x = 1/(4·3^{14} q) ≥ 1
P(|W_{s_1}| < n/2 | W_0) ≤ 8n · x^{−n/2} Σ_M ∏_{j∈M} Σ_{k≥1} (qx)^k Σ_{ℓ≤14k} 2·3^ℓ ≤ 8n x^{−n/2} Σ_M ∏_{j∈M} 3 Σ_{k≥1} (3^{14} q x)^k
= 8n x^{−n/2} 2^n = 8n (16·3^{14} q)^{n/2}. ∎

*What Theorem R is worth.* It shows that the area law for all large faces of a family follows from a statement
about one finite patch; it uses the product kernel only through (F3) and the light cone. Its threshold is useless
in practice: T = 8L gives m = 9, χ = 1369, ε_0 = 10^{−12321}. Sharper comparison theorems exist for attractive or
finitely dependent percolation, but every one I know pays a power 1/χ of ε for the overlap of the light cones.

## 7. Evidence for S, and what stands between it and a certificate [measured]

`sh run_drop.sh` (table in README): a block of L × L unit cells at density ½ in an EMPTY layer, good := at least a
quarter of the block's 3L² cells alive, T = 8L. The front of the living phase into the empty layer moves at
0.24 unit cells per generation (`python3 front.py speed 80 12 6 100 200 1`). S's failure probability for these
starts falls like exp(1.5 − 0.5·L²) over L = 3…5; outsides drawn from product measures of density 0.15…0.85, the
full outside and the outside "all X and Y alive" do no worse than the stationary fluctuation of the block count.

Between this and a certificate of S:
1. **S quantifies over every state of the 3L²((2m+1)² − 1) cells around the block and every block state in H.**
   The measurement samples a handful of outsides and one block law. No monotonicity reduces the outsides to
   extreme ones (the chain is not attractive); the probability is multi-affine in the outside's one-step
   marginals, so its minimum is at a vertex, one of 2^{cells}.
2. **H must be defined so that EVERY state in it is viable**, not typical ones: "a quarter alive" is false as a
   hypothesis (a quarter of the block full and the rest empty is in it and dies). A correct H is a set such as
   {x_B : min over outsides of P(alive and spread) ≥ 1 − ε}, whose non-emptiness and persistence is S itself.
3. **ε_0.** With the Peierls threshold of Theorem R (ln ε_0 = −28370 at T = 8L), L would have to be about 240 if
   the measured law continued: a patch of 5·10⁷ cells.
4. N1 says the difficulty is not an artefact of the method: any certificate through sets needs T ∝ L, and then
   bounded-difference concentration over T steps loses a factor T⁵ in the exponent (each coin moves up to (T−s)²
   later cells), so the "concentration + deterministic drift" idea cannot produce S either.

## 8. Not checked

- (PF) is quoted, not proved here. The deterministic part of Lemma P (minimal K′, components, h_a = |A∩D| + h_b,
  k_A ≥ |A∩D| − d_0, ℓ_A ≤ 14k_A, Σk_A ≥ n/2, no holes, K′∩A determined by A) was tested by enumeration on 29,000
  random bad instances, n = 4…10 (`percheck.py`, `data_percheck.txt`: 0 failures, largest ℓ_A/k_A = 6.0); the count
  of circuits and the final sum were not.
- N2 and N3 are proved for the families Λ_n = (nH,nK),(0,nD) (N3: n ∈ n_1ℕ); other growing families were not treated.
- The constants of Theorem R were not optimised and its numerical line was not machine-checked.
- Nothing here is in Lean.

## 9. Finite checks named in this file (all reproducible from this directory)

| claim | command | output to look for |
|---|---|---|
| kernel table, graph, stepper | `python3 kern.py table`; `python3 kern.py check` | fractions of §1; `ALL OK` |
| N1 on small faces (direction of the inequality) | `python3 n1check.py 1 0 2`; `python3 n1check.py 1 1 3` | `>= bound: True` twice each |
| best set certificate, 9 and 12 cells | `python3 peel.py 1 1 3 6`; `python3 peel.py 2 0 2 6` | table of §2 |
| N3 identity, Lemma J | `python3 checks.py n3` | `2.4e-15`; `violated in 0 of 20000` |
| N2 illustration | `python3 checks.py n2 80` | half-empty state moves by 0.033 |
| Lemma P, deterministic part | `python3 percheck.py n q instances seed [qwall]` (grid in README) | `failures 0` |
| evidence for S | `sh run_drop.sh`; `python3 droptab.py` | `data_drop_final.txt` |
| sweep price (§5, conjecture) | `sh run_sweep.sh` | `data_clone.txt`, `data_life_10.txt`, `data_tube_11.txt` |

N1, N2, N3 and Lemma C need no computation: their proofs use only (F1)–(F3), the light cone and `decay_bounds`.
