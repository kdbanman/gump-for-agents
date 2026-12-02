# research/blast/ref-skin: referee of the Lean skin chain (agent `leanskin`, commit d353469, and its successor)

The review is `REVIEW.md` (verdict per group, defects ranked, the successor's additions in Part 2, what was not
checked). Forecasts with their scores: `PREDICTIONS.md`. Each output file is what the command in its script's
docstring printed. Nothing outside this directory was modified; bulk files go to `research/scratch/blast/ref-skin/`.

| file | what |
|---|---|
| `skin_ref.py` | skins from the prose + `reference/oracle.py` only: `sets`, `kernel`, `red`, `reads`, `rates`, `surv`, `thin4`, `fw4`, `classes`, `dice`, `mutant` |
| `gen_eval.py`, `SkinEval.lean`, `SkinEval.out`, `samples.txt`, `redpts.txt` | Lean `#eval` of the definitions (lists, `Skin.next`, `red`) |
| `still_ring.py`, `vertex.py`, `vertex_z.py`, `capped.py`, `census.out` | the ring and the vertex cube under the oracle; lives of `ofHull 5 4` that freeze |
| `vertex/` | `RefVertexCube.lean`: the vertex cube is fixed by every coin pattern in `ofHull 5 4` (kernel) |
| `rim_freeze.py` | `ofHull` against the measured hull chains (columns A, B), cell counts |
| `clife.py` | lifetime of the face of `ofHull R d` (2,048 bit-sliced lanes, checked against the oracle) |
| `tlife.py`, `slab_iso.py` | the same for `ofTorus`; the slab torus of `density/slab.c` is `ofTorus` (neighbour lists) |
| `slab_diag.py`, `slab_rows.sh`, `slab_diag_*.txt` | an instrumented copy of `density/slab.c` (written under scratch): frozen lanes in the wrapped rows |
| `face_still.py`, `wrapped_still.py` | the notes' one-layer still-life counts |
| `succ_check.py`, `SuccAxioms.lean` | the successor's frozen states and depth witnesses under the oracle; its headline theorems' axioms |
| `SkinAxiomSweep.lean`, `SkinAxiomSweep2.lean` | `collectAxioms` over every constant of the Skin modules |
| `RefSkinProbe.lean` | degenerate instances, the λ = 1 law on the ring, the junk `log 0` |
| `make_cert_copies.py`, `cert/` | the certificate of `torus1011_rate` re-checked from source and corrupted 6 ways |
