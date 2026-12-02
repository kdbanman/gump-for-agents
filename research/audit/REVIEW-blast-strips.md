# Review of `research/blast/strips` (corner-free strips), from outside the session that wrote it

2026-12-02. Subject: the other session's branch at 2acf2af, `research/blast/strips/` and the entry "14:00 UTC.
Corner-free strips, checked and extended: no row of a rimmed face costs more than a wrapped row" of
`research/blast/REPORT.md`. Everything rebuilt here is in `research/audit/blaststrips/` (code, `runs.txt` with one line
a run, `queue.sh` and `queue2.sh` with every command, `table.py` for every number below); vessels and binaries are in
`research/scratch/audit_strips/`. Marks: **[proved]**, **[measured]** (this review's own code and runs unless it says
"theirs"), **[conjectured]**, **[read]** (judged from their files without a rebuild).

PARTIAL: the runs are still going; this file is rewritten when they end.

## 0. What was rebuilt and how it is anchored

- `vessel.py`: the prism |x+y| + |z| ≤ R, periodic under L·(2,−2,0), as a graph, from the lattice definition and
  `reference/oracle.py`'s own offsets (the slab and the octahedron are the lead's `research/audit/blast/geom.py`); the
  layers of the two diagonals that wind round the period, from the coordinates. `sf.c`: the lead's bit-sliced stepper
  (`research/audit/blast/fd.c`, 512 lanes) with new bookkeeping. Written and validated before `strips.c` was opened.
- **[measured] Oracle check** (`sh research/audit/blaststrips/validate.sh`, 4 min, log in `validate_log.txt`): 24
  runs on 14 vessels (prisms (R, L) = (5,5), (5,6), (5,7), (7,5), (7,6), (7,7), (9,3), (9,5), (9,6), (11,4), (11,5); slabs
  7×3 and 4×4; the octahedron R = 9), 2,000 to 20,000 generations each, the whole oracle array compared (a birth
  outside the vessel fails): identical. In the same runs the three things the bookkeeping looks for (an empty face,
  a wall of three dead layers, a non-empty dead sealed set) are recomputed in python from the coordinates in every
  generation and agree with `sf.c` in every generation, on runs that hold 1,306 to 17,781 generations with an empty
  face and as many with a wall (thin rods and soups that die). With one swapped neighbour 22 of the 24 fail within a
  few generations; the two that do not (the two "FAIL" lines of the log) are soups of density 0.2 and 0.25 that die
  within three generations, where the swapped cell sits among dead cells and nothing can differ.
- **A death, and how it is timed.** A lane runs successive lives from soups of density 0.4 (theirs: 0.5). A life
  ends at the first generation in which the face layer of any face is empty, looked for in every generation; that
  generation is the death's time; one death a life, however many faces are empty. Only ages ≥ T0 = 1,000 count
  (theirs: 200 to 1,000). ln τ_face = ln(faces × exposure / deaths); the error is 1/√deaths.
- **Repeating and settled states.** In every generation the lane is compared with its state at the last multiple
  of 64 and of 4,096 generations; a lane equal to either has been periodic since that snapshot, is censored there
  (exposure to the snapshot, no death) and reseeded. (A first version censored at the time of detection; on the
  4-row strip at L = 3, where 0.17% of lives settle with all faces occupied, that read 0.006 high. Those runs were
  thrown away.)
