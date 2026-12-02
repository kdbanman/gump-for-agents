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
