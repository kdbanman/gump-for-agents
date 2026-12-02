# Why a face dies at the rate it does: report of the night of 2026-11-18

For Kirby, from the session in charge of the blast. Everything is under `research/blast/`; each agent's directory
has a README with the command for every number, and `research/blast/README.md` is the index. Labels as in the
notebook: **[proved]**, **[measured]**, **[conjectured]**. "Refereed" means a second agent rebuilt the result with
its own code from the oracle; every finding below says whether that happened. The budget, not the clock, ended the
night: the Fable window filled at 30 to 45 points an hour with eight to ten agents, so the work ran from 03:10 to
about 06:25 UTC, not to 10:45. This report was itself refereed against its sources (`ref-report/REVIEW.md`) and
corrected.

## The short version

**A face does not thin out and die. A wrapped face dies of too much life, and a rimmed face cannot.**

- **A wrapped face (a wide torus or a tube) busts.** From an ordinary generation it over-fills in one step, to
  three quarters full (33 → 48.8 of 63 cells), together with the layers beneath it. Then four in five of its live
  cells have six or more live neighbours and die, almost nothing is born, and one generation later about 11
  scattered cells are left over layers that have crashed with them. Usually the fragments rebuild the face; about
  one time in 130 at 63 cells (one in 1,100 at 84, the outside audit's count) none of them is large enough, and
  the face is empty five to seven generations after it was normal. The crash is everywhere on the face at once:
  no hole, no front, no band in it. What it leaves is a dozen cells in clumps, and the order in which those go is
  patterned in space in about half the deaths (the audit's correction to this report's first wording). Nearly
  every death of a wrapped face goes this way.
- **A hull face fades instead.** Its rim cells have 7 neighbours inside the vessel where an interior cell has 9, so
  they are rarely overcrowded; the face lives through an over-full generation and is back to normal one generation
  later. It dies by a lopsided fade of about ten generations (of the cells that die in it, 58% starve and 42% are
  overcrowded: a tilt towards starvation, not pure starvation).
- **This is the rule and the lattice, not the chaos.** A one-layer surrogate with coins in place of the chaos,
  solved exactly, has the same two exits with the same dependence on shape; so has gump's 2D relative.

That is the mechanism in plain words, and it is why the differences between shapes "are not in the living state":
the living states are the same and the exits differ. It is **not** a derivation of 0.2087 or of 0.231, and there
is no formula yet. The 135-cell hull face is **not decided**: a forecast of 29.22 ± 0.02 (conditional on a
four-point straight line) and a first measurement on a coin-driven surrogate (between 29.26 ± 0.06 and 29.34,
depending on how the surrogate's own offset from gump continues) agree within about one error, and "the wrapped
price takes over" (29.163) is 1.5 to 3 errors below each.

**What the second phase added (the same day from 11:00 UTC; three solvers and one referee; details in the next
section).**

- **Boom and bust is confirmed on gump itself by another session's code**: four generations before death a
  wrapped face is at 0.72 to 0.75 of full on four faces (the launch level here: 0.738), and hull faces show no
  such generation. Forecast first; held.
- **The lifetime price is not the cost of a hole in the living state.** That was the PI's idea; it failed at
  every size reached (refereed).
- **The two prices are probably not both asymptotic [conjectured, from three measured facts].** Alive, the
  interior of a hull face is a wrapped face from two rows in (refereed). No row of a corner-free rimmed strip
  costs more than a wrapped row at the same loop (two codes agree). And the hull's 0.231 is a marginal price, a
  second difference, which sits above the average price for as long as the average is still rising with size;
  closed faces show the same. At what size the hull's marginal price comes down is not known.
- **The 120-cell tube is 24.5086 ± 0.0169, below every forecast, this report's included.** A tube's line bends
  (0.2023, 0.2013, 0.1957 per cell from 84 to 120 cells) and the night's fitted tube law is refuted.
  **Corrected 2026-11-24 (the lead's notebook entry of 2026-11-20, from the card session's own correction; read,
  not recomputed here): the drop is not confirmed.** The card session's CPU code reads 24.594 ± 0.040 at 120
  cells, on the straight line through 84 to 108 cells and on this report's forecasts (24.56 ± 0.03, 24.60 ± 0.07).
  The 126- and 132-cell tubes read 25.757 ± 0.032 and 26.906 ± 0.058 (one code), above this report's forecasts
  for them (25.66 ± 0.06, 26.78 ± 0.13). "Below every forecast" and "the night's fitted tube law is refuted" are
  withdrawn until the card's longer chain reports; what survives is a gentle fall of the slope (0.1979 ± 0.0011
  from 108 cells up, with the two 120-cell values pooled). Seeds at 126 cells scatter more than counting allows,
  which nobody understands yet.
- **The 135-cell hull face is still not decided.** A second sampler (gump on the whole hull, coin replacements at
  a low rate deep under the watched face) is exact at zero noise and matches brute force at 45 and 63 cells. Its
  blind test at 108 cells reads 23.422 ± 0.025, 23.228 ± 0.119 and 23.368 ± 0.065 at noise rates 1/16, 1/32, 1/64
  against gump's 23.3392; with every replication weighted equally that is +0.009 ± 0.044 from gump. One
  replication's rate is long-tailed there, so those errors understate, and the +0.083 at 1/16 is most likely a
  tail the sample did not meet, not a property of gump. The lead's independent rebuild confirms the chain and
  the sampler and reaches the same reading. The sampler never moves the initial state, and that is what stops it
  at 108 cells; it does not reach the 135-cell face. The extrapolations stand at 29.20 to 29.22 ± 0.03, against
  29.230 and 29.163.
- **Noise under a face lengthens its life, and only the near layers matter** (63 cells, coins at rate 1/4 from
  depth d down; two codes, this session's and the lead's rebuild, agreeing row by row): pooled, +0.003, +0.023,
  +0.040, +0.112, +0.315, +0.670 in ln τ for d = 6 … 1 (each ± 0.008 to 0.011). The two layers a face cell touches
  carry five sixths of it. Why fair coins lengthen a life is not settled; the control (coins at the replaced
  layer's own density) was run on 2026-11-24 (below), and coins of low density, or coins that copy the layer,
  shorten it.
- New small facts: thin strips and narrow tubes are cut across by firewalls before a face dies; a tetrahedron of
  gump has no steady state (its corners are shaved off); the 18-cell hull face lives 4.855 ± 0.015 and is too
  small to belong to the family.

**What the last-day blast added (2026-11-24; details in the entry at the end of this report).**

- **Lean: the first theorems about a lifetime, and the catalogue's laws for every N, checked by the kernel and
  refereed.** On the one-layer dice surrogate (private coins under each cell, not gump's shared ones): the 9-cell
  hull triangle's ln τ lies in (2.4837157463, 2.4837157464), with four more 9-cell faces; both exits at 9 cells;
  ln τ < 2.2165·A on every hull face and < 1.9228·A on every wrapped face; the quasi-stationary law is
  unique on every wrapped face (one price per orientation) and on every hull face. In core Lean: the
  tape theorem, the gun's line, the clock from a single cell (exact period 4N + 2, on its cycle exactly from
  generation N − 2 for N ≥ 6), nine signals, the unzip and call laws, the readers, the beam, the divider. Not proved: the
  limit of the price per cell and any lower bound (one for one-row faces came on 2026-12-02, below).
- **Open problem 9 (r), why coins lengthen a face's life** (63 cells; two codes agree within 2σ on every number). Coins at
  each replaced layer's own mean density keep +0.53 of the fair coins' +0.65 to +0.68 at d = 1; coins that copy
  the layer's current state shorten the life (−0.43 to −0.45, −0.17 to −0.18); the gain vanishes at a coin bias of 0.19–0.20. The
  proposed mechanism (lives ordered by the support's density under a low face, the layer leading the face) does
  not survive the referee. One code, unrefereed: the equivalent coin bias is not a constant (0.16 to 0.385 by
  replacement and size); with every cell not on a face a fresh coin every generation, 0.385 gives gump's life at
  45 and 63 cells but not at 84 (−0.165 ± 0.043), and there the face dies differently. **A skin four layers
  thick nearly decides a hull face's rate**: with every cell from depth 4 down a fresh coin at gump's own density every generation,
  the 45- and 63-cell faces die at gump's rate (+0.004 ± 0.007, +0.016 ± 0.012; a second code: +0.007 ± 0.004,
  +0.013 ± 0.018) and in gump's way to within 1% (death from one cell the same; dips 0.2–0.5% more frequent and as
  much less deadly); with three real layers they live 0.17 and 0.30 longer. **Corrected and extended on 2026-12-02
  [measured]:** on hull faces four layers leave a small excess, about +0.02 at 63 cells (+0.0216 ± 0.0056 over five
  codes, 3.9σ), and are consistent with gump within 0.04 at 84 cells (brute force −0.011 ± 0.037; a second code
  +0.030 ± 0.015); on wrapped faces four layers are not enough (+0.067 ± 0.009 at 63 cells, +0.122 ± 0.022 at 84) and
  five are.

**What the blast of 2026-12-02 added (details in the entry at the end of this report).**

- **The first lower bound on a lifetime, for rows of cells [proved: on paper and refereed (`ref-b2`), and checked by
  Lean's kernel, refereed (`ref-rowlife`)].** Gump's own rule on a ring of L cells along a line, or on a
  kagome row over shared coins, with fresh coins beneath at density about 0.93 or more (0.96 on the row), lives exponentially long in
  L: ln τ ≥ L·ln(1/(2ε)) − O(ln L) (0.916 per cell at the threshold ε = 1/5 of the line). Not for any face with six
  in-layer neighbours per cell, and not at gump's densities, where these rows die in O(1) generations; for tubes of
  the surrogate only a reduction to a finite game, which no exactly solvable block satisfies at any density scanned.
  In Lean the theorems are for rational densities only, and the kagome row holds the third face of each cube in its
  layer dead, which gump's rule would make alive in most generations at these densities (`ref-rowlife`, D1, D2).
- **How a hull face dies, on the four-layer skin chain [measured; unrefereed]: not by its noise.** The coins that
  enter before a fall or a death are ordinary coins (two codes; by one of them, at most about 3·10⁻⁴ nats per face
  cell against the 0.21 a death costs per cell), and a fall's own coins replayed on other living states do nothing. The warning is in
  the face's own configuration: a death is decided over 15 to 25 generations, the size dependence is already in the
  state ten generations before death, and the four real layers (the face and the three under it) carry 83–93% of the
  warning (one code). So no product tilt of the coins chosen without looking at the state can speed up the sampling
  by more than a few per cent, and no open-loop coin law by more than about 1.3 [bound proved, inputs measured].
  Setting the hull's core (the cells four or more layers under the watched face and three or more under every other
  face: 5% of the hull's cells at 45 cells, 17% at 84) dead, full or random moves ln τ by at most 0.13 at 45 cells (two
  codes, `ffs2` and `ref-price`); with every cell under the watched face's four layers dead instead, the four layers
  settle into a cycle within about a hundred generations and ln τ moves by 2–4 (`ref-price`). That a face's death
  rate is the escape rate of a deterministic chaotic transient is conjectured.

## Second phase (after the usage reset at 11:00 UTC): additions, newest last

*(The night's report follows unchanged below. What is added here is dated; forecasts for this phase are block 5
of `PREDICTIONS.md`.)*

**11:18 UTC. The card's own recorder sees the over-full generation on gump itself, at the same level, and none on
hull faces [measured by the GTX 1080 session's study, `research/dying2/` on `claude/gpu-local-1080`; read by the PI
after a forecast, block 5b, both parts held].** That study (another code, another machine, 2,500–8,000 natural
deaths per face) tabulates the dying face's population by lag before death. It reports means and medians and does
not mention an over-full face; its quantiles show it. Four generations before death the 90th percentile of the
dying face's population is 1.44, 1.43, 1.43, 1.39 of the living mean on the 63-cell torus, the 84-cell torus and
the 84- and 96-cell tubes, where the living 90th percentile is 1.15–1.20 and the dying median is 0.18–0.34. In
cells that is 47.0 of 63, 62.0 of 84, 62.0 of 84, 69.0 of 96: **0.746, 0.738, 0.738, 0.719 of the face, the launch
level of item 1 below (0.738)**. On the hull faces of 63 and 84 cells the dying face's 95th percentile never
exceeds the living one at any lag from 1 to 12 (1.25 and 1.23 of the mean at most). Reproduce:
`git show origin/claude/gpu-local-1080:research/dying2/data/2_4_14_lags.csv` (columns lag, mean, quantiles; likewise
`1_4_21`, `1_12_28`, `1_17_32`) and `…/research/dying2/hull/data/R13_death_timecourse.csv`. Not checked: nothing
was recomputed from that study's records, which are on the owner's machine. The same study finds that once k
cells are left the chance of death does not depend on the face (0.85, 0.63, 0.42 at k = 1, 2, 3 on four wrapped
faces; 0.77, 0.50, 0.30 on hull faces of 63 and 84 cells), so on gump too the lifetimes differ in how often a face
gets down to a few cells and not in what happens there.

### 12:28 UTC. The price of a hole is not the price of a face (`holes/`; a referee is at work on it)

The PI's idea was that the lifetime price is the cost of emptiness in the living state: −ln P(a region of a living
face is empty at an instant) = c·(cells) + (edge terms), with c = 0.2087, so that the hull's 0.231 could be looked
for in the living state of a large hull face. Forecast frozen first (`PREDICTIONS.md`, block 5). It failed.

- **[measured] A hole costs about 0.26 per cell.** On a 12 × 12 × 8 torus, mixed second differences of −ln P over
  rhombi of a × b unit cells (free of anything that depends on a alone or b alone) are 0.254 to 0.265 per cell
  wherever the short side is 2.5 unit cells or more, flat, from 6.3·10⁹ replica-generations. The smallest follows
  from the table that was already on file: (12.128 − 2·8.793 + 6.254)/3 = 0.265. Closed tori of the same shapes,
  same stepper, give 0.215 ± 0.003 at (3.5, 3.5). Reproduce: `python3 research/blast/holes/ana.py torus
  research/blast/holes/data/slab12_s101.txt`. Not reached: any hole wider than 4 unit cells, so "a wide hole comes
  back to 0.2087" is not excluded; an emptied patch is retaken from its edge at a quarter of a unit per generation.
- **[measured] The interior of a hull face is a wrapped face.** In a hull of radius 29 (360-cell faces), patches of
  12 to 27 cells two or more rows from every rim have the torus's −ln P within 0.002; one row in, a 27-cell patch
  is 0.010 dearer. (`sh research/blast/holes/finalize.sh`.)
- **[measured] The living state has no rim surplus.** A patch on the rim is likelier to be empty (27 cells: by
  0.98 in the logarithm on a rim, 3.21 in a corner), and further rows against the rim cost what the torus's cost.
  The 0.022 per cell between the two lifetime prices is not in the living state's cost of emptiness.
- **[measured] A patch empties by a boom and bust of its own, deeper than a dying face's.** 71% of the emptyings
  of a 27-cell interior patch contain a one-generation fall of half its cells, launched from 0.805 full (a dying
  wrapped face: 0.738) with the layer beneath at 0.67. In corners 23%: corners fade.
- **[measured] A new anchor: the 18-cell hull face, ln τ = 4.855 ± 0.015.** The hull's second differences per cell
  are then 0.355, 0.266, 0.231, 0.230 at sides 4 to 7.

What it changes. (1) [conjectured, the PI's argument] The two prices cannot both be asymptotic. A hull face's
interior is a wrapped face, so a large hull face can die the wrapped way inside while a rim zone of fixed width
dies in step, at a cost proportional to the rim: ln τ_hull ≤ 0.2087·A + (a term linear in the side) for large
faces. The hull's 0.231 is therefore the price of faces that are all rim zone, and the open question is where it
comes down, not whether. (2) The agent's "rows formula" (a price per cell by depth in rows from the nearest rim)
makes the triangle's second difference 3·c_⌊k/3⌋, the same for three consecutive sides. If that reading is right
from side 6 up, **the 135-cell face repeats 0.231 by construction (29.230) whatever deeper rows cost, and cannot
decide the question it was meant to decide; the 165-cell face is the first that can** (35.746 if rows three deep
cost 0.2087, 35.812 if 0.231). The 18-cell face breaks the rows formula at sides 4 and 5, where the corners
overlap. The rival reading puts the surplus in the corners. Triangles cannot separate the two.
**Correction, 12:32 UTC:** when I wrote the sentence above and block 6 of the forecasts I had forgotten that `rim/`
timed exactly such faces last night (strips on a periodic prism, no corners; "What was found", item 6), and that
its numbers already speak against both readings. At a loop of 3 units a row costs the same whether it is the
third, fourth or fifth from a rim (1.525, 1.558, 1.557 per row of 9 cells), so there is no price by depth; and a
strip of 48 to 75 cells shows the hull's excess with no corner anywhere, so corners are not needed. What a strip
has instead is two prices that depend on its loop L: added width costs 0.172, 0.196, 0.2017 per cell at L = 3, 4,
5 (rising), added length 0.2455, 0.2308, 0.2177 at L 3→4, 4→5, 5→6 (falling). They can only meet between 0.202
and 0.218, and the wrapped 0.2087 is inside that; 0.231 is passed on the way down. Block 6 is therefore not blind
and item 1 is withdrawn. The new agent (`strips/`) is now asked to check `rim/`'s table with its own code and to
extend it one step in each direction (4 unit rows at L = 7, 5 unit rows at L = 6), with closed tubes of the same
girth as the control.
**Referee (12:43 UTC; `ref-hull/HOLES.md`, own code, `holes`' code not opened): no number broken, two readings
corrected.**
- The torus values are confirmed (five patch sizes within 1.8 errors; mixed differences 0.2637 ± 0.0005 and
  0.2586 ± 0.0014 against 0.2646 and 0.2595; the errors are honest by seed scatter). **But −ln P is not bulk +
  perimeter + corner at these sizes** (its pure second differences in one side are −0.018, −0.071, −0.103 at
  2, 3, 4 units, where that form gives zero), so the mixed difference is the cost of one more row on a strip 2 to
  4 units wide, not a bulk cost. What stands: at no size reached does a hole cost the lifetime price. What does
  not: "wide holes cost 0.26". The PI's hypothesis is unsupported, not refuted for wide holes.
- Hull interior, rim and corner patches: confirmed at radius 21 (interior minus torus +0.0004 ± 0.0003 and
  +0.0009 ± 0.0010; rim −0.985, corner −3.207).
- The 18-cell face: 4.8526 ± 0.0016 and 4.8570 ± 0.0013 from soups of 0.35 and 0.50, plateau confirmed. But 14.5%
  of its first deaths empty two or more faces at once (2.5% at 30 cells, 0.2% at 45) and the hull lives 16
  generations, about its relaxation time: counted per emptied face it is 4.693, and the rows formula's miss
  falls from 0.27 to 0.10. It is doubtful as a member of the family; fits that lean on it (the agent's price of
  0.223) lean on that.
- The two narrow-torus lifetimes that disagreed with the table on file are a difference of definition: the table
  sets aside face deaths that follow a transverse firewall (65% of deaths on the 2 × 8 torus, 13% on 3 × 6); the
  referee reproduces both ways of counting (9.472 ± 0.007 against the table's 9.4888; 8.464 against `holes`' 8.450).
  `holes`' "a hole is dearer than a closed torus by 0.044 at (3.5, 3.5)" stands (firewall shares 3% or less there);
  its entries for tori two units wide and for 3 × 6 do not.
- The bust statistics on the torus are confirmed to three digits.
Not checked by the referee: the fits, the reading of the extra 0.05, triangles and strips, the radius-29 run.

### 13:21 UTC. The 120-cell tube: below every forecast, and the bend goes on

**Read this entry with the correction of 2026-11-24 in the short version: the card's 120-cell value is not
reproduced by its second code (24.594 ± 0.040), and the statements below that rest on 24.5086 alone (the chord
0.1957, "refuted", the scores of the forecasts as missed) are withdrawn until the card's longer chain reports.**

The card's final value for the loop-12 tube of 120 cells is **24.5086 ± 0.0169** (eight seeds, 3,494 face deaths,
no firewalls; another session's measurement, read from its branch: `git show
origin/claude/gpu-local-1080:research/gpu-local/README.md`, "Chain 3"). The night's forecasts were all high: the
PI's 24.56 ± 0.03, `tube1d/`'s 24.563 ± 0.030 (its three forms spanned 24.53 to 24.61), the dice chain's 24.60 ±
0.07, the card's own 24.576 ± 0.020. Scores in `PREDICTIONS.md`. The chords are 0.2023 ± 0.0004, 0.2013 ± 0.0008,
0.1957 ± 0.0016 per cell from 84 to 120 cells: the last step bends by 2.7 errors of the second difference.
- [measured, the card's] A tube's price is not a constant at any length reached, and `tube1d/`'s saturating form
  with an asymptote of 0.2004 per cell is refuted: the local slope is already below it.
- [conjectured] Two readings, with forecasts for the card's next tubes (126 and 132 cells) frozen in block 7: a
  slow bend with a low fluctuation at 120 cells, or a second way to die whose rate hardly falls with length (a
  local death that spreads along the tube) taking over. The second would make the tube's lifetime stop growing
  with its area, as the lead's open question (l) asks.
- [measured, `rim/`; the comparison is the PI's] A rimmed strip of loop L is a tube of girth L with two ends, and
  its rows cost 0.172, 0.196, 0.2017 per cell at L = 3, 4, 5 with no bend from 4 to 7 rows: less than closed tubes
  of the same girth pay at 54 to 108 cells (0.2072 falling to 0.2057 at loop² 16). If a row's price belongs to the
  girth alone, closed tubes should bend down towards the strip's values (about 0.185 at loop² 12). Not tested;
  `strips/` is measuring closed tubes and strips with one code.
Not checked: nothing of the card's was recomputed here.

### 14:00 UTC. Corner-free strips, checked and extended: no row of a rimmed face costs more than a wrapped row (`strips/`; unrefereed, but itself an independent check of `rim/`)

`strips/` rebuilt `rim/`'s prism with its own code (oracle-exact on ten vessels; octahedron anchors 6.8046 ±
0.0018 and 9.8219 ± 0.0018) and took the table one step further each way. Reproduce every number:
`sh research/blast/strips/collect.sh`.

- **[measured] `rim/`'s nine lifetimes stand** (all within 0.02 but one at +0.038 ± 0.022; χ² 19 on 9). One number
  derived from them does not: the mixed second difference at 4→5 rows, L 4→5 is 0.2486 ± 0.0043, not 0.2262 ±
  0.0078 (the two pooled: 0.2436 ± 0.0037). The night's sentence "0.6 errors from the hull's 0.2307" is withdrawn;
  it is above it.
- **[measured] Thin strips are cut across by firewalls before a face dies**, and that, not the faces, bends their
  lifetimes: 4 rows: 0.2%, 3%, 33% of lives at L = 5, 6, 7; 3 rows: 86% at L = 6. With those lives set aside (the
  lead's booking) the 3-row strip's face lifetime keeps growing where all first deaths saturate at 10.2.
- **[measured] The two new points.** (4 rows, L = 7): 19.111 ± 0.024 with no firewall before (18.716 ± 0.020 by all
  first deaths). (5 rows, L = 6): 20.300 ± 0.022. The price of added length for 4 rows is 0.2450, 0.2301, 0.2210,
  0.2177 ± 0.0021 per cell at L 3→4 … 6→7: flattening near 0.217. The price of added width (4→5 rows) is 0.1702,
  0.1945, 0.2052, 0.2112 ± 0.0013 at L = 3 … 6: still rising, and past 0.2087.
- **[measured] A row of a rimmed strip costs no more than a row of a closed tube of the same girth**: strip minus
  tube, per cell, −0.03, −0.013 ± 0.001, −0.003 ± 0.001, +0.001 ± 0.003 at girth 3, 4, 5, 6. And a row costs the
  same two rows deep and three rows deep (0.1702 against 0.1716; 0.1945 against 0.1947 at L = 3, 4). **No row
  carries a surplus of 0.02.**
- **[proved, algebra] The hull's kind of number is a marginal price.** If ln τ = a(L) + w·3L·p(L), the mixed
  second difference is (L+1)·p(L+1) − L·p(L): the price of the cells added at the margin, above the average row
  price p for as long as p is still rising with size. In a strip a marginal price of 0.24 goes with an average
  row price of 0.21 [measured]; closed faces show the same at girth 4 (0.2276 against 0.2070).
- **[measured, 2.4 errors] A caution of the size of the effect:** the 4-row strip is already thin at L = 5 (from 5
  to 6 rows the row price is 0.1994 ± 0.0023, not 0.2052), so the last width price and mixed difference are
  inflated by an unknown part.
- **[measured; cause from T2] A tetrahedron of gump has no steady state.** Its corners are shaved by the four
  opposite diagonal families (3.3 layers gone by generation 50, 8.0 by 12,800; the octahedron loses none) and its
  faces' hazard climbs with age. There is no tetrahedral face law to compare with.

What it means for the two prices [conjectured]. Three independent lines now say that 0.231 is not a second
asymptotic price: a hull face's interior is a wrapped face in the living state (`holes/`, refereed); no row of a
corner-free rimmed face costs more than a wrapped row (`rim/`, `strips/`); and a second difference is a marginal
price, which sits above the average while the average is still climbing, on closed faces too. What none of them
gives is the size at which the hull's marginal price comes down. The agents' forecasts for the 135-cell face
from this side are 29.20 ± 0.03 (`strips/`), 29.21 ± 0.03 (`holes/`), against 29.230 for "the second difference
repeats"; they are extrapolations and do not decide it. Not checked: second seeds for most long runs; the
thickness of the 4-row strip at L of 6 and more; nobody has rewritten `strips/`' stepper.

### 14:57 UTC. The noisy hull: a sampler with all eight faces real; its blind test at 108 cells is not clean (`noisy/`; unrefereed)

The chain: gump's rule on every cell of the hull, all eight faces real; after each generation the cells 6 or
more layers under the watched face and 3 or more under every other face are hit by darts that set a cell to a
fair coin, at a rate ε per cell and generation. ε = 0 is gump. The sampler is the night's subset simulation, over
the darts; it is exact for the chain at any ε > 0 [proved, standard]. The aim was to extrapolate in ε at the
target size and not in size.
- [measured] At zero noise the stepper is gump bit for bit (`python3 research/blast/noisy/validate.py 1200`), and
  brute force of the chain shows **no offset from gump at 45 and 63 cells at any ε up to 0.3** (63 cells: weighted
  mean +0.003 ± 0.004). The sampler against brute force at 63 cells: −0.024 ± 0.023, +0.019 ± 0.018, +0.003 ±
  0.018 at ε = 1/64, 1/16, 1/4. At 84 cells, ε = 1/16: 18.173 ± 0.029, which is +0.032 ± 0.029 above gump.
- [measured, interim] **108 cells, blind (gump: 23.3392 ± 0.0099).** With about a third of the planned
  replications: 23.433 ± 0.052 at ε = 1/16 (96 replications), 23.49 ± 0.09 at 1/32 (19), 23.39 ± 0.09 at 1/64
  (about 150, scatter 1.0 per replication). Weighted mean **+0.093 ± 0.044 above gump**; the line's intercept at
  ε = 0 is +0.05 ± 0.13. Reproduce: `python3 research/blast/noisy/fit.py` on the rows in
  `research/blast/noisy/data/runs/`.
- What that says: the offset from gump grows with the face (+0.008 ± 0.009, +0.032 ± 0.029, +0.09 ± 0.04 at 63, 84,
  108 cells) as the night's dice chain's did, and at small ε, where the chain is nearest to gump, the sampler's
  replications scatter too much to extrapolate. **The method does not reach the 135-cell face** better than the
  night's surrogate did (29.26 ± 0.06 to 29.34), and the 135-cell runs were not started.
- A fact about the machine: the planned runs were cut at 14:07 UTC because this container is stopped whenever
  the session has no turn, agent or tracked job in flight, and detached processes die with it. The rest of the
  108-cell runs were restarted at 14:57 UTC as a tracked job (`sh research/blast/noisy/pi_resume_B.sh`, four
  cores, 105 minutes); the final numbers are appended below when it ends.
Not checked: no referee has rewritten the chain or the sampler (the window had no room for one); whether the
offset at 108 cells is the chain's or the sampler's (the script `prod_A_brute84.sh`, 10 core-hours, would say at
84 cells); other noise regions.

**Final numbers of the blind test at 108 cells, 16:39 UTC** (the tracked job ended; all planned replications in;
about 10 core-hours in all). [measured] Gump: 23.3392 ± 0.0099.

| ε | replications | ln τ | minus gump | scatter of one replication | largest share of the rate |
|---|---|---|---|---|---|
| 1/16 | 440 | 23.422 ± 0.025 | +0.083 ± 0.027 | 0.52 | 0.015 |
| 1/32 | 300 | 23.228 ± 0.119 | −0.111 ± 0.119 | 2.06 | 0.115 |
| 1/64 | 360 | 23.368 ± 0.065 | +0.029 ± 0.066 | 1.23 | 0.056 |

- Weighted mean over the three: 23.408 ± 0.023, which is **+0.069 ± 0.025 above gump** (2.8 errors; χ² 3.0 on 2).
  **Corrected 20:52 UTC, after the lead's rebuild: this is not a fair summary.** Its weights are 0.15 : 0.04 : 1
  (ε = 1/64 : 1/32 : 1/16): a sample that meets a large replication gets a lower ln τ and a larger error at once,
  hence no weight. With all 1,100 replications weighted equally the value is 23.349 ± 0.043, **+0.009 ± 0.044
  from gump** (`fit.py` now prints both). The line in ε and its intercept below rest on the same errors and are
  withdrawn: the rebuild's bootstrap interval for the intercept is [−0.20, +0.15].
- A line in ε: intercept at ε = 0 **23.314 ± 0.082, which is −0.025 ± 0.083 from gump**; slope +1.7 ± 1.4 per unit
  of ε (χ² 1.6 on 1).
- Reproduce: `python3 research/blast/noisy/fit.py` (rows in `research/blast/noisy/data/runs/`; the runs are
  `sh research/blast/noisy/prod_B_108.sh` as far as it got, then `sh research/blast/noisy/pi_resume_B.sh`).

What the final numbers change, and what they do not. At ε = 1/16 the chain reads above gump by three of its
errors at 108 cells, where it read +0.032 ± 0.029 at 84 cells and nothing at 63: that offset is real for this
chain or for its sampler, and it grows with the face. The extrapolation to zero noise agrees with gump, but only
to ± 0.08, and the two readings of the 135-cell face are 0.067 apart; the slope it rests on is 1.2 errors from
zero. So the interim verdict stands: **the method, as tuned, does not decide the 135-cell face**, and the
135-cell runs were not started. Not checked, beyond the list above: the error bars at ε = 1/32 and 1/64 are not
to be read as Gaussian (at 1/32 the value moved from 23.386 at 200 replications to 23.228 at 300, and one
replication carries 11% of the summed rate); no second set of seeds; no referee.

### 16:40 UTC. The outside audit of the night's report (`research/audit/REVIEW-blast.md`, on `main`; the lead's, not this session's)

The pull request was merged at 14:17 UTC after an audit that rebuilt the night's main claims from the oracle with
its own code (`research/audit/blast/`; 234,823 deaths of a 63-cell wrapped face, 281,631 of a 63-cell hull face,
a wide face and a tube at 84 cells). Read by the PI at 16:40 UTC; nothing below is recomputed here.
- [measured by the audit] **Confirmed:** boom and bust on wrapped faces at 63 and 84 cells (launch at 0.7376·A
  against this report's 0.738; fall 48.79 → 11.24 against 48.83 → 11.18); the fade on the hull face; the cause
  given for it, now cell by cell (in an over-full generation the hull's interior cells survive as rarely as a
  wrapped face's, 0.34 and 0.33, and its rim row twice as often, 0.66); the exactly solved surrogate to every
  digit recomputed; the tilt identity.
- **Three statements of this report it qualifies, and the report now carries the qualification:**
  1. "No hole, no front, no band" holds for the crash (the two halves of the face fall in the same generation in
     88% of deaths at 63 cells, 92% at 84) and is too strong for what follows it: the cells' last-alive times are
     patterned in space in about half the deaths. `anatomy/`'s own table had a plane beating shuffles in 32.5% of
     deaths against 11.9% on a living face, and the report passed over it. The short version is reworded.
  2. "About one bust in 130 kills" is the 63-cell number; at 84 cells it is one in 1,100. Item 1 below should be
     read with that.
  3. "The same number of survivors is deadlier after a bust" (0.334 against 0.236): the direction is confirmed,
     the size is smaller under the audit's definition (0.311 against 0.260).
- **What the audit says is not a result**, and this report agrees: the tube's asymptote 0.2004 and its K = 2 curve
  and 0.0046·L² (refuted at 120 cells, the 13:21 entry above); the 192-cell and staggered-crash statements, which
  rest on a surrogate that is 0.12 ± 0.05 off at 120 cells; "0.079 + 0.136" as parts of the price; the
  living-state estimator beyond 108 cells; the 135-cell forecasts.
- New from the audit: the chance that a face with k cells left dies is lower on the hull than on a wrapped face
  under one definition (0.77, 0.50, 0.30 against 0.86, 0.64, 0.44 at k = 1, 2, 3), and neither the bust nor the
  shared rim row accounts for it. That was "unreconciled" in this report; it is a fact with no explanation.
- Not checked by the audit (its section 9): anything above 84 cells on gump; `rim/`, `split-hull/`, `ref-hull/`,
  the dice chains and their samplers; and the whole of the second phase above, which it predates.

### 18:07 UTC. Gump in Lean: the first theorems are machine-checked (`lean/`; unrefereed)

On the owner's word of about 17:50 UTC ("go ahead and install lean, and start work in its direction"). Lean 4.36.0.
- [proved, machine-checked] In core Lean, no Mathlib: the lattice and the rule; **T1** (layer histogram); "a dead
  sealed set stays dead whatever happens elsewhere" and "unions of sealed sets are sealed" (the opening of **T6**);
  **T2** (octahedral confinement) and the diagonal hull; **T3** (firewall), both halves; **T4** (closed slabs). No
  `sorry`; axioms `propext`, `Classical.choice`, `Quot.sound` only. T2 and T3 are two instances of the sealed-set
  lemma. Reproduce: `sh research/blast/lean/check.sh`.
- [measured] The Lean rule is gump: run by a stepper that evaluates the verified `step`, it prints the four 2012
  closed-cube logs in `reference/golden/` line for line (side 11 through its 4,218 generations, with `--long`) and
  equals `reference/oracle.py` state for state on three soups for 60 generations; a corrupted state is caught.
- The aim and the climb are in `lean/README.md`: every theorem of the project checked, and the measured laws
  turned into theorems, the face law with its constant included.
Not checked: no second agent has read the Lean statements against `docs/AUTOMATON.md`; that the stepper misses no
birth is argued, not yet proved in Lean.

### 19:37 UTC. The noisy hull's sampler under the review's questions: the tail, the families, the odd sweeps (`noisy/`; the lead's rebuild is still to report)

Asked by the lead on pull request 39. Rows: `research/blast/noisy/data/runs_diag/` (from `sh research/blast/noisy/diag.sh`).
- [measured] **The law of one replication has a rare heavy tail at 108 cells** (`python3 research/blast/noisy/tails.py`).
  At 63 and 84 cells the largest replication is 1.4 to 2.5 times the mean; at 108 cells 20, 35 and 7 times at
  ε = 1/64, 1/32, 1/16, with the median at 0.80, 0.73, 0.90 of the mean. An unbiased estimate with such a law reads
  high in ln τ in most samples; its error bar from the scatter knows nothing of the part of the tail it has not
  caught. One replication of 35 times the mean among the 440 at ε = 1/16 would move that value by −0.077.
- [measured] **Ancestry** (`python3 research/blast/noisy/anc.py research/blast/noisy/data/runs_diag`; `nz.c` now
  prints it, with no change to its random numbers). The dying chains of one replication descend from a median of
  47, 54 and 56 distinct initial states at ε = 1/64, 1/32, 1/16 (30 replications each; 130 at 63 cells, 86 at 84),
  and the largest family holds 0.15 to 0.22 of them. So a typical replication is not one start reweighted. The
  tail is: in each set the replication with the largest rate has a largest family of 0.32 to 0.71.
- [measured] **Odd sweeps off** (every sweep proposes anywhere; 420 replications at 108 cells, ε = 1/16):
  **23.330 ± 0.043, which is −0.009 ± 0.044 from gump** and 0.092 ± 0.050 below the value with the odd sweeps on
  (23.422 ± 0.025; 1.8 combined errors). Its replications scatter more (0.88 of the mean against 0.52), its
  families are fewer (median 38), and 32 of its 420 replications have one family holding half or more of the dying
  chains; those 32 carry 0.21 of the summed rate. A fresh 30 replications with the odd sweeps on read 23.339 ± 0.075.
- What this says. Read as code, the odd sweeps leave the conditional law invariant (the window before the first
  minimum always holds the same number of bits, and a move is refused unless its reverse is proposable), so both
  forms estimate the same number without bias and differ by 1.8 errors. [conjectured] The +0.083 of the 14:57 entry
  is the sampler's, not gump's: either a tail not yet caught with the odd sweeps on, or a fault in them that the
  reading missed. Not decided. `diag2.sh` (running) repeats on against off at 84 cells, where the lead's rebuild
  will have the chain by brute force. **The sentence of the 14:57 entry "that offset is real for this chain or for
  its sampler, and it grows with the face" should be read with this: nothing here shows an offset of the chain.**
- What it means for the method: its variance at 108 cells is in the initial states, which the moves never touch.
  A sampler that also moves the initial state (an independence move among stationary snapshots, accepted iff the
  score stays under the level) is the next form to build; forecast in `noisy/PREDICTIONS.md`, block 3, item 5.
Not checked: the brute force of the chain at 84 cells (the rebuild's, and block 3's first two forecasts wait on
it); ancestry with the odd sweeps on beyond 30 replications per ε; no second code for the sampler.

### 20:52 UTC. The lead's rebuild of the noisy hull; on against off at 84 cells; how deep a face's death is decided (`noisy/`)

**The rebuild** (the lead's, read on pull request 39 and not recomputed here; `research/audit/REVIEW-blast-noisy.md`
and `research/audit/blastnoisy/` on its branch). The chain is confirmed from the README alone. Brute force of
the watched face minus gump: 45 cells −0.000 ± 0.003, +0.007 ± 0.004, +0.001 ± 0.003 at ε = 1/16, 1/4, 1; 63 cells
+0.015 ± 0.007, −0.011 ± 0.009, −0.004 ± 0.013; **84 cells +0.027 ± 0.038 at ε = 1/4**. The sampler is exact for
the mean rate at 45 and 63 cells against that brute force. At 108 cells the numbers reproduce to the digit and
the summary did not stand (the correction is written into the 14:57 entry above). Its reading of the +0.083: 65%
the sampler's tail, 20% the chain, 15% a fluctuation. About one replication in 280 has a rate above ten times
the median; those carry 8% of the summed rate; the ε = 1/16 sample met none.
- [measured] **On against off at 84 cells, ε = 1/16** (`sh research/blast/noisy/diag2.sh`; rows in
  `noisy/data/runs_diag/`; `python3 research/blast/noisy/ana.py research/blast/noisy/data/runs_diag`): odd sweeps
  on 18.171 ± 0.020 (250 replications), off 18.144 ± 0.019 (240); gump 18.141 ± 0.005. So on is +0.030 ± 0.021
  from gump, off +0.003 ± 0.020, and on minus off is +0.027 ± 0.028. With the 100 earlier replications, on is
  +0.031 ± 0.017. All within errors of each other and of the rebuild's brute force. Not closed: on sits above off
  at both sizes (1.0 and 1.8 errors) and above gump at 63, 84 and 108 cells. `diag3.sh` (running) brings on
  minus off at 84 cells to about ± 0.014.
- [measured] **The depth series** (63 cells, brute force, coins at rate ε = 1/4 at depth ≥ d under the watched
  face and ≥ 3 under the others; gump 13.633 ± 0.001; `noisy/data/depth.txt`, one seed and 12,000,000 generations
  a row, 3,750 to 7,400 deaths of the watched face):

  | d | 6 | 5 | 4 | 3 | 2 | 1 |
  |---|---|---|---|---|---|---|
  | ln τ of the watched face minus gump | −0.005 ± 0.012 | +0.019 ± 0.012 | +0.054 ± 0.012 | +0.101 ± 0.012 | +0.304 ± 0.014 | +0.674 ± 0.016 |
  | added by layer d alone | | +0.024 | +0.035 | +0.047 | +0.203 | +0.370 |

  Coins under a face lengthen its life, never shorten it. The two layers a face cell touches (T1: two
  neighbours one layer down, one neighbour two layers down) carry +0.37 and +0.20; each layer below adds about
  0.7 of the one above it (+0.047, +0.035, +0.024), and the sixth is at the noise. **Corrected 2026-11-19 by the
  lead's repeat on a second code and other seeds** (`sh research/audit/blastnoisy/depth.sh`; its rows agree with
  these, χ² 7.1 on 6): pooled, the layers add +0.355 ± 0.015, +0.203 ± 0.013, +0.072 ± 0.012, +0.017 ± 0.012,
  +0.020 ± 0.012 from the first down, so "0.7 of the one above" was this seed; the ratios are 0.57, 0.35, then
  noise. What stands: the two layers a face cell touches carry five sixths of the effect, the third a tenth,
  the fourth and fifth together +0.04 ± 0.02. [conjectured] That is the same
  sign and size as the night's dice chain's offset (coins everywhere under six layers: +0.024 at 63 cells), and it
  says what a surrogate under a face must get right: two layers exactly, the third roughly, and below that it
  hardly matters.
Not checked: the depth series has one code and one seed a row, and the region's size changes with d (57 to 132
cells); the 84-cell brute force at ε = 1/16 (block 3, item 1) has not been run by anyone; no second seeds.

### 22:16 UTC. The odd sweeps are cleared at 84 cells (`noisy/`)

[measured] `sh research/blast/noisy/diag3.sh` added about 800 replications each way at 84 cells and ε = 1/16
(rows in `noisy/data/runs_diag/`; `python3 research/blast/noisy/ana.py research/blast/noisy/data/runs_diag`).
Odd sweeps on: 18.142 ± 0.010 (1,050 replications; 18.145 ± 0.010 with the 100 committed earlier). Odd sweeps
off: 18.146 ± 0.009 (1,040). Gump: 18.141 ± 0.005. **On minus off: −0.001 ± 0.014.** Both forms agree with gump
to ± 0.011, where one replication's law has no long tail. So the +0.027 ± 0.028 of the entry above was a
fluctuation, the fault reading of the odd sweeps is closed, and the +0.083 at 108 cells is left with one
explanation: the tail of one replication's rate. It also says, through a sampler that is exact for the chain,
that the chain at 84 cells and ε = 1/16 is within 0.011 of gump (block 3's first forecast asked for this by brute
force, which nobody has run). Not checked: no second code for the sampler at 84 cells.

## What was found

1. **Boom and bust on wrapped faces [measured by four independent codes: `anatomy/`, `split-slab/`, `tube1d/`,
   `boom/`; refereed by `ref-anatomy/` and `ref-boom/`, which could not break it].**
   - The launch of a death (the last generation with at least half the face alive) has a population in one hump
     at 0.738·A at 48, 57, 63 and 75 cells (referee: 0.7380 ± 0.0002, 0.7386, 0.7375, 0.7381; its width grows like
     A^0.58); the living mean is 0.517·A. On the 63-cell torus the fall is 48.83 → 11.18, and 99.5% of the cells
     that die in it are overcrowded.
   - The face does not breathe: lag-1 and lag-2 autocorrelations of its population are +0.136 and −0.031. The
     over-full generation comes in one step from a normal face. One generation earlier nothing carries the price
     (a static cost of 0.005 per cell): the price is paid in one generation.
   - It is a breath of at least four layers: at the launch layers 1 to 4 hold 0.738, 0.637, 0.562, 0.504 of A
     (normally 0.517, 0.435, 0.406, 0.416), after layers 2 to 4 were slightly under-full one generation before
     (0.400, 0.354, 0.376: real but weak, 0.4–0.6 standard deviations per layer); one generation later 0.222,
     0.152, 0.190, 0.301. (`ref-anatomy/` saw a fifth layer over-full too.) A fatal fall takes the layer beneath
     the face from 39.9 to 9.9 of 63 where a non-fatal fall of half the face takes it to 18.6, so the face
     population is not a Markov state: the same number of survivors is deadlier after a bust (0.334 against 0.236
     from four cells).
   - The kill is a fragmentation: among the survivors of a bust, clusters of 1, 2, 3, 4–6, 7–12 cells fail to
     regrow the face 0.900, 0.634, 0.276, 0.078, 0.0051 of the time. (A different experiment gives a like number:
     one live cell left by hand on an otherwise emptied face over living chaos regrows it 0.138 ± 0.002 of the
     time.)
   - The earlier "57–59% of deaths contain a fall of half the face" was a threshold cutting one hump in two; 84%
     contain a fall of 0.4 of the face. There are not two classes of death on a wrapped face.
2. **The fade on hull faces [measured: `anatomy/`, `model/`, `boom/`, `ref-anatomy/`; the GTX 1080's own study of
   hull deaths on its branch agrees on the time course].** 1.1–1.6% of deaths of the 63-cell hull face contain a
   fall of half the face. Its return map has no cliff: one generation after 48 or more cells a wrapped face is at
   20.2 and a hull face at 29.9. Falls of half the face are 68 times rarer on the hull and, when they happen, as
   deadly. A plane fitted to the last-alive times beats 95% of shuffles in 77% of hull deaths, at 0.6 lattice units
   per generation (this fit and the next number were not refereed); the last cell is on the rim line 54% of the
   time, which is only 1.10 times the rim line's share of live cells. Neighbours inside the vessel, by enumeration:
   interior 9, rim row 7, corner 4 (`python3 research/blast/rim/budget.py`).
3. **The two exits are in the rule, not in the chaos [exact, `rigour/`; refereed: `ref-proofs/` recomputed the
   shares to every digit with its own code].** The one-layer dice surrogate (the face layer on gump's rule, every
   cell drawing private coins for the three cells beneath it) was solved exactly on 25 small faces. The share of
   its death flux through a half-face fall is 0.94, 0.57–0.79, 0.82 on wrapped faces of 9, 12, 15 cells and 0.017,
   0.020, 0.003 on rimmed ones of 9, 12, 18. The referee's rider: a tube one unit cell round falls to 0.21 at 15
   cells, so what matters is whether the cells can be overcrowded, not whether the face is wrapped.
4. **The price of a wrapped face: a split and a static part, not a formula [measured, `boom/`, `model/`;
   refereed by `ref-boom/`].**
   - The rate is exactly a sum over launches, 1/τ = Σ_p ν(p)·d(p): ν the frequency of a generation with face
     population p in the living state, d the chance that it is the launch of a death. At the launch point the two
     slopes in the area are **0.079 for the over-full face and 0.136 ± 0.001 for the rest** (0.147 ± 0.006 between
     63 and 75 cells). `boom` reported their sum, 0.2099, against the measured 0.2087 as if it were a test. The
     referee showed it is not: the sum rule is an identity, so the sum at the hump returns the lifetime slope of
     the very runs used (0.2154 ± 0.0011 from 48 and 63 cells, whose lifetimes have slope 0.2156).
   - The first part is a property of the living state alone: −ln P(population = xA) = 1.9 + ψ(x)·A with ψ = 0.056,
     0.075, 0.098, 0.127 at x = 0.70, 0.73, 0.76, 0.79, from the card's histograms of 16 faces of 54–120 cells; 1.27
     times a Gaussian's; identical on loop-12 tubes and wide faces to 0.001 per cell (`model/`, unrefereed except
     for one row).
   - **Three quarters of the price is static [measured, `ref-boom/STATIC.md`; not refereed].** By plain running on
     tori of 48–108 cells: the living state's frequency of "all four layers at or above the launch profile" falls
     as e^(−0.166 ± 0.003 per cell), and given that state the chance of death is 0.273, 0.162, 0.117, 0.061 at 48,
     57, 63, 75 cells, i.e. e^(−0.057 ± 0.003 per cell). Tightening the state raises the chance of death towards 1
     (0.85 at 48 cells), but the state of near-certain death costs 0.23–0.25 per cell, more than the price: the
     face launches from a shallower state and takes its chance on the kill. Out of sample, with the kill law fitted
     on 48–63 cells and only living-state frequencies at the target size: 15.53 ± 0.16, 17.33 ± 0.10, 22.13 ± 0.11
     at 75, 84, 108 cells against 15.64, 17.54, 22.54; low, and lower with size.
   - **A wide face's lifetime read from its living state, with a fitted kill law [measured, `ref-boom/STATIC.md`,
     second half; not refereed].** No static event whose rarity is the whole price was found: for "at least 0.70
     full now and at most 0.20 full next generation" (a function of the present state) the static rate is 0.150 per
     cell and death given it still falls as e^(−0.068 per cell); a deeper crash costs more than the price. Death is
     decided when about four cells are left (given 2, 4, 6, 8 cells two generations after an over-full face the
     chance of death is 0.81, 0.48, 0.24, 0.11 at every size). What does work is cruder: **ln τ(A) = −ln ν_A(face
     ≥ 0.74·A) + 0.1273·A − 1.37**, the two numbers fitted on 48, 57, 63 cells and the frequency ν measured in the
     living state at the target size, gives 15.676 ± 0.037, 17.568 ± 0.050, 22.575 ± 0.086 at 75, 84, 108 cells
     against 15.6442, 17.5387, 22.5405 (the 108-cell run contained no death). So over wide faces the kill costs a
     fixed 0.127 per cell and the bend of the price with size (0.2158 below 63 cells, 0.2087 above) is all in how
     often the living face is over-full. On the 84-cell tube the same formula returns the wide value, 0.23 too
     high: a tube's face is over-full exactly as often, and its whole discount is in the kill.
     **Applied beyond the reach of deaths (the last run of the night, 07:00 UTC):** on wide tori of 126, 144 and 192
     cells the estimator gives 26.324 ± 0.113, 30.055 ± 0.139, 40.030 ± 0.242 (with the kill law refitted on 1.1
     million deaths: 26.329 ± 0.042, 30.062 ± 0.051, 40.043 ± 0.142), where the wide-face line 13.1623 + 0.20861·(A −
     63) gives 26.305, 30.060, 40.073 and the card's 126-cell face on file is 26.4045 ± 0.1043. A threshold
     systematic of about ± 0.1 at 192 cells is not in those errors. **If the kill law holds beyond the 108 cells
     to which it was checked, a wide face still pays 0.2087 per cell at 192 cells: neither bending nor rising.**
     The dice-chain sampler's 40.49 ± 0.20 for the same face is 1.8 errors above this.
   - **A measured two-layer map finds the wrapped route and falls 23% short of its price; it does not give the
     hull's [computed, `ref-anatomy/THEORY.md`, `boom/`; refereed by `ref-map/`].** Let a face be a Markov chain
     on (face population, population of the layer beneath) with the drift and covariance measured in living gump
     and Gaussian noise. With nothing fitted its cheapest way to an empty wrapped face is one jump up and a crash,
     (33, 25) → (45, 43) → (16, 6), where gump's dying faces go (33.3, 25.2) → (48.6, 39.7) → (12.1, 9.9); its action
     is 0.1606 per cell at 63 cells (three codes: 0.160–0.165) against 0.2087. The shortfall is mostly the
     non-Gaussian tail of the single jump (+0.80 ± 0.03 nats at 63 cells, about +0.025 per cell); with it and
     smaller corrections added linearly the author gets 0.200–0.207 [conjectured: a ledger]. For the hull the same
     chain gave 0.2313 per cell at 63 cells, the rimmed price to three digits, and the referee refuted it as a
     price: it is the action at one size divided by the area (0.209, 0.226, 0.232 at 30, 45, 63 cells), its
     increments per cell are 0.2605, 0.2477 where gump's are 0.2010, 0.2119, and its route depends on what is called
     "the layer beneath". One map does not hold two prices.
5. **Tubes [measured; unrefereed except the sampler; the reading in the last bullet is conjecture].**
   - "1.85" and "3.0" are two slopes of one curve: against the wide-face line the discount of a loop²-12 tube is
     0.0046·L² from 54 to 108 cells (L the tube's length in lattice units).
   - A tube's living state does not depend on its length; at 54–84 cells a tube's face is over-full exactly as
     often as a wide face's of its area and its crash leaves the same survivors; **the discount is in the chance
     of death given the launch** (`boom/`, `model/`). At 72 cells a more frequent four-layer launch state accounts
     for 0.076 ± 0.011 of the tube's 0.164.
   - **A band of a living tube and a whole tube are the same object** (`tube1d/`): the probability that a band of
     width w right round the girth of a long living tube is momentarily empty, times the lifetime of a closed tube
     of length w, is e^(−3.855 ± 0.022), e^(−3.893 ± 0.053), e^(−3.98 ± 0.20) at w = 5, 6, 7 units (loop² 13: the same
     curve, constant 4.06 ± 0.05). The price of one more unit falls with the length already emptied on one curve
     for both: 0.236 per cell at 2 units, 0.219 at 4, 0.206 at 6, 0.2013 at 9. Fitted jointly: ln τ(L) = a + sL −
     ln(1 + K·e^(−L/ξ)) with c∞ = 0.2004 per cell and ξ = 1.95 lattice units at K = 2 (χ² 3.4 on 9; K = 3 fits as
     well, 3.2; K = 1 does not, 11.1). A power of the length in front (τ ∝ L^0.75·e^(0.194·cells)) fits the tubes
     alone.
   - **Beyond brute force, on a surrogate** (`split-slab/`: six layers of the true rule over two layers of coins,
     sampled by subset simulation over the coins; refereed by `ref-slab/`: surrogate and sampler confirmed, exact to
     0.02–0.03 where truth is cheap; whether its 96- and 108-cell calibrations were really blind was not audited).
     **The 120-cell tube: 24.60 ± 0.07** (the referee's pooled value for gump, nine runs, χ² 2.8 on 8). At 192
     cells, the agent's final values for gump with the errors it would defend: **tube 38.85 ± 0.12, wide torus
     40.49 ± 0.20**, wide minus tube 1.65 ± 0.2. The wide-face line gives 40.07: the surrogate is 0.42 above it, two
     of its errors and inside the possible drift of the surrogate's offset beyond 108 cells (the referee's own
     pooling: 40.25 ± 0.26, "above the line not established"). So 0.2087 at 192 cells is neither confirmed nor
     refuted. The tube against `tube1d`'s forecasts (39.17, 39.01, 38.92, 38.86 for K = 1, 2, 3 and the power law):
     K = 1 is disfavoured at 2.7 errors, the others are not separated. The errors at 192 cells are limited by a
     heavy tail: the dying chains of one replication descend from few initial states, and one replication can
     carry a quarter to a half of the summed rate.
   - **A long tube does not stop busting; it stops busting all at once [measured on the surrogate's deaths, with
     gump's natural deaths at 63 and 84 cells matching it row for row; `split-slab/` §9; unrefereed].** The share
     of deaths with a face-wide fall of half the face stays 0.54–0.70 on wide tori to 192 cells and falls on
     loop-12 tubes (about 0.50, 0.50, 0.42–0.45, 0.26, 0.15–0.17 at 84, 108, 120, 144, 192 cells; the last two good
     to ± 0.1). Cut into sections two units long, every section of a dying tube still goes from 0.69–0.73 full to
     0.22 in one generation at every length, and at least one section busts in 95–98% of deaths. What changes is
     the timing: the two halves of a tube crash in different generations in 0.17, 0.21, 0.26, 0.29, 0.65 of deaths
     at 84 … 192 cells; the two halves of a wide torus in 0.03 at 108 and at 192 cells. A wide face is rigid in
     time, a tube is not.
   - [conjectured, the PI; forecast frozen before the measurement, block 3] Each freedom of timing multiplies the
     rate, which is the discount; a boundary between sections that crash at different times costs per unit of its
     length, which is why the discount needs a short girth and ends near loop² 21. Tested the same hour (block 4;
     `split-slab/` §10): if timings formed a simple chain, −ln P(neighbouring sections crash together) per cell
     would be the discount. On the 192-cell tube it is 0.0136 ± 0.0021, 0.0129, 0.0135 for sections of 2, 3, 4 units
     (constant in the section length, as a chain requires), 1.4–1.6 times the measured discount of 0.008–0.010; the
     number is soft (0.008–0.011 with a stricter definition of a crash, 0.019–0.032 with a looser one), and no
     one-parameter chain fits both it and the decay of the timing correlation. On the wide 192-cell torus
     neighbouring quarters crash together in 0.998 of deaths: no discount. **The order of magnitude, not the
     number.**
   - Loop² 16 is a different problem at length: a cut right through the slab neither heals nor spreads, and a
     168-cell tube lives only ln τ = 17.42 ± 0.17 (`tube1d/`). The lifetime saturates.
6. **Rims [measured, `rim/` (unrefereed) and `split-hull/` (dip rates refereed by `ref-hull/`)].**
   - Corner-free strips (prisms bounded by two diagonal families, periodic along their common direction) show an
     excess over the wrapped price with no corner anywhere: their mixed second difference in width and length is
     0.274, 0.259 and 0.2262 ± 0.0078 per cell in three determinations (the last, at the largest sizes, is 0.6
     errors from the hull's 0.2307 and 2.2 from 0.2087). So the excess is not made by corners. But a strip has no
     single price: a cell of added width costs 0.2017 ± 0.0015, a cell of added length 0.2455, 0.2308, 0.2177 as
     the strip grows from 3 to 6 units; its bust share is 0.15–0.20.
   - **Where the hull's rim term lives.** With ν(p) the rate of dips to p times the usual population (plain
     running, radius 7 to 21) and q = 1/(τν): −ln q(0.6) is a straight line in the area with no rim term over 45,
     63, 84, 108 cells, −2.049 + 0.17014·A (χ² 1.1 on 2). About nine tenths of the lifetime's rim term is in how
     often the face dips to 0.6 of its population; from there to empty a hull face pays 0.170 per cell.
   - **Where the 0.022 between rimmed and wrapped faces sits in that decomposition [measured, `ref-hull/WRAPPED.md`;
     one code; lifetimes taken from the anchors].** On wide tori of 63, 84, 108 cells −ln q(0.6) rises 0.157 per
     cell (0.158, then 0.156) against the hull's 0.170; the stretch from 0.6 to 0.4 of the population costs 0.051
     per cell on both, so 0.013 of the difference sits below 0.4 of the population, and the other 0.008 in the
     hull's dip term. A wrapped face dips LESS often than a hull face of its area (by 0.26, 0.37, 0.53 in ln ν at
     63, 84, 108 cells) and dies sooner because its dips are 2 to 3.8 times more often fatal: they are a different
     event. 40–48% of a wrapped face's dips to 0.4 of its population, and 71% of its deaths at 63 cells, come
     within a few generations of an over-full face (1–3% and 5% on the hull). A loop-12 tube against a wide face
     in the same decomposition: it reaches 0.4–0.5 of its population e^0.46 and e^0.85 times more often at 84 and
     108 cells, and those dips are less often fatal by 0.24 and 0.47.
7. **The same two exits in gump's 2D relative, with the prices the other way round [measured and exact, `toy/`;
   unrefereed].** In B34/S234 on the range-2 cross an edge row that is a ring dies by boom and bust (the row
   over-fills to 19.4 of 24 where 13.9 is normal, the cap takes it to one or two cells), and the edge of a box,
   whose end cells are protected, fades over 6–8 generations. There the flash is the DEARER exit per cell: the
   ring's deaths are two exponential laws, flash 0.30 + 0.455·L and no flash 4.03 + 0.327·L, the flash share falls
   from 0.90 at 12 cells to 0.47 at 32 (and, forecast first, 0.290 ± 0.024 at 36 against 0.298), and the ring's
   local price falls with it, 0.441 → 0.384, towards the box's steady 0.34. So the "0.416 against 0.343" on file for
   that rule is a crossover between exits. The exactly solved one-row surrogate has two prices that do not
   converge by 24 cells (open segment 0.4593 ± 0.0003, ring 0.519–0.528), and a control rule whose end cells can be
   overcrowded has one price, the difference dying as e^(−L/2.0). Which shape is dearer depends on which exit is
   cheaper per cell.
8. **Why rare-event sampling fails on gump itself, and what works [measured, four agents].** On wrapped faces
   there is no ladder of levels: the rare step is the over-full generation, the crash jumps every level at once,
   and sixteen clones of one parent count as two, because the fate is sealed at the launch. On hull faces forward
   flux is biased where it is not starved (estimate − anchor = −0.027 ± 0.018, −0.173 ± 0.044, −0.35 ± 0.26 at 45,
   63, 84 cells; `ref-hull/` built a second sampler of another design and met the same wall): a dip lasts ten
   generations and a flip deep in the chaos needs several to reach the face. What works is to put honest dice
   under six layers of rule and sample the dice. Its limit is a heavy tail in the rates of single replications,
   which is the common cause of the soft numbers at 192 cells (item 5) and at 135 cells (below).

## What was proved

- **The tilt identity [proved for the dice surrogate; `rigour/THEOREMS.md`, Theorem 2; refereed: `ref-proofs/`
  found no gap and checked it to 10⁻¹⁴ on ten shapes with its own code].** Let ε_i(x) = −ln P(cell i is dead next |
  x), E = Σ_i ε_i, and μ_s ∝ μ·e^(−sE) with μ the quasi-stationary law. Then ln τ = ∫₀¹ ⟨E⟩_s ds, and ⟨E⟩₁ ≤ ln τ ≤
  ⟨E⟩₀ ≤ 2.509·A (the upper exponential bound, with its constant). The referee's correction to the reading: the
  split into costs per cell is not canonical, and all the non-locality sits in the tilted measures.
- **One price, conditionally [Theorem 3].** If local means along the tilt depend on far geometry only up to
  K·e^(−r/ξ), then wrapped and rimmed faces have one bulk price, loops give discounts per cell, and a discount
  growing like length² cannot persist. The referee: a valid implication (as written it needs a K₀/A added at the
  end of the tilt), whose hypothesis is plausibly false on wide tori "and probably on rimmed faces too". Its
  evidence [measured, exact to 15 cells and by simulation to 30]: on wide tori the tilted law is a mixture of
  sparse faces and over-full faces, the valley between the two humps deepening as 1.2, 3.9, 15 at 12, 18, 27 cells,
  while triangles keep one hump through 30 cells; in both families the steepest slope of ⟨E⟩_s/A rises with size.
  [conjectured, the PI's reading] In the language of the theorem the two exits are a first-order transition in the
  emptying ensemble.
- **The seam identity [proved; `image/README.md`; refereed: `ref-proofs/` enumerated it on gump's own one-layer
  rule to 10⁻¹⁵; a seam one unit thick fails].** A torus is its loop-free cover conditioned on the whole history
  of a seam, two graph steps thick, recurring one loop along, reweighted by one over that history's probability.
  What does NOT follow from it without more: that density deficits add over loops, are per cell and do not depend
  on the tube's length, and that the decay rate is a gap of the transfer matrix. Those are [conjectured]. The
  numbers of the density law were not derived: the picture at one instant carries none of f(9), a cell's own
  six-generation history 10% of it.
- No lower bound e^(cA) was proved for any model with the cap, and no inequality between shapes: the exact rows
  show that "a tube never outlives a wide face" and "a rim always costs" are both false as general statements.

## The 135-cell face: not decided

`split-hull/` built forward-flux sampling for hull faces and it failed calibration (item 8). Two things stand in
its place.

**A forecast, 29.22 ± 0.02, conditional.** The dip rate to 0.6 of the population, measured by plain running at 135
cells, plus the line −2.049 + 0.17014·A, gives 29.223 ± 0.014; `ref-hull/` rebuilt it with its own stepper (dip
rates agree value by value from radius 9 to 21; line slope 0.17016 ± 0.00014) and gets 29.219 ± 0.010, or 29.232 ±
0.023 from a quadratic through the same four values. Its verdict: 29.22 ± 0.02 if the line has no rim term, which
the fit knows only as −0.027 ± 0.043; about that the method is silent. It favours 29.230 over 29.163 half on
evidence (the dip to 0.4 of the population, 14.65 of the 29.2 with all of the rim term, is measured at 135 cells
and sits on trend) and half by construction. Two more forecasts, blind to the samplers, agree: 29.210 ± 0.035
(`rim/`) and 29.215 ± 0.030 (`model/`); mine was 29.22 ± 0.03. They are extrapolations of the same five faces.
Beyond 135 cells the dip rate's own second difference shrinks (−0.176, −0.181, −0.176, −0.168 ± 0.002, −0.160 ±
0.004 from 63 to 198 cells): this route puts the 165- and 198-cell faces at 35.780 ± 0.014 and 43.011 ± 0.019,
below "the second difference repeats" (35.812, 43.085), with levels disagreeing by ± 0.03 and ± 0.05 there.

**A first measurement on a surrogate, 29.30 ± 0.09 after its referee** (`split-hull/README.md`, "Dice under the
hull"; `ref-dicehull/REVIEW.md`). Gump's true rule on every hull cell within five layers of the watched face, fair
coins on the two layers below, sampled by subset simulation over the coins; parameters frozen before any run above
63 cells. The referee confirmed the chain with its own code (chain minus gump −0.003 ± 0.005 at 45 cells, +0.024 ±
0.019 at 63; living state right at 135 cells; coins at density 0.42 or two layers deeper shift ln τ by 0.03 or
less). The sampler's readings, chain minus gump: +0.001 ± 0.019 and −0.044 ± 0.039 at the tuning sizes, +0.047 ±
0.024 at 84 cells and +0.126 ± 0.034 at 108 (both blind; the last without one giant replication, 17 times the
median rate, with which it is +0.05 ± 0.08). At 135 cells the chain reads 29.420 ± 0.042 on 156 replications,
drifting down as replications accumulate (29.453 at 120). The agent first read this as 29.40 for gump, "above
every forecast". The referee's corrections: the ± 0.042 is not an honest error (the dying chains of one
replication descend from 25–44 of 4,096 initial chains; the estimator is unbiased in the rate but heavy-tailed, so
the value can only come down as rare large replications arrive); a constant offset is rejected (χ² 14.2 on 3) and
a line in the area gives +0.147 ± 0.040 at 135 cells. **Gump by this method: 29.30 ± 0.09**, with the offset
extrapolated, not measured: 0.8 errors above 29.230 and 1.5 above 29.163. On the chain a hull face still dies by a
fade at every size (11 generations; a fall of half the face in 0.1%, 1.3%, 0.3% of deaths at 84, 108, 135 cells,
though falls of 0.4 of the face rise from 3% to 9%).

**The last run (`split-hull/`, 06:14 UTC; after the referee, not itself refereed).** With fresh stationary lanes
per seed: 84 cells, 234 replications, chain − gump +0.051 ± 0.026; 108 cells, 460 replications, +0.059 ± 0.046;
**135 cells, 385 replications, chain 29.397 ± 0.037**. The heavy tail has now been met at 135 cells: the running
pooled value fell from 29.498 (first 50) to 29.397, the first large replication arriving between 200 and 250, as
the referee said it would. Less the pooled blind offset (+0.053 ± 0.022): 29.344 ± 0.043; the value the agent
defends for gump is **29.34, +0.06, −0.10**, the downward error wider because the offset may be partly a sampling
bias that grows with size. A first reading at 165 cells: chain 36.09 ± 0.07 on 65 replications, tail not yet met
(so probably 0.05–0.1 high), 36.04 less the offset, against 35.78 by the dip-rate route. Where the chain's excess
over the dip-rate forecast sits: not between 0.6 and 0.5 of the population (gump's own tables are on trend there
at 135 cells, 0.000 ± 0.017), possibly between 0.5 and 0.4 (+0.09 ± 0.07), and on the chain all of it is in the
passage from the last seven or eight cells to none, where plain running cannot check and the sampler scatters
most.

**The deciding test the referee named, run last (`ref-dicehull/REVIEW.md`, "Brute force of the chain at R = 13").**
The chain itself, brute-forced at 84 cells with the referee's own code on four cores: ln τ = 18.2005 ± 0.0223
(2,004 deaths). Chain minus sampler +0.009 ± 0.034: **the sampler is exact at 84 cells**, and the referee
withdraws "unsampled tail" at that size. Chain minus gump +0.060 ± 0.023: **the offset is the chain's own**, and by
brute force it grows with size (−0.003, +0.024, +0.060 at 45, 63, 84 cells). So what the 135-cell chain value
(29.397 ± 0.037) means for gump depends on how that offset continues: held constant it gives 29.34–29.36; continued
as a line in the area, 29.26 ± 0.06. Why six layers of rule over coins sit above gump by an amount that grows on a
hull and not on a slab (where the same construction is within 0.02 to 108 cells) is not known.

So: forecast 29.22 ± 0.02 (conditional); surrogate between 29.26 ± 0.06 and 29.34 (+0.06, −0.10), depending on
the chain's offset; the old GPU value 29.34 ± 0.25. They agree with each other within about one error, and all sit at or
above "the second difference repeats" (29.230); the wrapped price taking over (29.163) is 1.5 to 3 errors below
each, on evidence that is partly by construction in the forecast and partly an extrapolated offset in the
surrogate. That is a lean against "two prices is a small-size effect that ends by 135 cells", not a decision.
The deciding test, named by the referee: brute-force the chain itself at 84 cells (0.03 in about an hour on four
cores), which separates "the chain is not gump" from "the sampler's unsampled tail"; then many more initial states
per replication, and the 165-cell face.

## Forecasts frozen before the data

| what | forecast | by |
|---|---|---|
| 120-cell tube (1,18),(0,40) | 24.56 ± 0.03 | PI, block 0 |
| | 24.563 ± 0.030 | `tube1d` (its later K = 2 fit: 24.571) |
| | 24.575 ± 0.025 | `model` |
| | 24.570 ± 0.025 | `rigour` |
| | 24.59 ± 0.05 | `split-slab`, bookkeeping (blind test on the 108-cell tube: 22.171 ± 0.057 against 22.160) |
| | 24.60 ± 0.07 | `split-slab`'s surrogate sampler as pooled by its referee: the only measurement of anything |
| 135-cell hull face | 29.22 ± 0.02 (conditional); surrogate 29.34 (+0.06, −0.10) and 29.30 ± 0.09 | see above |
| 165-cell hull face | 35.780 ± 0.014 (dip-rate route), 35.79 ± 0.05 (PI), 35.74 ± 0.09 (`rim`), 35.76 ± 0.08 (`model`); surrogate 36.04 ± 0.07, tail not met | |
| 192-cell tube (1,30),(0,64) | 39.17 / 39.01 / 38.92 / 38.86 for K = 1 / 2 / 3 / a power law; surrogate 38.85 ± 0.12 | `tube1d`; `split-slab` |
| wide 192-cell torus | 40.07 (the line); 40.35 ± 0.25 (`split-slab`, for gump) | |
| 240-cell tube | 48.63 (K = 2); 48.40 ± 0.25 (`model`) | |
| 200-cell wide torus | 41.716 ± 0.05 (`model`'s form; the straight line gives 41.742) | |

The first five numbers for the 120-cell tube extrapolate the same three anchors and are not independent; that
face separates only K = 1 (24.608) from the rest. The GPU's value for it lands after this report.

## Referees, in one line each (details in the items above and in each `REVIEW.md`)

- `ref-anatomy/`: boom and bust confirmed with its own code and sharpened (one hump, no breathing, the layer
  beneath as the hidden variable). Not checked: holes, the band test, anything above 63 cells.
- `ref-boom/`: launch hump, four-layer profile and island table confirmed; "0.2099 against 0.2087" refuted as
  evidence. Its sentence for you: there is no formula yet; a formula must produce 0.738, 0.079 and 0.136 from the
  rule.
- `ref-proofs/`: nothing marked proved broke; 14 exact rows recomputed to every digit; the seam identity's
  consequences and Theorem 3's hypothesis are not established.
- `ref-map/`: the two-layer map's wrapped half confirmed at 63 cells; its hull half refuted.
- `ref-slab/`: the dice chain and its sampler confirmed; 120-cell tube 24.60 ± 0.07; 192-cell numbers are not
  measurements to their first quoted errors; long-tube shares are a trend.
- `ref-hull/`: dip rates confirmed; 29.22 ± 0.02 fair and conditional; its own sampler failed like the first.
- `ref-dicehull/`: the hull chain confirmed; the 135-cell reading corrected from "29.40, above every forecast" to
  29.30 ± 0.09, nothing decided. (The agent's later run of 385 replications, 29.34 +0.06 −0.10, came after this
  review and bears it out.)
- `ref-report/`: this report against its sources; its corrections are applied here.
- Unrefereed: `rim/`, `toy/`, `tube1d/`, `model/` (mostly), `split-slab/` §9–§11, `ref-boom/STATIC.md`,
  `ref-anatomy/THEORY.md` beyond what `ref-map/` checked, `pi/`.

## What failed

- **My front gas.** I read the quadratic tube discount as two-stage deaths through a band right round the girth.
  `anatomy` measured it within the hour: no band-first class. With one edge cost for every loop the form has χ²
  3,160 on 49 (`model/`). Dead.
- **"Two prices because two routes", as I first wrote it,** and my forecast that a strip's added width would cost
  nearer 0.231 (it costs 0.2017). On a wrapped face there is one route; a hull face at equal area fades more readily
  than a wrapped face thins, and lives longer only because it cannot bust.
- **Sampling gump itself** with clones and levels: four samplers built, none calibrated (item 8).
- **A formula for the price:** the tangent construction (spread 0.63 in ln τ over 48–66 cells); min over x of
  [boom + tail price × survivors] (0.275 against 0.207); one-variable maps (0.188–0.219, launched from the wrong
  place); the two-layer Gaussian map (0.160–0.165, and nothing for the hull); "every surviving cluster fails on
  its own" (right to a factor 1.5 only by two errors of a factor 2–5 cancelling); the launch split read as a test.
- **The numbers of the density law** from a response round the loop; the simple timing chain as the law of the
  tube's discount.
- **Exact solution at gump's own loop lengths:** a synchronous product costs 2^(A + frontier); exact reach is 18
  cells.
- **My own forecasts** (`PREDICTIONS.md`, blocks 0–4), sixteen scored: 6 held (the two 96-cell faces and the bend
  of loops 13 and 16; wide faces rigid in time; the timing statistic constant in section length on the 192-cell
  tube and absent on the wide torus), 3 half right (boom and bust persisting on wide faces but not tubes; the
  halves of long tubes crashing apart; the size of the timing jitter), 7 failed (band-first deaths; one edge cost
  for patches and tubes; wide tori carrying the front term; the strip's width price; the tube's advantage sitting
  in a more frequent over-fill or fewer survivors; a half of a 192-cell tube busting as one; the timing chain's
  number). Six are still open, the 120-cell tube and the 135-cell face among them.

## What is not known, in order of what I would do next

1. **Settle the 135-cell hull face.** The sampler is now known to be exact at 84 cells; what is missing is the
   chain's own offset from gump at 108 cells by brute force of the chain (about a day of four cores, or an hour of
   the GPU), and why it grows. Then the 165-cell face. The forecast route's own second difference is shrinking beyond 135
   cells; whether "0.231" is a price or a long transient is still the question you asked.
2. **The kill, or: is the price static?** Of the 0.21 per cell, 0.079 is the rarity of an over-full face, 0.166 the
   rarity of an over-full stack of four layers, and the remaining 0.057 is still only measured from deaths. The
   next state to try is one the rule itself names: the number of face cells that will be alive next generation
   (a function of the present state). If "over-full now and nearly empty next" has a static rarity equal to the
   price, the price is a large deviation of the living state, measurable at any size without a death.
   Tried at the end of the night (item 4, last bullet): no such event was found, but a two-number kill law on
   top of a living-state frequency forecasts wide faces to 108 cells. The same estimator reaches 126–192 cells by
   plain running and would say, without a single death, whether the wide price keeps bending.
3. **Whether 0.2087 lasts.** Two indirect readings at 192 cells now disagree by 1.8 errors: the living-state
   estimator puts a wide face on the line (40.03 ± 0.24), the dice-chain sampler 0.42 ± 0.20 above it, with a
   possible drift of the surrogate underneath. On the surrogate the face still busts as one. Nobody has seen gump
   itself die above 126 cells.
4. **A tube's asymptote** (0.2004 with K = 2, or lower with a power in front): tubes of 240–360 cells on the
   surrogate, with the timing of their sections recorded.
5. **The wrapped face's own decomposition by area** (`ref-hull`'s next step): the rate of over-full generations at
   two or three thresholds and the chance that one ends in death, on wide tori of 57–84 cells and on tubes.
6. **A lower bound.** Nothing with the cap in it has one.

## What I found beautiful

A face dies of too much life. For a week the price per cell was read off the lower tail of a face's population,
because a face that is dying is thinning. The route is through the upper tail: the face fills in one step, four
layers together, and the rule's cap turns a full face into an almost empty one in the next. The rim of a hull face
is safe from that for the plainest of reasons, a rim cell can hardly count to six, and so the same rule gives a
hull face a different death. The exactly solved surrogate, which has no chaos in it at all, does the same, and so
does the 2D relative, where the prices come out the other way round.

And one identity nobody had asked for: in a long living tube, the chance that a stretch of it is empty at this
instant is the death rate of a closed tube of that length, up to a constant. The dead tube is already there,
momentarily, inside the living one.

## The last-day blast (2026-11-24)

On the owner's word for a last day from 11:00 UTC 2026-11-24 (`PI.md`). Agents: `dice`, `tape`, `chain` (Lean),
`density` (open problem 9 (r)); referees `ref-lean`, `ref-tape`, `ref-dice`, `ref-chain`, `ref-density`, each with
its own code from `reference/oracle.py`. The Lean account is `lean/README.md` (table, what is not proved, the climb)
with `lean/notes/{tape,dice,chain,link}.md` and `lean/STATEMENTS.md` (205 rows, each Lean statement verbatim beside
its source sentence); the reviews are `ref-*/REVIEW.md`.

### Lean: what is now a theorem [proved, checked by Lean's kernel]

Reproduce everything: `sh research/blast/lean/check.sh --mathlib` and `sh research/blast/lean/check.sh --long`
(results at the end of this entry). Kernel tier only: no `sorry`, no `native_decide`, no axiom beyond `propext`,
`Classical.choice`, `Quot.sound`. Every file below was read by a referee against its source and attacked; no
referee broke a theorem.

- **The catalogue's laws, for every N** (core Lean, `lean/Gump/`; refereed by `ref-tape`, three reviews). The tape
  theorem: every word over {B, C} moves one unit per two generations, on the whole lattice (`tape_run`,
  `Tape.lean`). The gun's line: period exactly 4 and preperiod exactly 2N for every N ≥ 2 (`Line.line_orbit`,
  `Line.lean`). A clock of every length, exact period 4N + 2 (`Clock.clockOf_period`, `Clock.lean`), and **the clock
  from a single cell**: one added cell lights the clock of N units into that oscillator for every N, on the cycle at
  generation N − 2 and at no earlier one for N ≥ 6 (`Clock.lit_clock`, `lit_enters_at`, `lit_clock_exact`;
  `ClockLit.lean`, `ClockLitOdd.lean`, `ClockLitFirst.lean`). The nine rigid signals of the rake train
  (`Tape.Signals.signal_run`, `TapeSignals.lean`). The unzip law in its sharp form, final from 2k + 6 and not at
  2k + 4 (`Unzip.unzip_law_sharp`, `UnzipProof.lean`, by a new argument: a front of fixed shape sweeping the
  stretch). The call law of push 9, both parts, for every k (`Call.call_law`, `CallUnionLocal.lean` and four more
  `Call*.lean`). The two readers: the clock's left cap, and the call line's (a different cap), each eat every word
  and keep no trace (`Clock.reader_run`, `Reader.reader9_run`). The beam, period exactly 4 for every N
  (`Beam.beam_period`). The divider, period exactly 8 from generation 2N − 3 for every N ≥ 8
  (`Divider.divider_period`; on the oracle N = 3 … 7 obey the same law, so N ≥ 8 is the proof's limit). On the
  oracle, the referee confirmed the clock for N = 6 … 30, the beam for N = 1 … 20 and 30, the divider for N = 8 … 20,
  24, 30 (`python3 research/blast/ref-tape/rt_third.py dump2.txt dump3.txt`).
- **The first lifetime theorems** (`lean/mathlib/GumpMath/Dice*.lean`; refereed by `ref-dice`, two reviews;
  `DiceMean.lean` by `ref-chain`'s fourth). On the one-layer dice surrogate, defined in Lean as a killed chain
  (`Face.P`; the referee's own kernel from the oracle equals it on all 1,310,720 entries of the five 9-cell faces):
  for every quasi-stationary law of the 9-cell hull triangle, λ is in a 19-digit interval and
  **ln τ ∈ (2.4837157463, 2.4837157464)** (`hull3_tau`, `DiceHull3.lean`), and the same for four more 9-cell faces
  (tori (1,0),(0,3), (1,1),(0,3), strip 1×3, patch 1×3). **Both exits at 9 cells**: of the death flux, the bust
  carries 0.936852–0.936853 on the torus (1,1),(0,3) and 0.017017–0.017018 on the hull triangle
  (`torus113_bust_flux`, `hull3_bust_flux`, `DiceFlux.lean`; the share among deaths from the quasi-stationary law,
  not among all deaths from a fixed start). **Theorem 1 at every size**: ln τ < 2.2165·A on every hull face
  (`lntau_le_hull_all`, `DiceHullAll.lean`), < 1.9228·A on every wrapped face (`lntau_le_torus`,
  `DiceTorusReg.lean`), < 2.5095·A on every face with all its coins; true with room (1.9228 is 4.1 to 6.4 times
  ln τ/A on tori up to 12 cells, `ref-dice/review2.py d`). τ = E_μT = 1/(1 − λ) (`qsd_mean`, `DiceMean.lean`, the
  referee's proof taken over).
- **The chain theory** (`lean/mathlib/GumpMath/Chain*.lean`, 16 modules, `rigour/THEOREMS.md` on an abstract
  finite killed chain, with Perron–Frobenius built since Mathlib has none; refereed by `ref-chain`). The tilt
  identity, ln τ = ∫₀¹⟨E⟩_s ds = Σ_i c_i (`tilt_identity`, `ChainTilt.lean`); a dominant quasi-stationary law on every
  finite killed chain (`exists_qsd`); Theorem 1 (`upper_bound_coins`, 2.51·A; `kagome_sharp_bound`, 2.2412·A on
  wrapped faces); Lemma 0 with its geometry on every wrapped face (H,K),(0,D), one price per orientation, ln τ =
  HD(c_X + c_Y + c_Z), one price per cell on rotation-invariant tori (`wrapped_lemma0`, `wrapped_one_price_HD`,
  `wrapped_rotation_HD`, `ChainTorus.lean`); the rate from every start (`decay_bounds`); Lemma R; the seam identity
  (its modelling step a hypothesis); Theorem 3 as an implication from (SSM); and a weaker hypothesis proved sufficient
  for one price: convergence, at almost every tilt, of the per-cell tilted energy, a jump along the tilt allowed
  (`price_of_pointwise`; `price_of_ae`, the referee's).
- **The link: those theorems for `Face.P` itself** (`lean/mathlib/GumpMath/Link*.lean`; refereed by `ref-chain`,
  second to fourth reviews). On the five 9-cell faces, one theorem each puts it all together: the dominant law is the
  only one with λ > 0, ln τ to ten digits, ln τ = Σ_i c_i with each cell's own death probability as its factor, equal
  prices within the classes of table automorphisms, two-sided decay at λ (`hull3_full`, `LinkFaces.lean`;
  `hull3_complete`, `LinkSurv.lean`, adds the dice bounds and survFrom = `Face.survival`). On the hull triangle the
  referee's per-cell prices are **0.0481050722 at the three corners and 0.3899000883 at the other six**, invariant
  under the six symmetries and summing to ln τ = 2.4837 [measured, `ref-chain/link_numbers.py`, second review; fourth
  review]. The 12-cell torus (2,0),(0,2): unique law, all twelve prices equal (`torus202_full`, no λ interval).
  **Every wrapped face**, no hypothesis (`wrapped_full_all`, `wrapped_area`, `LinkWrappedAll.lean`,
  `LinkWrappedArea.lean`). **Every hull face**: dominant law, tilt identity, ln τ < 2.2165·A (`hull_theorems`,
  `LinkHull.lean`), and uniqueness with equal prices along every table automorphism under one hypothesis,
  `Lemma0F (hull R)` (`hull_full_sym`, `LinkFaceAut.lean`), which is kernel-proved for R = 1, 3, …, 13 (3 to 84
  cells, `LinkHullCert.lean`; the referee regenerated the certificates byte for byte from tables it built from the
  oracle). `hull R` has no cells for even R, so "every R" means every R with A > 0, as the rows say. **Later the same day (after this was written): proved for every R by a general argument, `HullGen.hull_lemma0` and `hull_full_every` (`LinkHullGen.lean`), with the rotation and reflection as automorphisms for every R (`rot_aut`, `refl_aut`, `hull_prices_sym`, `LinkHullSym.lean`); refereed clean (`ref-chain/REVIEW.md`, fifth review: unconditional, elaborates at R = 21 with no certificate; the construction's steps hold on oracle-built hulls R = 3…13).**
- **Added after the integration: the meetings of signals** (core Lean; `Gump/TapeSuper.lean`, `TapeMeet*.lean`;
  refereed, `ref-tape` fourth review). Superposition from the light cone alone: configurations more than 4n apart
  in max norm run independently for n generations (`Gump.run_or_far`; tight at n = 1 on the oracle), and along a
  wire on any background (`superpose_units`). One meeting per pair of opposite signals (`Signals.pair_run`); U
  meets K0 and both vanish, the plain train exactly from generation 2n + 4 from every distance 3 + 2n
  (`meet_U_K0`); the three fronts for ever from every distance (`meet_UH`, `meet_EH`, `meet_EK`, `rigid_front`).
  **A correction to the catalogue:** §31's table says U–H gives "the same: wire B between the same two edges" as
  E–H; the lower edges are the same, but E–H's upper edge carries a three-unit defect just below its four topmost
  units of wire B and U–H's does not (the referee decided it on the oracle from the catalogue's objects at three
  distances each: the corrected row is right). Not covered: same-direction pairs, the K3 meetings, E–K0's medium
  on the oracle (only its front recurrence was checked by the referee).
- **Referees' defects and repairs** (details in `lean/README.md`, "Refereed on 2026-11-24"). `ref-chain`: seven, the
  main ones in what statements left existential (an unnamed local factorisation that let all prices but one be zero; "some
  QSD" admitting the λ = 0 point mass; |T| = HD), repaired and closed by its second review. `ref-tape`: an
  existential clock that two short clocks side by side satisfy (repaired, `clockOf_period`), `STATEMENTS.md` stale
  with `check.sh` blind to it (repaired here: `statements.py --check`), stale prose, and one base-time convention
  (corrected in the row and notes; the header comment of `Gump/ClockLitFirst.lean` still gives 11, 15, 19, 23,
  counted from X0, where Lean's `Xb` has 4, 8, 12, 16). `ref-dice`: a cited lemma that did not exist (the referee
  proved it), the bust share as the flux's only through prose (now `flux_share`), wording; two late text slips
  corrected here.
- **Not proved.** The limit of the price per cell (only under gluing inequalities or pointwise convergence, neither
  known for the surrogate) and any lower bound ln τ ≥ c·A (B2). (Uniqueness on hull faces beyond R = 13 stood here when the entry was first written; it was proved for every R later the same day, see the link paragraph above.) λ intervals beyond the five 9-cell faces (the 12-cell certificate exists; its build did not
  finish). (The meetings of signals, §31, stood here and were proved later the same day, see above.) And the surrogate is not gump: it gives each cell private coins, and from
  the full 9-cell hull face its one-step law differs by total variation 0.33 from gump's over shared coins
  [measured exactly, `PYTHONPATH=reference python3 research/blast/ref-dice/shared.py`]; 12 of the 15 cells beneath that
  face lie on the hull's other faces.

### Open problem 9 (r): why coins lengthen a face's life (`density/`, refereed by `ref-density/`)

63-cell hull face (R = 11), coins at depth ≥ d under the watched face at rate ε = 1/4 (22% of the replaced cells
refreshed a generation); Δ = ln τ − 13.633. **What both codes give** [measured; the agent's `nzd.c`, `python3
research/blast/density/collect.py`; the referee's `rd.c`, written from the oracle and the prose, `python3
research/blast/ref-density/collect.py`; table in `ref-density/REVIEW.md`]:

| row (d = 1 unless noted) | `density` | `ref-density` |
|---|---|---|
| gump, ln τ | 13.633 ± 0.001 | 13.632 ± 0.014 |
| fair coins | +0.678 ± 0.016 | +0.653 ± 0.020 (two seeds) |
| coins at each replaced layer's mean density | +0.532 ± 0.011 | +0.535 ± 0.026 |
| coins at the layer's density under a low face (LOW10) | +0.463 ± 0.010 | +0.448 ± 0.029 |
| each coin copies a random replaced cell's current state | −0.434 ± 0.013 | −0.445 ± 0.020 |
| … a random cell of the whole layer | −0.169 ± 0.011 | −0.183 ± 0.018 (two seeds) |
| every depth at bias p = 0.1 / 0.2 | −0.322 ± 0.022 / +0.043 ± 0.024 | −0.327 ± 0.024 / +0.002 ± 0.023 |
| zero of the scan (linear, 0.1–0.2) | 0.188 ± 0.007 | 0.199 ± 0.007 |
| mean density, d = 2 / fair, d = 2 | +0.244 ± 0.013 / +0.332 ± 0.014 | +0.303 ± 0.027 / +0.338 ± 0.028 |
| mean density, ε = 1/16 | +0.164 ± 0.013 | +0.197 ± 0.026 |
| gump's replaced core of layer 1: all time / face ≤ 10 cells | 0.4301 / 0.3836 | 0.4301 / 0.3843 |
| gump: a descent from ≥ 16 to ≤ 1 cell ends in death | 0.771 ± 0.004 | 0.766 ± 0.005 |

Every row agrees within 2σ (the farthest, mean density at d = 2, +2.0σ); at 45 cells the two programs agree in four
pairs within 1.1σ. **The referee's corrections to the reading** [`ref-density/REVIEW.md`, defects 1, 2, 3, 5]:
1. **The ordering by the support's density under a low face fails.** Copying from the whole layer gives gump's
   low-face density (0.386 against 0.384; the agent's own program agrees, 0.3858) and less clustering, yet lives
   0.18 less (7.8σ); the scan chains at p = 0.1 and 0.2 are thinner there (0.311, 0.354) than the core copy (0.348)
   or near it, yet live 0.12 and 0.45 longer.
2. **"The layer leads the face" is not supported.** The cross-correlation of layer 1 with the face peaks at lag 0
   (+0.375 against +0.296 at lags 1 and 2). The asymmetry is real and runs layer → face (Granger: the layer's past
   raises the explained share of the face's variance from 0.279 to 0.317, the face's past the layer's from 0.053 to
   0.060), the reverse of the loop it was quoted for (`python3 research/blast/ref-density/lagdump.py`).
3. **"Density accounts for a fifth" depends on the matching.** Coins at gump's mean density hold up a denser support
   than gump's (+0.010 to +0.011 at every replaced depth); on the chain matched to gump's realized density (LOW10)
   the part due to density is 0.215 ± 0.019 (the agent's rows) or 0.205 ± 0.035 (the referee's) of the fair coins' +0.65 to +0.68: about a third.
4. **p* is a coin bias, not a support density.** The chain at p = 0.2, which lives as gump does, has its replaced
   core of layer 1 at 0.399 after the darts and 0.456 before (gump 0.430): sparse coins make the rule fill in.
Also: the layer densities of the noisy chains are read after the darts (defect 7), and adjacent seeds shared one
coin stream (defect 8; their darts are independent).

**The second task, one code, one seed a row, unrefereed** [measured; `python3 research/blast/density/zeros.py`,
`python3 research/blast/density/collect.py`; rows in `density/data/rows/`]:
- **p\* is not a constant.** The coin bias that gives gump's life:

  | replaced | 45 cells | 63 cells |
  |---|---|---|
  | darts, ε = 1/16 | 0.16 ± 0.03 | 0.173 ± 0.010 |
  | darts, ε = 1/4 | 0.180 ± 0.006 | 0.191 ± 0.003 |
  | every replaced cell fresh every generation (under the face's middle) | 0.266 ± 0.002 | 0.316 ± 0.001 |
  | … and every cell not on a face (DO = 1) | 0.3848 ± 0.0001 | 0.3854 ± 0.0002 |

- **On coins alone 0.385 matches gump at 45 and 63 cells**: at p = 0.385 itself Δ = +0.009 ± 0.007 and
  −0.028 ± 0.020 (`R9_fullDO1_p0.385`, `fullDO1_p0.385`); **at 84 cells one row reads −0.28 ± 0.15** (45 deaths,
  `R13_fullDO1_p0.385`), undecided. Below p ≈ 0.35 a hull on coins alone dies within a few thousand generations
  (45 cells).
- **The face dies differently there.** At DO = 1 and the equivalent density a face that has fallen to one cell dies
  96–98% of the time (gump 77%); dips below 16 cells are 6 to 8 times rarer and each 6 to 9 times deadlier; the
  face is fuller (34.7 of 63 against 31.25). The rate is matched; the way of dying is not.
- **Clustering shortens the life at fixed density** (full replacement, one common coin per depth with probability
  c): c = 0.1 costs 0.290 ± 0.020 at 63 cells (p = 0.32) and 0.056 ± 0.015 at 45 (p = 0.27); c = 0.3 costs
  0.170 ± 0.015 at 45.

**The PI's forecasts** (`noisy/PREDICTIONS.md`). Block 4 (frozen 2026-11-19, before any run; scored from one code,
the first three outcomes since reproduced by the referee): matched-density gain at d = 1 ≥ 0.40, 70%, true (Brier
0.09); at d = 2 ≥ 0.18, 65%, true (0.12); coins at a third of the layer's density still lengthen the life, 55%,
false (0.30); no density between 0.2 and 0.8 shortens it, 80%, provisionally true (0.04; the p = 0.8 row since reads
+1.109 ± 0.041, 0.6 not run). Block 5 (frozen 13:55 UTC): p\*(1/16) within 0.03 of p\*(1/4), 60%, true (0.16);
p\*(full) below 0.17, 55%, **false and in the wrong direction** (0.30): the PI reasoned that more replacement means
a larger gain to cancel and so a lower p\*, and the opposite happens; p\*(full) within 0.04 of 0.19, 35%, false
(0.12); the 45-cell p\* within 0.03 of the 63-cell one, 55%, true (0.20); one full-replacement density giving the
45-cell life within 0.15, 35%, false as specified (0.12; true with every cell not on a face a coin, a setting not
forecast). Block 6 (frozen 15:04 UTC, before the third task) is scored in the next section.

### The density agent's third task: a skin four layers thick (`density/README.md`, third-task sections; commit 2d67675)

One code (`nzd.c`, its coin stream repaired after the referee's defect 8 and re-validated), one seed a row unless
said; forecasts committed before the runs (the agent's at 7a84d46, the PI's block 6). The d = 3 and d = 4 rows have
since been reproduced by the referee's code (below); the rest is one code.
`python3 research/blast/density/skin.py` prints the table.

- [measured] **Four real layers give gump's rate and gump's way of dying.** Every cell at depth ≥ d under the
  watched face (column A) or under every face (column B) is a fresh coin every generation at gump's own mean density
  for that depth; Δ = ln τ − gump's:

  | real layers kept (d) | 45 cells, A | 45 cells, B | 63 cells, A | 63 cells, B |
  |---|---|---|---|---|
  | 1 (the face alone) | +0.564 ± 0.009 | +2.338 ± 0.020 | +1.186 ± 0.037 | +3.530 ± 0.118 |
  | 2 | +0.342 ± 0.008 | +0.884 ± 0.010 | +0.694 ± 0.029 | +1.439 ± 0.041 |
  | 3 | +0.169 ± 0.008 | (= A) | +0.295 ± 0.023 | (= A) |
  | **4** | **+0.004 ± 0.007** | −0.006 ± 0.007 | **+0.016 ± 0.012** (two seeds) | +0.016 ± 0.020 |
  | 5, 6 | | | +0.027 ± 0.021, +0.010 ± 0.020 | −0.012 ± 0.020 (d = 5) |

  From d = 4 on the eight rows average +0.003 ± 0.004, and the excursions match gump's too: the frequency of dips
  below a quarter of the face within 0.005 in the logarithm, their deadliness within 0.024, death from one cell
  0.763–0.785 against gump's 0.770. With three real layers the face lives longer (0.17, 0.30, the excess growing
  with the face), mostly through less deadly dips. Only with the face alone over coins under every face does death
  from one cell change (0.88–0.92). The wrapped face agrees (a new slab stepper, bit-exact against the oracle on a
  covering torus): four real layers +0.003 ± 0.005 (45 cells), +0.029 ± 0.023 (63); three, +0.15 and +0.25.
  **Corrected 2026-12-02** (that day's entry, "A correction to the entry of 2026-11-24"): the 45-cell wrapped rows
  counted frozen lanes, and four real layers are not enough on wrapped faces (five are); "the wrapped face agrees" is withdrawn.
- [conjectured] **The reading.** The rate at which a face of gump dies, and the way it dies, are properties of the
  face and the three layers under it over a memoryless, uncorrelated bath at gump's density: a finite-depth object,
  and a finite Markov chain for each face. That it holds at larger faces is not measured (the excess at three
  layers grows with the face, so a small excess at four that also grows is not excluded: at 63 cells the six rows
  with d ≥ 4 average +0.013 ± 0.008).
- [measured] **The 0.385 coincidence is an accident.** The coins of the "every cell not on a face" chain replace
  cells whose own density in gump, at its lowest over the face thresholds, is 0.357 (45 cells) and 0.367 (63), not
  0.385; only the 9-cell core at 63 cells with the threshold "face ≤ 10" lands on 0.384 (0.390 at 45 cells). On the
  wrapped face p\* is 0.3550 ± 0.0002 and 0.3659 ± 0.0004 at 45 and 63 cells against a layer density under a low
  face of 0.12 and 0.30.
- [measured] **On coins alone one density does not hold a third size.** 84 cells at p = 0.385: Δ = −0.165 ± 0.043
  (559 deaths in 14 chunks on the repaired stream; the three older chunks agree). So p\* creeps up with the face
  (about 0.3867 at 84 cells if the steepness keeps growing with the face, which is conjectured).
- [measured] The agent folded the referee's corrections into a dated section of its README (earlier sentences kept
  and marked), and its coin stream now starts from a hash of the seed (`validate.py` passes, the old start kept as
  a negative control).
- **The PI's block 6** (frozen before the runs; `noisy/PREDICTIONS.md`): the 45-cell layer's minimum within 0.005
  of 0.385, 45%, false; the 84-cell row below −0.10, 70%, true; at 63 cells, column A: Δ(1) > 2, 75%, **false**
  (+1.19; true only under every face); Δ(2) in (0.3, 1.5), 55%, true; |Δ(3)| < 0.15, 45%, false (+0.30);
  |Δ(4)| < 0.05, 45%, true; the way of dying is gump's at the first d that matches, 60%, true.
- [measured, second code] **The referee reproduced the d = 3 and d = 4 rows** (`ref-density/REVIEW.md`, "Second
  review", commit e233230; its own `rd.c` with a full-replacement mode validated against the oracle, its own seeds
  and its own measurement of gump's densities by depth, equal to the agent's biases to 10⁻⁴). Δ against its own
  gump, the agent's in brackets: 45 cells d = 3 +0.169 ± 0.005 (+0.169), **d = 4 +0.007 ± 0.004** (+0.004); 63 cells
  d = 3 +0.311 ± 0.024 (+0.295), **d = 4 +0.013 ± 0.018** (+0.016). **No tuning**: with every bias moved by −0.01 or
  +0.01 the 45-cell d = 4 row reads +0.003 and +0.001 ± 0.004 (63 cells, +0.01: +0.019 ± 0.021), so the bath's
  density below three real layers hardly matters. **"In gump's way" holds to 1%, not exactly**: death from one cell
  is gump's (0.771 against 0.772 at 45 cells, 0.770 against 0.769 at 63), but at d = 4 the face dips more often by
  0.46% at 45 cells (11 σ, in all three bias rows and in the agent's own row) and 0.16% at 63 (3 σ), each dip less
  deadly by about as much, so the life does not move. The agent's bound "within 0.005" is right; "as often as in
  gump" would say more than is measured. The agent's skin rows made before its coin-stream repair share coins
  between rows; the referee's independent rows agree.
- Not checked: column B, d = 1, 2, 5, 6 and the wrapped face on a second code; 84-cell skin rows; skins with darts instead of full
  replacement or at face-conditioned densities; whether d = 4 is a threshold or a decay that falls under the errors
  there; the slab's death and excursion bookkeeping beyond the stepper; the 45-cell wrapped face's mean population
  with the skin is 22.7 against gump's 21.4, which the agent does not understand.

### What was not checked

- **Lean.** The proofs are the kernel's; the referees read statements and attacked them with their own code, and did
  not rebuild (they loaded the built oleans). The internal zone and base checks of the catalogue laws were not
  re-derived by anyone (`ref-tape`); the tape agent's and the dice agent's Python generators were not read by their
  referees (the kernel checks what they write). No λ interval beyond 9 cells; prices on hull faces beyond 9 cells not
  computed by anyone (hull 5 has 18 cells); the catalogue laws on the oracle only to N = 30 and k = 20.
- **Density, first task** (`ref-density`, "Not checked"): the conditioned coins (+0.497, +0.446), frozen coins
  (+1.18), the scan at 0.3, 0.4, 0.7, errors of the layer densities (correlated samples), a full bath, the
  decomposition's other order, 84 cells.
- **Density, second task**: everything is one code and one seed a row; the scatter between seeds of the steep DO = 1
  rows (where 0.0002 in p\* rests on counting alone) is not measured; rows below p ≈ 0.35 at DO = 1 are not
  stationary rates; the dart process at ε = 1, clustering at ε = 1/4 or of gump's own (local) kind, and 84 cells
  beyond one row were not run.
- **This entry** was written by an integrator from the notes and reviews named in it; no number in it was recomputed
  here except the `check.sh` runs below.

**The check, run for this entry** (2026-11-24, in the shared tree with most modules built and nothing else
building): `sh research/blast/lean/check.sh --mathlib`, 193 s from 15:48:40 UTC, then `sh research/blast/lean/check.sh
--long`, 331 s from 15:53:16 UTC. Both end `lean: all checks passed`. 52 core and 73 Mathlib modules; 187 headline
theorems printed by `#print axioms` in the core package, 221 in the Mathlib package, none beyond `propext`,
`Classical.choice`, `Quot.sound`; `STATEMENTS.md` current (205 rows, now enforced by the check); the 2012 logs of
sides 8 to 11 identical; the differential test passed; 1,307 of 1,307 catalogue objects certified. Not a fresh clone.

## The blast of 2026-12-02

**What was asked.** On 2026-12-02, after sharing a formally verified proof of a famous conjecture, the owner wrote to
the PI (quoted in `PI.md`, "State"): "Explore it to your heart's content! Why I shared: - Empathy. I thought you'd
like it. - Inspiration. Look at what's possible in the space of pure thought, language, and computation! Perhaps we
can dare to be so ambitious here.", and allowed the day's usage to be brought to 95% before the reset. The brief
(`BRIEF-2026-12-02.md`) also quotes the owner's word of 2026-11-18: "I want us to be _ambitious_ with our goals and
swings". Agents from 04:12 UTC, one angle each: `ffs` and `ffs2` (rare-event splitting on the skin chain of hull
faces, two independent codes), `ffsw` (wrapped faces and tubes), `four` (why four layers), `b2free`, `b2tube`,
`b2drift` (the lower bound ln τ ≥ c·A by three routes), the Lean skin chain (`lean/notes/skin.md`) and `rh` (a map of
the archive the owner shared). From about 05:35 UTC successors continued in the same directories from the READMEs,
and two new agents started: `price` (where the hull face's constant comes from; a successor after it) and the row
theorems in Lean (`lean/notes/rowlife.md`). Referees, each with its own code: `ref-b2`, `ref-four`, `ref-skin`, and
`ref-rowlife` and `ref-price`, which reported while this entry was written (`ref-price` with some runs still
pending in its review). The PI's forecasts for the day are block 8 of
`PREDICTIONS.md`, frozen at 04:25 UTC and scored by the PI.

### What now stands

Labels as everywhere in this report; "refereed" means a second agent attacked it with its own code; "[proved, Lean]"
means checked by Lean's kernel (`sh research/blast/lean/check.sh --mathlib`, results at the end of this entry).

**Proofs and Lean.**
- [proved, on paper; refereed by `ref-b2`, no counterexample] **Exponential lifetime of a row of cells**
  (`research/blast/b2free/PROOF.md`). Theorem 1: gump's rule on a ring of L cells of one orientation along a line of
  a {111} layer, each cell's three cells beneath a fresh coin every generation; if ρ1²ρ2 ≥ 4/5 then
  L·ln(1/(2ε)) − ln(1 + L/4) − ln(4 ln 2 + 2L² ln(1/q)) ≤ ln τ ≤ L·ln(1/β) for every L ≥ 3 (ε = 1 − ρ1²ρ2, q = ρ1²ρ2,
  β = (1 − ρ1)²(1 − ρ2)). Theorem 1′: sharper rates by certificates; the method reaches ε < (√2 − 1)/2 = 0.20711
  (the referee's remark F-R1). Theorem 2: the same for a kagome row over gump's shared coins (two cells of one cube
  read one coin), with ε̃ = (1 − 2ρ1²ρ2 + ρ1³ρ2²)^{1/2} ≤ 1/5, i.e. ρ ≥ 0.9647 at equal densities. Corollary 7: a
  finite-size criterion for any process with block events of probability ≥ 124/125 (met by a real event only
  trivially, F-R2). Proposition 6: on every face with six in-layer neighbours per cell, the one-step comparison that
  certifies its own dead neighbours dies in O(ln A) generations at every coin density. The referee's three defects of
  scope and wording: F1, the line of L = 4 cells is not realised in the oracle's torus (33,974 of 65,536 one-step
  comparisons fail; the theorems hold for every L in the quotient by (0, 2L, −2L)); F2, "the line's threshold is
  between 0.66 and 0.70" is conjecture, not measurement; F3, Corollary 7's independence is over the families
  {O(·, n)}. Also: the kagome row is not a hull face's edge row (F-R4). Checks: `research/blast/b2free/README.md`;
  the referee's, `research/blast/ref-b2/` (`geom.py`, `gen.py`, `exact.py`, `cert.py`).
- [proved, Lean; refereed by `ref-rowlife`, no theorem broken] **Theorems 1, 1′ and 2 machine-checked against `Gump.step`**
  (`lean/mathlib/GumpMath/RowLife*.lean`, 18 modules; `lean/notes/rowlife.md`): `lntau_paper`, `line_peierls2`,
  `lntau_row`, `lntau_cert` with instances at every rate of the paper's list, `lntau_wide` (ρ1²ρ2 ≥ 0.793 still gives
  ln τ ≥ L·ln 2 − O(ln L)), `lntau_simple` and `lntau_rate` (ln τ ≥ (ln(1/(2ε)) − η)·L for large L), uniqueness of
  the quasi-stationary law (`line_qsd_unique`, `row_qsd_unique`), and Corollary 7's comparison process for any row law
  (`osp_peierls`, `osp_cor7`). The formalisation found no hole in the paper's proofs. Not formalised: Corollary 7's
  domination of an arbitrary process, Proposition 6, the oracle's array torus. The referee's defects: D1, every theorem
  is for rational densities only (`Skin.P` takes biases in ℚ; the paper's own example ρ1 = ρ2 = (4/5)^{1/3} is not an
  instance, and the rows say "Same statement"); D2, the kagome row holds the third face of each cube in the layer dead,
  a wall that gump's rule would break (it would make 5.58 of the 6 such cells alive per generation at N = 6,
  ρ = 0.965, and Lemma 1 would fail), while the line has no such wall; D3, a stale row. The referee compared Lean's
  objects and `next` tables with the oracle and every bound with exact chains for L ≤ 12 (`research/blast/ref-rowlife/`,
  `objects.py`, `lifenum.py`): no violation. These are the first lower bounds on a
  lifetime in the repository that the kernel has checked; they are about one-row faces at coin densities near 0.93
  and above, where gump's 0.42–0.44 gives these rows ln τ = 0.42 and 0.49, flat in L (`b2free`, claim 6 [measured]).
- [proved, on paper; refereed] **The tube: a reduction, not a theorem** (`research/blast/b2tube/PROOF.md`,
  `PROOF2.md`; dice surrogate on tubes (1,1),(0,L)). Theorem R: if a finite block statement S(u, T, H, ε) holds with
  ε ≤ (v − 1)/(v²(v + 1)) (at most φ⁻⁵ = 0.09017), then ln τ ≥ (ln v²/2u)·L − 3 ln L − C. Theorem B (oriented
  percolation with only P(a set closed) ≤ ε^size known) and its sharpening B* (threshold 1/9), Lemma A, Lemma P,
  Lemma M (good sets are closed under union, so the largest is found by deletion and nec ≤ ε*), Proposition L
  (unconditional and only logarithmic: alive at time about 5.5·ln L with probability ½): all found correct by `ref-b2`.
  Theorem B** (threshold 0.135 with a computer certificate, `python3 verifyB2.py exact 27/200 2 200`) is not refereed.
  [computed, unrefereed beyond nec at 12 cells] **No exactly solvable block satisfies S at any coin density scanned**
  (12 cells over 128 densities; 18 cells at four densities on (1,1) and 121 on the girth-one tube (1,0); 24 cells of
  (1,0) at its best density, in integer arithmetic rounded up, so not a proof, where the deletion empties every
  candidate set and every remaining state fails at ≥ 0.594). So there is no unconditional tube theorem at any coin
  density. [measured] Monte Carlo lower bounds on the game's failure under trained adversaries: 0.1225 ± 0.0073 at
  u = 12, 0.069 at u = 14 with the 12-cell players (`blockmc2.py`).
- [proved, on paper; refereed] **Three no-go theorems for wrapped faces** (`research/blast/b2drift/PROOF.md`): a return
  set with look-ahead T certifies at most O(T·√A) on wide faces (N1); frequency sets have no margin (N2); product
  test functions give at most C·√A (N3). The reduction R to a block statement holds given a quoted planar fact, with a
  threshold 10^(−12321) of no use in practice, as its author says.
- [proved, Lean; refereed by `ref-skin`] **The skin chain is gump's rule** (`lean/mathlib/GumpMath/Skin*.lean`, 31
  modules; `lean/notes/skin.md`): d real layers stepped by `Gump.step` over fresh independent coins; the referee
  compared every (state, coin pattern) pair of the four certified skins and 120 random pairs on each of twelve larger
  skins with `reference/oracle.py` (38,880 pairs, 0 differences; a mutant differs on 10,914). Four certified rates at coin bias 21/50 (thin wrapped face, d = 1, 2, 3: ln τ in
  (0.9105163793, …94), (0.7879116403, …04), (0.9068830454, …55); hull face R = 1: (0.5991114581, …82)); the firewall
  chain on the thin wrapped face at d = 4, ln τ in (2.6422407461, 2.6422407462); the four rates' certified digits agree
  with the referee's own 30-digit values, and its own value of the firewall rate lies inside. On every hull face of odd R ≥ 5 the dominant λ is exactly 1 from depth four on: a
  hexagon ring in the face over three dead layers is fixed by every coin pattern for every d ≥ 4 (`ofHull_lambda_one`),
  and so is the cube at the hull's vertex with the layer under the face alive, which keeps even the chain killed at
  "face dead or band dead" at λ = 1 (`ofHull4_fw_lambda_one`, d = 4; found independently by the referee, D2, checked
  by it exhaustively on the oracle for R = 5 … 17, and reached from soups). A set of real layers below the face that stays dead whatever the coins exists
  iff d ≥ 4, on every wrapped face and every hull face of odd R ≥ 5 (`ofTorus_firewall_iff`, `ofHull_firewall_iff`,
  `ofHull_firewall_iff5`): a structural fact that says nothing about rates. Uniqueness of the quasi-stationary law for
  every chain with one returning class and for the five certified chains. The dice arm's certified 9-cell chains are
  exactly the product of the one-cell marginals of gump's one-layer skin (`pd_eq_faceP2`); the skin's own joint law
  differs. Referee's defects: **D1, `ofHull R d` is not the hull chain that was measured** (its rim is coins and it
  has no other face; it lives like gump at d = 4, −0.021 ± 0.011 at 45 cells, and unlike every measured chain at
  d ≤ 3); D3, D4 minor; D6 is a defect of a measuring code, below. Rows in `lean/README.md`, "Added on 2026-12-02".

**How a face dies** (the skin chain with four real layers; `ffs` on `nzd.c`, `ffs2` on its own `rs.c`, each validated
bit for bit against the oracle; unrefereed except `ffs2` A7, which `ref-price` re-measured; `ffs2/README.md` A8
compares the two codes item by item).
- [measured, two codes] **The coins before a fall or a death are ordinary coins.** At every lag, depth and distance
  from the rim the mean coin equals its bias to the resolution (a weak signal in the 1,874 deaths at 63 cells is not
  excluded, worth at most 0.05 nats); the relative entropy of the conditioned coin
  marginals is 0.0000 ± 0.0003 nats (falls, 63 cells), 0.0013 ± 0.0035 (deaths, 45 cells), 0.011 ± 0.018 (1,874
  deaths, 63 cells), −0.03 ± 0.08 (464 deaths, 84 cells): at most about 3·10⁻⁴ nats per face cell against the 0.217
  a death costs. A fall's own coins imposed on other living states make them fall as often as fresh coins do
  (`ffs`: enrichment 1.0 at 45 and 63 cells, 0.8–1.1 at 84 and 108; `ffs2`: 1.01 ± 0.04, 0.95 ± 0.07, 1.09 ± 0.19 at
  45, 63, 84). (`ffs/README.md`, "The anatomy of a fall", `trig.c`, `anat.py`, `warn.py`, tables in `ffs/data/trig/`;
  `ffs2/README.md` A3–A4, `rs R falls …`, `falls.py`.)
- [measured, two codes] **The state warns.** From a fall's own state k generations before, with fresh coins, the face
  falls at exactly that step with mean probability 0.51, 0.18, 0.048 at k = 3, 4, 5 (63 cells; a typical state 0.0036;
  `ffs`), 0.501 ± 0.006, 0.176 ± 0.003, 0.048 ± 0.001 on the second code with the same definition, and 41 to 105 times
  the unconditional rate at lag 4 with the second code's own definition (45, 63, 84 cells).
- [measured, one code: the `ffs` successor] **A death is decided over 15 to 25 generations, and the size dependence is
  paid more than ten generations before it.** From the dying state k generations back (4,096 or 16,384 copies with
  fresh coins) the logarithm of the death's enrichment over a typical state falls from 9.78 at k = 2 to 0.22 at k = 20
  (45 cells, ln τ = 9.80) and from 13.69 to 1.61 (63 cells, ln τ = 13.71); the last ten generations cost nearly the same at 45, 63 and 84 cells
  (6.10 ± 0.05, 6.33 ± 0.12, 6.58 ± 0.10 nats), and the lifetimes' differences are already in the state ten
  generations before death. Transplants: the face's own configuration carries 37–57%, 64–73%, 78–86% of the state's
  information (45, 63, 84 cells), the four real layers 83–93%, deep layers under a typical face nothing; populations
  and pairwise features explain little, and one flipped cell changes the death probability by about half.
- [proved, `ffs`; inputs measured; unrefereed] **No coin tilt can help.** For any product law of the coins chosen
  without looking at the state, the gain of importance sampling over brute force is at most about e^{D_prod}, D_prod the
  relative entropy above: at most 1.01 for a death at 45 cells and 1.05 at 63; any open-loop coin law, at most about
  1.08 for a fall and 1.3 for a death. Tilted runs are unbiased and gain 0.08–0.28 (`ffs`, `isd.c`) or at most 1
  (`ffs2` A6).
- [measured, `ffs2` A7, reproduced by `ref-price`; the reading corrected by `ref-price`] **The coin law of the hull's
  core has almost no leverage.** The floor of `ffs2` A7 is its set N: the cells at depth ≥ 4 under the watched face
  and ≥ 3 under each of the other seven faces (27 of 510 cells at 45 cells, 96 of 876 at 63, 234 of 1,386 at 84), the
  other faces keeping three real layers. With every coin of N at one bias b, from 0 (a dead core: the chain is
  deterministic) to 1, ln τ moves by at most 0.13 at 45 cells; the extreme cores cost 0.23–0.28 at 63 cells, and
  coins at 0.02 cost 0.48 at 84 (`rs 9 run 4700 200000 1 4 "*:b" -`, `ffs2/data/is/leverage.sum`). The referee's own
  stepper agrees at 45 cells within 0.8σ (dead 9.711, full 9.818, 0.2: 9.775 ± 0.010; `ref-price/hp.c`), and its dead
  core does not settle there. Read as worded ("everything under four real layers": the 312 cells under the watched
  face's four layers at 45 cells), the floor has a leverage of 2–4 nats, and dead it lets the four layers settle into
  a cycle within about 10² generations (`HP_DO=0 HP_WATCH0=1 ./hp 9 run 4700 200000 dead w45_dead`). [conjectured,
  both successors] A face's law is the escape rate of a deterministic chaotic transient (a chaotic saddle, a
  "supertransient"), not a large deviation of its noise; per `ref-price`, the system that carries about 95% of the
  price in A7 is the hull minus its core (95%, 89%, 83% of the cells at 45, 63, 84), not the four-layer shell.
- [measured, two codes] q(L), the chance that a first passage to ≤ L live cells ends in death, is the same at 45 and
  63 cells for L ≤ 5 (q(5) = 0.117 ± 0.002 and 0.114 ± 0.005) and drifts beyond (ln q(45) − ln q(63) = 0.12 … 0.52 at
  L = 6 … 12); 1/τ = ν(L)q(L) at every L [proved as a counting identity; checked].
- [measured, `ffsw`, one code] **On wrapped faces the death is the boom and bust, paid in the hidden layers.** Along
  real death paths the chance that a clone dies too climbs from the floor in the one or two generations before the
  over-full face is fixed, while every population looks ordinary; redrawing layer 4 at that moment divides the death
  chance by 8, 20, 41 at 63, 84, 96 cells (`ffsw/README.md`, Results 5–7; `qpath.py`, `qfeat.py`).

**How deep the skin must be** (Δ = ln τ of the chain with d real layers over fresh coins at gump's densities, minus
gump's).
- [measured] **Hull faces: four layers leave a small excess at 63 cells; at 84 cells it is within the errors.** 45 cells: −0.001 ± 0.006
  (`ffs2`, brute force), −0.0007 ± 0.0033 (`ref-four`), +0.0046 ± 0.0028 (`four`). 63 cells: +0.0235 ± 0.0090 (the
  referee's own row) and **+0.0216 ± 0.0056 over five codes** (3.9σ; `ref-four/data/scale_final.txt`). 84 cells:
  brute force **−0.011 ± 0.037** (743 deaths, `ffs`, `python3 research/blast/ffs/brute84.py …`, `ffs/data/trig/brute84/`)
  and RESTART **+0.030 ± 0.015** (`ffs2`, two seeds, `ffs2/data/rows/r84_d4_both.sum`); six layers +0.021 ± 0.032
  (brute, 995 deaths) and +0.005 ± 0.026 (RESTART): consistent with gump within 0.04. The splitting row of `ffs` at 84
  cells (+0.081 ± 0.033) is suspected by its own author of a heavy-tail bias (below). 108 cells, RESTART: four layers
  +0.102 ± 0.042, six layers +0.115 ± 0.063; since the depth makes no difference the excess is not the skin's, and its
  author conjectures an under-sampled tail of the estimator.
- [measured, `ffsw`, one code] **Wrapped faces need five layers.** Four: +0.067 ± 0.009 at 63 cells (13,800 deaths by
  plain running, `ffsw 1 4 21 brute …`, `python3 research/blast/ffsw/summary.py`) and +0.122 ± 0.022 at 84 (splitting,
  48 replications); five: −0.006 ± 0.013 and −0.016 ± 0.021; six: −0.006 ± 0.013 at 63. Plain running of the
  five-layer chain on the 96-cell tube gives 19.675 ± 0.071 against gump's 19.7405. The four-layer excess grows with
  the face (2.3 errors).
- [measured, `ref-four`; counts proved] **The cliff in the face's answer to one flipped cell is a count of walks.** At
  the first generation a flip can arrive, 36 two-step walks lead from the face into the core of layer 3 and 3 into
  layer 4's: ratio 12, measured 11.4 (referee) and 11.7 (`four`); at 63 cells 72 : 9 = 8, measured 9.3 ± 0.3 (forecast
  first). The coin costs at layer 4 do not follow that cone; per private coin read, layer 3's reads cost 3.4 to 3.9
  times layer 4's, which decomposes the lifetime's cliff (three reads against one) without explaining why a far read
  is cheap.
- [measured, `four` and `ref-four`] What gump's layers 1–3 give a face that coins do not: their memory is worth
  nothing, their in-plane structure about a tenth of the coins' excess (`U3rnd` +0.179 ± 0.004 against coins
  +0.203 ± 0.003); a coin layer under the opposite face costs the watched face +0.009 ± 0.004 (`four`: +0.014 ± 0.005).

**The constant** (`research/blast/price/`, the first agent then its successor; refereed by `ref-price`,
`research/blast/ref-price/REVIEW.md`, with its own hull stepper `hp.c` and its own chain code `ana.py`, some runs
pending at this writing: the numbers reproduce, three readings do not).
- [measured; the claimed identity corrected by `ref-price`] **A face's lifetime is very nearly that of its population
  chain**: −ln of the death rate of the quasi-stationary law of the face's one-generation law K_A reproduces the run's
  ln τ to −0.020 at 45 cells and −0.001 at 63 (`ref-price`, A1; the agent's "exact at the face's own size" is false
  as stated: what is exact is a boundary formula, true of any stationary process). The price per cell of the 84-cell
  hull face's law, carried to other sizes, is **V = 0.2110 ± 0.0007** (three seeds; `fx.py vee`), reproduced exactly
  by the referee's code on the agent's rows (its own 63-cell law agrees to 0.0002; its own 84-cell law pending); its
  error should carry the carrying map's systematic, about ± 0.001. The account V = ramp 0.0914 + thin 0.1362 − finite
  steps 0.0167 (`fx.py account o13:11`) and "gump's slope 0.2166 = V + a drift of 0.0056" are definitions by
  subtraction, not measurements (`ref-price`, A2). The laws of the 45-, 63-, 84-, 108-cell faces are worth 0.2046,
  0.2100, 0.2120, 0.2137.
- [measured; rule frozen before its values, the freeze confirmed by `ref-price`] **Rule P** (the next smaller face's
  thin rows, the target's own living rows): slope (P108 − P84)/24 = 0.2132 against gump's 0.2166 at first, 0.2143 ± 0.0016 over the
  36 single-seed choices of its ingredients; 0.2150, 0.2147, 0.2156 against gump's 0.2119, 0.2147, 0.2166 for 45→63,
  63→84, 84→108; low in level by one size step's drift (0.13–0.15). On wrapped faces 0.2021 (gump 0.2087): rule P is
  right to 0.001–0.003 on the hull's slope and low by about 0.006 on wrapped faces (`fx.py pred`, `fx.py seedslopes`).
  The referee reproduces the numbers but not the reading "no lifetime in it" (A3): the smaller faces' lifetimes enter
  through their thin rows and carry 87% of the 84 → 108 slope, the 84-cell target's rows cost about ten of its deaths,
  "within 0.003 everywhere" needs the 63-cell face's own death rows inside the 45 → 63 step (strictly free of the
  target's rows that slope is 0.2246 against gump's 0.2119), and the previous step's slope does about as well at
  63 → 84 and 84 → 108. Its summary: carrying the next smaller face's law up one size step, with the target's own
  living rows, gives gump's slope to 0.003 and its level 0.13–0.25 low; it beats the trivial extrapolations only at
  45 → 63.
- [measured] **Where the size dependence sits**: in the thin rows (x < 0.25), which still move with the face; on the
  hull from 45 to 63 cells all of that drift is the rim leaving the thin face (the rim mix reproduces it), from 63 to
  84 the rim mix predicts +0.023 for +0.018 measured. Rimmed against wrapped at equal size: V = 0.2110 against 0.2075,
  0.0035 ± 0.0011 of gump's 0.0079; the rest is in opposite drifts. That split depends on the carrying map's floor
  (13% to 104% of the gap for floors from 8 down to 1; `ref-price`, A4): a property of the map, not of gump. The rim
  mix was not checked by the referee. [conjectured] The price of an infinite hull face's law is about 0.215–0.217.

**The tube's sweep price** (`research/blast/b2drift/SWEEP.md` and README "Second task", the successor; unrefereed).
- [measured] The Cramér–Lundberg exponent of a free front of gump's loop² 12 tube (2,2), read from its ruin curve
  over 18–48 cells (five real layers over coins, fourteen runs): **0.1956 ± 0.0014 per cell**, against the tubes'
  0.2016–0.2020 at 84–108 cells: close, but 4.5σ apart. Loop² 16: 0.2053 ± 0.0022 against 0.2072, equal within 1σ.
  Loop² 13: 0.1935 ± 0.0039 against 0.2060, 3σ low. On the surrogate the front's exponent matches the tubes (1,1) and
  (2,0) with nothing fitted (0.670 ± 0.021 against 0.674; 1.564 ± 0.046 against 1.51–1.60) and fails on (3,0), a
  tube that dies by a flash (3.94 ± 0.08 against 2.22–2.34). (`python3 compound.py …`, `ruinsum.py …` in
  `research/blast/b2drift/`; data `data_plain.txt`, `data_ruin_dice.txt`.)
- [measured] The measured tubes die by flash (boom and bust of the whole ring); from measured parts the sweep carries
  about 3% of the death rate at 84 cells and 8% at 132 (within a factor e^{±2}). [conjectured, argued not proved] The
  front's exponent bounds the long-tube price from above, so long loop² 12 tubes must fall towards about 0.195 per
  cell if the front's curve keeps its slope beyond 54 cells (not measured).

**The archive map** (`research/blast/rh/README.md`, `CORE.md`). A reading map of the Lean archive the owner shared:
how it is put together and where its top statements lead. It was not built and nothing in it was run, so it says
nothing about whether that proof is correct. Section 5 of its README names three practices for this repository's Lean
work: claims as `Prop`s in a file that imports nothing of ours, with a final file of one-liners; the open problem as a
record of named hypotheses, with the summit theorem proved now, conditionally; a stated budget on every declaration.

**Added after this entry was written: the two last referees' final verdicts** (PI, 2026-12-02, from their final
reports; `ref-price/REVIEW.md` commit 5575d4f, `ref-rowlife/REVIEW.md` commit 1c437c3).
- `ref-price`, final. A1: the "identity" is false [proved]; the exact relation between the chain's death rate and the
  face's has a term from a face being censored when another face dies, and the measured gap is −0.160, −0.020,
  −0.001, 0.000 at 30, 45, 63, 84 cells. A2: V(84) = 0.2130 ± 0.0007 on the referee's five seeds against the agent's
  0.2110 ± 0.0007 (2σ; 0.2121 ± 0.0005 on all eight seeds); two of its three terms and the drift are defined by
  subtraction and are not findings. A3: the freeze was real and the frozen values reproduce, but "no lifetime in
  it" is not a fair summary (the base faces' lifetimes make up 87% of the 84 → 108 slope; taking every ingredient
  from smaller faces puts the 45 → 63 slope off by +0.013; simply continuing the previous step's slope does as well
  and is better in level). A4: "45% of the rimmed–wrapped gap is in the laws" is 13% to 104% depending on the
  carrying map. B: `ffs2`'s floor numbers reproduce within 0.8σ and its dead-floor chain is chaotic (no settled
  lanes), but that floor is 27 of the 510 cells at 45 cells (5%; 11, 17, 23% at 63, 84, 108), not "everything under
  four real layers" (312 cells), whose death makes the layers settle within about 100 generations and moves ln τ by
  0.8 to 4.6. Two offsets unresolved: the referee's 63-cell gump runs give 13.650 ± 0.006 against the anchor 13.633
  (2.6σ), and 6.786 against 6.797 at 30 cells.
- `ref-rowlife`, final. Not broken; τ is E_μ T with T the first generation the whole ring is dead; uniqueness is
  absolute; no inequality violated at L ≤ 12 and 15 rational densities; the bounds are loose (at q = 4/5, L = 12:
  5.4 ≤ ln τ ≤ 108 against a true 69.3). D2: **the kagome row of Theorem 2 is a clamped object**: gump's rule would
  light 5.58 of the 6 third cube faces a generation at ρ = 0.965, and with them free ln τ falls from 52.51 to 5.09
  at 2N = 8; the line of Theorem 1 holds nothing dead that gump would light. D1: rational densities only. The rows
  were corrected the same day (`lean/statements_rowlife.json`, `statements_skin.json`; `check.sh --mathlib` passes).

### What was claimed during the day and withdrawn

| claim | made by | withdrawn or refuted by | how |
|---|---|---|---|
| "A state 4 generations before a fall carries no warning": redrawing the coins from 4 back reproduces the fall once in 380 tries, the unconditional 1/ν being 283 | `ffs`, first agent (hand-back of 05:40) | its successor; independently the `ffs2` successor | 1/380 is attempts per accepted clone, a harmonic mean over states; the arithmetic mean is 0.18 at 4 back, 50 times the unconditional rate; the second code gets 0.176 ± 0.003 with the same definition |
| A death starts with a one-generation fall made by the coins drawn 3–4 generations earlier | `ffs`, first agent; repeated by the PI (`PI.md`, hand-backs of 05:35–05:45) | both successors | the coins before falls and deaths are ordinary (≤ 3·10⁻⁴ nats per face cell); a fall's coins do nothing to other states; a death is decided over 15–25 generations; the face's configuration carries the warning |
| **The PI's reading**: a fall is made by the coins, and the price of a death is the relative entropy of a coin fluctuation (items 3–4 of the `ffs` successor's brief); told to the owner | the PI | the `ffs` successor, with the `ffs2` successor | D_prod per face cell 0.00003 ± 0.00008 (45 cells) and 0.0003 ± 0.0015 (63) against 0.217; the proved bound (no coin tilt gains more than e^{D_prod}); tilted runs gain nothing; the coin law has almost no leverage. The PI's own account: `PREDICTIONS.md`, block 8 scored |
| P(death \| fall) hardly depends on size; the size dependence is in how often deep falls happen | `ffs`, first agent | narrowed by the `ffs2` successor (A5) | true for falls to ≤ 5 cells, which are nearly deaths; beyond, q drifts with size (4–20 se); counted in time the size dependence is acquired 10–25 generations before death |
| Four real layers on a wrapped face give gump's rate (+0.003 ± 0.005 at 45 cells, +0.029 ± 0.023 at 63) | `density`, third task (entry of 2026-11-24); repeated by the PI in this report and in `BRIEF-2026-12-02.md` | `ffsw` (both agents); `ref-skin`, D6 | four layers: +0.067 ± 0.009 at 63 cells, +0.122 ± 0.022 at 84, five layers needed; the 45-cell slab rows counted frozen lanes (corrected +0.075) |
| "Four layers suffice by a near-cancellation" (+0.0046 at 45 cells) | `four` | `ref-four` | `E24` is a different perturbation, not a term of the chain; four layers fail at 63 cells: +0.0216 ± 0.0056 over five codes (3.9σ) |
| "Texture is worth nothing; only being in step counts" | `four` | `ref-four` | a snapshot of gump's own layers from a random past time costs +0.179 ± 0.004 against coins' +0.203 ± 0.003 (5.1σ): in-plane structure is worth about a tenth of the coins' excess |
| The factor 12–16 between layers 3 and 4 in the face's answer is unexplained beyond the 3.3 of a product of mean answers; "the cause is reading [proved]" | `four` | `ref-four` | the factor is a count of two-step walks, 36 against 3 (12; measured 11.4–11.7), 8 at 63 cells (measured 9.3 ± 0.3, forecast first); the label "[proved]" covers the layer facts, not the reading; the coin costs at layer 4 do not follow the cone |
| Being "in step" explains why three layers are not enough and four are | `four` | `ref-four` | "in step" (δ > 0) is the ordinary equal-time correlation and is the same at every depth: layer 4 is as in step with layer 2 (0.00740) as layer 3 with layer 1 (0.00744) |
| Kill the skin chain at "face dead or the three real layers above the coins dead"; then λ < 1 is the right conjecture (`lean/notes/skin.md` §8) | `leanskin` | `ref-skin`, D2; the `leanskin` successor | the vertex cube, with the layer under the face alive, is fixed by every coin pattern at d ≥ 4; the firewall chain has λ = 1 on every hull face at d = 4 [proved, Lean] |
| "The line's threshold for equal densities is between 0.66 and 0.70 [measured, exact]" | `b2free` | `ref-b2`, F2 | over L ≤ 13 the per-cell step of ln τ is still falling at every density from 0.66 to 0.70: conjecture |
| Theorem 1 realised in the oracle's torus for every L ≥ 3; the kagome row "runs along a hull face's edge" | `b2free` | `ref-b2`, F1 and F-R4 | at L = 4 a coin feeds two line cells (33,974 mismatches); the theorems hold in the one-period quotient, which Lean uses. On a hull, two of an edge row's cells beneath are live cells of the adjacent face |
| "κ* is at most every local price" (reason 2 of `SWEEP.md` §2) | `b2drift`, first agent | its successor | the surrogate's (3,0) tube: front 3.94 ± 0.08 against the tube's 2.22–2.34; a ring dies by a flash, a stretch with living bulk beside it is refilled |
| 84 cells, four layers, by splitting: 18.2217 ± 0.0330 (+0.081) | `ffs` successor | itself | 1.9 combined errors above the brute count of the same chain, 18.1299 ± 0.0367; the splitting value is heavy-tailed and suspected biased high; the brute count is the one to use |
| The 96- and 108-cell tubes by splitting: 20.173 ± 0.131 and 22.455 ± 0.178 | `ffsw`, first agent's queue | its successor | a replication holding few deaths' worth reads ln τ̂ high by about half its variance (+0.46 at one death's worth, 400 replications at 63 cells); 28 replications at 96 cells by the ln of the mean rate: 19.835 ± 0.048, still +0.094 ± 0.048 above gump, unresolved |
| The population-chain formula "fails as a prediction of the hull's slope, cleanly" | `price`, first agent | its successor | true for the 63-cell functions held fixed at every size; rule P, with the next smaller face's thin rows and the target's own living rows, gives the slopes to 0.001–0.003 |
| `lntau_paper` and `lntau_row` are the paper's Theorems 1 and 2, "Same statement" | `leanrow` (rows of `statements_rowlife.json`, notes) | `ref-rowlife`, D1 (narrowed) | for rational ρ1, ρ2 only; the paper's own example (4/5)^{1/3} is not an instance |
| A face's lifetime is its population chain's, "exact at the face's own size [identity proved]" | `price` successor | `ref-price`, A1 | exact only up to a boundary term (−0.020 at 45 cells, −0.001 at 63, −0.16 at 30); the exact identity holds for any stationary process |
| Rule P predicts the slope "with no lifetime in it", within 0.003 everywhere | `price` successor | `ref-price`, A3 | the smaller faces' lifetimes carry 87% of the 84 → 108 slope; strictly free of the target's rows the 45 → 63 slope is 0.2246 against 0.2119; the previous step's slope does about as well beyond |
| About 45% of the rimmed–wrapped gap is in the laws at equal size, the rest in opposite drifts | `price` successor | `ref-price`, A4 | the share depends on the carrying map's floor, 13% to 104% |
| The floor under four real layers has almost no leverage; the four-layer shell's own chaos carries about 95% of the price | `ffs2` successor (A7); repeated in the integrator's brief and in this entry's first commit (0202cae) | `ref-price`, B | the floor measured is the hull's core (5–17% of the cells); with every cell under the four layers dead the layers settle into a cycle and the leverage is 2–4 nats at 45 cells |
| Theorem 2 is gump's rule on a kagome row over its real shared coins | `b2free`; `leanrow` | `ref-rowlife`, D2 (narrowed) | the row's vessel holds the third face of each cube in the layer dead; gump's own step would make it alive in most generations at these densities and break Lemma 1; the mathematics is unaffected |

### A correction to the entry of 2026-11-24

- **The wrapped-face skin rows at 45 cells were wrong** (`ref-skin/REVIEW.md`, D6). The slab stepper
  `research/blast/density/slab.c` has no guard against a lane that never dies (the hull code `nzd.c` has one), and on
  the 45-cell wrapped face with d ≥ 4 a dead band under a one-layer still life is absorbing (`still_of_firewall`), so
  the rows counted the exposure of frozen lanes and their τ grew with the run's length. With the hull code's face
  guard, skin − gump at 45 cells is **+0.245 with three real layers (reported +0.150), +0.075 with four (reported
  +0.003), +0.025 with five (reported −0.016)**; without the settled exposure, +0.235, +0.065, +0.020. The 45-cell
  wrapped anchor itself moves from 9.3524 to about 9.26 under the guard, which moves the one-layer p* = 0.3550 by
  about −0.003 [derived by the referee, not run]. The 63-cell rows hold no frozen lane and stand. Reproduce:
  `research/blast/ref-skin/slab_diag.py`, `slab_rows.sh`, outputs `slab_diag_*.txt` and `slab_runlength.out`
  there. A one-line note now stands in that entry.
- **"Four layers"**: the entry's sentence "the wrapped face agrees" is withdrawn: four real layers are not enough on
  wrapped faces at 63 and 84 cells and five are (`ffsw`, above). On hull faces the entry's four-layer rows stand as
  measured, but the excess at 63 cells is not zero (+0.0216 ± 0.0056 over five codes) and at 84 cells it is within the
  errors (−0.011 ± 0.037 by brute force, +0.030 ± 0.015 by RESTART). The entry's conjectured reading ("the face and the
  three layers under it over a memoryless bath") fails on wrapped faces, where the face and four layers under it are
  needed. The short version is corrected accordingly.

### What was not reached

- **The 135-cell hull face.** No route reached it. Splitting on the skin chain gains a factor 0.4 to 8 in variance at
  45–84 cells, and no coordinate tried does better, because a death is decided in the arrangement of a few layers
  over 15 to 25 generations and clones share their fate (`ffs`, `ffs2`, `ffsw`). Brute force on the `ffs` basin costs
  about 250 cpu-hours per death at 135 cells [conjectured by scaling]. What is left: a coordinate computed by
  simulation (a short-rollout estimate of the death probability), or a committor learnt from configurations.
- **The 120-cell tube** (the card's 24.5086 ± 0.0169 against its CPU code's 24.594 ± 0.040). Splitting on the chain
  cannot decide it (variance gains capped at about 4–10 at 120 cells by extrapolation, against the 10³ needed;
  `ffsw`, "The 120-cell tube"). What would settle it: about 2,000 deaths on an independent code (1,400 more than the
  CPU code had: about 450 idle thread-hours with `fr.c`), after a cheap first check that each code's stepper matches the oracle on (1,18),(0,40)
  (`ffsw`'s does) and that each code's death bookkeeping agrees on one shared set of recorded lives.
- **An unconditional tube theorem** at any coin density: the reduction stands, and no exactly solvable block
  satisfies its finite statement.
- **A lower bound for any face with six in-layer neighbours per cell**, of gump or of the surrogate, on paper or in
  Lean.

### What was not checked

- **Lean.** The proofs are the kernel's. `ref-rowlife` did not re-derive the internal definitions of the Peierls
  induction, numbers beyond L = 12, or whether the row without its wall lives exponentially long; its repairs D1–D3
  (wording in `lean/statements_rowlife.json` and `lean/notes/rowlife.md`) were not made by the time of this entry. `ref-skin` did not check D1 at 63 cells for d ≤ 3 or at
  other sizes, coin-proof oscillators, a kernel proof of D2 beyond R = 5 (`SkinCorner` has d = 4), the proofs of
  `SkinMarg` and `SkinDeaf` (statements read only), or that `red` is the quotient in general. Two rows of
  `lean/statements_skin.json` the referee asked to correct (the ring row's "E T = ∞", the word "upstream" in the
  OneClass rows) were not corrected by the time of this entry.
- **The proofs on paper** (`ref-b2`, "Not checked"): b2free's kernels beyond L = 12, Lemma 2 exhaustively beyond
  L = 8; b2tube's integer rounding in `gameup.py`, its Monte Carlo, the 15-cell game, the 128-density scan, the 18-cell
  and girth-one tables (only nec at 12 cells was rerun); b2drift's planar fact (quoted), its cloned front exponents.
  Theorem B** and everything written after the review are unrefereed.
- **How a face dies.** Unrefereed; the two codes agree item by item where both measured. The death-decision curve,
  the transplants and the flips are one code (`ffs`); D_prod's errors are null (chi-square) errors, not
  bootstrapped; the obstruction is proved for state-independent tilts only; the coins were examined over the last 6
  (falls) or 24 (deaths) generations only. `ffsw`'s committor study is 300 deaths at 63 cells and 100–150 per seed at
  84 and 96; its bound on splitting assumes crossings independent and Poisson.
- **Skin depth.** The 108-cell RESTART rows are heavy-tailed (single replications scatter by 0.36–0.39); the `ffs`
  and `ffs2` 84-cell rows differ in method and were not pooled here; the wrapped-face results are one code; five
  layers on wrapped faces were not tested beyond 96 cells.
- **The constant and the sweep.** `ref-price` left runs pending (its own 84-cell law, the 63-cell dead core, the
  108-cell law) and did not check the rim mix, the falls table, the tangent estimate or the wrapped and tube rows (no
  slab stepper: it evaluated the agent's rows); its own 63-cell gump runs sit 2.9σ above the anchor, unresolved. The
  sweep is unrefereed and one code family. `price`: three seeds at 84 cells, two at 63 and
  108, one elsewhere; rule P's floor and depth were fixed before its values and varied afterwards (slope
  0.2097–0.2138); the asymptotic price is an extrapolation of four laws, the last partly borrowed. `b2drift`: the
  front's curve measured only to 54 cells; the two fronts of a real band treated as independent replicas; the upper
  bound is an argument, not a proof.
- **This entry** was written by an integrator from the READMEs, notes and reviews named in it; no number in it was
  recomputed here except the `check.sh` runs below.

**The check, run for this entry** (2026-12-02, in the shared tree with every module already built and no other build
running): `sh research/blast/lean/check.sh --mathlib`, 60 s from 11:08:39 UTC, then `sh research/blast/lean/check.sh
--long`, 330 s from 11:09:48 UTC (differential test 183 s, census 73 s). Both end `lean: all checks passed`. 57 core
and 124 Mathlib modules; 214 headline theorems printed by `#print axioms` in the core package and 437 in the Mathlib
package (120 from `AxiomsSkin.lean`, 77 from `AxiomsRowLife.lean`), none beyond `propext`, `Classical.choice`,
`Quot.sound`; `STATEMENTS.md` current (381 rows); the 2012 logs of sides 8 to 11 identical; three soups equal to the
oracle; the differential test passed with every mutant caught; 1,307 of 1,307 catalogue objects certified. A
referee's one-file `lake env lean` probe overlapped the start of that `--long` run, so both were run again with no
other Lean process alive: `--mathlib` 44 s from 11:27:24 UTC, `--long` 380 s from 11:28:08 UTC, the same final line
and counts. Not a fresh clone.
