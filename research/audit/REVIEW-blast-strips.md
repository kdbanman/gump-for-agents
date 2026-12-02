# Review of `research/blast/strips` (corner-free strips), from outside the session that wrote it

2026-12-02. Subject: the other session's branch at 2acf2af: `research/blast/strips/` and the entry "14:00 UTC.
Corner-free strips, checked and extended: no row of a rimmed face costs more than a wrapped row" of
`research/blast/REPORT.md`. Everything rebuilt here is in `research/audit/blaststrips/` (code; `runs.txt`, one line a
run; `queue.sh` and `queue2.sh`, every command; `table.py`, every number below; its output `table_out.txt`); vessels
and binaries are in `research/scratch/audit_strips/`. Marks: **[proved]**, **[measured]** (this review's own code and
runs unless it says "theirs"), **[conjectured]**, **[read]** (judged from their files without a rebuild).
A strip (w, L) is their prism |x+y| + |z| ≤ 2w − 1 with period L·(2,−2,0): four faces of w unit rows, 3wL cells each.
"Theirs" for a lifetime is `strips/data/table_out.txt`.

PARTIAL: the long runs are still going; sections 2 and 3 and the verdicts are rewritten when they end.

## Verdict in brief

1. **The firewall set-aside: stands, with a correction that touches only the 3-row strips.** It is a censoring,
   not a selection: a life's exposure is kept up to its first wall and only its death is left out, which estimates
   the rate of face deaths from the uncut state whatever the walls do. My code with the same rule reproduces every
   row that has walls (shares 6.0, 44.3, 85.6, 97.4, 99.5, 3.0, 31.6% against their 6.1, 44.3, 85.6, 97.4, 99.5, 3.0,
   32.6%). The walls are an exit of their own: their rate per unit of length does not depend on L (4 rows: 1.65 ± 0.18,
   1.41 ± 0.09, 1.42 ± 0.05 × 10⁻⁹ a generation at L = 5, 6, 7) while the face-death rate falls thirteenfold a unit.
   The correction: "three consecutive dead layers of one diagonal" is not every irreversible cut. A prism is also cut
   by **kinked walls** (a dead sealed band that follows one winding diagonal on one side and the other on the other
   side: 84 cells at 3 rows where the straight wall has 81, 180 at 4 rows against 144), which their test does not
   see. Counting any dead sealed set as the cut, the 3-row strip's "face lifetimes" are 0.04, 0.10, 0.15, 0.19, 0.25
   higher at L = 4 … 8 (4 to 22% of the deaths their rule keeps came after a cut); the 4-row strip's move by 0.0006
   (L = 6) and 0.002 (L = 7), and closed tubes of girth 3 not at all.
2. **Rows that rested on one code:** see section 2 (being completed).
3. **The inference:** see section 3 (being completed).

## 0. What was rebuilt and how it is anchored

- `vessel.py`: the prism as a graph, from the lattice definition and `reference/oracle.py`'s own offsets (the slab
  and the octahedron are the lead's `research/audit/blast/geom.py`); the layers of the two diagonals that wind round
  the period, from the coordinates. `sf.c`: the lead's bit-sliced stepper (`research/audit/blast/fd.c`, 512 lanes)
  with new bookkeeping. Both were written and validated before `strips.c` was opened.
- **[measured] Oracle check** (`sh research/audit/blaststrips/validate.sh`, 4 min, `validate_log.txt`; again on the
  final binary, `validate_final.sh`, `validate_final_log.txt`): 24 runs on 14 vessels (prisms (R, L) = (5,5), (5,6),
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
| (4, 7), two seeds with the search | 18.6602 ± 0.0208 / 18.7164 ± 0.0196 | 19.0401 ± 0.0251 / 19.1106 ± 0.0239 | 31.6 / 32.6 | 19.0420 ± 0.0251 | 0.19% (3 of 1,586) |
| closed 3×5 | 9.2503 ± 0.0015 / 9.2467 ± 0.0032 | 9.2710 ± 0.0015 / 9.2672 ± 0.0032 | 2.1 / 2.2 | 9.2728 ± 0.0015 | 0.18% |
| closed 3×7 | 12.1845 ± 0.0044 / 12.1799 ± 0.0050 | 12.8553 ± 0.0062 / 12.8519 ± 0.0071 | 49.5 / 49.6 | 12.8554 ± 0.0062 | 0.01% (3 of 25,742) |

**A firewall by my own definition [measured].** A set of dead cells each with at most 3 neighbours outside it stays
dead whatever happens elsewhere (T6), so "the largest dead sealed set is non-empty and no face is empty yet" is the
complete test for an irreversible loss; three dead layers of one diagonal are one instance.
- In a prism there is a second instance. `python3 research/audit/blaststrips/kink.py 5 6` prints examples (`kink_log.txt`):
  a sealed band of 84 cells across the 3-row prism that holds one whole layer of each winding diagonal and pieces of
  their neighbours, with no three consecutive layers of either dead. It follows one diagonal on one side of the
  prism and the other on the other side. In the life runs the sealed sets found while no wall is present have 84
  cells at 3 rows (10% quantile and median; the straight wall has 81) and 180 at 4 rows (144): one object. It is
  44% of the first-found sealed sets at 3 rows (L ≥ 5) and 20% at 4 rows; most turn into a straight wall within
  tens to hundreds of generations (the cut erodes), and in between a face can die.
- Those deaths are what their rule keeps and should not: the last column. They are deaths after a cut and not
  faces dying on their own: in vessels where nothing can be cut a sealed set in the generation before the death is
  rare (0.04% of deaths in the octahedron R = 9; 0.13% at (5, 4); 0.02% at (6, 4); more only at L = 3, where a wall is
  half the vessel: 0.4% at (5, 3), 0.9% at (4, 3)).
- A lower bound that does not lean on that argument: counting only deaths that came 32 or more generations after
  a sealed set had been found, the 3-row values rise by 0.004, 0.021, 0.038, 0.055, 0.070 at L = 4 … 8.
- Closed tubes of girth 3 have no kinked walls (3×7: 2 of 25,155 first sealed sets came without a straight wall), so
  the lead's table of tubes, which uses the same rule, is not touched by this at that girth. Not checked: girth 4.
- What it changes in `strips/README.md`: the 3-row row of its table (8.609, 10.432, 12.146, 13.804, 15.350 become
  8.653, 10.529, 12.293, 13.985, 15.647), the 3-row length prices (0.2084, 0.1960, 0.1880, 0.1847 per cell at L 4→5 … 7→8
  in place of 0.2025, 0.1905, 0.1842, 0.1717), and item 0.7's deficits of the 3-row strip under the line through 4 and
  5 rows (−0.11, −0.24, −0.40 at L = 4, 5, 6 in place of −0.14, −0.34, −0.55): smaller by a quarter, still there. Its
  items 0.2 and 0.7 stand as statements. Nothing that rests on 4 or more rows moves by more than 0.002.

**Two rows of theirs that are high for a reason their README names** (settled lanes whose exposure piles up).
(3 rows, L = 3): 6.6463 ± 0.0032 against 6.6251 ± 0.0036 here; their own age bins read 6.633 from age 1,000 and 7.95
from age 2,000 (459 deaths), mine 6.627 and 6.641 ± 0.052. Closed 3×4: 7.3959 ± 0.0022 against 7.3881 ± 0.0011 here;
their age bins read 7.385, 7.386, 7.384 up to age 2,400 and 7.397, 7.399, 10.3 after (their run of this tube predates
their snapshot test; its oldest lane was 400,536 generations old in a vessel that lives 800). Neither row carries
a conclusion.
