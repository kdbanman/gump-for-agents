# Outside review of "How a face dies" (research/blast: `ffs`, `ffs2`), 2026-12-02

Reviewer: a subagent of the lead, outside the session that made the claims. Code and rows:
`research/audit/blastdeath/` (`fd.c`, `run.sh`, `jobs*.txt`, `rows.txt`, `anat.py`, `rep.py`, `collect.py`, `out/`).
Every number below marked **mine** was made by `fd.c`, which is the earlier outside reviewer's chain
(`research/audit/blastskin/sk.c`) with instruments added; no number was made by, or with code from, `ffs` or `ffs2`.
Tags: **[proved]** with the argument here; **[measured]** with the command in "Reproduce"; **[theirs]** = the
session's statement, not verified here.

## Verdicts

| # | claim (the session's words, shortened) | theirs | mine | verdict |
|---|---|---|---|---|
| 1 | the coins before a fall or a death are ordinary coins; at most about 3·10⁻⁴ nats per face cell | D_prod = 0.0013 ± 0.0035 (5,082 deaths, 45 cells), 0.011 ± 0.018 (1,874 deaths, 63 cells), 0.0000 ± 0.0003 (falls) | not exactly ordinary: the nine coins under the face are alive 0.21 percentage points less often three generations before a death (26 s.e., 4.1·10⁶ deaths; 9.8 s.e. at 63 cells); D_prod = (1.81 ± 0.04)·10⁻⁴ nats = 4.0·10⁻⁶ per face cell (45 cells), (2.5 ± 0.6)·10⁻⁴ = 3.9·10⁻⁶ per face cell (63 cells); falls 2.3·10⁻⁵ and 5.9–7.7·10⁻⁴; pair correlations −0.0005 ± 0.0008; a death's coins on other states 1.009 ± 0.009 | **stands with rewording**: "ordinary to one part in 10⁴ of the death's price", not "ordinary"; the conclusion (a death is not made by a run of coins) stands, with a bound 75 times tighter |
| 2 | the warning is in the face's own configuration | the state warns (falls: 0.51, 0.18, 0.048 at 63 cells); the face carries 37–57% (45), 64–73% (63) of it, the four layers 83–93% | the state warns (0.509 ± 0.003, 0.180 ± 0.002, 0.048 ± 0.001); the face alone 49–58% for k ≤ 8, 35% at k = 10, nothing at k ≥ 16 (45 cells); 67–73% for k ≤ 10, 41% at 16 (63); four layers 80–86% and 89–93% | **stands with rewording**: the warning is in the real layers' state, not the coins; "the face's own configuration" is half of it at 45 cells and only in the last 8–10 generations |
| 3 | a death is decided over 15 to 25 generations (one code) | L(k) from 9.78 (k = 2) to 0.22 (k = 20) at 45 cells; 13.69 to 1.61 at 63 | L(k) reproduced at every k at both sizes (9.804 … 0.28 ± 0.03; 13.63 … 1.82 ± 0.16); by a window definition the excess risk lasts to k ≈ 24 (45 cells) and ≈ 30 (63 cells); the median death is more likely than not only 4–5 generations ahead | **stands with rewording** (now two codes): 15–25 is the reach of a mean dominated by a minority of deaths; say which statistic |
| 4 | the coin law of the core has almost no leverage: ≤ 0.13 at 45 cells; every cell under the four layers dead: 2 to 4 nats | dead 9.698, full 9.806, gump 9.82; literal floor: full 7.245, 0.2: 7.59, dead: settles | core (27 cells): dead −0.122 ± 0.002, full −0.004 ± 0.003, fair +0.006 ± 0.003, extremes of seven biases −0.122 … +0.017; literal floor (312 cells): full −2.58, 0.2: −2.45, 0.8: −0.80, fair −0.005, dead: no living chain; 63 cells, core of 96: dead −0.324 ± 0.004, full −0.343 ± 0.004 (REPORT.md has 0.23–0.28) | **stands** at 45 cells (with the reading the session's own referee fixed: "core" = 27 cells); at 63 cells the extreme cores cost 0.32–0.34 |
| 5 | [proved] no state-independent coin tilt gains more than e^{D_prod} | proof in `ffs/README.md` | proof read and correct for *product* laws fixed in advance; for correlated state-independent laws the proved bound is e^{D(P_D^C‖P)}, not e^{D_prod} | **stands with rewording** ("product tilt"); inputs now D_prod = 1.8·10⁻⁴ (gain ≤ 1.0002) and χ² < 0.03 (any open-loop law, gain ≤ 1.03) |

Found here and not in their report:
- **[proved; checked]** *The coins' mean before a death is the coin law's first-order leverage.* Summed over all lags
  and coins, (p′ − p)/(p(1 − p)) = −d ln τ/dδ (δ a common shift of every bias). Measured: −0.126 ± 0.026 (lags 1–24),
  −0.153 ± 0.036 (lags 1–48) from the coins before 4.1·10⁶ deaths, against −0.134 ± 0.009 from five lifetimes at
  shifted biases. So claims 1 and 4 are one fact seen twice, and "exactly ordinary coins" would require a leverage of
  exactly zero. (Section 4.2.)
- **[measured]** The coins are **not** exactly ordinary before any of the three events, and the deviation has a
  shape: it sits in the nine (45 cells) or eighteen (63 cells) coins of depth 4, two to five generations before the
  event, and alternates in sign from one generation to the next (death: +, −, + at lags 2, 3, 4; one-generation fall:
  −, +, −, + at lags 2–5). `ffs2`'s "largest −0.057 sd at lag 4, depth 4, z = −3.6" at 63 cells was the edge of it
  (true value −0.022 sd; z = −44 with 3.9·10⁶ falls).
- **[read, one line of `ffs/trig.c`; not run]** `ffs`'s "other lanes" (its typical states and the lanes its coins-alone
  test is run on) are the lanes that are still in the same life at t, i.e. states at t − k *selected for surviving k
  generations under their own coins* (`age[m] > k + 1`, the age being the lane's at t). That would explain why its
  typical state dies half as often as P(D) at k = 4 (20 against 38.6 expected; "step 4 is too early for a typical
  state"): in an unselected sample the rate is P(D) at every step (mine: 1.00 ± 0.01 at each of steps 1–24). It does
  not change a verdict (their k ≥ 8 counts are within errors of the expectation).
- **[measured]** A six-cell core (four real layers under all eight faces) held permanently alive shortens the life by
  0.097 ± 0.004, more than the 27-cell core held alive (0.004): the leverage is not monotone in the size of the core.

## 1. Definitions (theirs, as fixed for this review)

The READMEs were read for definitions before any code was written; `ffs/anat.py` (three lines) and `ffs/trig.c` (one
line) were read afterwards to settle two of them.

- **The chain** ("column A", four real layers). Hull of radius R (cells with |x| + |y| + |z| ≤ R in doubled
  coordinates; R = 9, 11: 510, 876 cells; faces of 45, 63 cells). Depth of a cell under a face = (R − s·p)/2. The
  watched face is (+,+,+). N = the cells at depth ≥ 4 under the watched face **and** ≥ 3 under each of the other
  seven: 27 cells at R = 9 (9 each at depths 4, 5, 6), 96 at R = 11 (18, 21, 21, 18, 18 at depths 4–8; 93 have a real
  neighbour). Each generation every real cell takes gump's rule and every cell of N takes a fresh independent coin
  whose bias is gump's mean density at that depth (0.41676, 0.41678, 0.41448 at R = 9; 0.41655, 0.41565, 0.41564,
  0.41655, 0.41490 at R = 11; from the earlier outside reviewer's `blastskin/dens/`; theirs agree to 10⁻⁴).
  Both of their codes and this one use the same N [theirs, confirmed by their referee `ref-price` from `rs.c`].
- **Life, death, τ.** 512 hulls from soups of density 0.35; a life ends at the first generation at which any of the
  eight faces is empty and is replaced by a soup; a hull-generation is counted from age 201. A **death** is a
  counted generation t at which the watched face is empty (ties with another face included: 0.4%).
  τ = counted hull-generations / deaths; P(D) = 1/τ.
- **The coins before.** C(s) = the coins standing in the cells of N in the state of generation s, read by the step
  s → s + 1 (`ffs`: "the coins C_s drawn before the step s → s + 1"; `ffs2`: "C(t) = the coins read by the step
  X(t) → X(t + 1)"). **Lag k** before an event at t = C(t − k). With four real layers C(t − 1) cannot reach the face
  by t [proved by them from T1; used here as a control]. Their windows: lags 1–6 (falls), 1–24 (deaths; 1–12 at
  84 cells). Mine: lags 1–64 (deaths), 1–12 (falls).
- **Fall A** (`ffs`): the first generation at which the face's population is ≤ LF since it was last ≥ lamA, in a
  counted hull; LF = 12, lamA = 22 at 45 cells; 17, 31 at 63. **Fall B** (`ffs2`): F(t − 1) ≥ ⌈P̄⌉ and
  F(t) ≤ ⌊0.65 P̄⌋ (22 → ≤ 14; 32 → ≤ 20), both generations counted. They are different events (A: the end of a
  slide; B: the collapse of an over-full face), and the coins before them differ (section 4.4).
- **The statistic in nats.** D_prod = Σ over coins i and lags k of D(p′_ik ‖ p_i) − (number of terms)/(2N), where
  p′_ik is the frequency of a live coin i at lag k over the N events and D the relative entropy of two coins;
  the subtracted term is the mean of the plug-in sum under the product law; the quoted error is that law's,
  √(2·terms)/(2N). Per coin **cell**, not per depth class (settled from `ffs/anat.py`, lines 106–108). "Per face
  cell" = D_prod/A. "Against 0.217" = the slope of ln τ in the face's area.
  *Ambiguity:* "at most about 3·10⁻⁴ per face cell" is the 63-cell central value 0.02/63 of their first sample, not
  a confidence bound; their own bounds at 2 errors are 1.9·10⁻⁴ (45 cells) and 7·10⁻⁴ (63 cells). I compare with the
  quantity, D_prod/A.
- **"Ordinary" beyond the marginals.** Their second test: the event's own coins C(t − k … t − 1) imposed on other
  living states produce the event at step k as often as fresh coins do ("enrichment"). The ratio is
  1 + χ²(P_D^C ‖ P), the chi-square of the law of the window's coins given the event, and D(P_D^C ‖ P) ≤ ln(1 + χ²)
  [their argument, correct]. This is the only test of the joint law of the coins.
- **"The state warns"; "decided".** From the state X(t − k) of a hull that has the event at t, with fresh coins:
  P_k = the probability that the event happens at **exactly** step k. For deaths
  L(k) = ln(mean over deaths of P_k / P(D)). The mean over states-before-death of P_k equals E[P_k²]/E[P_k] over
  typical states, so L(k) is a collision (order-2) information, an upper bound on the relative entropy of the dying
  state against the typical one, and is carried by the deaths with the largest P_k. "Decided over 15 to 25
  generations" = the range of k over which L(k) falls from ln τ to about zero. *Ambiguity:* "decided" could also
  mean "more likely than not"; both are measured in section 5.
- **Transplants.** The dying hull's real cells of depth < m under the watched face at t − k are copied into other
  living hulls (their own cells elsewhere), fresh coins; L′(k) as L(k); share = L′/L.
- **Leverage; core.** Leverage = the change of ln τ when every coin of N gets one bias b in [0, 1] instead of
  gump's. "Core" = N above (27 cells at 45 cells). "Every cell under the four layers" = the 312 cells at depth ≥ 4
  under the watched face, with only the watched face looked at (their referee's variant W).

## 2. The instrument and its validation

`fd.c` = `sk.c` (rule, 512-hull bit-sliced step, coin generator, vessel and plan files, life protocol, `trace`)
with: a ring of the last K + 2 states; counts of live coins by cell and lag over deaths, falls A and B, and over a
control (every counted hull at a death's generation); dumps of single deaths; replays on a second coin stream.
Changes to `sk.c`: darts removed; a threshold T ≥ 65536 is a cell always alive; the dips/hit1 columns dropped.

- **[measured]** `python3 research/audit/blastdeath/validate_fd.py` → `VALIDATION PASSED`
  (`blastdeath/validate_out.txt`): with coins off `fd`'s states equal `reference/oracle.py`'s in every cell, 4 hulls,
  1,200 generations, R = 9 and 11; with coins on they equal `oracle.step` followed by the coins of a re-implemented
  generator (R = 9, 11; N of this review, of column B, and the watched-face-only variant); the four negative controls
  fail; constant coins (T = 0, 65536) hold the cells of N and the real cells follow the oracle. The harness is the
  earlier reviewer's `validate.py` (`trace_check`) pointed at the `fd` binary. Run on the final source; the binary
  it built is byte-identical to the one that made the rows.
- **[measured]** Replays: a dying hull's state at t − k with its **own** coins dies at exactly step k in all 512
  copies: 2,400 of 2,400 checks (`own_mismatch 0`; 200 deaths × 12 lags, R45; the same at 63 cells).
- **[measured]** The control coins equal their bias: over 1.9·10⁹ control hull-generations (D45) χ² = 1,839 on the
  1,728 (coin, lag) cells (expected ± 59: 1.9 s.e. high; largest |z| 3.6), 199 on the 192 (depth, lag) cells; summed
  over lags 1–64 the control's excess is −0.0003 ± 0.0005 coins. Lag 1 before deaths is null (D_prod = (−1 ± 1)·10⁻⁶).
  The generator's dispersion across the 512 hulls of one draw is binomial: variance ratio 0.9998 ± 0.0003 and
  1.0005 ± 0.0003 (`cointest 27313 20000000 4501`, `… 6301`).
  At 63 cells (D63, 2.8·10⁸ control hull-generations) χ² = 6,161 on 6,144 (± 111).
- **[measured]** Unselected typical states die at rate P(D) at every step of a replay: 0.996 ± 0.002 pooled over
  steps 1–24 (C45; the 0.4% is the other seven faces ending lives first).
- **[measured]** ln τ of the chain: **9.8223 ± 0.0005** (45 cells; 4,110,423 deaths) and **13.6554 ± 0.0014** (63 cells);
  theirs 9.8234 ± 0.0044 and 13.649–13.659 ± 0.012–0.020; the earlier reviewer's `sk` rows 9.8211 ± 0.0013.
- A fault of mine, corrected: the first fall replays (run R45) took one fall per sampled generation, which leaves
  the other hulls of that generation with fewer falls than typical and biases the "typical state" column at the
  last step (0.0039 for 0.0047). `fd.c` now replays every fall of a sampled generation; run RF45 replaces R45's
  fall rows (own-state and coins-on-others columns were not affected: 0.626/0.626, 0.267/0.266, 0.086/0.086).

## 3. What was run

Every run is one line of `blastdeath/rows.txt` and one line of `jobs.txt`, `jobs2.txt`, `jobs3.txt`
(`sh research/audit/blastdeath/run.sh all`): tag, R, DW, DO, bias, seed, generations of 512 hulls, options.

| tag | cells | seeds | generations each | what |
|---|---|---|---|---|
| D45 | 45 | 4501–4504 | 4·10⁷ | coins and populations at lags 1–64 before every death (4,110,423); 400,000 deaths dumped |
| D63 | 63 | 6301–6310 | 9·10⁷ | the same (539,965 deaths); the deaths of 6301–6303 dumped |
| F45, F63 | 45, 63 | 4511, 6311 | 10⁷, 5·10⁶ | coins at lags 1–12 before 4.9·10⁷ / 9.0·10⁶ falls A and 2.2·10⁷ / 3.9·10⁶ falls B |
| R45, R63 | 45, 63 | 4521, 6321 | 2·10⁶, 3·10⁷ | replays of 40,000 / 17,882 deaths (own state, transplants, coins alone); falls at 63 cells |
| RF45 | 45 | 4522 | 2·10⁶ | replays of 20,000 falls A and 11,204 falls B |
| C45 | 45 | 4531 | 1.4·10⁷ | a death's coins on other states, 359,268 deaths, k = 8, 16, 24 |
| LA_* | 45 | 4610–4616 | 6·10⁶ | core N (27 cells) at bias 0, 0.02, 0.2, 0.4157, 0.5, 0.8, 1 |
| LS_* | 45 | 4641–4644 | 2·10⁷ | gump's biases shifted by −0.10, −0.05, +0.05, +0.10 |
| LB_* | 45 | 4620–4623 | 6·10⁶ | six-cell core (four layers under all eight faces): gump's density, 0, 0.5, 1 |
| LW_* | 45 | 4630–4636 | 1–6·10⁶ | the 312 cells under the watched face's four layers, watched face only |
| LW2_*, LW1_* | 45 | 4650–4655 | 3·10⁶ | N widened towards the other faces (two, one real layer under them; 78, 168 cells) |
| LA63_*, LS63_* | 63 | 6610, 6616, 6643, 6644 | 9·10⁷ | core N (96 cells) at bias 0 and 1; gump's biases shifted by −0.10, +0.10 |

About 8 core-hours on one 4-core machine.

## 4. Claim 1: the coins before a death or a fall

### 4.1 Deaths at 45 cells [measured]

`python3 research/audit/blastdeath/anat.py research/scratch/audit_death/D45_s450[1-4].sum --lags 24 --dump
research/scratch/audit_death/D45_s4501.dump research/scratch/audit_death/D45_s4502.dump` → `out/anat_d45.txt`.
N = 4,110,423 deaths. Mean coin minus bias, in units of 10⁻⁴ (z in brackets; nine cells pooled at each depth):

| lag | depth 4 | depth 5 | depth 6 |
|---|---|---|---|
| 1 (control) | −0.2 (−0.3) | −0.7 (−0.8) | +0.4 (+0.5) |
| 2 | **+6.2 (+7.7)** | −1.1 (−1.4) | −0.2 (−0.3) |
| 3 | **−21.1 (−26.0)** | **−5.3 (−6.6)** | −0.1 (−0.2) |
| 4 | **+12.8 (+15.8)** | **+3.7 (+4.6)** | +0.1 (+0.1) |
| 5 | −1.4 (−1.8) | −2.7 (−3.4) | −0.4 (−0.4) |
| 6 | +2.8 (+3.4) | +0.1 (+0.2) | +0.6 (+0.7) |
| 7 | −2.4 (−3.0) | −2.1 (−2.6) | −0.1 (−0.2) |
| 8–16 | −3.1 … +0.6 (\|z\| ≤ 3.8) | −1.6 … +0.8 (≤ 2.0) | −2.2 … +1.0 (≤ 2.7) |
| 24, 32, 40, 48, 56, 64 | \|z\| ≤ 1.2 | ≤ 1.5 | ≤ 1.9 |

- The deviation is real: the per-coin z at lag 3 is −9.5 to −12.1 in each of the six depth-4 coins nearest the hull's
  other faces and −3.0 to −5.2 in each of the three central ones; at lags 2 and 4 the three central coins carry
  +7.1 … +7.7 and +5.2 … +10.0 (coins equivalent under the face's symmetry agree; the control shows nothing,
  section 2). The largest single-coin shift is 0.29 percentage points (−12.1 s.e.), 0.7% of its bias.
- **D_prod = (1.81 ± 0.04)·10⁻⁴ nats** over their window (lags 1–24, 648 terms), (1.59 ± 0.02)·10⁻⁴ of it in lags
  1–6; (1.88 ± 0.07)·10⁻⁴ over lags 1–64. Per face cell **4.0·10⁻⁶**, against their "at most about 3·10⁻⁴" and the
  0.217 a cell costs. Their 0.0013 ± 0.0035 was a correct null at their resolution; the true value is 20 times below
  their error.
- Total excess of live coins before a death: −0.031 ± 0.006 coins (lags 1–24), −0.037 ± 0.009 (1–48),
  −0.044 ± 0.010 (1–64): a death is preceded by three hundredths of a coin too few, out of 270 live coins in 24
  generations.
- Populations before a death (the same runs): the face is 21.38, 20.21, 18.21, 13.30, 6.58 at lags 24, 14, 10, 6, 3
  (typical 21.60); layer 1 falls from 19.38 to 12.33; layers 2 and 3 stay within 2.4 and 1.3 cells of normal. Theirs
  (5,082 deaths): 21.3, 20.1, 18.1, 13.2, 6.5; 19.3 → 12.3; "within 2.3 and 1.1". Reproduced.

### 4.2 Why it cannot be exactly zero: the score identity [proved]

Let every bias be p_i + δ. For a hull started from a soup, the probability of any event E determined by the soup
and the coins is a sum over coin sequences of (soup) × Π (p_i + δ)^{c}(1 − p_i − δ)^{1−c} × 1_E, so

  d/dδ ln P_δ(E) = E_δ[ Σ_{s,i} (c_is − p_i − δ) / ((p_i + δ)(1 − p_i − δ)) | E ].

Take E = "the watched face dies at T" and E′ = "the hull is alive at T − 1", T large. In the quasi-stationary
regime P(E) = P(E′)·λ with λ = 1/τ the watched face's hazard, so d ln λ/dδ is the difference of the two conditional
score sums: the dying hull's coins against a surviving hull's. If that difference is confined to finitely many lags
before T (measured: it is; below), then at δ = 0

  **Σ_{k ≥ 1} Σ_i (p′_ik − p″_i) / (p_i(1 − p_i)) = −d ln τ/dδ**,

p′_ik the frequency of coin i alive at lag k before a death and p″_i its frequency in surviving hulls. (The
survivors' own tilt is the total death rate of a life times d ln τ/dδ per generation, about 5·10⁻⁵ in the score:
0.003 over 64 lags, a fortieth of the death's; measured on the control: −0.001 ± 0.002. So p″ = p here.) ∎
The same holds depth by depth, and for falls with the fall's rate in place of λ (neither was checked).

**[measured]** Left side, from the deaths of 4.1: −0.126 ± 0.026 (lags 1–24), −0.153 ± 0.036 (1–48), −0.183 ± 0.042
(1–64). Right side, from four runs at shifted biases (`LS_*`, 5.1·10⁵ deaths each) and the chain:
ln τ = 9.8067, 9.8153, 9.8223, 9.8272, 9.8342 (± 0.0014; the middle ± 0.0005) at δ = −0.10, −0.05, 0, +0.05, +0.10;
straight line, slope **d ln τ/dδ = +0.134 ± 0.009** (χ² = 3.9 on 3). The two sides agree (0.3, 0.5, 1.2 s.e.).
(The earlier reviewer's rows at ±0.05 give +0.14 ± 0.04.)

Consequences. (i) "The coins before a death are ordinary coins" and "the coin law has almost no leverage" are the
same statement to first order; a face lives 0.13% longer per percentage point of core density, and that is exactly
the 0.03 missing coins. (ii) The marginals cannot be exactly the bias unless the lifetime is stationary in the
bias; it is not (0.134 ± 0.009, and the scan of section 6). (iii) The identity gives the *sum* of the shifts only;
their alternating shape (4.1) is extra, and it is what D_prod sees.

### 4.3 The joint law before a death [measured]

- **Pairs.** From 400,000 dumped deaths (D45, seeds 4501, 4502): the 209,628 pair correlations r among the 648 coins of
  lags 1–24 give Σ(N r² − 1) = −364 ± 647, i.e. Σ r²/2 = **−0.0005 ± 0.0008 nats** beyond the product of the
  conditioned marginals (controls: +0.00001 ± 0.0008); the variance of the number of live coins in a generation is
  1.000 ± 0.002 of the product law's at each of lags 1–16. At 63 cells (161,407 deaths, 2,653,056 pairs):
  −0.005 ± 0.007 nats.
- **The whole sequence.** `python3 research/audit/blastdeath/rep.py research/scratch/audit_death/C45_s4531.rep
  5.4228e-5` → `out/rep_c45.txt`. The coins of a dying hull's last k generations, imposed on the about 470 other
  hulls' states at t − k (unselected: every hull counted at t − k), kill them at exactly step k 9,067, 9,260, 9,260
  times (k = 8, 16, 24; 359,268 deaths, 1.70·10⁸ trials each) against 9,175, 9,018, 9,144 with fresh coins on the
  same states: ratio 0.988 ± 0.015, 1.027 ± 0.015, 1.013 ± 0.015, pooled **1.009 ± 0.009**; against the expected
  number 0.999 ± 0.006. Theirs: 1.096 ± 0.090 (3,000 deaths). So χ²(P_D^C ‖ P) = 0.009 ± 0.009, below 0.03 at two
  errors: everything the last 24 generations of coins say about a death, in any combination, is under 0.03 nats.
  (At 63 cells the same test has 30 deaths in all and says nothing: 0.94 ± 0.17.)

### 4.4 Falls [measured]

`anat.py research/scratch/audit_death/F45_s4511.sum` and `…/F63_s6311.sum` → `out/anat_f45.txt`, `out/anat_f63.txt`.
Mean coin of depth 4 minus bias, units of 10⁻⁴ (z):

| | N | lag 2 | lag 3 | lag 4 | lag 5 | D_prod, lags 1–6 (nats) |
|---|---|---|---|---|---|---|
| fall A, 45 cells | 49,145,311 | +0.8 (+3.4) | **+7.2 (+30.5)** | +0.4 (+1.7) | **−6.2 (−26.5)** | (2.3 ± 0.0)·10⁻⁵ |
| fall A, 63 cells | 9,018,429 | +0.8 (+1.9) | **+5.5 (+14.2)** | +1.1 (+2.8) | **−2.7 (−7.0)** | (2.3 ± 0.2)·10⁻⁵ |
| fall B, 45 cells | 22,278,450 | **−5.7 (−16.5)** | **+36.7 (+105.5)** | **−36.4 (−104.4)** | **+5.9 (+16.9)** | (5.85 ± 0.00)·10⁻⁴ |
| fall B, 63 cells | 3,912,677 | **−8.6 (−14.7)** | **+31.3 (+53.4)** | **−25.8 (−43.9)** | +1.2 (+2.0) | (7.66 ± 0.04)·10⁻⁴ |

Depth 5 follows at a quarter of the size (fall B, lags 3 and 4: +8.6, −10.8 at 45 cells; +7.8, −7.4 at 63); at
depths ≥ 6 the largest |z| of 96 tests is 3.7 (fall B, lag 5, depth 6, 45 cells); lag 1 shows nothing. Their
statements: "D_prod = −0.0003 ± 0.0003 … 0.0000 ± 0.0003" (`ffs`, falls A: the true value is ten times below their
error) and "every (lag, depth) mean within 0.06 binomial sd … z = −3.6 at lag 4, depth 4" (`ffs2`, falls B: that
was the signal).

The fall's own coins on other states (`rep.py … RF45_s4522.rep`, `… R63_s6321.rep`; ratio to fresh coins on the same
states at exactly step k = 3, 4, 5, 6): fall A 0.998 ± 0.003, 0.997 ± 0.004, 1.002 ± 0.004, 0.998 ± 0.005 (45 cells),
1.010 ± 0.008, 0.992 ± 0.009, 0.996 ± 0.010, 0.982 ± 0.010 (63); fall B 1.005 ± 0.006, 1.007 ± 0.008, 0.992 ± 0.009,
1.014 ± 0.009 (45), 1.003 ± 0.012, 0.993 ± 0.016, 1.010 ± 0.017, 0.983 ± 0.016 (63). Theirs: 1.0 (`ffs`),
1.01 ± 0.04 and 0.95 ± 0.07 (`ffs2`). Reproduced, ten times tighter.

### 4.5 Deaths at 63 cells [measured]

`anat.py research/scratch/audit_death/D63_s63*.sum` → `out/anat_d63.txt`. N = 539,965 deaths (ten
runs; ln τ = 13.6554 ± 0.0014). The eighteen coins of depth 4 at lags 2, 3, 4, in units of 10⁻⁴: +4.0 (z = +2.5),
**−15.5 (−9.8)**, **+8.8 (+5.6)**; depth 5 at lags 3, 4, 5: −2.6 (−1.8), +3.0 (+2.1), −3.4 (−2.3); of the 320
depth-and-lag tests 3 are beyond 3 s.e. (0.9 expected), of the control's none. The same signs as at 45 cells and 0.7
of the size per coin. **D_prod = (2.5 ± 0.6)·10⁻⁴ nats** over lags 1–24 ((1.9 ± 0.3)·10⁻⁴ over lags 1–6,
(2.4 ± 0.4)·10⁻⁴ over 1–12): 3.9·10⁻⁶ per face cell, as at 45 cells. Theirs: 0.02 ± 0.10 (352 deaths),
0.011 ± 0.018 (1,874 deaths), "a weak signal … is not excluded, worth at most 0.05 nats": there is a signal and it is
worth 2.5·10⁻⁴ nats. The identity of 4.2 at this size: the score sums are −0.03 ± 0.13, −0.26 ± 0.19, −0.11 ± 0.22
(lags 1–24, 1–48, 1–64) against −d ln τ/dδ = −0.165 ± 0.030 (ln τ = 13.6342 ± 0.0043 and 13.6671 ± 0.0043 at biases
shifted by −0.10 and +0.10, `LS63_*`): compatible, without power. Pairs: −0.005 ± 0.007 nats (4.3).

### 4.6 Verdict on claim 1

Stands with rewording. The session's sentence "the coins before a fall or a death are ordinary coins" is true to
the resolution of its samples and false as an exact statement: with 10³ times more events the coins directly under
the face, two to five generations before the event, deviate from their bias by up to 0.2 (death) and 0.4
(one-generation fall) percentage points, tens of standard errors. What the claim is used for survives and is sharpened:
the relative entropy of the conditioned coin marginals is 1.8·10⁻⁴ nats for a death at 45 cells (4·10⁻⁶ per face
cell, a 54,000th of the 0.217 a cell costs), pair correlations add less than 0.002, and the whole coin sequence of
the last 24 generations carries less than 0.03 nats (χ²). A face's death is not made by an unusual run of coins.

Proposed wording: "The coins before a death or a fall are ordinary to one part in 10⁴ of the event's price: their
means deviate by at most 0.4 percentage points, in the layer under the skin and two to five generations before (tens of
standard errors with 10⁶–10⁷ events); D_prod = 1.8·10⁻⁴ nats for a death at 45 cells; the summed deviation is
exactly the coin law's first-order leverage."

## 5. Claims 2 and 3: what warns, and how early

`python3 research/audit/blastdeath/rep.py research/scratch/audit_death/R45_s4521.rep 5.4228e-5` → `out/rep_r45.txt`
(40,000 deaths); `… R63_s6321.rep 1.1697e-6` → `out/rep_r63.txt` (17,882 deaths); 512 fresh-coin copies of the dying
hull's real cells at t − k per death and k; errors by bootstrap over deaths.

**The state warns [measured].** Falls, own state k generations before, fresh coins, P(fall at exactly step k), k = 3,
4, 5: fall A 0.626 ± 0.002, 0.266 ± 0.002, 0.086 ± 0.001 (45 cells; theirs 0.61, 0.26, 0.087 and 0.631 ± 0.006,
0.265 ± 0.004, 0.089 ± 0.002) and 0.509 ± 0.003, 0.180 ± 0.002, 0.048 ± 0.001 (63 cells; theirs 0.51, 0.18, 0.048 and
0.501 ± 0.006, 0.176 ± 0.003, 0.048 ± 0.001); a typical state 0.0117, 0.0112, 0.0108 (45) and 0.0038, 0.0037, 0.0036
(63; theirs 0.011 and 0.0036). Fall B, k = 3 … 6: 0.574 ± 0.003, 0.192 ± 0.002, 0.042 ± 0.001, 0.0113 ± 0.0001 (45;
`ffs2`: 0.582 ± 0.005, 0.193 ± 0.003, 0.041 ± 0.001, 0.0111 ± 0.0003) and 0.443 ± 0.003, 0.101 ± 0.001, 0.0146 ± 0.0002,
0.0034 ± 0.0001 (63; `ffs2`: 0.447 ± 0.005, 0.099 ± 0.002, 0.0137 ± 0.0004, 0.0039 ± 0.0001 and, its second run,
0.433, 0.100, 0.0147, 0.0035); lag-4 enrichment 41 and 66 (theirs 41, 65). Reproduced.

**How far ahead a death is decided [measured].**

| k | 2 | 3 | 4 | 6 | 8 | 10 | 13 | 16 | 20 | 24 | 30 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 45 cells: mean P(dies at exactly k) | 0.983 | 0.782 | 0.422 | 0.0525 | 0.0079 | 0.0022 | 5.1e-4 | 1.5e-4 | 7.1e-5 | 5.7e-5 | 5.2e-5 | 5.4e-5 |
| L(k), mine | 9.804 | 9.575 ± 0.002 | 8.959 ± 0.003 | 6.875 ± 0.007 | 4.981 ± 0.008 | 3.715 ± 0.011 | 2.23 ± 0.02 | 1.04 ± 0.03 | 0.28 ± 0.03 | 0.05 ± 0.03 | −0.04 ± 0.03 | −0.01 ± 0.03 |
| L(k), theirs | 9.78 | 9.57 | 8.97 ± 0.02 | 6.88 ± 0.03 | 4.95 ± 0.04 | 3.68 ± 0.05 | 2.25 ± 0.10 | 1.20 ± 0.15 | 0.22 ± 0.08 | 0.04 ± 0.05 | | |
| W(k) = ln(P(dies within k + 24) / typical) | 6.56 | 6.43 | 6.09 | 4.99 | 3.97 | 3.17 | 2.14 ± 0.02 | 1.38 ± 0.02 | 0.56 ± 0.03 | 0.17 ± 0.03 | −0.02 ± 0.02 | −0.08 ± 0.01 |
| share of deaths with q ≥ 1/2 / q ≥ 0.1 | 1.00 / 1.00 | 0.96 / 1.00 | 0.72 / 0.99 | 0.16 / 0.61 | 0.04 / 0.25 | 0.02 / 0.12 | 0.005 / 0.04 | 0.002 / 0.02 | 0.001 / 0.006 | 0 / 0.002 | | |
| 63 cells: L(k), mine | 13.626 | 13.330 ± 0.003 | 12.600 ± 0.007 | 10.44 ± 0.01 | 8.62 ± 0.01 | 7.22 ± 0.02 | 5.39 ± 0.04 | 3.62 ± 0.08 | 1.82 ± 0.16 | 0.40 ± 0.26 | −0.07 ± 0.32 | −0.07 ± 0.30 |
| L(k), theirs (two runs) | 13.69 | 13.39 | 12.68 ± 0.04 | 10.39 ± 0.06 | 8.67 ± 0.09; 8.60 ± 0.05 | 7.36 ± 0.12; 7.24 ± 0.06 | 5.47 ± 0.17; 5.30 ± 0.10 | 3.82 ± 0.28; 3.89 ± 0.21 | 1.61 ± 0.50; 1.14 ± 0.24 | 0.80 ± 0.54; 0.43 ± 0.29 | | |
| W(k) | 10.39 | 10.23 | 9.84 | 8.71 | 7.70 | 6.83 ± 0.02 | 5.62 ± 0.04 | 4.51 ± 0.06 | 3.32 ± 0.11 | 2.14 ± 0.16 | 0.33 ± 0.19 | −0.05 ± 0.11 |
| share of deaths with q ≥ 1/2 / q ≥ 0.1 | 1.00 / 1.00 | 0.94 / 1.00 | 0.66 / 0.97 | 0.14 / 0.54 | 0.04 / 0.22 | 0.02 / 0.10 | 0.004 / 0.03 | 0.001 / 0.01 | 0.001 / 0.004 | 0 / 0.001 | | |

q = the fraction of the 512 copies that die within k + 24 generations (the committor of a 24-generation horizon
beyond the true death time); "typical" = (k + 24)·P(D). P(D) used: 5.4228·10⁻⁵ (D45) and 1.1697·10⁻⁶ (the first
two D63 runs; all ten give 1.1737·10⁻⁶, which would lower the 63-cell rows by 0.003).

- Their curve L(k) is reproduced at every k at both sizes: within 1.3 of their errors everywhere except k = 4 at
  63 cells (2.0; 0.8 once their P(D), ln τ = 13.71, is replaced by mine) and their second run's k = 20 at 63 cells
  (1.14 ± 0.24 against my 1.82 ± 0.16: 2.4 combined errors; the statistic is a mean carried by a few deaths, and
  bootstrap errors are optimistic there). At k = 2 and 3, where they give no errors, mine differ by +0.02, +0.01
  and −0.06, −0.06, the difference of the two P(D). "One code" is now two.
- L(2) − L(10) = 6.089 ± 0.011 (45 cells) and 6.41 ± 0.02 (63 cells); theirs 6.10 ± 0.05 and 6.33 ± 0.12. The last ten
  generations cost 0.32 ± 0.02 more at 63 cells than at 45, of the 3.84 by which ln τ differs: 92% of the size
  dependence is in the state ten generations before the death. Their sentence stands, and the small difference is
  now fourteen times its error rather than 1.8.
- **What "decided" depends on.** (a) Their statistic asks for death at *exactly* step k; the copies of a state 6–10
  generations before a death die mostly at other steps (k = 8, 45 cells: 0.8% at step 8, 6.3% earlier, 2.1% later
  within 24), so L(k) mixes loss of doom with loss of timing. With a window (W) the excess risk is still 0.56 ± 0.03
  at k = 20 and 0.17 ± 0.03 at k = 24 at 45 cells, and 2.14 ± 0.16 at k = 24 and 0.33 ± 0.19 at k = 30 at 63 cells: the
  reach is about 24 generations at 45 cells and about 30 at 63, longer than L says (0.05 and 0.40 at k = 24), and it
  grows with the face. (b) Both are means over deaths, and both are carried by a minority: at k = 10 two thirds
  (45 cells) and three quarters (63) of the deaths have **no** copy dying at step 10, and only 12% and 10% have
  q ≥ 0.1. The median death becomes more likely than not between 4 and 5 generations before it happens, and has
  q < 0.1 until 6–7 generations before, at both sizes. (c) Slightly negative values at k ≥ 30 (W(40) = −0.08 ± 0.01)
  are selection, not noise: a state 40 generations before a death has by construction survived 40 generations.
- The face's population alone: the relative entropy of its law at lag k before a death against the typical law is
  3.2, 1.65, 0.81, 0.38, 0.17, 0.035, 0.007 nats at lags 4, 6, 8, 10, 12, 16, 20 (45 cells; 400,000 deaths) and 6.3,
  3.7, 2.0, 0.98, 0.46, 0.09, 0.017 (63 cells; 161,407 deaths): a tenth to a quarter of L(k) at k = 8–10 (a relative
  entropy against a collision information, so the comparison is rough), nothing beyond 20.

**Where the warning sits: transplants [measured].** Share L′/L of the death's enrichment that survives when only
some layers of the dying hull are put into other living hulls (fresh coins; exactly step k):

| k | 4 | 6 | 8 | 10 | 13 | 16 | 20 |
|---|---|---|---|---|---|---|---|
| 45 cells: the face alone | 0.58 | 0.54 | 0.49 | 0.35 | 0.14 | −0.04 | (L = 0.28) |
| face and layer 1 | 0.64 | 0.63 | 0.65 | 0.60 | 0.46 | 0.36 | 0.19 |
| the four layers (198 cells) | 0.86 | 0.82 | 0.86 | 0.86 | 0.80 | 0.73 | 0.57 |
| 63 cells: the face alone | 0.73 | 0.73 | 0.72 | 0.67 | 0.56 | 0.41 | 0.15 |
| face and layer 1 | 0.76 | 0.78 | 0.79 | 0.78 | 0.71 | 0.69 | 0.19 |
| the four layers (276 cells) | 0.91 | 0.91 | 0.93 | 0.93 | 0.91 | 0.89 | 0.65 |

(Errors of L′: 0.01–0.03 at 45 cells; 0.01–0.14 at 63 cells for k ≤ 16, 0.2–0.3 at k = 20.) Theirs: the face 37–57%
(45 cells), 64–73% (63 cells; 0.72, 0.66, 0.58, 0.26 at k = 8, 10, 13, 16); four layers 83–93%. Reproduced, except
that at 45 cells the face's share is not a range but a decline to zero: at 13 generations before a death the face's
own configuration holds a seventh of the warning, at 16 none, while the four layers together still hold 0.73.

**Verdicts.** Claim 2 stands with rewording: the warning is in the state of the real layers (and not in the coins:
section 4); of it the face's own configuration is about half at 45 cells and three quarters at 63 during the last
8–10 generations, and little or nothing earlier. Claim 3 stands with rewording: the numbers are right and are now
made by two codes; "decided over 15 to 25 generations" is the reach of the *mean* enrichment at exactly step k; by a
window it is 24 (45 cells) to 30 (63 cells) generations and grows with the face; the typical death is foretold
(q ≥ 0.1) only 6–7 generations ahead and decided (q ≥ 1/2) 4–5 ahead.

## 6. Claim 4: the leverage of the coin law [measured]

`python3 research/audit/blastdeath/collect.py`. 45 cells; ln τ of the watched face, ± 1/√deaths; Δ against the chain
(9.8223 ± 0.0005).

**The core N (27 cells; every other face keeps three real layers; rows `LA_*`, `LS_*`):**

| every coin of N at bias | 0 (dead) | 0.02 | 0.2 | 0.4157 | 0.5 | 0.8 | 1 (alive) | gump's −0.10 | −0.05 | +0.05 | +0.10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ln τ, mine (± 0.0025; shifts ± 0.0014) | 9.7000 | 9.7154 | 9.7802 | 9.8230 | 9.8281 | 9.8389 | 9.8185 | 9.8067 | 9.8153 | 9.8272 | 9.8342 |
| Δ | −0.122 | −0.107 | −0.042 | +0.001 | +0.006 | +0.017 | −0.004 | −0.016 | −0.007 | +0.005 | +0.012 |
| `ffs2` (± 0.013) | 9.698 | 9.726 | 9.768 | | 9.837 | (0.7: 9.827; 0.9: 9.820) | 9.806 | | | | |
| `ref-price` (± 0.010) | 9.711 | | 9.775 | 9.838 | | 9.843 | 9.818 | | | | |

The largest change is the dead core's, **−0.122 ± 0.002**; "at most 0.13" stands, and the three codes agree (largest
difference 1.5 s.e., at 0.4157). With the cells of N constant the chain has no randomness after the soup; the guard
on every real cell (`FD_GUARDALL=1`) caught 3 hulls in a cycle (dead) and 0 (alive) in 3·10⁹ hull-generations.
Local slope +0.134 ± 0.009 per unit of bias (section 4.2).

**63 cells (N = 96 cells; `LA63_*`, `LS63_*`; 9·10⁷ generations each):** dead core 13.3312 ± 0.0037, alive
13.3121 ± 0.0036, against the chain's 13.6554 ± 0.0014: **−0.324 ± 0.004 and −0.343 ± 0.004** (one hull caught in a
cycle with the dead core, none with the alive one). `ffs2`: 13.382 ± 0.046 and 13.377 ± 0.046; `ref-price`:
13.337 ± 0.017 and 13.309 ± 0.028. REPORT.md's "the extreme cores cost 0.23–0.28 at 63 cells" is `ffs2`'s pair and
is low; with the two tighter codes it is 0.32–0.34. Local slope d ln τ/dδ = +0.165 ± 0.030 (0.134 ± 0.009 at 45 cells).

**Other floors (45 cells):**

| floor | cells of N | gump's density | 0 (dead) | 0.2 | 0.4157 | 0.5 | 0.8 | 1 (alive) |
|---|---|---|---|---|---|---|---|---|
| core of all eight four-layer skins (`LB_*`) | 6 | 9.8230 | 9.8256 | | | 9.8191 | | **9.7258 ± 0.0024** |
| N of the claim (`LA_*`) | 27 | 9.8223 | 9.7000 | 9.7802 | 9.8230 | 9.8281 | 9.8389 | 9.8185 |
| two real layers under the other faces (`LW2_*`) | 78 | 9.842 ± 0.004 | other faces die at once (16.4·10⁶ lives under 200 generations) | | | | | 8.660 ± 0.002 |
| one real layer under them (`LW1_*`) | 168 | 9.869 ± 0.004 | the same (52·10⁶) | | | | | 8.001 ± 0.001 |
| every cell under the watched face's four layers, watched face only (`LW_*`) | 312 | 9.8627 ± 0.0025 | **no living chain** | 7.371 (52,808 frozen faces replaced) | 9.7879 ± 0.0024 | 9.8173 ± 0.0025 | 9.0219 ± 0.0017 | **7.2456 ± 0.0013** |

- The literal floor's leverage: −2.58 (alive), −2.45 (0.2), −0.80 (0.8), −0.03 (0.4157), −0.005 (fair), +0.04
  (gump's density, cell class by cell class). `ref-price`: 7.245 ± 0.004 (alive), 9.005 ± 0.009 (0.8; mine differs by
  1.8 s.e.), 9.793 ± 0.013 (0.4157), 7.59 (0.2, "an upper bound"). "2 to 4 nats" stands for the alive and 0.2 floors.
- Dead literal floor (1·10⁶ generations, seed 4632): of 381,797 lives 195,489 ended by the face's death before age
  200, 778 after it (all before age 1,000), 185,530 were caught with every real cell in a cycle of period dividing
  840 or 792, and the 3.1·10⁸ hull-generations at ages over 1,000 contain no death: the four layers over a dead floor
  freeze or cycle, as their referee found. A lifetime is not defined; I did not reproduce the referee's "3–4.6".
- Not monotone in the core's size: six cells held alive cost 0.097 ± 0.004, twenty-seven cost 0.004 ± 0.003 (not in
  their report).
- A fair coin in place of gump's density moves ln τ by −0.004 ± 0.004 (6 cells), +0.006 ± 0.003 (27 cells) and
  −0.045 ± 0.004 (312 cells, against gump's density cell class by cell class).

**Verdict.** Stands at 45 cells, in the reading fixed by the session's own referee ("core" = the 27 cells that leave
three real layers under every other face); at 63 cells the extreme cores cost 0.32–0.34, not 0.23–0.28. Read as "everything under the four layers", the first half is false and the second
half ("2 to 4 nats") is the true statement, as REPORT.md now says.

## 7. Claim 5: the obstruction to coin tilts [proved; read]

Statement (`ffs/README.md`, "Importance sampling over the coins"): X₀ from the stationary law, coins C independent
Bernoulli(p_i) under P; Q the same with biases q_is fixed in advance; W = dP/dQ(C); D an event. Then
E_Q[(W 1_D)²] = E_P[W 1_D] = P(D)·E_P[W | D] ≥ P(D)·exp(E_P[ln W | D]) (Jensen), and
E_P[ln W | D] = Σ [p′ ln(p/q) + (1 − p′) ln((1 − p)/(1 − q))] = Σ [D(p′‖q) − D(p′‖p)] ≥ −D_prod, so one sample's
relative variance is at least e^{−D_prod}/P(D) − 1 against 1/P(D) − 1 for q = p.

- **Correct.** Each step was checked: the change of measure; Jensen; the identity
  D(p′‖q) − D(p′‖p) = p′ ln(p/q) + (1 − p′) ln((1 − p)/(1 − q)); linearity (only the conditioned marginals enter, so
  no assumption on the conditioned joint law is needed); samples sharing X₀ have covariance Var(P(D | X₀)) ≥ 0.
- **What it means.** It bounds the gain of the one-sample estimator W·1_D for a **product** law of the coins fixed in
  advance, with D_prod computed for the same event and the same set of coins (generations counted back from the
  event). For a state-independent law with correlated coins the same argument gives e^{D(P_D^C‖P)} [also in their
  README, also correct], and D(P_D^C‖P) ≥ D_prod, so "no state-independent coin tilt gains more than e^{D_prod}" is
  too strong by the word "tilt" unless it means a product law. Feedback laws (biases depending on the state) are
  not covered, as they say. Their remark that the bound "is attained only by a law whose coins are conditionally
  independent given D" is not proved and not needed.
- **Inputs, updated [measured].** D_prod = 1.8·10⁻⁴ nats for a death at 45 cells (lags 1–24; 1.9·10⁻⁴ for 1–64):
  the best product tilt is q = p′ (shifts ≤ 0.3 percentage points) and gains at most e^{0.0002} = 1.0002 (theirs:
  "at most 1.01"); at 63 cells D_prod < 4·10⁻⁴ at two errors, gain ≤ 1.0004 (theirs: 1.05). Any open-loop law over
  the last 24 generations: χ² < 0.03, gain ≤ 1.03 (theirs: about 1.3). Their sentence "a cross-entropy search converges to q = p′ = p: no tilt" should
  read q = p′ ≠ p, with nothing to gain.
- Not checked: their tilted runs (`isd.c`), `ffs2` A6.

## 8. Proposed wording for the ledger

- **[measured; level A: three codes, this one outside]** On the skin chain with four real layers, the coins under
  a face carry almost nothing of its death: the conditioned coin means deviate from the bias by at most 0.3
  percentage points (the nine coins of depth 4, three generations before: −0.21 ± 0.01; at 63 cells −0.15 ± 0.02),
  D_prod = (1.81 ± 0.04)·10⁻⁴ nats at 45 cells (4.1·10⁶ deaths) against a price of 9.82, (2.5 ± 0.6)·10⁻⁴ at 63 cells
  (5.4·10⁵ deaths); pair correlations add −0.0005 ± 0.0008; the death's whole coin
  sequence imposed on other states kills as often as fresh coins (1.009 ± 0.009). `REVIEW-blast-facedeath.md` §4.
- **[proved here; checked numerically; level B]** The summed deviation of the coins before a death equals minus the
  derivative of ln τ in the coins' bias: −0.126 ± 0.026 (coins, 24 lags) against −0.134 ± 0.009 (lifetimes). §4.2.
- **[measured; level A]** The state warns: L(k) of the session reproduced at every k (45 cells: 9.80, 8.96, 6.88,
  4.98, 3.72, 2.23, 1.04, 0.28 at k = 2, 4, 6, 8, 10, 13, 16, 20; 63 cells: 13.63 … 1.82). The enrichment's reach is
  24–30 generations by a window; the median death is decided 4–5 generations ahead. The face's own configuration
  holds half (45 cells) to three quarters (63) of the warning in the last 8–10 generations and none 16–20 before.
  §5.
- **[measured; level A: three codes]** The coin law of the 27-cell core moves ln τ by at most 0.122 ± 0.002 at
  45 cells (dead core); at 63 cells (96 cells) the dead and the alive core cost 0.324 ± 0.004 and 0.343 ± 0.004;
  with all 312 cells under the 45-cell face's four layers alive, 2.58; dead, the four layers freeze. §6.
- **[proved by the session; proof read; level B]** No product law of the coins fixed in advance gains more than
  e^{D_prod} = 1.0002 in importance sampling of a death at 45 cells; no open-loop law more than 1 + χ² ≤ 1.03. §7.

## 9. Not checked

- 84 and 108 cells; skins of 5 and 6 layers; wrapped faces (`ffsw`); their splitting and RESTART lifetimes.
- Their coin statistics other than the means: the "pushes" H, pivotal and harmful coins, `own_lagJ` / `own_dD`
  replays (own coins except one lag or depth fresh). Their flips ("one flipped cell changes the death probability by
  about half"), the regressions on populations and features, q(L), the largest one-generation drop inside a death.
- Three-coin and higher correlations of the coins are bounded only through the coins-alone test (χ² < 0.03), and that
  test was run for k = 8, 16, 24 at 45 cells only; at 63 cells it has no power (30 deaths in 2.6·10⁷ trials).
  The pair test is a sum over all pairs; a few strongly correlated pairs worth less than 0.002 nats in all would pass.
- The score identity was checked for the common shift only, not depth by depth; at 63 cells it has no power.
- At 63 cells only the dead and alive cores and the shifts ±0.10 were run; no other floor, no other bias.
- The transplants put layers into hulls whose other cells are typical; a transplant of everything *but* the face was
  not made. q uses a horizon of 24 generations past the death time; no other horizon was tried.
- The dead literal floor: cycles of periods not dividing 840 or 792 are not caught by my guard (they show as old
  hulls without deaths); no lifetime is quoted for it.
- `ffs`'s lane selection was read from one line of `trig.c`, not demonstrated by running it.
- Their code was not run. Their tables in `ffs/data/` and `ffs2/data/` were not recomputed from their raw outputs.

## 10. Reproduce

```sh
python3 research/audit/blastdeath/validate_fd.py                      # fd.c against reference/oracle.py, 1 minute
sh research/audit/blastdeath/run.sh all | xargs -P 4 -L 1 sh research/audit/blastdeath/run.sh    # every run, 8 core-hours
#   one run:  sh research/audit/blastdeath/run.sh TAG R DW DO BIAS SEED GENS [FD_...=...]      (adds a line to rows.txt)
S=research/scratch/audit_death; A=research/audit/blastdeath
python3 $A/collect.py                                                 # every ln tau (sections 2, 4.2, 6)
python3 $A/anat.py $S/D45_s450[1-4].sum --lags 24 --dump $S/D45_s4501.dump $S/D45_s4502.dump   # 4.1, 4.3, 5 (populations)
python3 $A/anat.py $S/D63_s63*.sum --lags 24 --dump $S/D63_s630[123].dump                      # 4.5
python3 $A/anat.py $S/F45_s4511.sum; python3 $A/anat.py $S/F63_s6311.sum                       # 4.4
python3 $A/rep.py $S/C45_s4531.rep 5.4228e-5                          # 4.3, a death's coins on other states
python3 $A/rep.py $S/R45_s4521.rep 5.4228e-5; python3 $A/rep.py $S/R63_s6321.rep 1.1697e-6     # 5 (and 63-cell falls)
python3 $A/rep.py $S/RF45_s4522.rep 5.4228e-5                         # 4.4, 5: falls at 45 cells
```

The outputs of these commands as made for this review are in `research/audit/blastdeath/out/`. Headline rows:
D45 (seeds 4501–4504, 4·10⁷ generations each, `FD_K=64`), C45 (seed 4531), R45 (4521), LA_b0 (4610), LS_* (4641–4644).
