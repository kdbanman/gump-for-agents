# Outside referee's report on `research/blast/b2free/PROOF.md` (row theorems of the blast of 2026-12-02)

Referee: a subagent of the lead, outside the blast session. Code and outputs: `research/audit/blastrow/`.

**This first version of the file is the referee's own list of gaps, written after reading PROOF.md and README.md of
`b2free` and BEFORE opening `research/blast/ref-b2/REVIEW.md`** (so that the comparison in the final version is not
anchored). It is replaced by the full report in later commits; the list is kept there as §1.

## Own list, before reading the session's referee (2026-12-02, 16:00 UTC)

Read line by line: Lemma 1, (D), (O), (1), Lemma 2 (a)-(d), the encoding, Lemmas 3, 4, Proposition 2, Corollary 3,
Lemma 5, Theorem 1' (i)-(iii), Theorem 1, the proof of Theorem 2, Corollary 7, Proposition 6. I found no wrong
step in any of them on this reading. What I mean to press on, most exposed first:

1. **The object is not a piece of gump's dynamics.** The four in-layer neighbours of the other two orientations are
   *held* dead. In gump such a cell (e.g. p_j + (1,-1,0)) has one neighbour on the line and three beneath, so it is
   born when those four are alive: the line is not a closed vessel of gump, with or without coins. The theorem is
   about gump's local rule with 7 of the 12 neighbours forced dead, 3 replaced by coins, 2 real.
2. **Ring closure.** j in Z_L needs a quotient of the lattice containing (0, 2L, -2L). In the oracle's cubic torus
   H = 2L the "two layers above" cell p_j + (0,2,2) coincides with the "two layers beneath" cell of p_{j+2} when
   L = 4 (4 = -4 mod 8), by hand; to be settled by code for all L, for the row as well, and in other quotients.
3. **Theorem 1' as stated in §0 hides a hypothesis**: §5 needs delta_1 <= 1/4, which for a certificate with kappa*f
   near 1 fails at small L. The six quoted rates need their (z, f) re-checked in exact arithmetic and the smallest L
   from which the bound holds.
4. **Lemma 3** (the union bound): correct as I read it (injectivity of S -> encoding is all that is used), but it is
   the step everything rests on; test it where it is tightest, i.e. on the extremal chain "alive iff open and a live
   cell in the closed neighbourhood", at small epsilon where the leading power of epsilon and its coefficient are a
   sharp combinatorial test, not only at epsilon near 1/5.
5. **Lemma 2 (b)** on a ring: "between two consecutive parents" for a non-root gap (an arc inside the ring minus a
   live site) and cyclically for the root; I checked the wrap-around cases by hand (a parent may contain the live
   site of the child's complement only as an end site).
6. **tau** is E_mu T for the quasi-stationary law, not E_full T; both are bounded in the statement. For q >= 4/5,
   1 - lambda is below double precision from L = 6 or so: an "exact ln tau" must be computed as sum mu(x) P(x, empty),
   not from an eigenvalue.
7. **Theorem 2**: identity (0), and that the only sharing is within a cube pair (to be checked from the oracle's
   offsets); 2.5 L coins; the upper bound uses (1-rho1)^{3L/2} >= (1-rho1)^{2L}.
8. **Corollary 7**: "independent for different n" must mean the whole families {O(.,n)} are mutually independent;
   3 | N is needed for residues mod 3 on Z_N. Meaningful, proof's key step (the comparison process xi and the
   pigeonhole on residue classes) is right. Not applied to anything.
9. **Proposition 6**: alpha_- = min(P(b=0), P(b=3)) needs a(0,3) = P(b in {1,2}) >= that minimum (true: otherwise
   P0, P3 > 1/3 against P0*P3 <= 1/64); the overlap of variables along a path only lowers the probability. Fine.
10. **Distance from gump**: q >= 0.8 against q = 0.081 at gump's densities; coins fresh and independent in time,
    with no feedback from the row to the cells beneath.
