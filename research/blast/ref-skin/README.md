# research/blast/ref-skin: referee of the Lean skin chain (agent `leanskin`, commit d353469)

The review is `REVIEW.md` (verdict per group, defects ranked, what was not checked). Scripts and their outputs are
beside it; each output file is what the command in the script's docstring printed.

| file | what |
|---|---|
| `skin_ref.py` | skins built from the prose + `reference/oracle.py` only; `sets`, `kernel`, `red`, `rates`, `mutant` |
| `gen_eval.py`, `SkinEval.lean`, `SkinEval.out` | Lean `#eval` of the definitions (lists, `Skin.next`, `red`) |
| `still_ring.py` | the six-cell ring on hull faces R = 5, 7, 9 under the oracle |
| `rim_freeze.py` | `ofHull` against the measured hull chains (columns A, B); lives from a soup at d = 4 |
| `SkinAxiomSweep.lean` | `collectAxioms` over all 716 constants of the 13 Skin modules |
| `RefSkinProbe.lean` | degenerate instances, the λ = 1 law on the ring, the junk `log 0` |
| `make_cert_copies.py`, `cert/` | the certificate of `torus1011_rate` re-checked from source and corrupted 6 ways |
