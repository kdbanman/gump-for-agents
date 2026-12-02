# Review of `research/blast/strips` (corner-free strips), from outside the session that wrote it

2026-12-02. Subject: the other session's branch at 2acf2af: `research/blast/strips/` and the entry "14:00 UTC.
Corner-free strips, checked and extended: no row of a rimmed face costs more than a wrapped row" of
`research/blast/REPORT.md`. Everything rebuilt here is in `research/audit/blaststrips/` (code; `runs.txt`, one line a
run; `queue.sh` and `queue2.sh`, every command; `table.py`, every number below; its output `table_out.txt`); vessels
and binaries are in `research/scratch/audit_strips/`. Marks: **[proved]**, **[measured]** (this review's own code and
runs unless it says "theirs"), **[conjectured]**, **[read]** (judged from their files without a rebuild).
A strip (w, L) is their prism |x+y| + |z| ≤ 2w − 1 with period L·(2,−2,0): four faces of w unit rows, 3wL cells each.
"Theirs" for a lifetime is `strips/data/table_out.txt`.

## Verdict in brief

| point | verdict | numbers that carry it (ln τ_face; here / theirs) |
|---|---|---|
| 1. the firewall set-aside | **stands, with a correction** that touches the 3-row strips only | a censoring, not a selection; same rule here: walls 6.0, 44.3, 85.6, 97.4, 99.5, 3.0, 32.2% / 6.1, 44.3, 85.6, 97.4, 99.5, 3.0, 32.6%. Kinked walls missed by the test: (3, 6) 12.2927 ± 0.0035 with any sealed set as the cut, 12.1447 ± 0.0032 / 12.1464 ± 0.0084 by their rule; (4, 6) moves by 0.0006, (4, 7) by 0.002 |
| 2. rows on one code | **stand**; one derived statement is weaker than written | (4, 7) 19.0694 ± 0.0181 / 19.1106 ± 0.0239 (−1.4σ); (5, 6) 20.2948 ± 0.0312 / 20.3003 ± 0.0216 (−0.1σ); (6, 5) 19.9579 ± 0.0252 / 19.9156 ± 0.0328 (+1.0σ); χ² 11.2 on 20 rows. Length price L 6→7 at 4 rows 0.2144 ± 0.0018 / 0.2177 ± 0.0021: still falling, not "flattening near 0.217" |
| 3. the inference | **the rows stand; the inference is not carried by them** and stays the conjecture it is labelled (at even odds, not their 0.65) | row price 4 → 5 rows at L = 6: 0.2112 ± 0.0011, 0.0026 ± 0.0011 (2.4σ) above the wrapped price and rising; marginal price of the 5 → 6 pair 0.2262 ± 0.0077, 0.5 combined errors from the hull's 0.2307 ± 0.0047; decided by (6 rows, L = 6) |

1. **The firewall set-aside: stands, with a correction that touches only the 3-row strips.** It is a censoring, not a
   selection: a life's exposure is kept up to its first wall and only its death is left out, which estimates the rate of
   face deaths from the uncut state whatever the walls do. My code with the same rule reproduces every row that has
   walls (shares 6.0, 44.3, 85.6, 97.4, 99.5, 3.0, 32.2% against their 6.1, 44.3, 85.6, 97.4, 99.5, 3.0, 32.6%). The
   walls are an exit of their own: their rate per unit of length does not depend on L (4 rows: 1.65 ± 0.18, 1.41 ± 0.09,
   1.42 ± 0.05 × 10⁻⁹ a generation at L = 5, 6, 7) while the face-death rate falls thirteenfold a unit. The correction:
   "three consecutive dead layers of one diagonal" is not every irreversible cut. A prism is also cut by **kinked
   walls** (a dead sealed band that follows one winding diagonal on one side and the other on the other side: 84 cells
   at 3 rows where the straight wall has 81, 180 at 4 rows against 144), which their test does not see. Counting any
   dead sealed set as the cut, the 3-row strip's "face lifetimes" are 0.04, 0.10, 0.15, 0.19, 0.25 higher at L = 4 … 8
   (4 to 22% of the deaths their rule keeps came after a cut); the 4-row strip's move by 0.0006 (L = 6) and 0.002 (L =
   7), and closed tubes of girth 3 not at all.
2. **Rows that rested on one code: stand; one derived statement is weaker than written.** (4, 7), (5, 6), (6, 5), every
   "no firewall before" value, the 3-row strips and the closed tubes 3×4, 3×5, 3×7 had one code. Rebuilt with a program
   written and validated before theirs was read: (5, 6) 20.2948 ± 0.0312 (1,028; two seeds) against their 20.3003 ±
   0.0216; (6, 5) 19.9579 ± 0.0252 (1,574; three seeds) against 19.9156 ± 0.0328; (4, 7) 19.0694 ± 0.0181 (3,051; four
   seeds) against 19.1106 ± 0.0239. χ² of mine against theirs 11.2 on 20 rows, two small rows of theirs left out that
   are high for a reason their README names (settled lanes: (3, 3) by 0.019, closed 3×4 by 0.008). The weaker statement:
   the 4-row length price at L 6→7 is 0.2144 ± 0.0018 here against 0.2177 ± 0.0021, pooled 0.2156 ± 0.0013, a step of
   −0.0053 ± 0.0015 from the price before: still falling, so "flattening near 0.217" is not established.
3. **The inference: the rows stand; the conclusion is not carried by them at their errors.** Measured and standing: at
   loops of 3, 4, 5 a row of a rimmed strip costs less than a row of a tube of the same girth, and a strip has a
   marginal price of 0.22 to 0.27 with no corner anywhere. Not in the table: that this marginal price comes down to the
   wrapped 0.2087. At a loop of 6 the one row price there is (4 → 5 rows) is 0.2112 ± 0.0011, 0.0026 ± 0.0011 (2.4σ)
   above the wrapped price and rising by +0.0060 ± 0.0012 a unit; its four points follow p∞ − b/L² with p∞ = 0.2252 ±
   0.0005 and none of the four other forms tried. The 5 → 6 pair says otherwise at L = 5 (0.2012 ± 0.0014, nearly
   level), the two pairs differing there by −0.0040 ± 0.0017; but its marginal price, rebuilt, is 0.2262 ± 0.0077: 0.5
   combined errors from the hull's 0.2307 ± 0.0047, 2.3 errors from 0.2087. "The 4-row strip is thin" is one of two
   readings of that difference, and the hull's own average of the same kind (first difference per added cell: 0.2120,
   0.2146, 0.2166) is above 0.2087 and climbing too. The row that separates the readings is (6 rows, L = 6): 23.92 if
   the 5 → 6 pair has levelled, 24.10 if the 4 → 5 pair's price is every row's; about 13 core-hours for ± 0.06.

## 0. What was rebuilt and how it is anchored

- `vessel.py`: the prism as a graph, from the lattice definition and `reference/oracle.py`'s own offsets (the slab
  and the octahedron are the lead's `research/audit/blast/geom.py`); the layers of the two diagonals that wind round
  the period, from the coordinates. `sf.c`: the lead's bit-sliced stepper (`research/audit/blast/fd.c`, 512 lanes)
  with new bookkeeping. Both were written and validated before `strips.c` was opened.
- **[measured] Oracle check** (`sh research/audit/blaststrips/validate.sh`, 4 min, `validate_log.txt`; again on the
  binary that made `runs.txt`, `validate_final.sh`, 1 min, `validate_final_log.txt`: 12 vessels, among them
  (13, 3), all identical): 24 runs on 14 vessels (prisms (R, L) = (5,5), (5,6),
  (5,7), (7,5), (7,6), (7,7), (9,3), (9,5), (9,6), (11,4), (11,5); slabs 7×3 and 4×4; the octahedron R = 9), 2,000 to
  20,000 generations each, the whole oracle array compared (a birth outside the vessel fails): identical. In the same
  runs the three things the bookkeeping looks for (an empty face, a wall of three dead layers, a non-empty dead
  sealed set) are recomputed in python from the coordinates in every generation and agree with `sf.c` in every
  generation, on runs that hold 1,306 to 17,781 generations with an empty face and as many with a wall. With one
  swapped neighbour 22 of the 24 fail within a few generations; the two that do not (the two "FAIL" lines of the
  first log) are soups of density 0.2 and 0.25 that die within three generations, where the swapped cell sits among
  dead cells and nothing can differ.
- **A death, and how it is timed.** A lane runs successive lives from soups of density 0.4 (theirs: 0.5). A life
  ends at the first generation in which the face layer of any face is empty, looked for in every generation; that
  generation is the death's time; one death a life, however many faces are empty. Only ages ≥ T0 = 1,000 count
  (theirs: 200 to 1,000). ln τ_face = ln(faces × exposure / deaths); the error is 1/√deaths.
- **Repeating and settled states.** In every generation the lane is compared with its state at the last multiple
  of 64 and of 4,096 generations; a lane equal to either has been periodic since that snapshot, is censored there
  (exposure to the snapshot, no death) and reseeded. (A first version censored at the time of detection; on the
  4-row strip at L = 3, where 0.17% of lives settle with all faces occupied, that read 0.006 high. Those runs were
  thrown away.)
- **Three bookings from the same lives.** "all": every first face death. "wall": their rule, with the wall (three
  cyclically consecutive dead layers of a winding diagonal, T3) looked for in every generation: exposure to the
  first generation with a wall, deaths with no wall in any earlier generation. "sealed": the same with "the largest
  dead sealed set is non-empty" (T6; the 9-core of the dead cells and the outside, which holds every wall) in place
  of the wall: searched every 16 generations and, for every death, exactly in the generation before it.
- **Anchors [measured].** Octahedron R = 9: 9.8235 ± 0.0012 (697,612 deaths; anchor 9.819 ± 0.003, theirs 9.8219 ±
  0.0018). Closed 4×4: 9.9263 ± 0.0018 (the lead's table 9.9324 ± 0.0020, which CLAIMS GL3 says reads 0.0017 high
  there; theirs 9.9235 ± 0.0041).

## 1. The firewall set-aside

**The rule as coded [read: `strips.c`, the `life` loop, after my code was validated].** A "firewall" is three
cyclically consecutive dead layers of one of the two diagonals whose layers wind round the period (T3). It is looked
for every 8 generations in lanes of age ≥ T0 that have none yet, once when a lane comes of age (a lane that already
has one never enters the risk set), and exactly, for every death, in the generation before it. The booking "no
firewall before" adds a lane's exposure up to the generation its first wall is seen and no further, and counts a
face death only if the lane has no wall flagged and none in the generation before the death. The lane runs on after
its wall until a face is empty (so both bookings come from one run). The share "fw%" is walls / (walls + deaths
counted). Lives are therefore not thrown out: they are censored at the wall.

**Is that a selection on the outcome? [proved for the estimator; measured for what it assumes]**
- [proved, elementary] With two exits of rates a (face death) and b (wall) from a stationary state, deaths of the
  first kind divided by the time spent before either exit estimates a, whatever b is and however the two depend on
  the state. What would be biased is dropping the walled lives with their exposure: that estimates a + b (the "all
  first deaths" column, nearly). Their code does the first, and so does mine; the two agree row by row (table).
- [measured] The walls are not face deaths under another name. (i) Their rate per unit of length is the same at
  every L once the strip is longer than the wall: 3 rows, 1.16, 1.87, 2.11, 2.17, 2.18 × 10⁻⁵ a generation at L = 4 … 8;
  4 rows, 1.65 ± 0.18, 1.41 ± 0.09, 1.42 ± 0.05 × 10⁻⁹ at L = 5, 6, 7 (theirs, from their counts: 1.61, 1.40, 1.39), while
  the face-death rate falls by e^2.6 a unit. A wall is a local event; a face death is not. (ii) After a wall the
  first face death comes a mean 441 generations later at (4, 6) and 932 at (4, 7); 8 of 245 and 1 of 733 come within
  32 generations, and no death has its first wall in its own generation. Calling every such quick case a face death
  moves (4, 6) by −0.001 and (4, 7) by −0.0006: "which came first" is not in doubt at 4 rows. (At 3 rows 14% of the
  walls at L = 6 are followed by a face death within 32 generations, 0.8% at L = 8.) (iii) When the wall appears the
  weakest of the four faces holds 16.4 of 72 cells at (4, 6) and 23.3 of 84 at (4, 7), against 33.0 and 38.9 in
  ordinary time (1% quantiles 21 and 27): thinned, as it must be with three of its 12 or 14 layers dead, not dying.
  (iv) The hazard of the deaths that are kept is flat in age (`table.py`, section D).
- [conjectured] What no booking can give is the lifetime the same strip would have if it could not be cut. The
  number is the rate of face deaths from the uncut state, and that state is the one walls are drawn from.

**Rows re-measured with and without the set-aside [measured]** (ln τ_face; mine / theirs; `table.py` sections A, C):

| strip (w, L) | all first deaths | no wall before (their rule) | walls, % | no sealed set before | share of the kept deaths that came after a cut |
|---|---|---|---|---|---|
| (3, 4) | 8.5529 ± 0.0009 / 8.5488 ± 0.0032 | 8.6118 ± 0.0010 / 8.6088 ± 0.0033 | 6.0 / 6.1 | 8.6531 ± 0.0010 | 4.1% |
| (3, 5) | 9.8520 ± 0.0012 / 9.8501 ± 0.0032 | 10.4330 ± 0.0017 / 10.4316 ± 0.0042 | 44.3 / 44.3 | 10.5289 ± 0.0017 | 9.2% |
| (3, 6) | 10.2116 ± 0.0012 / 10.2111 ± 0.0032 | 12.1447 ± 0.0032 / 12.1464 ± 0.0084 | 85.6 / 85.6 | 12.2927 ± 0.0035 | 13.9% |
| (3, 7) | 10.1606 ± 0.0013 / 10.1553 ± 0.0032 | 13.7906 ± 0.0079 / 13.8044 ± 0.0198 | 97.4 / 97.4 | 13.9845 ± 0.0087 | 17.8% |
| (3, 8) | 10.0445 ± 0.0009 / 10.0451 ± 0.0032 | 15.3973 ± 0.0137 / 15.3496 ± 0.0455 | 99.5 / 99.5 | 15.6471 ± 0.0155 | 22.3% |
| (4, 6) | 16.4657 ± 0.0110 / 16.4680 ± 0.0091 | 16.4960 ± 0.0112 / 16.4981 ± 0.0093 | 3.0 / 3.0 | 16.4966 ± 0.0112 | 0.06% (5 of 7,968) |
| (4, 7) | 18.6816 ± 0.0149 / 18.7164 ± 0.0196 | 19.0694 ± 0.0181 / 19.1106 ± 0.0239 | 32.2 / 32.6 | 19.0420 ± 0.0251 (seeds 11 and 12, where "no wall before" is 19.0401 ± 0.0251) | 0.19% (3 of 1,586) |
| closed 3×5 | 9.2503 ± 0.0015 / 9.2467 ± 0.0032 | 9.2710 ± 0.0015 / 9.2672 ± 0.0032 | 2.1 / 2.2 | 9.2728 ± 0.0015 | 0.18% |
| closed 3×7 | 12.1845 ± 0.0044 / 12.1799 ± 0.0050 | 12.8553 ± 0.0062 / 12.8519 ± 0.0071 | 49.5 / 49.6 | 12.8554 ± 0.0062 | 0.01% (3 of 25,742) |

**A firewall by my own definition [measured].** A set of dead cells each with at most 3 neighbours outside it stays dead
whatever happens elsewhere (T6), so "the largest dead sealed set is non-empty and no face is empty yet" is the complete
test for an irreversible loss; three dead layers of one diagonal are one instance.
- In a prism there is a second instance. `python3 research/audit/blaststrips/kink.py 5 6` prints examples
  (`kink_log.txt`): a sealed band of 84 cells across the 3-row prism that holds one whole layer of each winding diagonal
  and pieces of their neighbours, with no three consecutive layers of either dead. It follows one diagonal on one side
  of the prism and the other on the other side. In the life runs the sealed sets found while no wall is present have 84
  cells at 3 rows (10% quantile and median; the straight wall has 81) and 180 at 4 rows (144): one object. It is 44% of
  the first-found sealed sets at 3 rows (L ≥ 5) and 20% at 4 rows; most turn into a straight wall within tens to
  hundreds of generations (the cut erodes), and in between a face can die.
- Those deaths are what their rule keeps and should not: the last column. They are deaths after a cut and not faces
  dying on their own: in vessels where nothing can be cut a sealed set in the generation before the death is rare (0.04%
  of deaths in the octahedron R = 9; 0.13% at (5, 4); 0.02% at (6, 4); more only at L = 3, where a wall is half the
  vessel: 0.4% at (5, 3), 0.9% at (4, 3)).
- A lower bound that does not lean on that argument: counting only deaths that came 32 or more generations after a
  sealed set had been found, the 3-row values rise by 0.004, 0.021, 0.038, 0.055, 0.070 at L = 4 … 8.
- Closed tubes of girth 3 have no kinked walls (3×7: 2 of 25,155 first sealed sets came without a straight wall), so the
  lead's table of tubes, which uses the same rule, is not touched by this at that girth. Not checked: girth 4.
- What it changes in `strips/README.md`: the 3-row row of its table (8.609, 10.432, 12.146, 13.804, 15.350 become 8.653,
  10.529, 12.293, 13.984, 15.647), the 3-row length prices (0.2084, 0.1960, 0.1880, 0.1847 per cell at L 4→5 … 7→8 in
  place of 0.2025, 0.1905, 0.1842, 0.1717), and item 0.7's deficits of the 3-row strip under the line through 4 and 5
  rows (−0.11, −0.24, −0.40 at L = 4, 5, 6 in place of −0.14, −0.34, −0.55): smaller by a quarter, still there. Its
  items 0.2 and 0.7 stand as statements. Nothing that rests on 4 or more rows moves by more than 0.002.

**Two rows of theirs that are high for a reason their README names** (settled lanes whose exposure piles up).
(3 rows, L = 3): 6.6463 ± 0.0032 against 6.6251 ± 0.0036 here; their own age bins read 6.633 from age 1,000 and 7.95
from age 2,000 (459 deaths), mine 6.627 and 6.641 ± 0.052. Closed 3×4: 7.3959 ± 0.0022 against 7.3881 ± 0.0011 here;
their age bins read 7.385, 7.386, 7.384 up to age 2,400 and 7.397, 7.399, 10.3 after (their run of this tube predates
their snapshot test; its oldest lane was 400,536 generations old in a vessel that lives 800). Neither row carries
a conclusion.

## 2. Rows that rested on one code

Of the strip table in `strips/README.md` §2: (4, 3…6), (5, 3…5), (6, 3), (6, 4) had two codes for "all first deaths"
(`rim/` and `strips/`); **(4, 7), (5, 6), (6, 5), the whole 3-row row, the "no firewall before" column everywhere, the
closed tubes 3×4, 3×5, 3×7, the firewall shares of strips, and the tetrahedron had one.** (5, 6) and (6, 5) carry the
comparison at L = 6 and the caution about thin strips; (4, 7) carries "the length price is flattening near 0.217". All
but the tetrahedron are rebuilt here (`table.py` sections A, A2, B; ln τ_face, no wall before; deaths in brackets):

| row | theirs | here | difference |
|---|---|---|---|
| (4, 7) | 19.1106 ± 0.0239 (1,753; one seed) | 19.0694 ± 0.0181 (3,051; four seeds) | −1.4σ |
| (5, 6) | 20.3003 ± 0.0216 (2,142; three seeds) | 20.2948 ± 0.0312 (1,028; two seeds) | −0.1σ |
| (6, 5) | 19.9156 ± 0.0328 (927; one seed) | 19.9579 ± 0.0252 (1,574; three seeds) | +1.0σ |
| (4, 6) | 16.4981 ± 0.0093 (11,644) | 16.4960 ± 0.0112 (7,968; two seeds) | −0.1σ |
| (5, 5) | 16.9241 ± 0.0096 (10,768; two seeds); `rim/` 16.8863 ± 0.0203 | 16.9251 ± 0.0115 (7,531; two seeds) | +0.1σ; `rim/` is the one that is off |
| 3 rows, L = 4 … 8; closed 3×5, 3×7 | section 1 | section 1 | +0.9, +0.3, −0.2, −0.6, +1.0; +1.1, +0.4σ |

- **[measured] Every row agrees with theirs within 1.5 combined errors, bar the two small ones of section 1.** χ² of
  mine against theirs over all 23 rows measured by both: 43.1 (all first deaths) and 37.2 on 22 (no wall before), of
  which the two rows with settled lanes are 29.4 and 26.0; without them 13.7 on 21 and 11.2 on 20. Mine reads the higher
  on 15 of 21 rows, by 0.0017 ± 0.0009 in the weighted mean (soup 0.4 against 0.5, T0 1,000 against 200 to 1,000; not
  followed up); a common offset cancels in every price below.
- **[measured] On `rim/`'s nine strips a third code sides with `strips/`:** χ² 4.1 on 9 between mine and theirs, 16.5
  between mine and `rim/`, 19.6 between theirs and `rim/` (their "19 on 9"). `rim/`'s errors are too small by about a
  third, or it has a small offset that changes sign from row to row; `strips/`' correction of the mixed difference at
  (4.5 rows, L 4→5) (0.248, not 0.226) stands: here 0.2487 ± 0.0045, pooled 0.2487 ± 0.0030.
- **[measured] Seeds against each other:** χ² 11.9 on 17 over the 14 vessels run with more than one seed. The widest
  scatter is at (4, 7): my seeds read 18.9988 ± 0.0352, 19.0812 ± 0.0359, 19.0845 ± 0.0366, 19.1160 ± 0.0373 (χ² 5.9 on
  3); with their one seed, 19.1106 ± 0.0239, χ² 7.8 on 4; all pooled 19.0844 ± 0.0144. My first two seeds alone read
  19.0401 ± 0.0251, 2.0σ under theirs, which is why two more were run.
- **[measured] One derived statement is weaker than written: "the length price is flattening near 0.217".** Theirs at L
  6→7 for 4 rows: 0.2177 ± 0.0021; here 0.2144 ± 0.0018; the two pooled 0.2156 ± 0.0013. With the pooled value the
  sequence is 0.2453, 0.2298, 0.2209, 0.2156 at L 3→4 … 6→7 (steps −0.0155, −0.0089, −0.0053 ± 0.0015; on my rows alone
  the last step is −0.0063 ± 0.0021, on theirs −0.0033 ± 0.0023): still falling, each step about 0.6 of the one before,
  which continued would end near 0.208 and not at 0.217 [conjectured]. Nothing else in their verdict leans on this
  number.

## 3. The inference

What the report concludes: no row of a rimmed face costs more than a wrapped row; a second difference is a marginal
price, above the average while the average still climbs; so the hull's 0.231 is the cost of the next row of a
growing triangle and not the cost of a rimmed cell. It is marked [conjectured] there, and `strips/README.md` says
"the measurement does not pin where the row price ends". The rows, rebuilt (per cell, no wall before; mine and
theirs pooled; `table.py` sections E, F):

| | L = 3 | 4 | 5 | 6 |
|---|---|---|---|---|
| row price, 4 → 5 rows | 0.1700 ± 0.0001 | 0.1943 ± 0.0003 | 0.2052 ± 0.0005 | 0.2112 ± 0.0011 |
| row price, 5 → 6 rows | 0.1719 ± 0.0003 | 0.1949 ± 0.0007 | 0.2012 ± 0.0014 | |
| row price, 6 → 7 rows (new here: (7, 3) = 12.7793 ± 0.0042, 55,389 deaths, two seeds) | 0.1728 ± 0.0005 | | | |
| 5 → 6 minus 4 → 5 | +0.0019 ± 0.0003 | +0.0006 ± 0.0009 | −0.0040 ± 0.0017 | |
| closed tube of that girth, row price (the lead's table, lengths 5 → 6) | 0.196 to 0.209 (lengths 4 → 8) | 0.2070 ± 0.0002 | 0.2083 ± 0.0008 | 0.2101 ± 0.0024 |
| mixed difference, 4 → 5 rows, L → L+1 | 0.2670 ± 0.0013 | 0.2487 ± 0.0030 | 0.2412 ± 0.0069 | |
| mixed difference, 5 → 6 rows, L → L+1 | 0.2639 ± 0.0031 | 0.2262 ± 0.0077 | | |
| closed faces, mixed difference (the lead's table; 4→5 by 4→5, 4→5 by 5→6) | | 0.2069 ± 0.0012 | 0.2134 ± 0.0039 | |

**What the table supports at its errors.**
- [measured] **At loops of 3, 4 and 5 a row of a rimmed strip costs less than a row of a closed tube of the same
  girth**, for both pairs of widths, by 0.024 or more, 0.012, and 0.003 ± 0.001 (4 → 5 rows) or 0.0071 ± 0.0016 (5 → 6
  rows). Stands.
- [measured] **At a loop of 6 the statement is "the same", not "no more":** 0.2112 ± 0.0011 from 4 → 5 rows only. That
  is +0.0011 ± 0.0026 from the same-girth tube's row at lengths 5 → 6, −0.0008 ± 0.0012 from its row at lengths 4 → 5
  (0.2120 ± 0.0006), and 0.0026 ± 0.0011 (2.4σ) above 0.2086 ± 0.0001, the price of wrapped faces with no short loop.
  The strip's row price is the one still moving: +0.0243, +0.0109, +0.0060 ± 0.0012 per unit of loop, where the tube's
  has stopped.
- [measured] **A strip has a marginal price far above its row price with no corner anywhere** (0.22 to 0.27 against 0.17
  to 0.21). Against a closed face's mixed difference at the same sizes it is 0.042 ± 0.003 and 0.028 ± 0.008 higher for
  the 4 → 5 pair and 0.013 ± 0.009 for the 5 → 6 pair. Stands, and it is the one thing here that looks like the hull's
  excess.
- **That the marginal price comes down to the wrapped price is not in the table.** The two pairs of widths disagree
  about where the row price goes. The 4 → 5 pair shows no levelling: of the two-parameter forms p∞ − b·f(L) through its
  four points only f = 1/L² fits (χ² 0.3 on 2; 1/L, 1/L³, e^−L, e^−L/2 give 46, 21, 20, 43), and it ends at **p∞ =
  0.2252 ± 0.0005**, between the wrapped 0.2086 and the hull's 0.2307 ± 0.0047 and nearer the hull [the form is a
  conjecture; with the last three points only, anything from 0.212 to 0.248 fits]. The 5 → 6 pair has nearly stopped at
  L = 5: 0.2012 ± 0.0014, which is 0.0071 ± 0.0016 below the tube and 0.0044 ± 0.0018 below what the 1/L² form through
  its own first two points gives (0.2056). Their answer is that the 4-row strip is "thin" from L = 5 on, so that the
  first pair is inflated; that reading rests on (6, 5) alone. Rebuilt here that row is 19.9579 ± 0.0252 (1,574; three
  seeds) (theirs 19.9156 ± 0.0328), so the two pairs differ at L = 5 by −0.0040 ± 0.0017 (2.4σ) with the two codes
  pooled, and by −0.0030 ± 0.0023 on my rows alone. At L = 3 the difference has the other sign and goes on with depth:
  0.1700, 0.1719, 0.1728 from 4 → 5, 5 → 6, 6 → 7 rows (+0.0019 ± 0.0003, then +0.0009 ± 0.0007). There the deeper row
  is the dearer one, so "thin strips have dear rows" is not a rule that holds at every loop, and "a row costs the same
  two and three rows deep" (the report, from L = 3 and 4) holds to 0.002 and not to the errors.
- [conjectured] So the table allows a row price for long rimmed rows anywhere from about 0.200 (the thick pair has
  levelled, below the wrapped price) to 0.225 (rows cost the same at every depth and the thin pair's curve is the
  curve). The marginal price of the thick pair has one step, 0.264 → 0.2262 ± 0.0077 (theirs alone 0.218 ± 0.012, mine
  alone 0.2305 ± 0.0100): 0.5 combined errors from the hull's 0.2307 ± 0.0047 and 2.3 from 0.2087. "0.231 is a marginal
  price" is supported as a description (a marginal price of that size exists without corners) and not as a forecast
  (that it falls to 0.209 once the strip is thick). Their README gives its own reading 0.65 against 0.35 for "a marginal
  price near 0.23"; on the rebuilt rows I would not put it above even.

**What else would explain the same rows.**
1. [conjectured] *A rimmed row costs p(L) = 0.225 − 0.50/L² whether it is two or three rows deep.* Fits all four points
   of the 4 → 5 pair and the first two of the 5 → 6 pair; needs (6, 5) to be 20.005 (it is 19.9422 ± 0.0200: −2.9σ; on
   my rows alone −1.8σ). Then rimmed rows do end dearer than wrapped ones, by 0.017, and the hull's 0.231 is that price
   approached from above.
2. [conjectured] *Rows cost less the deeper they lie once the loop is long (and more when it is short).* Then there is
   no single price of a rimmed row to compare with 0.2087 or 0.231, and the 4 → 5 pair is not "inflated", only
   shallower. The table cannot tell this from thinness: both say ln τ(4, 5) lies under the line through 5 and 6 rows.
3. [measured, arithmetic on the anchors; `table.py` section H] *In the hull the average is above the wrapped price too.*
   The report's algebra makes 0.231 a marginal price that sits above an average still climbing towards 0.2087. The
   hull's average of that kind, its first difference per added cell, is 0.2010, 0.2120, 0.2146, 0.2166 (± 0.0002 to
   0.0005) for added rows of 5, 6, 7, 8 units (faces of 45 to 108 cells): past 0.2087 from the row of 6 units on and
   still climbing. The strip's row price at the same loop: 0.2052 ± 0.0005 at 5 (4 → 5 rows; 0.2012 ± 0.0014 from 5 →
   6), 0.2112 ± 0.0011 at 6; the thin pair's law p∞ − b/L² continues 0.2114, 0.2151, 0.2174 at 6, 7, 8. [conjectured] If
   an open row of k units is priced like a loop of k units, which is what the README's own reading of the hull assumes,
   the strips say as easily that the hull's first differences are row prices on their way to about 0.225 as that 0.231
   is on its way down to 0.209: the 135- and 165-cell faces are then 29.25 and 35.86, against 29.229 and 35.811 if the
   second difference repeats and their 29.20 ± 0.03 and 35.72 ± 0.07. It is not a derivation either way: the width price
   is a difference at fixed rims, blind to rim rows and corners, and in a triangle of side 6 to 8 no cell is more than
   two rows from a rim.

**What would separate the readings.**
- **(6 rows, L = 6).** It gives the 5 → 6 row price at a loop of 6, which nobody has. 23.92 if that price has levelled
  at its L = 5 value, 24.03 if the depth difference of L = 5 carries over, 24.10 if the 4 → 5 pair's price is every
  row's (0.2087 a cell would be 24.06). To ± 0.06 (the row price to ± 0.0035): about 280 deaths, 13 core-hours of plain
  running with this stepper (N = 1,296, 164 s a death on one core), no splitting sampler needed. That tells the first
  from the third; telling the second from either needs ± 0.02 (about 115 core-hours, or the sampler).
- **(6, 5) to ± 0.010 and (5, 5) to ± 0.005** (7,500 and 21,700 more deaths, about 6 core-hours) would put the depth
  difference at L = 5, now −0.0040 ± 0.0017, to ± 0.001: real or gone.
- (7 rows, L = 5), 22.9 to 23.0: whether the curve in w at L = 5 has one low point (4 rows) or goes on bending; 19
  core-hours for ± 0.03.
- The hull face of 165 cells: 35.72 ± 0.07 (theirs) against 35.81 to 35.86. The 135-cell face does not separate them
  (29.20 against 29.23 to 29.25), as the report says.

## 4. `strips/PREDICTIONS.md` scored against the rows

Their own scoring (`README.md` §5) is fair item by item; I found no forecast scored kindly. Rescored with the rows
of this review pooled in (`table.py` section G; misses in units of the forecast's own band):

| forecast | theirs (miss in bands) | mine and theirs pooled | score on the pooled value |
|---|---|---|---|
| A2 (4, 7) = 18.97 ± 0.10, no wall before | 19.111 (+1.4) | 19.084 ± 0.014 (+1.1) | missed |
| A2 length price 6→7 = 0.208 ± 0.008, no wall before | 0.2177 (+1.2) | 0.2156 ± 0.0013 (+0.9) | held |
| A2 the same by all first deaths ("the rod begins to die as a rod" was given 0.20, and is what happened) | 0.1874 (−2.6) | 0.1856 ± 0.0011 (−2.8) | missed |
| A3 (5, 6) = 20.15 ± 0.12 | 20.300 (+1.3) | 20.299 ± 0.018 (+1.2) | missed |
| A3 width price at L = 6 = 0.2045 ± 0.006 | 0.2112 (+1.1) | 0.2112 ± 0.0011 (+1.1) | missed |
| A3 mixed difference (4→5 rows, L 5→6) = 0.218 ± 0.03 | 0.2415 (+0.8) | 0.2412 ± 0.0069 (+0.8) | held |
| A5 wall shares: (4, 4) < 2%, (4, 6) < 10%, (3, 6) > 50% | 0.0, 3.0, 85.6 | 0.0, 3.0, 85.6 (mine) | held |
| A6 closed 3×4, 3×5, 3×7 = 7.39 ± 0.03, 9.27 ± 0.05, 12.85 ± 0.15 | 7.396, 9.267, 12.852 | 7.388, 9.271, 12.855 (mine) | held |
| B1 (6, 5) = 20.00 ± 0.06 | 19.916 (−1.4) | 19.942 ± 0.020 (−1.0) | at the edge of the band |
| B1 width price 5 → 6 rows at L = 5 = 0.205 ± 0.004 | 0.1994 (−1.4) | 0.2012 ± 0.0014 (−1.0) | at the edge of the band |
| B2 mixed difference (5→6 rows, L 4→5) = 0.246 ± 0.015 | 0.218 (−1.9) | 0.2262 ± 0.0077 (−1.3) | missed |

A1 (reproduce `rim/`), A6 (closed 4×4 … 5×5 against the lead's table), A7 and A8 (tetrahedron) were not rebuilt. Two
things the item-by-item scores do not say. (i) The direction: every forecast for the 4 → 5 pair, made on the expectation
that both prices close on 0.205 to 0.209, came out high ((4, 7), (5, 6), both prices), and the one for the thicker pair
came out low. (ii) The PI's block 6, item 5 (`research/blast/PREDICTIONS.md`: "the length price at L 6→7 for 4 unit rows
is below 0.2177, the value at 5→6: 75%; it is 0.209 to 0.216: 55%") was scored missed on both parts on 0.2177 ± 0.0021.
On the pooled 0.2156 ± 0.0013 both parts hold at the central value (it is below 0.2177 by 1.6 errors; on my rows alone
0.2144 ± 0.0018). Its items 6 (width price at L = 6 in 0.203 to 0.208: missed, 0.2112 ± 0.0011) and 8 (a strip's row
cheaper than a tube's at L = 4 and 5: held) keep their scores.

## 5. Proposed wording

For the entry "14:00 UTC. Corner-free strips, checked and extended" of `research/blast/REPORT.md`, and for whatever
the lead enters from it. Lifetimes are ln τ_face with no firewall before, `strips/` and this review pooled.

- Title: "... a row of a rimmed strip costs no more than a tube's row at every loop measured; where the row price ends
  is open" in place of "no row of a rimmed face costs more than a wrapped row".
- [measured, two codes] The lifetimes of `strips/` stand: χ² 11.2 on 20 rows against a program written without sight of
  it. (4, 7) 19.0844 ± 0.0144; (5, 6) 20.2985 ± 0.0178; (6, 5) 19.9422 ± 0.0200. Two small rows are to be quoted from
  the review: (3 rows, L = 3) 6.627 ± 0.004 and closed 3×4 7.3881 ± 0.0011 (`strips/` is 0.019 and 0.008 high there:
  settled lanes).
- [measured] "No firewall before" is a censoring at the first wall of three dead diagonal layers and is unbiased for the
  rate of face deaths from the uncut state. That test misses kinked walls: in 3-row strips 4 to 22% of the deaths it
  keeps follow a cut, and with any dead sealed set as the cut the 3-row values are 8.653, 10.529, 12.293, 13.984, 15.647
  at L = 4 … 8 (for 8.609, 10.432, 12.146, 13.804, 15.350). Strips of 4 rows move by 0.002 at most, closed tubes of
  girth 3 not at all.
- [measured] The price of added length for 4 rows is 0.2453, 0.2298, 0.2209, 0.2156 ± 0.0013 at L 3→4 … 6→7: still
  falling (last step −0.0053 ± 0.0015). In place of "flattening near 0.217".
- [measured] The price of added width, 4 → 5 rows, is 0.1700, 0.1943, 0.2052, 0.2112 ± 0.0011 at L = 3 … 6: below a
  tube's row of the same girth at 3, 4, 5 (by 0.024 or more, 0.013, 0.003 ± 0.001), equal to it at 6 (+0.0011 ± 0.0026),
  0.0026 ± 0.0011 (2.4σ) above the wrapped 0.2086 and still rising (+0.0060 ± 0.0012 a unit). From 5 → 6 rows it is
  0.1719, 0.1949, 0.2012 ± 0.0014 at L = 3, 4, 5. The two differ by +0.0019 ± 0.0003, +0.0006 ± 0.0009, −0.0040 ±
  0.0017: "a row costs the same two and three rows deep" holds to 0.002 at L = 3 and 4 and is open at 5. In place of "no
  row carries a surplus of 0.02": no row measured carries one; the largest is 0.0026 ± 0.0011 (2.4σ).
- [measured] A strip's marginal price (mixed second difference) is 0.267, 0.249, 0.2412 ± 0.0069 from 4 → 5 rows at L
  3→4, 4→5, 5→6 and 0.264, 0.2262 ± 0.0077 from 5 → 6 rows, with no corner anywhere.
- [conjectured; the rows do not decide it] That this marginal price comes down to the wrapped price once the strip is
  thick. For it: the 5 → 6 row price at L = 5 lies 0.0044 ± 0.0018 under the continuation of its own first two points,
  and the 4-row length price is still falling. Against it: the 4 → 5 row price follows 0.2252 − 0.50/L² through four
  points (χ² 0.3 on 2) and has passed the wrapped price; the 5 → 6 pair's marginal price is 0.5 combined errors from the
  hull's 0.2307 ± 0.0047 and 2.3 errors from 0.2087; the hull's own first differences per added cell (0.2120, 0.2146,
  0.2166) are above 0.2087 and rising. The sentence "three independent lines now say that 0.231 is not a second
  asymptotic price" should count the strips as compatible with that, not as a line of evidence for it.
- What decides it: (6 rows, L = 6), 23.92 against 24.10 (section 3).

## 6. Not checked, and what would settle it

- **The tetrahedron** (their §3, "no steady state"): not rebuilt. `vessel.py` has no tetrahedron; a builder and one run
  of the hazard by age would do (minutes).
- **The bust shares and the "two exits with different length prices"** (their §4): not rebuilt; needs their classifier
  written again.
- **`rim/`'s code**: not read. Its table is the odd one of three (section 2); its death definition and burn-in would say
  why.
- **The sealed-set booking has no second implementation.** The 9-core itself is checked against python in every
  generation of the validation runs; the sums of the booking (deaths kept, exposure) are not. `pycheck.py` with the
  `core` function of `kink.py` added would do it (minutes of python).
- **Kinked walls where they were not searched through the whole life**: strips of 5 and 6 rows and closed tubes of girth
  4 or more were searched only in the generation before each death (0.13% of deaths at (5, 4), 0.02% at (6, 4)). `sf …
  16` on `slab_4_0_4`, `prism_9_5` (30 s, 300 s) would settle whether the lead's tube table is touched at girth 4.
- **The common offset between the two codes** (mine higher by 0.0017 ± 0.0009): soup 0.4 against 0.5 or T0. One run of
  `sf` with soup 0.5 and T0 = 200 on (4, 4), 30 s. It cancels in every price.
- **The scatter of (4, 7) between seeds** (χ² on five seeds in section 2): two more seeds of 480 s each if it matters.
- **The lead's table of closed tubes and the hull anchors** are used as quoted (CLAIMS CN5, GL3; NOTEBOOK 2026-11-14).
- **The form p∞ − b/L²** is a fit to four points, not derived; and whether an open row of a triangle is priced like a
  loop of the same length is assumed by both readings of the hull, measured by neither.
- **Not run for lack of time**: (6 rows, L = 6), (6, 5) to ± 0.010, (7 rows, L = 5), anything at L = 7 beyond 4 rows
  (section 3 gives the cost of each). T0 below 1,000, other rim kinds, other soups: not tried.
- The bookkeeping of `sf.c` otherwise: the three primitives against python in every generation (`validate_log.txt`,
  `validate_final_log.txt`), the anchors of section 0, and `pycheck.py`, a plain numpy simulation of the "all" and
  "wall" bookings on (3, 4) at T0 = 300: all first deaths 8.5579 ± 0.0137 (5,306 deaths), no wall before 8.6172 ±
  0.0141, walls 6.1%, against 8.5528 ± 0.0010, 8.6122 ± 0.0010 and 6.1% from `sf` at the same T0 (`pycheck_log.txt`).

## 7. Commands

From the repository root; one core; times as measured here. The two queues append to `runs.txt`: move it aside
before running them again, or `table.py` will pool the old runs with the new.

    sh research/audit/blaststrips/validate_final.sh                                              # 1 min: 12 vessels against the oracle, 12 × PASS
    sh research/audit/blaststrips/validate.sh > research/audit/blaststrips/validate_log.txt      # 4 min: 24 runs on 14 vessels
    sh research/audit/blaststrips/queue.sh                                                       # 2 h 35 min: 36 runs, appends to runs.txt
    sh research/audit/blaststrips/queue2.sh                                                      # 33 min: 5 runs, then the three logs
    python3 research/audit/blaststrips/table.py > research/audit/blaststrips/table_out.txt       # 1 s: every number above, from runs.txt
    (cd research/audit/blaststrips && python3 kink.py 5 6)                                       # 10 s: a kinked wall
    (cd research/audit/blaststrips && python3 pycheck.py prism 5 4 300 9000)                     # 1 min: the bookkeeping in numpy

One headline number in under a minute (the kinked-wall correction at (3 rows, L = 6); the first line builds `sf`
and the vessel if they are missing):

    S=research/scratch/audit_strips; python3 research/audit/blaststrips/vessel.py check prism 5 6 2000 > /dev/null
    $S/sf $S/prism_5_6.bin life 11 1000 100000000 45 0.4 16 | tr ' ' '\n' | grep 'lt_\|walls\|D_t3'
    # lt_t3 = 12.14 (their rule; theirs 12.1464 ± 0.0084), lt_k = 12.29 (any dead sealed set), walls / (walls + D_t3) = 0.856

and one row of 4 unit rows in 3.5 minutes: `$S/sf $S/prism_7_6.bin life 11 1000 100000000 210 0.4 16` after
`python3 research/audit/blaststrips/vessel.py prism 7 6` gives lt_t3 = 16.49 ± 0.016 (theirs 16.4981 ± 0.0093).

A run is `sf VESSEL.bin life SEED T0 MAXDEATHS SECONDS SOUP PK` (PK = 16: search for sealed sets every 16
generations; 0: only in the generation before each death); `runs.txt` holds the counts of every booking, the
hazard by age, and the delays, one line a run. Runs are limited by the clock, so a rerun gives other deaths.
