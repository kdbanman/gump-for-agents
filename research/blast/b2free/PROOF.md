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
(unique, §5); q = ρ1²ρ2 = P(all three coins beneath a cell are alive), ε = 1 − q, β = (1−ρ1)²(1−ρ2).

> **Theorem 1.** If ρ1²ρ2 ≥ 4/5 then for every L ≥ 3
>
>     L·ln(1/(2ε)) − ln(1 + L/4) − ln(4 ln 2 + 2L² ln(1/q))  ≤  ln τ(Λ_L)  ≤  L·ln(1/β),
>
> and from the full line P(T = t) ≤ (2ε)^L (1 + L/4) for every t ≥ 1, E T ≥ (2ε)^{−L} / (8(1 + L/4)).
> In particular ln τ(Λ_L) ≥ 0.916·L − 3 ln L − 2 at ε = 1/5 (ρ1 = ρ2 = 0.9283), and
> 0 < ln(1/(2ε)) ≤ liminf ln τ/L ≤ limsup ln τ/L ≤ ln(1/β) < ∞: **the lifetime is exponential in the size of the face.**
>
> **Theorem 1′ (sharper rates).** For ε and a *certificate* (z, f) as in Lemma 4, ln τ ≥ L ln z − O(ln L)
> (exact form in §5); certificates checked in exact arithmetic give the rates ln z = 0.916, 1.504, 2.067, 2.888,
> 3.870, 4.585 at ε = 1/5, 3/20, 1/10, 1/20, 1/50, 1/100 (against ln(1/ε) = 1.609, 1.897, 2.303, 2.996, 3.912, 4.605).

How far this is from gump: the interval is ρ1²ρ2 ≥ 0.8, i.e. ρ ≥ 0.9283 for equal densities; gump's own values are
(0.44, 0.42), where ρ1²ρ2 = 0.081, and there the statement is **false for this face**: the line is subcritical
(exact ln τ = 0.423 for every L from 8 to 12; §7, [measured, exact]). Its true threshold for equal densities is
between 0.67 and 0.70 [measured, exact, §7]. The face is one row of cells; why the proof stops there, exactly, is §6.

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

So the chain is: coins b_{j,t} (j ∈ ℤ_L, t ≥ 1) independent, each with the law of Bin(2, ρ1) + Bin(1, ρ2), and
X_t(j) = 1{ s_j(X_{t−1}) + b_{j,t} ≥ 4 }. Call the site (j, t) **open** if b_{j,t} = 3 and **closed** otherwise:
the sites are independent and each is closed with probability ε. Two facts are all that the lower bound uses:

- **(D)** if X_{t−1} vanishes on {j−1, j, j+1} then X_t(j) = 0 (s = 0 and b ≤ 3);
- **(O)** if (j, t) is open and X_{t−1} does not vanish on {j−1, j, j+1} then X_t(j) = 1 (s ≥ 1 and b = 3).

(D) holds for gump on every face. (O) is where the line is used: see §6.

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

## 6. Why the proof stops at the line, exactly; and two routes to a face that are closed

**The step that fails.** (O) asks for an event of the coins beneath a cell that makes it alive whatever its
neighbours do, given only that its closed neighbourhood is not empty. A dead cell with one live neighbour needs
b = 3; a cell with three live neighbours and b = 3 has n = 6 and dies. So (O) holds iff no cell has three
in-layer neighbours: rings and paths of cells, nothing two-dimensional. On a face whose cells have 3 to 6
neighbours a comparison process must also certify that enough neighbours are dead.

**Proposition 6 (the one-step certified comparison is subcritical on every face with six neighbours).** Take the
dice surrogate S(G) on any face graph in which every cell has six distinct neighbours and three coins (every
wrapped face with loops longer than 2), a(s, k) its probabilities, α₋ = min{a(s,k) : k ≤ 5, (s,k) ≠ (0,0)},
α₊ = max a. Realise the chain by X_t(j) = 1{U_{j,t} ≤ a(X_{t−1}(j), k_j(X_{t−1}))} with independent uniform U.
Let ζ_0 = X_0 and ζ_t = {j : U_{j,t} ≤ α₋, some neighbour j′ of j has U_{j′,t−1} > α₊, and ζ_{t−1} meets the closed
neighbourhood of j} (for t = 1 read the condition on U_{·,0} as "some neighbour of j is dead in X_0"). Then
(a) ζ_t ⊂ X_t for every t, and ζ is monotone in ζ_0 and a function of the U's alone: a comparison that needs no
    control of the outside;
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

## 7. Finite computations (each with its command; outputs in `data/`)

| what | command | result |
|---|---|---|
| geometry of the line from the oracle's offsets | `python3 line.py geom 8` | two neighbours on the line, 3L distinct cells beneath, none shared |
| closed form of Lemma 1 against `reference/oracle.py` | `python3 line.py validate L 1500`, L = 3, 5, 8, 11 | 0 mismatches each; negative control fails (`data/validate.txt`) |
| certificates of Lemma 4, exact rationals | `python3 check_peierls.py cert` | Ψ(f) ≤ f for the 9 listed (ε, z, f); no certificate on the grid for ε ≥ 0.21 |
| Proposition 2 against exact P_full(T = t), exact rationals | `python3 check_peierls.py exact` | L = 3…6, ε = 1/5, 1/10: bound holds, largest ratio 0.44 |
| the same in floats, percolation chain and line chain | `python3 check_peierls.py float` (70 s) | L = 3…12, ε = 0.05…0.2, t ≤ 60: bound holds, largest ratio 0.77 |
| exact ln τ of the line (quasi-stationary law by power iteration, dense kernel) | `python3 line.py tau ρ1 ρ2 4 12` | table below (`data/line_tau.txt`) |
| sandwich chain | `python3 sandwich.py check`; `… disc 16 10 0.44 0.42 20`; `… hole 16 1 ρ ρ 6` | `data/sandwich_gump.txt`, `data/sandwich_scan.txt` |

Exact ln τ(Λ_L) [measured: floating point, one code; the closed form itself is validated against the oracle]:

| ρ1 = ρ2 | L = 4 | 6 | 8 | 10 | 12 | step 11 → 12 | Theorem 1's bound on the step |
|---|---|---|---|---|---|---|---|
| (0.44, 0.42) | 0.770 | 0.510 | 0.424 | 0.423 | 0.423 | 0.000 | none (subcritical) |
| 0.60 | 2.532 | 2.334 | 2.167 | 2.058 | 2.006 | −0.020 | none |
| 0.65 | 3.597 | 3.675 | 3.683 | 3.672 | 3.657 | −0.008 | none |
| 0.70 | 5.137 | 5.919 | 6.597 | 7.220 | 7.806 | +0.289 | none |
| 0.80 | 10.132 | 13.772 | 17.395 | 21.002 | 24.596 | +1.795 | none |
| 0.9283 (ε = 0.2) | 23.163 | 33.623 | 44.064 | 54.490 | 64.903 | +5.204 | ≥ 0.916 asymptotically, ≤ 7.906 |
| 0.9655 (ε = 0.1) | 32.117 | 47.121 | 62.113 | 77.086 | 92.044 | +7.468 | ≥ 2.067 (Theorem 1′), ≤ 10.10 |

The proved rate is a fifth to a third of the true one: the proof charges ε = P(b ≤ 2) for every dry cell, while a
cell between two live neighbours dies only when b = 0.

## 8. Not checked, not proved

- No second reader has gone through §2–§5. The numerical checks of Proposition 2 cover L ≤ 12 only and cannot see
  an error that matters only for long rings.
- The exact ln τ table is from one floating-point code (`line.py`), not rewritten independently.
- Paths with free ends (a gap at an end erodes from one side only) are not treated; the method should apply.
- The existence of lim ln τ/L is not proved (only that liminf and limsup lie in [ln(1/(2ε)), ln(1/β)]).
- Nothing here is about a face with more than two neighbours per cell, nor about gump's own coin densities, where
  this face dies in O(1) generations.
- The sandwich result is a simulation at one size (768 cells) with one code; it shows that one relaxation fails,
  not that the true worst case over outsides fails.
