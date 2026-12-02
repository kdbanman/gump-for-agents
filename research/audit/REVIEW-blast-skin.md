# Review of "the skin" (blast branch at 2acf2af): does a face with four real layers over a memoryless bath die as gump's face does?

Reviewer: a subagent of the lead, 2026-12-02 (04:15 to 08:15 UTC). Subject: `research/blast/density/README.md` (third
task: section 2, the skin on the hull, and section 4, the wrapped face), `research/blast/REPORT.md` ("The last-day
blast") and the referee's `research/blast/ref-density/REVIEW.md` ("Second review"), read in the read-only checkout
`research/scratch/blast-wt3`. Every number below marked "here" comes from this directory's own chain,
`research/audit/blastskin/sk.c`, written from the README's prose and `docs/AUTOMATON.md` before `nzd.c` or `rd.c` was
opened. Afterwards only the header comment of `nzd.c` (the definition of P₁) and `slab.c` (its life protocol) were
read. The bit-sliced rule function is the lead's (`research/audit/blast/fd.c`); the wrapped-face vessel is the lead's
construction (`research/audit/blast/geom.py`, `slab`).

Every number: `python3 research/audit/blastskin/collect.py` (reads `rows.txt`, one line per run; the tag in brackets
names the rows). Every row: its line in the `all` case of `research/audit/blastskin/run.sh` (vessel, region, seed,
generations). **Errors are counting errors, 1/√deaths, in quadrature with the control's**; where a tag has several
seeds the table of `collect.py` gives the χ² of the seeds about their pooled value.

@@BRIEF@@

## What was claimed

On the closed octahedral hull every cell at depth ≥ d under the watched face and ≥ 3 under the other seven ("column
A"; "column B": depth ≥ d under every face) is replaced, every generation, by a fresh coin whose bias is gump's own mean
density at that depth. Δ = ln τ of the watched face minus gump's. Claimed: d = 1, 2, 3 lengthen the life (+0.564,
+0.342, +0.169 ± 0.008 at 45 cells; +1.186, +0.694, +0.295 ± 0.023 at 63 cells); **d = 4 does not** (+0.004 ± 0.007,
+0.016 ± 0.012; the referee: +0.007 ± 0.004, +0.013 ± 0.018), nor does a shift of every bias by ± 0.01, and the face
dies "in gump's way" (death from one cell 0.77). The wrapped face "agrees" (one code: +0.003 ± 0.005 at 45 cells,
+0.029 ± 0.023 at 63). Reading [their label: conjectured]: the rate and the way a face dies are properties of the face
and the three layers under it over a memoryless bath at gump's density, a finite Markov chain for each face. They
state that faces above 63 cells were not measured and that a small excess at d = 4 that grows is not excluded.

## The chain here, exactly

- **Vessel and rule**: every cell with |x| + |y| + |z| ≤ R (doubled coordinates, one odd), the oracle's twelve
  neighbours, outside dead, B45/S345. Face f: s_f·p = R; f = 0 is (+,+,+). Depth of p under f: (R − s_f·p)/2, so a
  face's own cells have depth 0 (`skgeom.py`). This is their convention: the layers under the watched face of the
  63-cell hull have 63, 63, 75, 75, 81, 81 cells at depths 0 … 5, the replaced cells 9, 9, 18, 18, 21, 21, 18, 18 at
  depths 1 … 8; |N| = 42 and 27 (R = 9; d = 1, 4), 132 and 96 (R = 11), as they and their referee quote.
- **One generation**: every real cell takes the rule from the previous state; every cell of N takes a fresh coin
  (U < T, U sixteen fresh bits, T = round(bias · 2¹⁶)); then the faces are looked at. The rule's output on N is never
  read. Coins: eight xoshiro256++ generators (one per 64 hulls) seeded from a hash of the seed; soups from splitmix64
  on another hash of the seed, so neighbouring seeds share nothing.
- **Life protocol** (theirs): 512 hulls, soup 0.35, a life ends at the first generation with any face empty, a
  hull-generation is exposure when the hull's age after the step exceeds 200. τ_w = exposure / lives ended with the
  watched face empty (alone or tied). Where the eight faces are equivalent (gump; "S" and "B" rows below) every face
  is a watched face and τ₈ = 8 · exposure / all deaths: the same quantity from eight times the deaths. In gump
  Δ is always taken against τ₈.
- **Biases**: gump's density of each cell, measured here (`run.sh dens`, the control rows; `dens/dens_R*.txt`), averaged
  over the cells of N at the same depth under the watched face (column A, their convention) or over the cells of N
  with the same eight depths up to order (rows marked "orbit": a symmetry-invariant key, so that the eight faces stay
  equivalent). 63 cells, depths 1 … 8: 0.43014, 0.40937, 0.41489, 0.41655, 0.41565, 0.41564, 0.41655, 0.41490
  (theirs: 0.4301, 0.4094, 0.4149, 0.4166, 0.4157, 0.4157, 0.4165, 0.4150). 45 cells, depths 3 … 6: 0.41448,
  0.41676, 0.41678, 0.41448 (theirs 0.41451, 0.41679, 0.41679, 0.41451). 84 cells, depths 1 … 10: 0.43127, 0.40857,
  0.41501, 0.41647, 0.41560, 0.41567, 0.41567, 0.41560, 0.41647, 0.41502. **Their densities are reproduced to 10⁻⁴
  [measured].**
- **Settled and frozen hulls**: a hull identical to itself 840 generations before (no coins), or whose watched face is
  identical to itself 840 or 792 generations before (coins), is replaced by a soup and is not a death. **On the hull
  this never fired** (columns `settled`, `frozen`: 0 in every hull row, @@HULLEXP@@ hull-generations in all). On
  wrapped faces it matters a great deal (below).

**Validation** [measured; `sh research/audit/blastskin/run.sh check`, output in `validate_out.txt`; `validate.py darts`,
`validate.py slab`]: (1) coins off, `sk` = `reference/oracle.py` on every cell, 4 hulls × 1,200 generations, R = 9, 11,
13; a swapped neighbour entry fails at generation 2. (2) coins on, `sk` = a slow reference that steps with
`oracle.step` and overwrites N, built there from the definition, with U < T from a re-implementation of the generator
that assembles U as an integer: eight regions (R = 9, 11, 13; columns A and B; d = 1 … 5), 120 to 300 generations,
every cell; thresholds + 64, coins before the step, and two cells of N swapped each fail by generation 5. (3) the
coins' frequencies against T/2¹⁶ (max |z| 2.9 over 366 cells), successive draws and neighbouring hulls uncorrelated;
the same test against bias + 0.01 fails (|z| ≥ 18). (4) exposure, the eight death counts, ties, young lives, dips,
descents to one cell, those cut short, and the population sum are recounted in Python from a dump of every hull's
watched population and empty-face mask and equal the program's line number for number (gump, two skins, and the
watched-face-only mode; R = 9, 30,000 generations × 512 hulls). (5) the darts mode and the wrapped-face vessels against
the oracle likewise.

@@RESULTS@@

## Not checked

@@NOTCHECKED@@

## Reproduce

```sh
sh research/audit/blastskin/run.sh check            # validate.py: 2 minutes, ends VALIDATION PASSED
python3 research/audit/blastskin/validate.py darts  # the darts mode (5 s);  validate.py slab: the wrapped faces (25 s)
sh research/audit/blastskin/run.sh table            # every number above, from rows.txt
sh research/audit/blastskin/run.sh all              # every row as it was run: tag, vessel, region, seed, generations
#   one row:  sh research/audit/blastskin/run.sh row B13_d4 13 4 4 13204 60000000 --key orbit      (16 minutes, one core)
#   speeds on this machine (one core, AVX-512): 45 cells 5 us, 63 cells 8 us, 84 cells 14 to 20 us a generation of 512 hulls
```
