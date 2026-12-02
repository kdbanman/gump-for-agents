# blast/b2free: a theorem of exponential lifetime for gump's rule over coins, on the thinnest face

Agent `b2free`, 2026-12-02. Everything below is **[proved]** unless marked otherwise. The finite computations are
named with their scripts in the last section. Written for a referee: every step that is used is stated.

## 0. Statement

**The line face Λ_L** (L ≥ 3). The cells p_j = (1, 2j, −2j), j ∈ ℤ_L, of gump's lattice (doubled coordinates,
`docs/AUTOMATON.md` §1): cells of one orientation (normal axis x) on a line of the {111} layer x + y + z = 1, closed
into a ring of L cells (it is the set of X cells of the girth-one tube (1,0),(0,L) of `rigour/geom.py`). A cell's
twelve neighbours are: its two neighbours on the line p_{j±1} (coplanar, corner-touching); four other cells of the
same layer, of the other two orientations, which are **not part of the vessel** (dead for ever); three cells
beneath (two one layer in, one two layers in); three cells above (dead for ever, as for every face).
One generation: every cell beneath is replaced by a fresh independent coin, alive with probability ρ1 (one layer
in) or ρ2 (two layers in), 0 < ρ1, ρ2 < 1; then **gump's rule B45/S345** is applied to every cell of the line with
n = (live neighbours on the line) + (live coins beneath). No two cells of the line share a coin (§1), so on this
face "shared fresh coins" (object 2 of the brief), "private dice" (object 3) and "one real layer over coins"
(object 1 with d = 1) are the same chain. In the vocabulary of `rigour/THEOREMS.md` it is the chain S(G) for the
face graph G = ring of L cells, two neighbours and coins (2,1) per cell.

T = first generation at which the line is empty; τ = E_μ T = 1/(1 − λ) for the quasi-stationary law (μ, λ)
(unique, §4); q = ρ1²ρ2 = P(all three coins beneath a cell are alive), ε = 1 − q, β = (1−ρ1)²(1−ρ2).

> **Theorem 1.** If ρ1²ρ2 ≥ 4/5 then for every L ≥ 3
>
>     L·ln(1/(2ε)) − ln(1 + L/4) − ln(4 ln 2 + 2L² ln(1/q))  ≤  ln τ(Λ_L)  ≤  L·ln(1/β),
>
> and from the full line P(T = t) ≤ (2ε)^L (1 + L/4) for every t ≥ 1, E T ≥ (2ε)^{−L} / (8(1 + L/4)).
> In particular ln τ(Λ_L) ≥ 0.916·L − 3 ln L − 2 at ε = 1/5 (ρ1 = ρ2 = (4/5)^{1/3} = 0.92832), and
> 0 < ln(1/(2ε)) ≤ liminf ln τ/L ≤ limsup ln τ/L ≤ ln(1/β) < ∞: **the lifetime is exponential in the size of the face.**
>
> **Theorem 1′ (sharper rates).** For ε and a *certificate* (z, f) as in Lemma 4, ln τ ≥ L ln z − O(ln L)
> (exact form in §5); certificates checked in exact arithmetic give the rates ln z = 0.916, 1.504, 2.067, 2.888,
> 3.870, 4.585 at ε = 1/5, 3/20, 1/10, 1/20, 1/50, 1/100 (against ln(1/ε) = 1.609, 1.897, 2.303, 2.996, 3.912, 4.605).

**The kagome row R_L** (L even, L ≥ 4). The cells p_m = (1 + m, −m, 0), m ∈ ℤ_L: one row of the kagome lattice of
the same {111} layer, cells of two orientations alternating (normal x for m even, y for m odd), consecutive cells
nearest neighbours (perpendicular faces sharing an edge); the thinnest strip of a face, and the row that runs along
an edge of a hull face. Each cell again has exactly two in-layer neighbours in the vessel and three cells beneath,
but now **the two cells of the row that are faces of one cube (p_{m−1}, p_m, m even) share one cell beneath**, one
layer in (§1). Over private dice R_L is the same chain as Λ_L. Over gump's real shared cells beneath, each a fresh
coin, it is not a product over cells; write ε̃ = (1 − 2ρ1²ρ2 + ρ1³ρ2²)^{1/2} (the square root of the probability
that two cells of one cube both lack a coin).

> **Theorem 2 (the row over shared coins).** If ε̃ ≤ 1/5 (for equal densities: ρ ≥ 0.9647) then for every even L ≥ 4
>
>     L·ln(1/(2ε̃)) − ln(1 + L/4) − ln(4 ln 2 + 2L² ln(1/q))  ≤  ln τ(R_L)  ≤  L·ln(1/β),
>
> and from the full row P(T = t) ≤ (2ε̃)^L (1 + L/4) for every t ≥ 1.

> **Corollary 7 (a finite-size criterion with an explicit threshold; exact statement and proof in §6).** For any
> process whatever and a ring of N ≥ 3 blocks with 3 | N: suppose each block J has, at each step n, an event
> O(J, n) of probability ≥ 124/125 such that J is good at step n whenever O(J, n) occurs and one of J − 1, J, J + 1
> was good at step n − 1 (whatever the rest of the state), the events being independent for different n and, for
> each n, independent within each residue class of J mod 3. Then from the all-good start the first step with no
> good block has mean at least (5/2)^N / (8(1 + N/4)). No published percolation theorem is used.

How far this is from gump: the interval is ρ1²ρ2 ≥ 0.8, i.e. ρ ≥ 0.9284 for equal densities (0.9647 for the row over
shared coins); gump's own values are (0.44, 0.42), where ρ1²ρ2 = 0.081, and there the statement is **false for
these faces**: they are subcritical (exact ln τ = 0.423 for the line and 0.495 for the row over shared coins, the
same for every L from 8 to 12; §8, [measured, exact]). The line's true threshold for equal densities is between
0.66 and 0.70 [measured, exact, §8]. The faces are one row of cells; why the proof stops there, exactly, is §7.

## 1. The chain in closed form

**Lemma 1 (no crowding).** Write x ∈ {0,1}^{ℤ_L} for the state, b_j ∈ {0,1,2,3} for the number of live coins
beneath cell j, s_j(x) = x_{j−1} + x_j + x_{j+1}. Under gump's rule the next state is

    x′_j = 1  ⟺  s_j(x) + b_j ≥ 4.

*Proof.* n = k + b with k = x_{j−1} + x_{j+1} ≤ 2 and b ≤ 3, so n ≤ 5 and the upper ends of B45/S345 never bind.
A live cell stays alive iff n ≥ 3 iff x_j + k + b ≥ 4; a dead cell is born iff n ≥ 4 iff x_j + k + b ≥ 4. ∎

**Geometry [checked by script, `line.py geom L`].** From the twelve offsets of `reference/oracle.py`: the in-layer
neighbours of p_j on the line are p_{j±1}; the cells beneath are p_j + (−1,−1,0), p_j + (−1,0,−1) (one layer in)
and p_j + (0,−2,−2) (two layers in); the 3L cells beneath are distinct and none is on the line. **The closed
form is validated against the oracle** (`line.py validate L N`: the line and its coins placed in the oracle's
torus H = 2L, everything else dead, one call of `oracle.step`, compared cell for cell; 1,500 random generations for
each of L = 3, 5, 8, 11, no mismatch; negative control, one neighbour swapped: fails).

**The row [checked by script, `line.py rowgeom L`, `line.py rowvalidate L N`].** For R_L the same enumeration gives:
two neighbours on the row for every cell; 2.5·L distinct cells beneath; the only cells beneath shared by two cells
of the row are one cell one layer in for each pair (p_{m−1}, p_m), m even. Lemma 1 holds verbatim (k ≤ 2, b ≤ 3),
and the closed form with b_m = number of live cells among the three beneath p_m is validated against
`oracle.step` on the torus H = L (1,500 random generations for each of L = 6, 8, 12, no mismatch; negative control
fails; at L = 4 the oracle's torus H = 4 is too small to hold the row without collisions, and R_4 is the chain
defined by the closed form and the sharing pattern). For the row over shared coins the b_{m,t} are independent for different t and for different cubes, and
within a cube the two events "closed" are positively correlated:

    P(both closed) = 1 − 2q + ρ1³ρ2² = ε̃²,   P(one given site closed) = ε ≤ ε̃,   P(both open) = ρ1³ρ2² ≥ q².      (0)

Hence for every finite set S of sites, P(all of S closed) ≤ ε̃^{|S|} and P(all of S open) ≥ q^{|S|}.

So the chain is (for Λ_L, and for R_L over dice): coins b_{j,t} (j ∈ ℤ_L, t ≥ 1) independent, each with the law of Bin(2, ρ1) + Bin(1, ρ2), and
X_t(j) = 1{ s_j(X_{t−1}) + b_{j,t} ≥ 4 }. Call the site (j, t) **open** if b_{j,t} = 3 and **closed** otherwise:
the sites are independent and each is closed with probability ε. Two facts are all that the lower bound uses:

- **(D)** if X_{t−1} vanishes on {j−1, j, j+1} then X_t(j) = 0 (s = 0 and b ≤ 3);
- **(O)** if (j, t) is open and X_{t−1} does not vanish on {j−1, j, j+1} then X_t(j) = 1 (s ≥ 1 and b = 3).

(D) holds for gump on every face. (O) is where the line is used: see §7.

## 2. Gaps and their genealogy

G_t = {j : X_t(j) = 0}, the dry set. For G ⊂ ℤ_L let E(G) = {j : j−1, j, j+1 ∈ G} (erosion). By (D) and (O):

    E(G_{t−1}) ⊂ G_t,   and every site of G_t ∖ E(G_{t−1}) is closed at time t.          (1)

An *arc* is a set of m consecutive sites of the ring, 1 ≤ m ≤ L − 1. If G ≠ ℤ_L, G is the disjoint union of its
maximal arcs (its *gaps*), two different gaps are separated by at least one site outside G, and
E(G) = ⋃_γ γ°, where γ° is γ without its two end sites (empty if |γ| ≤ 2): three consecutive sites of G lie in one
gap, and (L ≥ 3) they are distinct.

Start from the full line (G_0 = ∅) and fix an outcome with T = t, 1 ≤ t < ∞. Since the empty state is absorbing,
G_s ≠ ℤ_L for s < t and G_t = ℤ_L.

*Nodes.* The root (ℤ_L, t), and the pairs (γ, s) with 1 ≤ s < t and γ a gap of G_s.
*Parents* of a node (γ, s): the pairs (γ′, s−1) with γ′ a gap of G_{s−1}, |γ′| ≥ 3 and γ′° ⊂ γ. (Nodes with s = 1
have none: G_0 = ∅.) Since γ′° is a non-empty arc inside E(G_{s−1}) ⊂ G_s, it lies in exactly one gap of G_s, or in
the root if s = t: **every (γ′, s−1) with |γ′| ≥ 3 is the parent of exactly one node.**
*The genealogy* 𝒯 is the set of nodes reached from the root through parents: a finite tree.
*Own sites* of a node: C(γ, s) = (γ ∖ E(G_{s−1})) × {s}. By (1) they are all closed.

**Lemma 2.** For every node (γ, s) of 𝒯:
(a) γ is the disjoint union of its own sites and of the interiors γ′° of its parents; so
    |γ| = |C(γ, s)| + Σ_{parents} (|γ′| − 2).
(b) Along γ, the interiors of two consecutive parents are separated by at least 3 sites, all of them own sites; if
    the root has exactly one parent it has at least 3 own sites.
(c) Own sites of different nodes are different space-time sites.
(d) |S| = L + 2(|𝒯| − 1), where S is the set of all own sites of all nodes of 𝒯.

*Proof.* (a) γ ∩ E(G_{s−1}) is the union of the γ′° over gaps γ′ of G_{s−1} with γ′° meeting γ, and such a γ′° is
inside γ by the uniqueness just noted. (b) Two parents are different gaps of G_{s−1}: after the last site b₁ of the
first comes a site outside G_{s−1}, and the first site a₂ of the second comes later; b₁, b₁ + 1, …, a₂ are at
least 3 sites, they lie between the two interiors, in γ (an arc, or the ring), and outside E(G_{s−1}) because
consecutive parents were taken. A single parent of the root has |γ′| ≤ L − 1, so L − (|γ′| − 2) ≥ 3.
(c) Nodes with the same s are different gaps of the same G_s, hence disjoint (the root is alone at s = t).
(d) Sum (a) over all nodes; every non-root node is the parent of exactly one node, so
Σ_nodes |γ| = |S| + Σ_{non-root} (|γ′| − 2), i.e. L = |S| − 2(|𝒯| − 1). ∎

(d) is the mechanism in one line: a gap loses two cells a generation, so every generation of every gap in the
ancestry of the fatal gap has to be paid for with two closed sites, and the fatal gap itself with L.

## 3. Counting genealogies

*Shapes.* A shape of length m ≥ 1 is a sequence (c_0; ℓ_1, c_1; …; ℓ_r, c_r), r ≥ 0, with ℓ_i ≥ 1, c_0 ≥ 0, c_r ≥ 0,
c_i ≥ 3 for 0 < i < r, and Σ c_i + Σ ℓ_i = m. An *abstract tree* of depth ≤ d for length m is a shape of length m
together with, for each i ≤ r, an abstract tree of depth ≤ d − 1 for length ℓ_i + 2 (depth 0: r = 0). Its *weight* is
ε^{sum of all the c's in all its shapes}. W_d(m) is the sum of the weights of the abstract trees of depth ≤ d for
length m, and F_d(z) = Σ_{m ≥ 1} W_d(m) z^m ∈ [0, ∞] for z > 0.

*Encoding.* Reading a non-root node (γ, s) from the first site of the arc γ gives a shape of length |γ|: c_0 own
sites, the ℓ_1 = |γ′_1| − 2 sites of the first parent's interior, c_1 own sites, … (Lemma 2 a, b). Doing this at
every node of the subtree above (γ, s) gives an abstract tree of depth ≤ s − 1, and that abstract tree together with
the position of γ determines the own sites of all those nodes (the parent with interior I is the arc I ∪ {both
neighbours of I}, one generation earlier). For the root: either it has no parent (all L sites own), or we choose
one parent, call a the first site of its interior, and read the ring from a: (ℓ_1, c_1; …; ℓ_r, c_r), r ≥ 1,
ℓ_i ≥ 1, c_i ≥ 3 (Lemma 2 b), Σ(ℓ_i + c_i) = L, with an abstract tree of depth ≤ t − 2 for each ℓ_i + 2.

**Lemma 3 (union bound).** From the full line, for every t ≥ 1,

    P(T = t) ≤ ε^L + L · Σ_{r ≥ 1} Σ_{(ℓ_i, c_i)} Π_{i ≤ r} ε^{c_i} W_{t−2}(ℓ_i + 2),

the inner sum over (ℓ_1, c_1, …, ℓ_r, c_r) with ℓ_i ≥ 1, c_i ≥ 3, Σ(ℓ_i + c_i) = L (and W_{−1} := 0).

*Proof.* Let 𝒮 be the family of sets S of space-time sites that occur as the set of own sites of the genealogy of
some outcome with T = t. On {T = t} all the sites of the outcome's own S are closed (1), so
P(T = t) ≤ Σ_{S ∈ 𝒮} P(all of S closed) = Σ_{S ∈ 𝒮} ε^{|S|}, the sites being independent. For each S ∈ 𝒮 fix one
outcome producing it and take its encoding (position a, root shape, abstract trees). By Lemma 2 (c) the weight of
that encoding is exactly ε^{|S|}, and the encoding determines S, so S ↦ encoding is injective. Hence
Σ_{S ∈ 𝒮} ε^{|S|} is at most the total weight of all encodings, which is the right-hand side (ε^L for the root
without parents; L positions a otherwise). ∎

**Lemma 4 (certificate).** Let z > 0, u = εz < 1, κ = u³ / (z²(1 − u)), and let f > 0 satisfy κf < 1 and

    Ψ(f) := u/(1 − u) + f / ( z² (1 − u)² (1 − κ f) )  ≤  f.

Then F_d(z) ≤ f for every d ≥ 0.

*Proof.* Induction on d. F_0(z) = Σ_{m ≥ 1} u^m = u/(1 − u) ≤ Ψ(f) ≤ f. For the step, let
Q_d(z) = Σ_{ℓ ≥ 1} W_d(ℓ + 2) z^ℓ = z^{−2} Σ_{p ≥ 3} W_d(p) z^p ≤ F_d(z)/z² ≤ f/z². Summing the weights of the
abstract trees of depth ≤ d + 1 by the number r of parents of their first shape (all terms are non-negative),

    F_{d+1}(z) = u/(1−u) + Σ_{r ≥ 1} (Σ_{c ≥ 0} u^c)² · Q_d(z)^r · (Σ_{c ≥ 3} u^c)^{r−1}
               = u/(1−u) + (1−u)^{−2} Q_d / (1 − Q_d u³/(1−u))  ≤  Ψ(f)  ≤  f,

because Q_d u³/(1−u) ≤ κ f < 1 and the expression increases with Q_d. ∎

**Proposition 2 (Peierls bound).** Under the hypotheses of Lemma 4, from the full line and for every t ≥ 1,

    P(T = t) ≤ δ₁ := ε^L + L z^{−L} · κf / (1 − κf).

*Proof.* In Lemma 3 the inner sum for fixed r is the coefficient of z^L in (Q_{t−2}(z) · Σ_{c ≥ 3} u^c)^r, a power
series with non-negative coefficients; a coefficient is at most z^{−L} times the value of the series, and
Q_{t−2}(z) u³/(1−u) ≤ κf by Lemma 4. Sum the geometric series over r ≥ 1. ∎

**Corollary 3.** If ε ≤ 1/5, then (z, f) = (1/(2ε), 5) is a certificate, and δ₁ ≤ ε^L + (L/4)(2ε)^L ≤ (2ε)^L (1 + L/4).

*Proof.* u = 1/2, κ = ε², Ψ(5) = 1 + 80ε²/(1 − 5ε²) ≤ 1 + (80/25)/(4/5) = 5, κf = 5ε² ≤ 1/5, κf/(1 − κf) ≤ 1/4. ∎

*Remark (the threshold 1/5).* With z = 1/(2ε) the fixed-point equation of Ψ is ε²f² − (1 − 15ε²)f + 1 = 0, solvable
iff 15ε² + 2ε − 1 ≤ 0 iff ε ≤ 1/5; a search over z finds no certificate for ε ≥ 0.21 (`check_peierls.py cert`).
The linear part alone (one parent per gap) would allow ε < 1/4; the series over several parents closes it at 1/5.

*Remark (dependent sites).* Independence enters only in Lemma 3, through P(all of S closed) = ε^{|S|}. If instead
P(all of S closed) ≤ ε̃^{|S|} for every finite set S of sites, Lemma 3, Lemma 4 and Proposition 2 hold with ε̃ in the
place of ε.

*Remark (generality).* §2–§3 use only (D), (O) and the independence of the sites: Proposition 2 holds for every
process on a ring driven by independent rows in which a site with a dry closed neighbourhood stays dry and an
open site (probability ≥ 1 − ε, independently) with a live cell in its closed neighbourhood is alive. For the
chain "alive next iff open and a live cell in the closed neighbourhood" (oriented site percolation with three
parents on a cylinder) it gives P(no open path from row 0 to row t, some open path to row t − 1) ≤ δ₁.

## 4. From the full line to every start

**Lemma 5.** (a) From the full line every state has positive one-step probability. (b) From every x ≠ ∅,
P_x(X_{s₀} = full) ≥ q^{s₀ L} with s₀ = ⌊L/2⌋.

*Proof.* (a) Every cell has s = 3 and is alive next iff b ≥ 1, probability 1 − β ∈ (0, 1), independently.
(b) Take i with x_i = 1 and let B_m = {j : ring distance from i ≤ m}. If all sites (j, m) with j ∈ B_m, 1 ≤ m ≤ s₀,
are open, then X_m ⊃ B_m for every m by (O) and induction (a site of B_m has a site of B_{m−1} in its closed
neighbourhood), and B_{s₀} = ℤ_L. These are at most s₀ L sites. ∎

Consequently the killed kernel Q on the non-empty states is irreducible and aperiodic (full → full has positive
probability), so there is exactly one quasi-stationary law μ, it charges every non-empty state, and
P_μ(T > n) = λⁿ, τ := E_μ T = 1/(1 − λ) (Darroch and Seneta 1965; in this repository
`lean/mathlib/GumpMath/ChainLemma0.lean`, `KilledChain.one_class`, whose hypotheses are (a) and (b) with u = full).
The bounds below do not use uniqueness: they hold for every probability vector μ on the non-empty states with
μQ = λμ.

## 5. Proof of Theorems 1 and 1′

**Theorem 1′.** Let (z, f) be a certificate for ε (Lemma 4), δ₁ as in Proposition 2, and suppose δ₁ ≤ 1/4. Then
(i) from the full line, P(T > n) ≥ 1 − nδ₁ for every n, and E T ≥ 1/(8δ₁);
(ii) for every quasi-stationary pair (μ, λ): 1 − λ ≤ 4δ₁ (ln 2 + s₀ L ln(1/q)), that is

    ln τ ≥ ln(1/δ₁) − ln(4 ln 2 + 4 s₀ L ln(1/q)) ≥ L ln z − ln(L κf/(1−κf) + u^L) − ln(4 ln 2 + 2L² ln(1/q));

(iii) for every quasi-stationary pair, 1 − λ ≥ β^L, that is ln τ ≤ L ln(1/β).

*Proof.* (i) P(T ≤ n) = Σ_{t ≤ n} P(T = t) ≤ nδ₁ (Proposition 2). Let n = ⌊1/(2δ₁)⌋; since 1/(2δ₁) ≥ 2,
n ≥ 1/(2δ₁) − 1 ≥ 1/(4δ₁), and E T ≥ Σ_{t < n} P(T > t) ≥ n(1 − nδ₁/2) ≥ (3/4)n ≥ 1/(8δ₁).
(ii) With the same n, by the Markov property at time s₀, Lemma 5 (b) and (i),

    λ^{s₀+n} = P_μ(T > s₀ + n) ≥ Σ_x μ(x) P_x(X_{s₀} = full) · P_full(T > n) ≥ q^{s₀ L} / 2.

So λ > 0 and (s₀ + n) ln(1/λ) ≤ ln 2 + s₀ L ln(1/q), whence
1 − λ ≤ ln(1/λ) ≤ (ln 2 + s₀ L ln(1/q))/n ≤ 4δ₁ (ln 2 + s₀ L ln(1/q)). The second form uses s₀ ≤ L/2 and
δ₁ = z^{−L}(u^L + L κf/(1−κf)).
(iii) Whatever the state, a cell is dead next when b = 0 (s ≤ 3), so P(x, ∅) ≥ β^L for every x, and
1 − λ = Σ_x μ(x) P(x, ∅) ≥ β^L. ∎

**Theorem 1** is Theorem 1′ with the certificate of Corollary 3: δ₁ ≤ (2/5)^L (1 + L/4) ≤ 0.112 for L ≥ 3 (the
right-hand side decreases with L), ln(1/δ₁) ≥ L ln(1/(2ε)) − ln(1 + L/4), s₀ L ≤ L²/2. At ε = 1/5:
ln(1/(2ε)) = ln(5/2) = 0.9163, ln(1/q) = 0.2231, and ln(1 + L/4) + ln(2.78 + 0.447 L²) ≤ 3 ln L + 2 for L ≥ 3. ∎

## 6. The row over shared coins (Theorem 2) and the finite-size criterion (Corollary 7)

**Proof of Theorem 2.** Lemma 1, (D), (O), §2 and the encoding of §3 do not involve the law of the coins. By (0)
and the remark on dependent sites, Proposition 2 holds with ε̃: P_full(T = t) ≤ δ₁(ε̃) ≤ (2ε̃)^L (1 + L/4) when ε̃ ≤ 1/5.
Lemma 5 (a): from the full row a cell is alive next iff one of its three coins is; for a pair of one cube all four
patterns have positive probability (both dead: all five coins dead; one dead: its three coins dead and a private
coin of the other alive). Lemma 5 (b): by (0), P(all of a set of sites open) ≥ q^{number of sites}. Theorem 1′ (i)
and (ii) follow as written. (iii): when all coins are dead every cell is dead next, probability
(1−ρ1)^{3L/2}(1−ρ2)^L ≥ β^L. ∎

**Corollary 7.** Let N ≥ 3 and let, for n ≥ 0, 𝓗_n ⊂ ℤ_N be random sets (the *good* blocks at step n: any function
of any process up to step n; no Markov property, no monotonicity) and O(J, n), J ∈ ℤ_N, n ≥ 1, events such that
- (O′) if O(J, n) occurs and 𝓗_{n−1} meets {J−1, J, J+1}, then J ∈ 𝓗_n;
- (I) for every finite set S of pairs (J, n), P(none of the O(J, n), (J, n) ∈ S, occurs) ≤ ε̃^{|S|}, with ε̃ ≤ 1/5.

If 𝓗_0 = ℤ_N then P(𝓗_m = ∅ for some m ≤ n) ≤ n (2ε̃)^N (1 + N/4) for every n, and the mean of the first m with
𝓗_m = ∅ is at least (2ε̃)^{−N} / (8(1 + N/4)).
(I) holds with ε̃ = ε^{1/3} if 3 | N, each O(J, n) fails with probability ≤ ε, the families {O(·, n)} are independent
for different n, and for each n the events O(J, n) with J in one residue class mod 3 are independent; so
**ε ≤ 1/125 suffices.**

*Proof.* Let ξ_0 = ℤ_N and ξ_n = {J : O(J, n) occurs and ξ_{n−1} meets {J−1, J, J+1}}. By (O′) and induction ξ_n ⊂ 𝓗_n.
The process ξ satisfies (D) and (O) with "(J, n) closed" meaning "O(J, n) fails", so §2–§3 apply to it with (I) in
Lemma 3: P(ξ_n = ∅, ξ_{n−1} ≠ ∅) ≤ (2ε̃)^N (1 + N/4) (Corollary 3), and the two conclusions are Theorem 1′ (i).
For the last claim: in each time row at least a third of the sites of S lie in one residue class mod 3. ∎

This is the one-dimensional comparison step of a block argument (Durrett's comparison theorem asks for
1 − 6^{−4(2M+1)²}; the first swarm's Theorem A rested on two published percolation statements it had not checked),
self-contained and with a constant that a finite computation can meet. It is about rings of blocks (tubes and
strips growing in one direction). The analogue for a torus of blocks growing in both directions needs the
genealogy of two-dimensional dry regions and is **not done here**.

## 7. Why the proof stops at the line, exactly; and two routes to a face that are closed

**The step that fails.** (O) asks for an event of the coins beneath a cell that makes it alive whatever its
neighbours do, given only that its closed neighbourhood is not empty. A dead cell with one live neighbour needs
b = 3; a cell with three live neighbours and b = 3 has n = 6 and dies. So (O) holds iff no cell has three
in-layer neighbours: rings and paths of cells, nothing two-dimensional. On a face whose cells have 3 to 6
neighbours a comparison process must also certify that enough neighbours are dead.

**Proposition 6 (the one-step certified comparison is subcritical on every face with six neighbours).** Take the
dice surrogate S(G) on any face graph in which every cell has six distinct neighbours and three coins (for
instance a wrapped face on which the six in-layer neighbours of every cell are distinct), a(s, k) its probabilities, α₋ = min{a(s,k) : k ≤ 5, (s,k) ≠ (0,0)},
α₊ = max a. Realise the chain by X_t(j) = 1{U_{j,t} ≤ a(X_{t−1}(j), k_j(X_{t−1}))} with independent uniform U.
Let ζ_0 = X_0 and ζ_t = {j : U_{j,t} ≤ α₋, some neighbour j′ of j has U_{j′,t−1} > α₊, and ζ_{t−1} meets the closed
neighbourhood of j} (for t = 1 read the condition on U_{·,0} as "some neighbour of j is dead in X_0"). Then
(a) ζ_t ⊂ X_t for every t, and ζ is monotone in ζ_0 and, after the first step, a function of the U's alone: a
    comparison that needs no control of the outside;
(b) α₋ ≤ 1/8, α₊ = 1 − min(P(b=0), P(b=3)) ≥ 7/8, and E|ζ_n| ≤ |ζ_0| · (7 α₋ (1 − α₊⁶))^{n−1} · 7 ≤ 7|ζ_0| · 0.4823^{n−1}
    for every coin densities: this comparison is extinct after O(ln A) generations.

*Proof.* (a) A cell with U_{j′,t−1} > α₊ ≥ a is dead at t − 1 whatever happened, so j has at most 5 live
neighbours at t − 1; a cell of ζ_{t−1} ⊂ X_{t−1} in its closed neighbourhood excludes (s, k) = (0, 0); hence
a(X_{t−1}(j), k_j) ≥ α₋ ≥ U_{j,t}. (b) The values: a(0,1) = a(1,0) = P(b=3), a(0,5) = a(1,5) = P(b=0),
a(1,2) = 1 − P(b=0), a(1,3) = 1 − P(b=3) are the extremes over k ≤ 5, and
P(b=0)P(b=3) = (ρ1(1−ρ1))² ρ2(1−ρ2) ≤ 1/64. A site of ζ_n is the end of a path j_0, …, j_n with j_s in the closed
neighbourhood of j_{s−1} (7ⁿ paths from each start) along which, for 2 ≤ s ≤ n, U_{j_s,s} ≤ α₋ and some neighbour
of j_s has U > α₊ at time s − 1; these events involve different variables except that the neighbour may not be
j_{s−1} (whose U is ≤ α₋), which only lowers the probability; x(1 − (1−x)⁶) increases in x. ∎

**The information-monotone (sandwich) chain floods [measured].** The sharpest comparison of this kind keeps for
every cell "known alive / known dead / unknown" and updates with the min and max of a(s, k) over what is unknown
(`sandwich.py`; it brackets the true chain whatever the unknown cells are, and more knowledge gives more
knowledge). On the wrapped face of 768 cells at gump's densities (0.44, 0.42), three unknown cells in an otherwise
exactly known living face: the unknown set grows to 87 cells in 8 generations, 566 in 20, and by generation 40 no
cell is known alive (20 seeds; true population 425 ± 10 throughout). The same at every equal density tried,
0.3, 0.5, 0.6, 0.7, 0.8, 0.9 (6 seeds each). So a block argument whose "whatever the outside does" is this
relaxation has nothing to work with after about ten generations, at any of these densities: a proof for a face
with six neighbours has to control typical states of the outside, not all of them.

## 8. Finite computations (each with its command; outputs in `data/`)

| what | command | result |
|---|---|---|
| geometry of the line from the oracle's offsets | `python3 line.py geom 8` | `coin cells: 24 distinct, none shared, none on the line: OK` (`data/geom.txt`) |
| closed form of Lemma 1 against `reference/oracle.py` | `python3 line.py validate L 1500`, L = 3, 5, 8, 11 | e.g. `L=8 N=1500: formula vs oracle.step mismatches = 0; negative control mismatches = 725`, `PASS` (`data/validate.txt`) |
| certificates of Lemma 4, exact rationals | `python3 check_peierls.py cert` | `eps=1/5 z=5/2 f=5: Psi(f)=5.000000 <= f True; x=0.20000; rate ln z=0.9163` and 8 more lines, then `PASS`; no certificate on the grid for ε ≥ 0.21 (`data/check_cert.txt`) |
| Proposition 2 against exact P_full(T = t), exact rationals | `python3 check_peierls.py exact` | L = 3…6, ε = 1/5, 1/10, e.g. `eps=1/5 L=6: max_t P_full(T=t) = 1.015138e-04 (exact, t=7); delta_1 = 6.208000e-03`; `PASS (largest ratio 0.4419)` (`data/check_exact.txt`) |
| the same in floats, percolation chain and line chain | `python3 check_peierls.py float` (70 s) | L = 3…12, ε = 0.05…0.2, t ≤ 60: `PASS (largest ratio 0.7670)` (`data/check_float.txt`) |
| Lemma 2 on simulated deaths, genealogy rebuilt from the definitions | `python3 genealogy.py sim L ε n` (and `… line ρ`) | (1), (a)–(d) hold on every one of 15,000 deaths, L = 3…16 (`data/genealogy.txt`) |
| Lemma 4 and the union bound below the root | `python3 genealogy.py w` | W_d(m) z^m ≤ f (exact rationals); exact P(a given arc is a gap at time s) ≤ W_{s−1}(m), within a factor 1.6 to 2.9, s ≤ 6, m ≤ 7 |
| the row: geometry, sharing, closed form against the oracle | `python3 line.py rowgeom L`; `python3 line.py rowvalidate L 1500`, L = 6, 8, 12 | `shared pairs: [(0, 7), (1, 2), (3, 4), (5, 6)]` at L = 8; `row L=8 N=1500: formula vs oracle.step mismatches = 0; negative control mismatches = 631`, `PASS` (`data/geom.txt`, `data/validate_row.txt`) |
| Theorem 2's bound against exact P_full(T = t), row over shared coins | `python3 check_peierls.py row` | L = 4…12, ρ = 0.965, 0.98: bound holds, largest ratio 0.12 (`data/check_row.txt`) |
| Theorems 1 and 2 against the exact ln τ (lower ≤ exact ≤ upper) | `python3 check_peierls.py thm` | e.g. `line rho=(0.9655,0.9655) L=12:   14.431 <=   92.044 <=  121.205`, `row  rho=(0.965,0.965) L=12:    6.162 <=   77.808 <=  120.687`; `PASS (14 rows)` (`data/check_thm.txt`) |
| exact ln τ of the line (quasi-stationary law by power iteration, dense kernel) | `python3 line.py tau ρ1 ρ2 4 12` | table below (`data/line_tau.txt`) |
| sandwich chain | `python3 sandwich.py check`; `… disc 16 10 0.44 0.42 20`; `… hole 16 1 ρ ρ 6` | `2000 generations: known cells contradicting the true chain = 0; negative control = 195279`, `PASS`; tables in `data/sandwich_gump.txt`, `data/sandwich_scan.txt` |

Exact ln τ(Λ_L) [measured: floating point, one code; the closed form itself is validated against the oracle]:

| ρ1 = ρ2 | L = 4 | 6 | 8 | 10 | 12 | step 11 → 12 | Theorem 1's bound on the step |
|---|---|---|---|---|---|---|---|
| (0.44, 0.42) | 0.770 | 0.510 | 0.424 | 0.423 | 0.423 | 0.000 | none (subcritical) |
| 0.60 | 2.532 | 2.334 | 2.167 | 2.058 | 2.006 | −0.020 | none |
| 0.65 | 3.597 | 3.675 | 3.683 | 3.672 | 3.657 | −0.008 | none |
| 0.70 | 5.137 | 5.919 | 6.597 | 7.220 | 7.806 | +0.289 | none |
| 0.80 | 10.132 | 13.772 | 17.395 | 21.002 | 24.596 | +1.795 | none |
| 0.9283 (ε = 0.2001, just outside Theorem 1) | 23.163 | 33.623 | 44.064 | 54.490 | 64.903 | +5.204 | at ε = 1/5: ≥ 0.916 asymptotically, ≤ 7.906 |
| 0.9655 (ε = 0.1) | 32.117 | 47.121 | 62.113 | 77.086 | 92.044 | +7.468 | ≥ 2.067 (Theorem 1′), ≤ 10.10 |

Near the threshold (`data/line_tau_crit.txt`, L = 9…13): the step of ln τ per cell is 0.022 → 0.011 at ρ = 0.66,
0.064 → 0.044 at 0.67, 0.125 → 0.098 at 0.68, 0.205 → 0.178 at 0.69 (still falling with L in every case), and
0.413 → 0.289 at 0.70 over L = 4…12: the threshold is between 0.66 and 0.70 and these sizes do not place it better.
The row over shared coins lives less long than the line over private coins once it lives at all
(`python3 line.py rowtau ρ ρ 4 12`, `data/row_tau.txt`): ln τ at L = 12 is 7.114 against 7.806 at ρ = 0.7, 21.454
against 24.596 at 0.8, 77.808 against 91.516 at 0.965; at gump's densities 0.495 against 0.423, both flat in L.

The proved rate is a fifth to a third of the true one: the proof charges ε = P(b ≤ 2) for every dry cell, while a
cell between two live neighbours dies only when b = 0.

## 9. What a referee should attack first (the author's judgment, most exposed first)

1. **Lemma 3, the union bound.** Three things must all hold: every outcome of {T = t} has a genealogy all of whose
   own sites are closed ((1), which needs both (D) and (O)); the weight of its encoding is exactly ε^{|S|}
   (Lemma 2 c: own sites of different nodes are different sites); the encoding determines S (the parent with
   interior I is I plus its two neighbours, one generation earlier). If own sites could coincide, or a gap of
   length ≥ 3 could be the parent of two nodes, the bound would be wrong. `genealogy.py sim` asserts exactly
   these on 15,000 simulated deaths; `genealogy.py w` compares the weights with exact probabilities below the root.
2. **Lemma 2 (b), the three own sites between two parents**, and the root with a single parent. The series in
   Lemma 4 uses "at least 3"; with "at least 1" the certificate (1/(2ε), 5) would fail at ε = 1/5 (Ψ(5) would be 17).
3. **Lemma 4's identity for F_{d+1}** (two free end runs, r interiors, r − 1 inner runs of length ≥ 3; all terms
   non-negative, values possibly infinite before the bound) and the coefficient extraction in Proposition 2.
4. **Theorem 1′ (ii)**: the step from the full start to an arbitrary quasi-stationary pair (Lemma 5 b and the
   choice of n); it costs the factor L² ln(1/q) and nothing else. Uniqueness of μ is quoted, not needed.
5. **Theorem 2**: the identity (0) and the claim that sites of different cubes or different times are independent
   (it rests on the sharing pattern printed by `line.py rowgeom`: only the pairs (p_{m−1}, p_m), m even, share, and
   exactly one cell).
6. **Whether these vessels deserve the name of a face.** The line and the row are sets of cells of a face layer
   with the rest of that layer held dead; they are face graphs in the sense of `rigour/THEOREMS.md` (any finite
   set of cells with their in-layer neighbours and coins), not wrapped faces and not hull faces. The identification
   with gump's rule is `line.py validate` and `rowvalidate` (one generation of `oracle.step` with the cells beneath
   set by hand): it validates the closed form of Lemma 1, not a long run of a deterministic vessel.
7. **Corollary 7, hypothesis (I)** for block events that are only independent three blocks apart: the residue-class
   argument needs 3 | N. And (O′) as stated asks for the event of the *receiving* block.
8. **Proposition 6**: that the two events at a site of a path (its own U small, a neighbour's U large one step
   earlier) are not positively correlated with those of the previous site of the path.
9. Not part of any theorem: the exact ln τ tables (floats, one code) and the sandwich simulation (one size).

## 10. Not checked, not proved

- No second reader has gone through §2–§6. The numerical checks of Proposition 2 cover L ≤ 12 only and cannot see
  an error that matters only for long rings; `genealogy.py` checks Lemma 2 on rings up to 16 cells.
- Corollary 7 is proved but not applied: no block event of probability ≥ 124/125 is exhibited for any face here.
- The exact ln τ table is from one floating-point code (`line.py`), not rewritten independently.
- Paths with free ends (a gap at an end erodes from one side only) are not treated; the method should apply.
- The existence of lim ln τ/L is not proved (only that liminf and limsup lie in [ln(1/(2ε)), ln(1/β)]).
- Nothing here is about a face with more than two neighbours per cell, nor about gump's own coin densities, where
  this face dies in O(1) generations.
- The sandwich result is a simulation at one size (768 cells) with one code; it shows that one relaxation fails,
  not that the true worst case over outsides fails.
