# Review of `price` (claim set A) and `ffs2` A7 (claim set B), 2026-12-02

Referee `ref-price`. Own code only: `hp.c` (hull stepper from `reference/oracle.py`), `ana.py` (chain, rule P, V, own
implementation from the READMEs' prose). Labels: **[proved]**, **[measured]**, **[conjectured]**. Errors are one
standard error. "Mine" = my stepper, my seeds, my evaluation; "my evaluation of their rows" = `ana.py` on
`research/blast/price/data/H2_*.txt`. Commands assume `ANA=research/blast/ref-price/ana.py` and the runs listed in
`README.md` (outputs under `research/scratch/blast/ref-price/`, summaries copied to `data/`).

## Validation of my stepper [measured]

`hp.c` equals `reference/oracle.py` state for state (hull embedded in an even torus, lanes 0–2): gump at 45 and 63
cells over 1,000 generations, at 84 cells over 200; dead, full, p:0.4157 and p:0.8 floors at 45 cells and the dead
floor at 63 over 300 (every real cell; floor law checked); floor = every cell under four layers (`HP_DO=0`) over 200.
Every negative control (`HP_NEG=1`: one corner neighbour of axis-0 cells replaced by an edge-sharing coplanar face)
FAILS at generation 0. `data/validate.txt`; command: `python3 research/blast/ref-price/validate.py ./hp 11 1000 gump`
(and `HP_NEG=1 …`).

## Summary

| claim | theirs | mine | difference | verdict |
|---|---|---|---|---|
| A1 own-size chain = face's lifetime, "identity" | exact; 13.6300 vs 13.6309 (63) | exact relation is a boundary formula [proved]; chain − own run −0.160 (30), −0.0201 (45), −0.0010/−0.0011 (63), −0.0000 (84) | 45 cells: their own table shows the same −0.021 | **false as stated** (an estimator identity up to a measured boundary term; holds for any process, Markov or not) |
| A2 V(hull 84) | 0.2110 ± 0.0007 (three seeds) | their rows, my code: 0.2110; my five seeds: **0.2130 ± 0.0007** (0.2119, 0.2136, 0.2127, 0.2105, 0.2142) | +0.0020 (2.0 σ) | evaluation reproduces exactly; measurement 2.0 σ high (eight seeds: 0.2121 ± 0.0005); split ramp/thin/finite is by subtraction; map systematic ≈ 0.001 |
| A2 V(hull 63) 84→108 | 0.2082 / 0.2087 (seeds), 0.2084 pooled | 0.2086 (two seeds pooled) | +0.0002 | reproduces |
| A3 P63 from 45 cells (rows ≤ 5 from the 63-cell face) | 13.507 | 13.517 (my rows, two target seeds 13.5156/13.5191) | +0.010 (≈ 1.7 σ of the base-seed scatter 0.006) | reproduces |
| A3 P63, no row of the target below p_c | — | **13.429 ± 0.006** against gump 13.633 | −0.20 | the rule is low by one size step's worth at 63 too |
| A3 rule P with my own rows at 84 and 108 | P84 17.974 (frozen), 18.012; slope 0.2132 (frozen), 0.2143 ± 0.0016 | P84 18.049; P108 23.183–23.275; slope 0.2139 (p_c 21), 0.2158 (p_c 18, the rule's choice), 0.2177 (p_c 16) | +0.0007 at equal p_c | reproduces; p_c moves it by 0.004 |
| A3 freeze | block 10, 3518698 | fx.py in that tree = the rule as used; the version 2.5 min earlier (2e758d2) gives P84 17.957, P108 23.064, slope 0.2128 | 0.0004 in slope | **freeze real** (one pre-freeze change, immaterial) |
| A3 "no lifetime" | none of the target | the base faces' lifetimes carry 0.1857 of the 0.2132 slope (87%) | — | **not a fair summary** (see A3) |
| A4 rimmed vs wrapped (evaluation) | Pw84 17.250, Pw108 22.102, V 0.2075/0.2070 | 17.2497, 22.1022, 0.2072/0.2070 on their rows | ≤ 0.0003 | evaluation reproduces; measurement not checked; the laws/drift split depends on the map |
| B floor leverage, 45 cells (ffs2's N) | dead 9.698, full 9.806, 0.2: 9.768 (± 0.013) | dead 9.711, full 9.818, 0.2: 9.775, 0.4157: 9.838, 0.6: 9.836, 0.8: 9.843 (± 0.010); gump 9.817 ± 0.004 | +0.013, +0.012, +0.007 (≤ 0.8 σ) | **reproduces, for ffs2's N** |
| B the dead floor's chain settles? | not guarded | ffs2's N: 2 of 105,767 lives settle (45 cells), 0 of 10,643 with a tight guard; ln τ unchanged | — | chaotic, does not settle, hazard flat in age; lives e^−0.11 (45) and e^−0.31 (63 cells: 13.337 ± 0.017 against 13.650) as long as gump |
| B what "the floor" is | "everything under four real layers" | ffs2's N = depth ≥ 4 under face 0 AND ≥ 3 under each other face: 27 of 510 cells at 45 (5%), 96/876, 234/1386, 465/2064 | 312 cells lie under four layers at 45 | **the wording is wrong**; with the literal floor (all 312 cells) the leverage is 0.8–4.6 nats and the dead-floor chain settles within ~10² generations |

## The `price` README's headline, sentence by sentence

| sentence (headline and "In brief") | kind | status here |
|---|---|---|
| "ln τ(A) = L_A(K_A), exact at the face's own size [identity proved]" | near-identity of the estimator | the exact relation has a boundary term: −0.160, −0.020, −0.001, 0.000 at 30, 45, 63, 84 cells [proved; measured] |
| "V := the slope in B of L_B(K↑B)" | definition (depends on the map K↑B) | V moves 0.2110–0.2125 (hull) and 0.2058–0.2103 (wrapped) with the map's floor 4–8 [measured] |
| "V = ramp 0.0914 + thin 0.1362 − finite steps 0.0167" | identity: thin and finite are defined by subtraction | ramp reproduces (0.0914 mine); V see below |
| "V(84) = 0.2110 ± 0.0007" | measurement | evaluation exact; my five seeds 0.2130 ± 0.0007 (+2.0 σ) |
| "slope 0.2166 = V + drift 0.0056" (and wrapped 0.2075 + 0.0009, tube 0.2070 − 0.0054) | identity (drift := slope − V) | drift 0.0036 with my V; map-dependent |
| "the ramp has converged: 0.089, 0.0914, 0.0913, 0.091" | measurement | reproduces (0.0893, 0.0914, 0.0915 at 63, 84, 108) |
| "the laws of 45, 63, 84 cells are worth 0.2046, 0.2100, 0.2120 (108 → 135)" | measurement | 63: 0.2103 mine; 84: 0.2138 mine (+0.0018) |
| "own law: 18.08 at 84, 23.26 at 108" | near-identity + borrowed rows | 18.131 (my five seeds, rows ≤ 5 from 63) |
| "rule P, frozen before its values, no lifetime in it: P84 17.974, P108 23.091, slope 0.2132" | measurement (a frozen forecast) | reproduces exactly; freeze real; "no lifetime" unfair (A3) |
| "slopes 0.2150, 0.2147, 0.2156 against 0.2119, 0.2147, 0.2166: within 0.003 everywhere" | measurement with post-freeze ingredient and p_c choices | 45 → 63 uses the 63-cell face's own death rows (strictly free: +0.013); p_c moves 84 → 108 by 0.004; previous-step slope does as well |
| "about 45% of the rimmed–wrapped gap is in the laws; the drifts order all three" | measurement under one map | 13%–104% under other maps; 70% with my hull V [measured] |
| "price of an infinite hull face's law 0.215–0.217"; "rule PG" | extrapolation / post-hoc fit | not checked |
| "the hull's thin drift is the rim leaving the thin face" | measurement | not checked |

## Claim A1: "a face's ln τ is −ln of the death rate of its population chain's QSD; exact at its own size"

**Theirs** (`price/README.md` item 1, "The chain, exactly"; `fw.py` header): in a quasi-stationary run the law π of p
among living faces is a left eigenvector of K_A with eigenvalue 1 − 1/τ "EXACTLY", so the chain has the face's
lifetime "by construction" [labelled: identity proved].

**The exact statement [proved].** Take any run: lives of one face, each a sequence of counted populations
p_0, …, p_n ending in death (p_n = 0) or in censoring (p_n ≥ 1: another face died, the lane was re-seeded, or the run
ended). Let M(p, p') be the number of consecutive pairs, N(p) = Σ_p' M(p, p') (p ≥ 1), K = M/N, Q = K on {1 … A},
λ_K = 1 − ρ(Q) (the QSD death rate the claim uses), h > 0 the right Perron vector of Q, π_e = N/ΣN (the empirical
occupation law), s(p) and e(p) the numbers of lives starting and censored at p, D the deaths. Counting occurrences of
p, Σ_q M(q, p) − N(p) = e(p) − s(p) for p ≥ 1, i.e. π_e Q = π_e + (e − s)/ΣN. Multiply by h:

  λ_K = (s − e)·h / (N·h),  and since Σ(s − e) = D:  λ_K / (D/ΣN) = 1 + (S/D)(⟨h⟩_s/⟨h⟩_π − 1) − (E/D)(⟨h⟩_e/⟨h⟩_π − 1),

S = Σs, E = Σe, ⟨h⟩_x the x-average of h. So the QSD chain reproduces the run's death rate D/ΣN exactly iff the start
and censoring laws have the h-mean of π_e. What IS an identity is π_e·K(0|·) = D/ΣN, with π_e, not with the QSD. Two
consequences: (i) the relation is counting: it holds for any set of lives of any process, Markov or not, stationary or not, so "exact at its own size"
carries no information about gump or about the population being Markov; (ii) it is not exact for hull faces, because
a hull life ends when any of the 8 faces dies, and a face is low when its neighbour face dies (E/D ≈ 7 censorings per
death at states with lower h).

**Mine [measured]** (`python3 $ANA ident g30a g45a g63a g63b g84a`; the formula reproduces the eigenvalue to 1e-10 or better in
every run, which also checks the bookkeeping):

| face | own run ln(8·exposure/deaths) | chain −ln λ_K | chain − run | ⟨h⟩_cens/⟨h⟩_π | censored mean p vs π mean |
|---|---|---|---|---|---|
| 30 cells (`g30a`, 154,680 deaths) | 6.7861 ± 0.0025 | 6.6255 | −0.1603 | 0.97489 | 11.1 vs 13.6 |
| 45 cells (`g45a`, 81,801 deaths) | 9.8173 ± 0.0035 | 9.7972 | −0.0201 (face 0 alone: −0.0190) | 0.99710 | 18.4 vs 21.6 |
| 63 cells (`g63a`, 12,107 deaths) | 13.6461 ± 0.0091 | 13.6451 | −0.0010 | 0.99985 | 27.7 vs 31.3 |
| 63 cells (`g63b`, 12,014 deaths) | 13.6538 ± 0.0091 | 13.6526 | −0.0011 | 0.99985 | 27.6 vs 31.3 |
| 84 cells (`g84a`, 319 deaths) | 18.1598 ± 0.0560 | 18.1598 | −0.0000 | 1.00000 | 38.3 vs 42.5 |

Against the anchors: chain − gump = 9.7972 − 9.819 = **−0.022 ± 0.004** at 45 cells; 13.649 − 13.633 = +0.016 ± 0.006
at 63 cells, which is my run's own offset from the anchor (my two seeds pooled 13.650 ± 0.006, +2.6 σ from 13.633; their
`pk` runs 13.6309 ± 0.0101 and 13.6386 ± 0.0072; ffs2 13.646–13.659), not the chain's (−0.001). Their own table shows
the same at 45 cells (chain 9.801 against their run's 9.8216: −0.021) and −0.16 at 30 cells.

**Verdict.** The sentence "exact at the face's own size [identity proved]" is false: the exact statement is the
boundary formula above; its term is −0.160 at 30 cells (theirs −0.161), −0.020 at 45, −0.001 at 63, −0.0000 at 84: it fades
with size because h is flat at the states where faces are censored. "63 → 63 reproduces
13.6300 (identity check)" is a check that the boundary term is small at 63 cells, not an identity. The term is small
against everything built on it later (rule P's deficits are 0.13–0.25), so no later number falls with it.

## Claim A2: V = ∫Θ − finite-step loss; hull 84: V = 0.2110 ± 0.0007 = 0.0914 + 0.1362 − 0.0167; slope = V + drift 0.0056

**Evaluation [measured; my code on their rows]** (`python3 $ANA vee 'theirs:H2_oR13|theirs:H2_R11' 84 108 135`): the
pooled 84-cell law carried to 84/108/135 cells gives ln τ 18.0812, 23.1447, 28.8682: **V = 0.2110** (84→108), 0.2120
(108→135); ladder (slope of Σθ) 0.2276. Seeds: `bR13` 0.2123, `cR13` 0.2109, `nR13` 0.2095 (theirs 0.2125, 0.2109,
0.2100; the 0.0002–0.0005 differences are their 0.5-count fill, which I do not use).

**My own law [measured]** (`python3 $ANA vee 'g84a+g84b+g84c+g84d+g84e|g63a+g63b' 84 108 135`; seeds 8401–8405,
29,000,000 generations, 1,562 face deaths, own ln τ 18.147 ± 0.025 against 18.141): **V = 0.2130** (84→108; single seeds
0.2119, 0.2136, 0.2127, 0.2105, 0.2142, sd 0.0015), 0.2138 (108→135); three seeds' ladder 0.2303. Against their 0.2110 ±
0.0007: **+0.0020 ± 0.0010 (2.0 σ)**.
The source of rows ≤ 5 does not matter (my 84-cell rows with their 63-cell rows: 0.2130; theirs with mine: 0.2110); the
difference is in the noisy thin rows p = 6–12 (θ(6) 0.624 against 0.587, θ(7) 0.589 against 0.620; three seeds). All
eight single seeds: 0.2121 ± 0.0005 (sd 0.0015). With my V the drift is 0.0036, not 0.0056, and V(hull) − V(wrapped) is 0.0055–0.0058
(70% of gump's gap), not 0.0035 (45%). My 63-cell law (two seeds pooled, `vee g63a+g63b 63 84 108 135`): V =
0.2065, 0.2086, 0.2103 against theirs (`iR11`) 0.2062, 0.2084, 0.2100: +0.0002 ± ≈0.0010. The laws themselves
reproduce: Σθ/A at the face's own size, ramp + thin, is 0.0893 + 0.1199 (mine, 63 cells) against 0.0893 + 0.1197 (`iR11`),
0.0823 + 0.1120 (mine, 45) against 0.0823 + 0.1122 (`R9`); θ(8), θ(11), θ(16) agree to 0.001. The ramp at 84 and 108 cells: 0.0914
(`g84a`) and 0.0915 (`g108a`) against 0.0914 and 0.0914 (`oR13`, `eR15`): "the ramp has converged" reproduces.

**What the decomposition is [proved by reading `fx.py account`].** Only V (slope of ln τ of the carried law), the
ladder (slope of Σθ of the carried law) and the ramp (Σ_{x ≥ 0.25} θ/A of the law at its own size) are computed;
"thin 0.1362" := ladder − ramp and "finite steps 0.0167" := ladder − V are defined by subtraction, so "V = ramp + thin −
finite" is an identity of definitions, not a measurement. "Thin 0.1362" is not the thin part of Σθ/A at 84 cells
(that is 0.1244, the README's own number); the two differ by the intercept of Σθ(B) ≈ 0.2276 B − 1.0. Likewise drift
:= gump's slope − V: "slope = V + drift" is a definition; the drift carries V's error and the anchors' (0.0056 ±
0.0009 at the seeds' scatter).

**V depends on the carrying map [measured]** (`FLOORP=f SMALLMAX=f-1 python3 $ANA vee 'theirs:H2_oR13|theirs:H2_R11' 84
108`; same for `zR84|wR63`, `rR84|wR63`): the map keeps rows ≤ 5 at equal population and scales rows ≥ 6. With the
floor of the map at 4, 5, 6, 8 (and 1 = every row scaled, the predecessor's map):

| floor of the map | 1 | 4 | 5 | 6 (theirs) | 8 |
|---|---|---|---|---|---|
| V hull 84 (`o13`) | 0.2013 | 0.2125 | 0.2112 | 0.2110 | 0.2113 |
| V wrapped 84 (`z84`) | 0.1931 | 0.2058 | 0.2064 | 0.2072 | 0.2103 |
| V tube 84 (`r84`) | 0.1928 | 0.2033 | — | 0.2070 | 0.2093 |
| hull − wrapped (gump: 0.0079) | 0.0082 | 0.0067 | 0.0048 | 0.0038 | 0.0010 |
| drifts hull / wrapped / tube | 0.0153 / 0.0153 / 0.0088 | 0.0041 / 0.0026 / −0.0017 | | 0.0056 / 0.0012 / −0.0054 | 0.0053 / −0.0019 / −0.0077 |

The hull's V is stable to 0.0015 for floors 4–8 (it is a property of the law); the systematic is larger than the
quoted ± 0.0007. The wrapped and tube V are not stable (0.2058–0.2103), so every statement that compares laws across
vessels inherits the map (claim A4).

**Verdict.** V(hull 84) = 0.2110 reproduces in evaluation (exactly) and, at 63 cells, in measurement with my own
stepper (+0.0002); at 84 cells my five seeds give 0.2130 ± 0.0007 (+2.0 σ), so V(84) = 0.2121 ± 0.0005 from eight seeds,
with a map systematic of ≈ ± 0.001 on top (floors 4–8). The drift 0.0056 is then 0.0046 ± 0.0012 and the law share of
the rimmed–wrapped gap 45–70%: neither is sharp. The three-term account and the drift are definitions, not findings.

## Claim A3: rule P, "the prediction with no lifetime in it"

**With every ingredient mine [measured]** (`python3 $ANA ruleP g63a+g63b g84a+g84b+g84c+g84d+g84e 11`; `python3 $ANA
ruleP g84a+g84b+g84c+g84d+g84e g108a PC g63a+g63b`; 84-cell law: five seeds, 1,562 deaths; 108-cell living rows `g108a`,
seed 15001, 1,000,000 generations, no death): P84 = **18.049** (theirs 17.974 frozen, 18.006–18.016 later; gump 18.141);
P108 = 23.275, **23.229**, 23.183 for p_c = 16, 18 (the rule's own choice: lowest row with ≥ 2,000 counts), 21 (gump
23.339); slope 0.2177, **0.2158**, 0.2139 against gump's 0.2166 and their 0.2132 (frozen, p_c = 21) / 0.2143 ± 0.0016
(their seeds). At equal p_c = 21 mine − theirs = +0.0007: reproduces. Moving p_c by five rows moves the slope by 0.004,
more than the claimed agreement. Same decomposition with three of my seeds: (L84 − L63)/24 = 0.1863 of 0.2154.

**Freeze [measured].** Commit 3518698 (06:53:46) adds only `PREDICTIONS.md` block 10; `fx.py` entered the tree in the
PI's snapshots 2e758d2 (06:51:19, fractional base row p_b) and 70aa144 (06:52:26, p_b rounded — the rule block 10
describes). The tree at 3518698 holds the rounded version; `fw.py` is unchanged since. Their frozen values
reproduce with their code at HEAD (P84 17.9739, P108b 23.0911) and with mine on their rows (17.9739, 23.0919). The
fractional version: P84 17.957, P108b 23.064, slope 0.2128 (against 0.2132). Values computed after the freeze: none
found in earlier commits. Verdict: **the freeze was real**; a change made ≤ 2.5 minutes before it moves the slope by
0.0004.

**Tracing every ingredient [measured; `python3 $ANA ...` and the pk headers in `price/data/`]:**

| ingredient | from | deaths in the run it came from | costs a lifetime? |
|---|---|---|---|
| rows p ≤ 5 | 63-cell face (`R11`; for P63 the target itself) | 9,834 | yes: a passage to ≤ 5 cells ends in death about 1 time in 9; these rows are the deaths |
| rows 6 ≤ p < p_c, Cramér-scaled | base = next smaller face (`R11` for P84; `bR13` for P108b) | 9,834; 150 | yes: they are the base's thin rows; the base's own-size chain reproduces the base's lifetime (13.6300 vs 13.633; 18.086 vs 18.141) |
| rows p ≥ p_c | target's run (`R13` for P84: p_c = 11; `R15` for P108b: p_c = 21) | 21; 0 | at 84 cells a run long enough for 2,000 counts at p = 11 sees ≈ 10 target deaths (`bR13`: 207 counts per death); at 108, p_c = 21 ≈ 0.1 death, p_c = 16 ≈ 1, p_c = 13 ≈ 5 (`eR15`); at 63, p_c = 11 ≈ 12, p_c = 16 ≈ 1.4 (mine) |

So rule P uses no death of the 108-cell target, about ten deaths' worth of run of the 84-cell target, and the full
lifetime of the base faces. **The slope is mostly the bases' lifetimes [measured; exact decomposition]:** with L_A the
own-size chain of the base law (L63 = 13.6300, L84(bR13, rows ≤ 5 from 63) = 18.0859),

  (P108b − P84)/24 = 0.2132 = (L84 − L63)/24 [0.1857] + (P108b − L84)/24 [0.2086] − (21/24)(P84 − L63)/21 [0.1810].

87% of the predicted slope is the difference of the two base faces' lifetimes, as carried by their death-bearing
rows; the rule's own content is the 0.0275 left. Put otherwise: the predicted 84 → 108 slope is 7/8 of the 63 → 84 slope
of the bases' own-size lifetimes ((L84 − L63)/21 = 0.2122, gump 0.2147) plus 1/8 of the carry rate a1 = 0.2069, plus
a2 − a1 = 0.0017.

**Reproduction at 63 cells from my 45-cell rows [measured]** (`python3 $ANA ruleP g45a g63b 11 [g63b]`; base `g45a`,
seed 4501; targets `g63a`/`g63b`, seeds 6301/6302): rows ≤ 5 from 45 cells (no row of the target below p_c = 11):
**13.4291** (target `g63b`), 13.4285 (`g63a`), 13.4354 (their 45-cell rows as base): 13.43 ± 0.006, **−0.20 against
13.633**. Rows ≤ 5 from the 63-cell target (their calibration's choice): 13.5156, 13.5191 against their 13.507. The rule
slides from the base's law to the target's own lifetime as p_c falls: p_c = 16, 11, 9, 6, 1 give 13.33, 13.43, 13.47,
13.56, 13.65 (targets pooled).

**Baselines with the same information [measured from the anchors].** Rule P uses the smaller faces' lifetimes; the
trivial extrapolations that use them too:

| step | gump's slope | rule P (README) | previous step's slope | ln τ ∝ A from each anchor |
|---|---|---|---|---|
| 45 → 63 | 0.2119 | 0.2150 (+0.0031) | 0.2010 (−0.0109) | 0.1967 (−0.0152) |
| 63 → 84 | 0.2147 | 0.2147 (0.0000) | 0.2119 (−0.0028) | 0.2110 (−0.0037) |
| 84 → 108 | 0.2166 | 0.2132 frozen (−0.0034); 0.2156 (−0.0010); 0.2143 ± 0.0016 over seeds | 0.2147 (−0.0019) | 0.2145 (−0.0021) |

In level the rule is low by 0.13–0.25 (P84 −0.167, P108b −0.248, P63 −0.13/−0.20); "previous anchor + previous
slope × ΔA" is low by 0.058 (84) and 0.045 (108).

**The first slope uses the target's own death rows [measured].** The frozen rule takes rows p ≤ 5 from the 63-cell face
for every target. For P84 and P108 that is a smaller face; for P63 it is the target itself and for P45 a larger face.
The README's first slope, 0.2150 = (13.507 − 9.637)/18, therefore uses the 63-cell face's own deepest rows at both
ends. With rows ≤ 5 from each base (no row of any face ≥ the target): P45 = 9.3915 (`ruleP theirs:H2_R7 theirs:H2_R9
9`), P63 = 13.4349 (`ruleP theirs:H2_R9 theirs:H2_R11 11`; mine 13.429), so

| step | gump | rule P, strictly free of the target's rows (their rows, my code) |
|---|---|---|
| 45 → 63 | 0.2119 | (13.4349 − 9.3915)/18 = **0.2246 (+0.0127)** |
| 63 → 84 | 0.2147 | (17.9739 − 13.4349)/21 = 0.2161 (+0.0014) |
| 84 → 108 | 0.2166 | 0.2132 (−0.0034), frozen |

"Within 0.003 everywhere" holds only with the 63-cell face's death rows inside the 45 → 63 step.

**Verdict.** The numbers reproduce (frozen values exactly; P63 within 0.010 with my own rows; my own 84-cell rows:
P84 18.049, slope 0.2139–0.2177 by p_c). "The slope is predicted within 0.003 with no lifetime used" is **not a fair summary**: (i) "no lifetime"
holds only for the 108-cell target; the 84-cell target's rows cost about ten of its deaths, the 45 → 63 step uses the
63-cell face's own death rows, and the smaller faces' lifetimes enter through their thin rows and carry 87% of the
84 → 108 slope; (ii) "within 0.003" holds for the README's best ingredients (frozen 84 → 108: 0.0034); with every
ingredient strictly from smaller faces the 45 → 63 slope is off by +0.013; and the previous step's slope, which uses
the same smaller faces' lifetimes, does as well at 63 → 84 and 84 → 108 (−0.0028, −0.0019) and better in level. A fair
summary: "carrying the next smaller face's law (its lifetime included) up one size step, with the target's own
living rows, gives gump's slope to 0.002–0.004 from 63 cells on and its level 0.13–0.25 low; no better than
continuing the previous step's slope."

## Claim A4: rimmed against wrapped; the split into law and drift

**Evaluation [measured; my code on their rows]:** Pw84 = 17.2497 (theirs 17.250), Pw108 = 22.1022 (22.102); wrapped
slope 0.2022 (0.2021), hull 0.2132; V(z84) 0.2072 (0.2075), V(r84) 0.2070 (0.2070); drifts 0.0056, 0.0012, −0.0054
(theirs 0.0056, 0.0009, −0.0054). **Not re-measured**: I have no slab stepper, so no wrapped or tube row is mine.

**The split is a property of the map [measured]** (table in A2): the hull − wrapped difference of the laws at equal
size is 0.0010 (map floor 8), 0.0038 (6, theirs), 0.0067 (4), 0.0082 (every row scaled), i.e. 13%, 48%, 85%, 104% of
gump's 0.0079; with every row scaled the hull and wrapped drifts are equal (0.0153 each) and only the tube's differs.
"About 45% of the gap is in the laws, the rest in opposite drifts" and "the laws at equal size set the hull apart, the
drifts order all three" are statements about the floor-6 map, not about gump; with my own hull law (V 0.2130, five seeds) the share
in the laws is 70% even at floor 6. The frozen-slope part (hull 0.2132 >
wrapped 0.2021, order right, difference 0.0111 against 0.0079) reproduces in evaluation and inherits A3's caveat: the same exact decomposition gives wrapped 0.2022 = (L84 − L63)/24
0.1770 (`xR84` with rows ≤ 5 from `wR63`: 17.4107; `wR63`: 13.1622) + 0.0252, hull 0.2132 = 0.1857 + 0.0275, so 0.0087 of the
frozen difference 0.0111 (78%) is the difference between the base faces' own lifetimes, carried by their death rows.

## Claim B: "the floor has almost no leverage" (ffs2 A7)

**Which cells are the floor [read from the code].** `rs.c` line 158: N = cells at depth ≥ d under face 0 AND depth ≥ 3
under each of the other seven faces (d = 4 in A7); every coin with a real neighbour is redrawn each generation; the
other 7 faces keep three real layers each, the watched face four. So the floor lies under every face, and it is the
core of the hull, not "everything under four real layers". `hp.c` uses the same set (`HP_D0=4 HP_DO=3`; `hp R cells`
prints the flag). Sizes (`hp R cells`): **27 of 510 cells at 45 cells (5.3%)**, 96/876 (11%) at 63, 234/1386 (17%) at
84, 465/2064 (23%) at 108; the cells at depth ≥ 4 under the watched face number 312, 600, 1020, 1596. The "four-layer
shell" that keeps "95% of the price" is 95%, 89%, 83% of the hull's cells at 45, 63, 84 cells.

**Mine at 45 cells, ffs2's N [measured]** (`./hp 9 run 4600 400000 FLOOR f45_FLOOR`; `python3 $ANA floors …`; face 0;
10,000–11,300 deaths each):

| floor | dead | full | 0.2 | 0.4157 | 0.6 | 0.8 | gump (face 0; 8 faces) |
|---|---|---|---|---|---|---|---|
| ln τ, mine | 9.711 ± 0.009 | 9.818 ± 0.010 | 9.775 ± 0.010 | 9.838 ± 0.010 | 9.836 ± 0.010 | 9.843 ± 0.010 | 9.819 ± 0.010; 9.817 ± 0.004 |
| ffs2 (± 0.013) | 9.698 | 9.806 | 9.768 | — (0.3: 9.838, 0.5: 9.837) | — (0.7: 9.827) | — (0.9: 9.820) | 9.799 |
| mine − gump | −0.106 | +0.001 | −0.042 | +0.021 | +0.019 | +0.026 | |

Mine − theirs: +0.013 (0.8 σ), +0.012 (0.8 σ), +0.007 (0.4 σ). With four real layers under every face (`HP_DO=4`,
floor 6 cells): dead floor 9.842 ± 0.010.

**Is the dead-floor chain alive or settled? [measured]** With ffs2's N it is chaotic: 2 of 105,767 lives at 45 cells
were caught in a cycle of period ≤ 256 (guard every 2,048 generations); with the guard every 128 generations (period
≤ 64): 0 of 10,643; without any guard (as `rs.c`) 9.712 against 9.711. At 63 cells (`./hp 11 run 6600 2000000 dead f63_dead`, seed 6610 as `f63_deadA` with the age-resolved output; 3,293
face-0 deaths): **13.337 ± 0.017** (ffs2 13.382 ± 0.046: −0.045, 0.9 σ), my gump 13.650 ± 0.006: **−0.31**; no lane caught
in a cycle, an unguarded run is identical, and the hazard of face 0 is flat in age (1.59, 1.71, 1.61, 1.73, 1.79 × 10⁻⁶
per generation at ages 0–20k, 20–50k, 50–100k, 100–200k, > 200k; `data/f63_deadA_age.txt`). So the dead-floor chain
lives e^−0.11 (45 cells) and e^−0.31 (63 cells) as long as gump and is chaotic throughout. Full floor at 63 cells
13.309 ± 0.028 (ffs2 13.377 ± 0.046: −0.068, 1.3 σ; −0.34 against my gump); coins at 0.4157, 13.662 ± 0.033 (+0.012).

**The floor as worded: every cell under four layers [measured]** (`HP_DO=0 HP_WATCH0=1 ./hp 9 run 4700 200000 FLOOR
w45_FLOOR`: floor = the 312 cells at depth ≥ 4 under face 0, real = the 198 cells of the four layers, a life ends
only when face 0 is empty):

| floor | dead | 0.2 | 0.4157 | 0.8 | full |
|---|---|---|---|---|---|
| ln τ of face 0 | chaos ends in ~10² generations (mean life 140): 70,715 of 146,024 lives settle, about 75,000 end by face 0's death before age 200, 98% of exposure is in settled lanes; with the cycling exposure removed 5.2–6.9 (`HP_CHK=128 HP_PER=64`, `w45c_dead`) | 7.59 (frozen real cells in most lanes; an upper bound) | **9.793 ± 0.013** | 9.005 ± 0.009 | 7.245 ± 0.004 |

At 63 cells (floor = 600 cells, real = 276): dead, mean life 194 generations, 50% of lives settle, 95.5% of exposure in
settled lanes, ln τ with the cycling exposure removed 3.8–5.6 (`HP_CHK=128 HP_PER=64 HP_DO=0 HP_WATCH0=1 ./hp 11 run 6711
40000 dead w63c_dead`); coins at 0.4157, **13.781 ± 0.049** against my gump 13.650 ± 0.006: **+0.13 ± 0.05 (2.7 σ)**
(`HP_DO=0 HP_WATCH0=1 ./hp 11 run 6710 800000 p:0.4157 w63_p0.4157`; 424 deaths). With ffs2's N the same coins give
+0.012 ± 0.033 (mine) and +0.016 ± 0.012 (last week): the literal four-layer skin over gump-density coins is not yet
gump at 63 cells.

So the four layers alone over a dead floor are not a long-lived chaotic system: they settle into a cycle long before
a face would die in gump; coins at gump's density keep them alive (−0.026 ± 0.016 against gump at 45 cells, +0.13 ±
0.05 at 63). The floor's leverage, read literally, is 0.8 (coins 0.8) to 3–4.6 (dead) nats at 45 cells.

**Verdict.** The numbers of A7 reproduce for ffs2's N (≤ 0.8 σ at 45 cells, ≤ 1.3 σ at 63), and its dead floor does not
settle at 45 or 63 cells. The
reading does not: "making everything under four real layers dead … moves ln τ by at most 0.13" is false for the cells
the words name (0.8–4.6 nats at 45 cells, 8–10 for the dead floor at 63, and the dead case settles; gump-density coins
there give +0.13 ± 0.05 at 63 cells); it is true for a core of 5–23% of the hull that leaves every
other face's three outer layers real. Nothing in A7 contradicts last week's rows: coins at depth ≥ 4 (same N) change
nothing because N is small, coins from depth 1 replace most of the hull, and a hull on coins below one real layer is
a different vessel. "The four-layer shell's own chaos carries about 95%" should read "the hull minus its core (95%,
89%, 83% of the cells) carries ≈ 95% of the price"; the growth of the floor's leverage with size (mine 0.11, 0.31 at 45,
63 cells; theirs 0.13, 0.23–0.28, 0.48 at 45, 63, 84) tracks the core's share of the hull (5%, 11%, 17%) [conjectured
link, not tested].

## Defects, ranked

1. **B, reading**: "the floor" is ffs2's N, a core of 27 of 510 cells at 45 cells, not everything under four real
   layers; the literal reading gives 0.8–4.6 nats of leverage at 45 cells and a dead chain that settles in ~10²
   generations.
   `./hp 9 cells | awk '$4==1' | wc -l`; `HP_DO=0 HP_WATCH0=1 ./hp 9 run 4700 200000 dead w45_dead`.
2. **A3, reading**: "no lifetime in it" — the bases' thin rows carry the smaller faces' lifetimes (87% of the 84 → 108
   slope), and the 84-cell target's rows cost about ten target deaths.
   `python3 $ANA ruleP theirs:H2_bR13 theirs:H2_R15 21 theirs:H2_R11` with the decomposition in A3.
3. **A1, statement**: "exact at the face's own size [identity proved]" is false; the exact relation has a boundary term
   (−0.020 at 45 cells, −0.16 at 30). `python3 $ANA ident g45a`.
4. **A4/A2, reading**: the laws/drift split (45% of the gap in the laws; "the drifts order all three") depends on the
   map's floor (13%–104%) and on V(hull 84), which my five seeds put 0.0020 higher (70% at floor 6). `FLOORP=8 SMALLMAX=7 python3 $ANA vee 'theirs:H2_zR84|theirs:H2_wR63' 84 108`.
5. **A2, presentation**: "thin 0.1362" and "finite steps 0.0167" are differences, the account is an identity; V's
   error omits the map systematic (≈ 0.001). Read `fx.py cmd_account`.
6. **B, program**: `rs.c` has no settled-lane guard (grep finds none); harmless for ffs2's N at 45 cells (my guarded and
   unguarded runs agree to 0.001; at 63 cells no lane cycles and the runs are identical).
7. **A3, process**: the rule's code was committed in a PI snapshot 2.5 minutes before the freeze commit and changed
   (p_b rounded) between two snapshots 67 seconds apart; immaterial (0.0004 in slope). `git diff 2e758d2 70aa144 --
   research/blast/price/fx.py`.

## Forecasts scored (`PREDICTIONS.md`, blocks 1–5, commits 4d30365, 4e11b00, ee46bd2, 1c1fad3, d1ac040)

| # | forecast (probability) | outcome | score |
|---|---|---|---|
| 1 | dead floor within 0.05 of 9.698 (70%); > 0.05 below gump (80%) | 9.711; −0.106 | true; true |
| 2 | settled < 1% of lives (65%); guard moves ln τ < 0.03 (70%) | 2 of 105,767; 0.001 | true; true |
| 3 | full ± 0.05 of 9.806; 0.2 ± 0.05 of 9.768; 0.4157 ± 0.03 of 9.819; 0.6, 0.8 ± 0.05 of 9.819 (70–75%) | 9.818; 9.775; 9.838; 9.836; 9.843 | true ×5 |
| 4 | all six within 0.15 of 9.819 (70%); dead furthest (60%) | max 0.106 (dead) | true; true |
| 5 | 63 cells dead floor within 0.08 of 13.382 (65%); settled < 1% (55%) | 13.337 ± 0.017; 0 of 40,499 | true; true |
| 6 | gump 45 within 0.02 of 9.819 (90%); 63 within 0.03 of 13.633 (85%) | 9.8173; 13.650 | true; true |
| 7 | chain − own run within 0.02 at 63 (70%), 0.05 at 45 (70%); boundary formula to 1e-6 (95%) | −0.001; −0.020; 1e-10 | true ×3 |
| 8 | P63 (rows ≤ 5 from 45) in [13.40, 13.60] (60%), below 13.633 (90%); their variant within 0.05 of 13.507 (65%) | 13.429; 13.516–13.520 | true ×3 |
| 9 | ≥ 20 target deaths per 2,000 counts at p_c = 11, 84 cells (60%) | 9.7 | **false** |
| 10 | W dead below 9.0 (75%), below 8.0 (50%) | 5.2–6.9 with the cycling exposure removed; the raw 9.23 / 13.33 are not lifetimes | true; true (only after removing cycles) |
| 11 | W coins 0.4157 within 0.15 of 9.819 (45%); below it (70%) | 9.793 | true; true |
| 12 | W full below 9.0 (60%) | 7.245 | true |

| 13 | my three-seed V(84) within 0.002 of 0.2110 (65%); above it (60%) | 0.21304 | **false** (by 0.00004); true |
| 14 | sd of my three single-seed V below 0.002 (60%) | 0.0009 | true |
| 15 | my pooled 84-cell ln τ within 0.05 of 18.141 (80%) | 18.140 ± 0.033 | true |
| 16 | 63 cells, literal floor, coins 0.4157 within 0.05 of 13.650 (55%); below it (65%) | 13.781 ± 0.049 | **false**; **false** |
| 17 | 63 cells, literal floor, dead: mean life < 1,000 and most exposure settled (80%) | 194; 95.5% | true |
| 18 | my five-seed V(84) in [0.2115, 0.2135] (70%); above 0.2120 (60%) | 0.2130 | true; true |

Tally: 31 true, 4 false of 35 clauses. Most forecasts were safe ones, conservative in probability; the misses: (9) rule P's 84-cell rows are
cheaper than I thought (≈ 10 deaths, not ≥ 20); (13) my V(84) is higher than theirs by just over 0.002; (16) the
literal four-layer skin over gump-density coins lives longer than gump at 63 cells.

## Not checked

- Wrapped faces and tubes: no slab stepper of mine; every wrapped or tube number above is my evaluation of their rows.
- The 108-cell law below p_c and the 108-cell lifetime (my one 108-cell run: 1,000,000 generations of living rows, no
  death); 135 cells.
- The rim mix (`pkr2.c`, `rimlaw.py`), the falls table, the tangent estimate, the "sweep" section.
- rule P's seed scan (`fx.py seedslopes`, 0.2143 ± 0.0016) was not re-run; its ingredients' evaluation was.
- A7 at 84 cells (17.660 ± 0.058 by RESTART, coins 0.02) and its fate-leverage table; the coin scan at 63 cells beyond
  dead, full and 0.4157.
- My 63-cell gump runs sit at 13.650 ± 0.006, 2.6 σ above the anchor 13.633 ± 0.001 (their CPU runs 13.631–13.639,
  ffs2 13.646–13.659); not resolved. At 45 cells mine is 9.8173 ± 0.0035 against 9.819. At 30 cells mine is 6.786 ± 0.003 against
  their `pk` 6.797 ± 0.002 and the anchor 6.804 (lives there end mostly before age 200; protocol details such as ties
  and settled lanes matter at that size); not resolved, not used.
- An AddressSanitizer/UBSan build of `hp.c` ran 30,000 generations at 63 cells clean (not part of any result).
- The settled-lane guard sees periods ≤ 256 (≤ 64 in the tight runs); longer cycles are bounded only by the
  age-resolved exposure (63-cell dead floor: hazard flat from age 200 to > 200,000; truncating lives at any age from
  50,000 up moves ln τ by < 0.01).
