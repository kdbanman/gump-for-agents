# Review of research/blast/four (commit 416014e): why four layers, and why a cliff

Referee `ref-four`, 2026-12-02. DRAFT: the table and the scores are filled in when the rows finish.

## Program

`rf.c` [measured]: written from `reference/oracle.py` and `research/blast/ref-density/rd.c` (geometry, step, RNG,
life protocol unchanged), not from `ec.c`/`nzd.c`. Gump mode equals the oracle bit for bit (R = 9, seeds 101, 202,
3 soups × 1,200 generations; `RF_NEGCTL=1` fails at generation 1) and equals rd.c's stored rows bit for bit (seed
9601, 500,000 generations: same exposure, deaths, maxage). Each replacement mode (full replacement of a core layer;
reader images of coins or of the state G generations back; the 3 central and the 6 other core cells of layer 4)
equals a Python step written here, with negative controls that fail (`data/validate_300.txt`,
`data/validate_core_300.txt`). Two routes to the same chain agree bit for bit: rd.c's full replacement of core ≥ 4
(`full9_A_d4_s9604`), rf's full replacement, and rf's "every reader reads a coin image" (`data/rows/x*`); a delay-0
image is gump bit for bit. `RF_DMG` leaves the run bit-identical and gives exact zeros inside the light cone.

```sh
S=research/scratch/blast/ref-four; gcc -O3 -march=native -o $S/rf research/blast/ref-four/rf.c -lm
python3 research/blast/ref-four/validate.py $S/rf 300; python3 research/blast/ref-four/validate.py $S/rf 300 core
```

## Lean (`Four.lean`, item 6) [proved; checked here, nothing built]

`cd research/blast/lean && export PATH=$HOME/.elan/bin:$PATH && lake env lean /home/user/gump-for-agents/research/blast/four/Four.lean`
(the agent's own route: core package `Gump`, its `.olean`s of 18 Nov; `Four.lean` identical to 416014e): exit 0, no
error, no `sorry`; `#print axioms`: `two_steps_tip` and `far_late_invisible` use `propext, Classical.choice,
Quot.sound`; `far_shares_none` and `far_unique` use none (`data/lean_four.txt`).
The four statements say what the README says: `far_unique` (with `far_mem`, `far_dot`: exactly one of the 12 offsets
has d·o = −4); `far_shares_none` (no s with s = p + o₁ = p + far + o₂, the far cell having p's orientation);
`two_steps_tip` (agreement on every q with d·q > d·p − 8 and on p + 2·far gives equal states after two steps);
`far_late_invisible` (a change at p + far alone leaves every other neighbour of p unchanged one step later).
What they do not carry: the README's "The cause is reading [proved]" (In brief) labels a causal reading as proved;
the theorems prove the reading facts, not that they cause the cliff. And they are statements on the infinite
lattice: in the 45-cell hull the tip p + 2·far of most face cells is not a coin (next section), which the README's
use of `two_steps_tip` does not mention.
