# blast/b2tube: a lower bound e^{cL} for the dice surrogate on tubes, reduced to one finite statement

Agent `b2tube`, 2026-12-02. **Status, in one paragraph.** The target theorem (ln τ ≥ c·L − C on a family of tubes)
is **not proved**. What is proved here, completely, is the reduction

> **Theorem R.** If the block statement S(u, T, H, ε) of §3 holds for some u ≥ 2, T ≥ 1, some set H of non-empty
> states of u units and some ε < φ⁻⁵ = 0.09017 (φ the golden ratio), then on every tube (1,1),(0,L) with
> L = 2un, n ≥ 2: from every start in which every piece is in H, P(T_ext > t·T) ≥ 1 − t(n+1)x⁻ⁿ for all t, where
> x = x(ε) > 1 is explicit; hence ln τ ≥ (ln x / 2u)·L − 3·ln L − C(u, T) for the quasi-stationary lifetime τ.

S is a statement about a finite game (a segment of 2u units, an adversary on the ten cells outside). It is
**[measured, not proved]** to hold near u = 16–20 (regions of 96–120 cells; §6), against nine heuristic
adversaries only (four of them one-sided optimal players of a 12-cell game); an exact evaluation needs 2^{6u}
states, which stops near 24 cells. §6 says what stands between, with three exact computations that measure the
distance. Everything in §§2–5 is **[proved]** (written out below; the combinatorial core, Theorem B, is also
checked exhaustively on small rings by `verifyB.py`). The only unconditional consequence is **logarithmic**:
Proposition L (§2), P(T_ext ≤ t) ≤ V̄_t^{⌊L/4⌋} from the start "all X alive", V̄_20 = 0.9591, V̄_40 = 0.99889.
Nothing here has been refereed.

Labels: **[proved]** = a complete argument is written here; **[measured]** = Monte Carlo; **[conjectured]**.

---

## 1. The object

**The chain S on a tube.** (`THEOREMS.md`, "The chain"; `lean/notes/dice.md` §1.) ρ1 = 11/25, ρ2 = 21/50.
a(s, k) = P(B45/S345 fires on k + b), b = Bin(2, ρ1) + Bin(1, ρ2); as exact rationals over 31250
(`python3 tube.py`):

    a(1,·) = 2541, 12518, 25566, 28709, 18732, 5684, 0      (k = 0…6)   = 0.0813 0.4006 0.8181 0.9187 0.5994 0.1819 0
    a(0,·) =    0,  2541, 12518, 23025, 18732, 5684, 0                   = 0      0.0813 0.4006 0.7368 0.5994 0.1819 0

So a(s,k) < 1 always, and a(s,k) > 0 iff (s = 1, k ≤ 5) or (s = 0, 1 ≤ k ≤ 5); the smallest positive value of
a and of 1 − a is α := 2541/31250.

**The tube Λ_L = (1,1),(0,L)** (`geom.torus(1, 1, L)`; 3 cells per unit of length). Cells X_b, Y_b, Z_b, b ∈ Z_L
(the *unit* b is {X_b, Y_b, Z_b}); in-layer neighbours, with multiplicity, read off `geom.py` (printed by
`python3 tube.py`; they are distinct cells when L ≥ 5):

    N(X_b) = X_{b−2}, X_{b+2}, Y_{b−1}, Y_b, Z_b, Z_{b+1}
    N(Y_b) = Y_{b−1}, Y_{b+1}, X_b, X_{b+1}, Z_b, Z_{b+2}
    N(Z_b) = Z_{b−1}, Z_{b+1}, X_{b−1}, X_b, Y_{b−2}, Y_b

Only three facts about the graph are used in §§2–5: (G1) it is invariant under b ↦ b + 1; (G2) **range 2**: every
neighbour of a cell of unit b lies in units b − 2 … b + 2; (G3) for Lemma P only, the explicit lists. Λ_∞ is the
same graph with b ∈ Z.

One generation from x ∈ {0,1}^{Λ_L}: the cells of the next state are independent, cell i alive with probability
a(x_i, k_i(x)), k_i(x) = Σ_{j ∈ N(i)} x_j (**product kernel**). ∅ is absorbing. T_ext = first time the state is ∅.

**Why this family and not the girth-one tube (1,0),(0,L).** [measured] The brief names (1,0),(0,D) first. On
it the surrogate barely spreads: from a seeded stretch the front moves about 0.02 units per generation, and the
mean lifetime from a density-½ start is 1030, 2483, 4540, ≥ 14,300 generations at L = 16, 24, 32, 48 (400 runs
each; 8 of 400 still alive at 60,000 at L = 48): ln grows by 0.11, 0.075 and ≥ 0.07 per unit of length, i.e.
about 0.024 per cell, a tenth of the wide faces' price (`python3 sim.py spread 0 120 400 200 1`;
`python3 sim.py life 0 L 400 7 60000`). The tube (1,1) spreads at 0.30 units per generation and fills to density
0.52 (`python3 sim.py spread 1 120 400 200 1`), with ln τ growing by about 0.67–0.69 per unit
(`rigour/README.md`, claim 5). A block argument on (1,0) would need blocks roughly ten times longer.

## 2. Games on a segment, and the product lemma

Let R be a set of m consecutive units of Λ_∞ and ∂R the set of cells outside R with a neighbour in R (by (G2)
they lie in the two units on each side; for (1,1) they are five cells on each side). The **R-game** is the
controlled chain on {0,1}^R in which, at every generation, an adversary who knows the whole past chooses
z ∈ {0,1}^{∂R}, and then the cells i ∈ R become alive independently with probabilities a(x_i, k_i(x, z)) (the
neighbour count taken in (x, z)); write P_z(x, ·) for this product law on {0,1}^R. For f: {0,1}^R → [0, ∞) and
a horizon T define the **value**

    V^f_0 = f,      V^f_{s+1}(x) = max_{z ∈ {0,1}^{∂R}} Σ_y P_z(x, y) V^f_s(y).

(V^f_T(x) is the largest expectation of f(X_T) the adversary can force from x; only the recursion is used.)

On the ring Λ_L with L ≥ m + 4, a segment R of m consecutive units has its ∂R inside the two units on each side,
which are distinct units outside R; and for the chain S on Λ_L, given X_s = x, the law of X_{s+1}|_R is exactly
P_z(x|_R, ·) with z = x|_{∂R}.

**Lemma A (product supermartingale) [proved].** Let R_1, …, R_q be pairwise disjoint segments of Λ_L, R_j of
m_j ≤ L − 4 units, f_j ≥ 0 functions on {0,1}^{R_j}, T ≥ 0, and (X_s) the chain S on Λ_L from any start. Then

    E[ Π_j f_j(X_T|_{R_j}) | X_0 = x ] ≤ Π_j V^{f_j}_T(x|_{R_j}).

*Proof.* Put M_s = Π_j V^{f_j}_{T−s}(X_s|_{R_j}), 0 ≤ s ≤ T. Given X_s = x the cells of X_{s+1} are independent,
so the restrictions X_{s+1}|_{R_j} to the disjoint sets R_j are independent, with laws P_{z_j}(x|_{R_j}, ·),
z_j = x|_{∂R_j}. Hence

    E[M_{s+1} | X_s = x] = Π_j Σ_y P_{z_j}(x|_{R_j}, y) V^{f_j}_{T−s−1}(y) ≤ Π_j V^{f_j}_{T−s}(x|_{R_j}) = M_s,

each factor being bounded by the maximum over z. By the Markov property (M_s) is a supermartingale;
E[M_T | X_0 = x] ≤ M_0. ∎

The lemma uses nothing but the product kernel: the "adversary" of block j is the real outside, which may depend
on everything, including the other blocks.

**Proposition L (what the lemma gives with no further input: a logarithmic bound) [proved; the constants are
integer upper bounds computed by `gameup.py`].** Let R be 4 consecutive units (12 cells), f = 1[x = ∅], and
V_t = V^f_t(x_X), x_X the state "the four X cells alive, Y and Z dead". Let L ≥ 8 and start the chain S on Λ_L
from u = "all X alive". Then for every t ≥ 0

    P(T_ext ≤ t) ≤ V_t^{⌊L/4⌋} ≤ V̄_t^{⌊L/4⌋},

    t    :   4          8          12         16         20         24         30         40
    V̄_t  :   0.2938390  0.6458417  0.8273415  0.9159713  0.9591096  0.9801023  0.9932464  0.9988857

*Proof.* Take ⌊L/4⌋ disjoint segments of 4 ≤ L − 4 units. If X_t = ∅ every one of them is empty; u restricted
to each is x_X; Lemma A with f_j = f. ∎ `python3 gameup.py 40` (25 s): the recursion of this section on the 4096
states and 24 × 24 distinct actions, every number an int64 upper bound at scale 2⁻²⁸ with products rounded up
(the float64 version `game.py 4 40` agrees to the digits printed; `gameup.py --mc` checks the tables for two
fixed outsides against a direct simulation, within 2σ; `gameup.py --brute` recomputes V_1, V_2, V_3 at 40 random
states by brute force over all 1024 outside patterns with neighbour counts taken straight from `geom.py`: V_1
equals the exact Fraction, the largest difference is 2·10⁻¹⁶). 1 − V̄_t falls by 0.697 per two generations, so the bound says
"alive at time ≈ 5.5·ln L with probability ½" (for instance P(T_ext > 20) ≥ 1 − 0.9591^{⌊L/4⌋}: 0.985 at L = 400)
and no more: each segment is alone against a worst-case outside, and against it a 12-cell segment dies at rate
0.18 per generation. An exponential bound needs segments that reseed each other, which is what S asks for.

## 3. The block statement S(u, T, H, ε)

Fix u ≥ 2 (units per *piece*), T ≥ 1, and H ⊂ {0,1}^{3u} \ {∅} (a set of non-empty states of u consecutive
units, read from left to right; by (G1) "the piece P is in H" makes sense for every translate P of the piece).
Let R = units 0 … 2u − 1 of Λ_∞, with left piece P = units 0 … u − 1 and right piece P′ = units u … 2u − 1, and
let f = 1[x|_P ∉ H or x|_{P′} ∉ H].

> **S(u, T, H, ε):** V^f_T(x) ≤ ε for every x ∈ {0,1}^R with x|_P ∈ H or x|_{P′} ∈ H.

In words: if one half of a block is good, then after T generations both halves are good with probability at
least 1 − ε, whatever the other half's state and whatever the ten cells outside do at every generation. It is a
finite statement: 2^{6u} states, at most 2^{10} actions (576 distinct ones for (1,1)), T steps of the recursion.

## 4. Theorem B: oriented percolation on a ring when only products of closures are controlled

This section is self-contained and has nothing to do with the chain S.

**Setting.** n ≥ 2. Rows s = 0, 1, 2, …; in each row the sites are Z_n. For E ⊂ Z_n put

    er_s(E) = {k : k ∈ E and k + 1 ∈ E}  (s even),     er_s(E) = {k : k − 1 ∈ E and k ∈ E}  (s odd).

So er_s(E) ⊂ E, er_s(Z_n) = Z_n, and for E ≠ Z_n, er_s removes one end site from every maximal cyclic run of E
(the last one for s even, the first for s odd): a run of length ℓ becomes a run of length ℓ − 1 (nothing if
ℓ = 1), and the images of distinct runs are separated by at least two sites. For a cyclic interval I ≠ Z_n write
par_s(I) for I with the removed end site put back (one more site after its last one for s even, before its first
one for s odd): |par_s(I)| = |I| + 1 and, if par_s(I) ≠ Z_n, er_s(par_s(I)) = I; a run I of er_s(E) comes from
the run par_s(I) of E.

Given sets C_s ⊂ Z_n (the *closed* sites of row s) define D_0 = ∅, D_{s+1} = er_s(D_s ∪ C_s). (D_s is the set of
sites of row s not reached from row 0 by an oriented path of open sites of the brick lattice; D is non-decreasing
in C.)

> **Theorem B [proved].** Let (C_s)_{s ≥ 0} be random subsets of Z_n with
> P(k ∈ C_s for all (k, s) ∈ 𝒮) ≤ ε^{|𝒮|} for every finite set 𝒮 of pairs (k, s).
> Let v > 1 and ε ≤ (v − 1)/(v²(v + 1)), x = v². Then for every t ≥ 1
>
>     P(D_t = Z_n and D_{t−1} ≠ Z_n) ≤ εⁿ + n·x⁻ⁿ ≤ (n + 1)·x⁻ⁿ,   hence   P(D_t = Z_n) ≤ t(n + 1)x⁻ⁿ.
>
> The right side of the condition is largest at v = φ, where it equals φ⁻⁵ = 0.09017; for ε < φ⁻⁵ the best x is
> the square of the larger root v of ε·v²(v + 1) = v − 1 (ε = 0.035: x = 17.5; ε = 0.05: x = 10.6; ε = 1/12: x = 4; ε = 0.09: x = 2.77).

No independence is assumed, only the product bound for sets of closed sites.

*Proof.* Fix t ≥ 1. A **history** is M = (M_0, …, M_{t−1}), M_s ⊂ Z_n; D^M is defined from it as D is from C,
E^M_s := D^M_s ∪ M_s, |M| := Σ|M_s|. Histories are ordered by inclusion in every row, and D^M is non-decreasing
in M. Let 𝓜 be the set of histories with D^M_t = Z_n.

*Step 1 (union bound).* On the event {D_t = Z_n, D_{t−1} ≠ Z_n} the history (C_0, …, C_{t−1}) is in 𝓜; let
M ⊂ C be a minimal element of 𝓜 below it. Then D^M_{t−1} ⊂ D_{t−1} ≠ Z_n. So the event is contained in the
union of the events {M ⊂ C} over the set 𝓜* of minimal elements M of 𝓜 with D^M_{t−1} ≠ Z_n, and

    P(D_t = Z_n, D_{t−1} ≠ Z_n) ≤ Σ_{M ∈ 𝓜*} ε^{|M|}.

*Step 2 (Lemma B2: the shape of a minimal history).* Let M ∈ 𝓜*, D_s = D^M_s, E_s = E^M_s. Then
- (a) M_s ∩ D_s = ∅ for all s (a closure inside D_s can be removed without changing E_s);
- (b) E_{t−1} = Z_n (because er(E) = Z_n only for E = Z_n);
- (c) E_s ≠ Z_n for s ≤ t − 2 (otherwise D_{s+1} = Z_n and then D_{t−1} = Z_n);
- (d) for s ≤ t − 2 every run of E_s has length at least 2;
- (e) hence, for s ≤ t − 2, the runs of D_{s+1} are exactly the er_s-images of the runs of E_s, and
  E_s = ∪_{I run of D_{s+1}} par_s(I): **E_s is determined by D_{s+1}**, M_s = E_s ∖ D_s, and M_{t−1} = Z_n ∖ D_{t−1}.

*Proof of (d).* Suppose {j} is a run of E_s, s ≤ t − 2. If j ∈ M_s, remove it: E_s loses a run of length one,
er_s(E_s) is unchanged, so are all later rows, and the smaller history is still in 𝓜: contradiction. So j ∈ D_s,
and s ≥ 1 because D_0 = ∅. Put J_s = {j}. We construct, for r = s − 1, s − 2, …, 0 in turn, a run J_r of E_r with
er_r(J_r) = J_{r+1}, |J_r| = s − r + 1 and J_r ⊂ D_r. At r = 0 this says ∅ ≠ J_0 ⊂ D_0 = ∅, the contradiction that
proves (d).
Suppose J_{r+1}, …, J_s are constructed (0 ≤ r < s). J_{r+1} is a run of E_{r+1} contained in D_{r+1}, hence a
maximal run of D_{r+1} = er_r(E_r), hence (E_r ≠ Z_n by (c)) the image of a run J_r of E_r with
|J_r| = |J_{r+1}| + 1. It remains to see J_r ⊂ D_r. If not, K := M_r ∩ J_r ≠ ∅; let M′ be M with K removed from
row r. Rows before r are unchanged. In row r, E′_r = E_r ∖ K, so the run J_r is replaced by a subset of
J_r ∖ K, whose erosion is a set K_{r+1} ⊂ J_{r+1} with |K_{r+1}| ≤ |J_r ∖ K| − 1 ≤ |J_{r+1}| − 1; the other runs are
unchanged, so D′_{r+1} = (D_{r+1} ∖ J_{r+1}) ∪ K_{r+1}. For r < r′ ≤ s suppose D′_{r′} = (D_{r′} ∖ J_{r′}) ∪ K_{r′}
with K_{r′} ⊂ J_{r′}, |K_{r′}| ≤ |J_{r′}| − 1. Since J_{r′} ⊂ D_{r′} is a whole run of E_{r′} and M_{r′} is the
same, E′_{r′} = (E_{r′} ∖ J_{r′}) ∪ K_{r′}, where K_{r′} lies inside the old run and touches no other run. If
r′ < s, erosion gives D′_{r′+1} = (D_{r′+1} ∖ J_{r′+1}) ∪ K_{r′+1} with K_{r′+1} = er(K_{r′}) ⊂ er(J_{r′}) = J_{r′+1}
and |K_{r′+1}| ≤ max(|K_{r′}| − 1, 0) ≤ |J_{r′+1}| − 1. At r′ = s: |J_s| = 1, so K_s = ∅ and E′_s = E_s ∖ {j};
{j} was a run of E_s, so er_s(E′_s) = er_s(E_s) and every later row is unchanged. Thus M′ ∈ 𝓜 and M′ ⊊ M:
contradiction. So J_r ⊂ D_r. ∎

(a)–(e) and the count |M| = n + Σ_{s ≤ t−2} #runs(E_s) are confirmed on every minimal history of the rings
(n, t) = (2..3, 1..4), (4, 1..4), (5, 1..3), (6, 2..3), (7, 2) by exhaustive enumeration: `python3 verifyB.py`.

*Step 3 (Lemma B3: weights).* By (e), M ∈ 𝓜* is determined by (D_1, …, D_{t−1}) and
ε^{|M|} = ε^{n − |D_{t−1}|} Π_{s=0}^{t−2} ε^{|E_s ∖ D_s|} with E_s = par_s(D_{s+1}) := ∪_I par_s(I), D_s ⊂ E_s.
Call a set D ⊊ Z_n *eroded* if its runs have length ≤ n − 2 and are pairwise separated by at least two sites
(every D_s, 1 ≤ s ≤ t − 1, is eroded; ∅ is eroded). For eroded D′ the parents par_s(I) of its runs are pairwise
disjoint and non-adjacent cyclic intervals of length ≤ n − 1. Define, for eroded D,

    w_0(D) = 1[D = ∅],     w_{s+1}(D′) = Σ_{D ⊂ par_s(D′), D eroded} ε^{|par_s(D′) ∖ D|} w_s(D).

Then Σ_{M ∈ 𝓜*} ε^{|M|} ≤ Σ_{D eroded} ε^{n − |D|} w_{t−1}(D) (each M is one term of the expanded right side).
Let G^{(0)}_ℓ = 0 and, for ℓ ≥ 1,

    G^{(s+1)}_ℓ = Σ_{D ⊂ {1,…,ℓ+1}} ε^{ℓ+1−|D|} Π_{J run of D} G^{(s)}_{|J|}       (runs in the line {1,…,ℓ+1}).

*Claim:* w_s(D) ≤ Π_{I run of D} G^{(s)}_{|I|}. For s = 0 both sides are 1[D = ∅]. If it holds for s, then in
the sum defining w_{s+1}(D′) a set D ⊂ par_s(D′) is a union of sets D_I ⊂ par_s(I), and because the parents are
non-adjacent and are not the whole ring, the runs of D are the runs of the D_I inside the lines par_s(I); the sum
factorises over the runs I of D′ into the sums defining G^{(s+1)}_{|I|}. ∎

*Step 4 (Lemma B4: a scalar fixed point).* Fix y ∈ (0, 1/ε) and put c = Σ_{j ≥ 1}(εy)^j = εy/(1 − εy),
g_s = Σ_{ℓ ≥ 1} G^{(s)}_ℓ y^ℓ ∈ [0, ∞]. A subset D of a line of m ≥ 1 sites is the same thing as a non-empty word
of maximal blocks, alternately "in D" (weight G_{length}) and "not in D" (weight ε^{length}); summing y^m × weight
over all such words gives c + g + 2cg + cgc + gcg + … = (c + g + 2cg)/(1 − cg) =: Φ(g) when cg < 1. The left side
contains every term of Σ_ℓ G^{(s+1)}_ℓ y^{ℓ+1} (the terms with m = 1 are extra and non-negative), so

    y·g_{s+1} ≤ Φ(g_s)    whenever c·g_s < 1.

Φ is non-decreasing on [0, 1/c). So if g* ∈ [0, 1/c) satisfies Φ(g*) ≤ y·g*, then g_s ≤ g* for every s
(induction from g_0 = 0). Φ(g) ≤ y·g reads y·c·g² − (y − 1 − 2c)·g + c ≤ 0, which has a solution g ≥ 0 iff
β := y − 1 − 2c > 0 and β² ≥ 4yc²; then the smaller root g* = (β − √(β² − 4yc²))/(2yc) satisfies
c·g* ≤ β/(2y) < 1/2. With y = x = v² the condition β ≥ 2c√y is (v − 1)(v + 1) ≥ 2c(1 + v), i.e.
v − 1 ≥ 2εv²/(1 − εv²), i.e. **ε ≤ (v − 1)/(v²(v + 1))** (which also gives εx < 1).
d/dv of the right side vanishes at v² = v + 1, v = φ, with value (φ − 1)/(φ²·φ²) = φ⁻⁵.

*Step 5 (closing the ring).* Under the condition, with G = G^{(t−1)} and g = g_{t−1} ≤ g*:

    Σ_{D eroded} ε^{n−|D|} w_{t−1}(D) ≤ εⁿ + Σ_{∅ ≠ D ≠ Z_n} ε^{n−|D|} Π_{runs I of D} G_{|I|}.

Every non-empty D ≠ Z_n has a run; choosing the first site k of one of its runs and reading the ring from k
gives a word (run, gap)^r of total length n, r ≥ 1, so the last sum is at most
n·[yⁿ] Σ_{r ≥ 1} (g(y)c(y))^r ≤ n·x⁻ⁿ·c g*/(1 − c g*) ≤ n·x⁻ⁿ (all coefficients are non-negative, so a
coefficient is at most the value at x divided by xⁿ; and c g* < 1/2). With Steps 1 and 3 this is the theorem;
the last statement follows by summing over the first row s ≤ t with D_s = Z_n (D_0 = ∅ ≠ Z_n). ∎

*Checks of Theorem B* (`python3 verifyB.py`, 1 s, exact polynomials in ε): the recursion for G against the direct
subset sum; Σ_{M ∈ 𝓜*} ε^{|M|} ≤ Σ_D ε^{n−|D|}Π G coefficient by coefficient for the rings listed above; both
below εⁿ + n·x⁻ⁿ c g*/(1 − c g*) at ε = 1/20 and 1/12. `python3 verifyB.py --mc` (9 s): with independent closures of
density 0.09 and 0.05 the frequency of a first death at a given row is 1.7·10⁻⁴ (n = 4), 1·10⁻⁵ (n = 6) against the
bounds 1.8·10⁻², 3.9·10⁻³: the bound is far from sharp (its rate is x(ε), the truth is near 1/ε), which does not
matter here.

## 5. Theorem R: the block statement gives an exponential lifetime

**Renormalisation.** Assume S(u, T, H, ε). Let n ≥ 2, L = 2un (so L ≥ 4u ≥ 2u + 4). Pieces
P_i = units iu … (i + 1)u − 1, i ∈ Z_{2n}. *Stage* t is time tT. The blocks of stage t are
β(k, t) = P_{2k+π} ∪ P_{2k+π+1}, k ∈ Z_n, π = t mod 2: a tiling of the tube by segments of 2u units, shifted by
one piece from one stage to the next. Let (X_s) be the chain S on Λ_L, and

- G_t = {i ∈ Z_{2n} : X_{tT}|_{P_i} ∈ H} (good pieces); the block (k, t) is *occupied* if it contains a good piece;
- D̂_t = {k : (k, t) is not occupied};
- C_t = {k : (k, t) is occupied, and not both of its pieces are in G_{t+1}} (*closed* blocks).

**Claim 1 [proved].** P(k ∈ C_s for all (k, s) ∈ 𝒮) ≤ ε^{|𝒮|} for every finite 𝒮.
*Proof.* Induction on the largest stage t in 𝒮. Write 𝒮 = 𝒮′ ∪ (K × {t}), 𝒮′ in stages < t. The event
{𝒮′ ⊂ C} is determined by (X_s)_{s ≤ tT}. Given X_{tT} = x, the event {k ∈ C_t for all k ∈ K} is empty unless
every block (k, t), k ∈ K, is occupied in x, and then it is the event that X_{(t+1)T}|_{β(k,t)} has a piece
outside H, for every k ∈ K. The blocks β(k, t), k ∈ K, are pairwise disjoint segments of 2u ≤ L − 4 units, so by
the Markov property, Lemma A (with f_k the function f of §3, translated) and S, its conditional probability is
at most Π_{k ∈ K} V^f_T(x|_{β(k,t)}) ≤ ε^{|K|}. Multiply by 1[𝒮′ ⊂ C] and take expectations. ∎

**Claim 2 [proved].** D̂_{t+1} ⊂ er_t(D̂_t ∪ C_t), with er_t as in §4.
*Proof.* For t even, β(k, t + 1) = P_{2k+1} ∪ P_{2k+2}, and P_{2k+1} ⊂ β(k, t), P_{2k+2} ⊂ β(k + 1, t). If
k ∉ D̂_t ∪ C_t then β(k, t) is occupied and not closed, so both its pieces are good at stage t + 1, in particular
P_{2k+1}: the block (k, t + 1) is occupied. Likewise if k + 1 ∉ D̂_t ∪ C_t (P_{2k+2} is good). So
k ∈ D̂_{t+1} forces k, k + 1 ∈ D̂_t ∪ C_t. For t odd, β(k, t + 1) = P_{2k} ∪ P_{2k+1} with P_{2k} ⊂ β(k − 1, t) and
P_{2k+1} ⊂ β(k, t): the same with k − 1, k. ∎

> **Theorem R [proved].** Assume S(u, T, H, ε) with u ≥ 2 and ε ≤ (v − 1)/(v²(v + 1)) for some v > 1; x = v².
> Let n ≥ 2, L = 2un, and let X_0 be any state of Λ_L in which every block of stage 0 is occupied (for instance
> every piece in H). Then for every t ≥ 1
>
>     P(T_ext ≤ tT) ≤ t(n + 1)x⁻ⁿ.
>
> In particular P(T_ext > T·⌊xⁿ/(2(n + 1))⌋) ≥ 1/2: **the lifetime from the named start is at least
> exp((ln x/2u)·L − ln(2(L/2u + 1)))·T with probability ½.**

*Proof.* D̂_0 = ∅. With D_0 = ∅, D_{t+1} = er_t(D_t ∪ C_t) as in §4, Claim 2 and the monotonicity of er give
D̂_t ⊂ D_t for all t. If X_{tT} = ∅ then no piece is in H (H contains no empty state), so D̂_t = Z_n = D_t. By
Claim 1 the sets C_t satisfy the hypothesis of Theorem B, so P(X_{tT} = ∅) ≤ P(D_t = Z_n) ≤ t(n + 1)x⁻ⁿ. ∎

**Lemma P (a short path to everywhere) [proved].** Let L ≥ 5 and let 𝓛 be the set of states x of Λ_L in which
some cell can be alive next. For every x ∈ 𝓛 and every state y, P^m(x, y) ≥ α^{3Lm} with m = ⌈L/2⌉ + 5,
α = 2541/31250.
*Proof.* A transition x → y has positive probability iff every live cell of y can be alive next from x, and then
its probability is at least α^{3L} (a product of 3L factors a or 1 − a, each positive, hence ≥ α). Let
u = {X_b : b ∈ Z_L}. (i) x → {i} for some cell i that can be alive next. (ii) {i} → {X_b} for an X-cell: if
i = X_b it survives with k = 0; if i = Y_b or Z_b, the dead cell X_b has k = 1; everything else may be dead.
(iii) {X_{b+2j} : |j| ≤ r} → {X_{b+2j} : |j| ≤ r + 1} and → itself: its cells have k ≤ 2 (only X-neighbours are
alive), the two new cells are dead with k ≥ 1, all else may stay dead; after at most ⌈L/2⌉ such steps (padding
with the identity step) the state is the whole class {X_{b′} : b′ ≡ b mod 2} if L is even, or u if L is odd.
(iv) L even, S = {X_{b′} : b′ ≡ b mod 2}: S → S ∪ {all Y} (cells of S have k = 2; every Y_{b′} is dead with
exactly one of X_{b′}, X_{b′+1} alive, k = 1); then S ∪ {all Y} → u (cells of S: k = 4, may survive; the other
X_{b′}: dead with k = Y_{b′−1} + Y_{b′} = 2, may be born; Y may die; Z stays dead). (v) u → u and u → y for
every y: in u every X has k = 2, every Y_b has k = 2 (X_b, X_{b+1}), every Z_b has k = 2 (X_{b−1}, X_b), so
every cell may be alive or dead next. Counting 1 + 1 + ⌈L/2⌉ + 2 steps to u (pad with u → u), then one step to
y: m = ⌈L/2⌉ + 5. ∎ (`python3 verifyP.py 5 6`: exhaustive over the 2^{15}, 2^{18} states; u is reached within 3
generations from every state of 𝓛, which is every state but ∅ and the full one.)

> **Corollary (the quasi-stationary lifetime) [proved, given S].** Under the hypotheses of Theorem R, let μ be
> a quasi-stationary law of S on Λ_L with eigenvalue λ > 0 (it exists and is unique: `THEOREMS.md` Lemma 0) and
> τ = E_μ T_ext = 1/(1 − λ). Then
>
>     ln τ ≥ n·ln x − ln(4(n + 1)) + ln T − ln( ln 2 + 3L(⌈L/2⌉ + 5)·ln(1/α) )    whenever xⁿ ≥ 2(n + 1),
>
> with ln(1/α) = 2.5095; so ln τ ≥ (ln x/2u)·L − 3 ln L − C with C depending only on u and T.

*Proof.* μQ = λμ on the non-empty states, Q the kernel restricted to them, so P_μ(T_ext > s) = λ^s. States
outside 𝓛 have zero rows in Q, so λ = Σ_x μ(x)(Q1)(x) ≤ μ(𝓛). Let y_0 be a state with every piece in H (H ≠ ∅;
y_0 ≠ ∅) and m = ⌈L/2⌉ + 5 as in Lemma P (L = 2un ≥ 8). Then
μ(y_0) = λ^{−m} Σ_x μ(x)Q^m(x, y_0) ≥ λ^{−m} μ(𝓛) α^{3Lm} ≥ α^{3Lm} =: p (because λ ≤ 1 ≤ m). Let
t = ⌊xⁿ/(2(n + 1))⌋ ≥ 1; by Theorem R, P_{y_0}(T_ext > tT) ≥ 1/2, so λ^{tT} ≥ μ(y_0)·P_{y_0}(T_ext > tT) ≥ p/2,
1 − λ ≤ ln(1/λ) ≤ ln(2/p)/(tT), and τ = 1/(1 − λ) ≥ tT/ln(2/p) with t ≥ xⁿ/(4(n + 1)). ∎

**Remarks.** (1) The reduction uses the graph only through (G1), (G2): it holds verbatim for every tube
(H, K),(0, L) of any girth with u at least its range. (2) Theorem B's threshold 0.09017 is the classical contour
threshold for Stavskaya-type percolation, here with no independence assumed; a block statement in which
spreading is asked only with moderate probability and persistence with high probability would need a new
Theorem B and would not change the size at which S becomes true by much.

## 6. The block statement: evidence, and what stands between it and a proof

**S is not proved for any (u, T, H, ε).** What is known:

**(i) [measured] Against heuristic adversaries S fails at 8–12 units per half and holds, with a margin of two,
at 16.** `blockmc2.py` (tube (1,1); H_θ = {score ≥ θ}, the score of a half being Σ a(x_i, k_i) over its *core*
cells, units 2 … u − 3 of the half: a function of the half alone, equal to the expected number of live core cells
one generation later). Outside (two units on each side), overwritten every generation by: dead; alive; coins ½; a
copy of the region's edge units; "greedy" (per side, whichever of dead/alive/copy minimises the expected population
of the region's edge units); and four **trained** adversaries, the optimal one-sided players of the exact 12-cell
game for the objectives "empty the segment" and "minimise its population" (`train.py`), reading the region's four
edge units. Starts: left half from a zoo (coins of all densities, blobs, blob plus dust, single orientations,
crowded with holes), kept if θ ≤ score < θ + 1.5; right half empty, full or coins ½. "Worst" = largest failure
frequency over all (start, right half, outside) at 150 replicas, then **re-measured with 2000 fresh replicas**
(the first pass is biased upwards by the selection):

| u (region cells) | T | θ | outsides | starts | mean failure | worst, first pass | worst, re-measured |
|---|---|---|---|---|---|---|---|
| 8 (48) | 40 | live count in [5,20]…[8,20] (`blockmc.py`) | dead, alive, coin | 6 counts × 4 placements | — | 0.21–0.34 | — |
| 12 (72) | 60 | 6 | dead, greedy, kill-dead, pop-copy | 120 | 0.044 | 0.187 | **0.103 ± 0.007** |
| 14 (84) | 75 | 7 | the same | 120 | 0.021 | 0.100 | **0.069 ± 0.006** |
| 16 (96) | 90 | 8 | dead, greedy, four trained | 120 | 0.010 | 0.073 | **0.035 ± 0.004** |
| 16 (96) | 90 | 8 | dead, alive, coin, copy, greedy | 120 | 0.007 | 0.060 | **0.044 ± 0.005** |
| 16 (96) | 90 | 8 | dead, kill-dead, pop-copy; the 120 most fragile of 2400 starts | 120 | 0.011 | 0.067 | **0.042 ± 0.005** |
| 20 (120) | 120 | 10 | dead, alive, coin, copy | 100 | 0.0014 | 0.027 | — |
| 20 (120) | 120 | 10 | dead, kill-dead, pop-copy | 100 | 0.0025 | 0.047 | **0.011 ± 0.002** |

Commands and outputs: `README.md`, "Evidence for S"; raw outputs in `data/`. So the measured worst failure
crosses φ⁻⁵ = 0.090 between 12 and 14 units per half and is 0.035–0.044 at 16 and 0.011 at 20 (x(0.044) = 12: the theorem would
then read ln τ ≥ 0.078·L − 3 ln L − C on the tubes L = 32n). Two mechanisms set the size: the smallest members
of H are clumps of 8–10 live cells near the outer end, which die out with probability 0.03–0.04 (0.2 for the
4–6-cell clumps that θ = 5 admits); and a half must still be above θ at time T (P(score < 8) = 0.007 per half at
u = 16, 0.065 at u = 12).

**(ii) What this is not.** S quantifies over all 2^{6u} starts and all adaptive adversaries. The zoo has a few
hundred starts and the adversaries are fixed, myopic, or optimal only for a 12-cell one-sided game. The worst
cases found so far (a crowded region with a crowded outside; a small clump at the outer end against the trained
players) were found by widening the search, not predicted. How strong a true adversary is, is known exactly only
on a 12-cell segment [computed, `game.py 4 30`, float64; the "opt" column is also bounded rigorously by
`gameup.py`]: the optimal adversary empties it at 0.165 per generation, the best myopic one at 0.06, dead outside
at 0.013 (P(empty at T = 10) from the best start: 0.684 against 0.287 and 0.047). On a 15-cell segment
(`game.py 5 10 opt,dead,myopic`) the three rates are 0.084, 0.023, 0.006: one more unit halves the optimal
adversary's rate (a factor e^{−0.68}, the tube's own price per unit of length), and extrapolating these two sizes
[conjectured] gives 90·0.165·e^{−0.68(u−4)} for the chance that a half of u units is emptied within T = 90: 0.09 at
u = 11.5, 0.064 at 12, 0.017 at 14, 0.004 at 16, the order of the Monte Carlo's worst failures (which also count
halves that are alive but below θ). On a 96-cell region the
adversary reaches only the edges, and the trained players raise the mean failure from 0.010 (dead outside) to
0.015–0.019, not more; but this is the measured effect of *these* players.

**(iii) What stands between S and a proof.** S at u = 16 is the value of a game with 2^{96} states. The
recursion of §2 is exact and cheap per state (the kernel is a product); in this directory it runs at 12 cells in
a second per generation and at 15 cells in 20 s (`game.py`), and with the transfer product of `rigour/qsd.c`
could reach about 24 cells (2^{24} states × 576 actions). The gap to 84–96 cells is 60–70 binary orders of
magnitude. And blocks small enough to enumerate cannot satisfy S: a 12-cell segment is emptied by the optimal
outside at rate 0.165 (Proposition L's table), a 15- or 18-cell tube lives e^{4.4}, e^{5.1} generations even
unopposed (`rigour/README.md`); the living tube is stable because neighbours reseed each other, which a
worst-case outside forbids. So a proof of S must control large blocks without enumerating them. Routes:
1. *A one-step comparison with a monotone automaton* (given the present, disjoint blocks are exactly independent
   one generation later, so classes of small blocks whose worst-case one-step transition laws dominate a monotone
   kernel would give a genuine monotone automaton, for which S is an exact computation with no adversary).
   **[computed, negative at 9 cells]** `python3 onestep.py 3` (4 min): for blocks of 3 units, the largest
   one-generation persistence "x in H, both neighbours in H ⇒ X′ in H" certified over all micro-states is
   p(H) = 0.30–0.31 (H = 489 or 442 of the 511 non-empty states, found by pruning from five families of starting
   sets); no set found reaches 0.5. The reason is visible in the output: neighbours "in H" still show all 32
   edge patterns, i.e. they are as bad as an adversary, and isolated cells have mean offspring
   0.0813 + 6·0.0813 = 0.57 < 1, so growth is cooperative and a class has to certify a clump. Blocks of 4 units
   (2^{22} configurations per evaluation) were not tried; nothing suggests they reach the 0.9 a supercritical
   comparison needs.
2. *A potential.* A local f ≥ 0 and λ, κ < 1 with E[λ^{f(X′)} | x] ≤ κ·λ^{f(x)} for every state of a block with
   0 < f(x) < cap and every outside. For f a sum of window terms the left side is a product of matrices indexed
   by overlapping windows of x, and "for all x" is a constrained joint-spectral-radius statement with a finite
   certificate valid for blocks of every length. Not started; the obstacle is that the score used above is *not*
   such a potential (a sparse pair has score 1.84 and expected next score about 1.1): the potential has to be a
   reproductive value of clumps.
3. *Larger exact games.* No transfer formulation of the game in the long direction exists (the adversary couples
   all generations); nothing here suggests the recursion can pass 30 cells.

## 7. What was not checked

- No referee has read §§2–5. The places to attack first: Lemma B2 (d) (the removal argument), Step 3 (that the
  parents of the runs of an eroded set are non-adjacent, so the weights factorise), and Claim 1 (that the closed
  set of stage t is measurable at time (t + 1)T and Lemma A applies to the blocks of one stage).
- `verifyB.py` covers rings up to n = 7 and t ≤ 4 only; it supports Steps 1–3. Step 4 is algebra; it is checked
  numerically at three (ε, x) on the series truncated at ℓ ≤ 14.
- Lemma 0 (uniqueness of μ) is taken from `THEOREMS.md` and the Lean arm; the Corollary needs only that μ is a
  quasi-stationary law with λ > 0, and Theorem R does not use it at all.
- Proposition L's constants: `gameup.py` is integer arithmetic with upward rounding, but the graph bookkeeping it
  imports from `game.py` is checked only by simulation for two fixed outsides (`gameup.py --mc`) and by brute
  force over all 1024 outside patterns at 40 random states (`gameup.py --brute`), not by a second program.
- S itself: see §6. No exact game was evaluated above 15 cells (and at 15 cells only to T = 10); the Monte Carlo has no adaptive adversary beyond
  the trained 12-cell players and no systematic search over starts.
