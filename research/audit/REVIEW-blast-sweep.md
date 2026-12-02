# Review of `research/blast/b2drift/SWEEP.md`: is a tube's free front cheaper to sweep back than the tube is to kill?

Outside reviewer (subagent), 2026-12-02. Programs, commands and small outputs: `research/audit/blastsweep/`
(its `README.md` lists them). Every number marked **mine** comes from `sw.c`, which passed the validation of §2;
numbers marked **theirs** are quoted from SWEEP.md and were not recomputed from their files. Labels: **[proved]**,
**[measured]** (with the command), **[conjectured]**. Slopes are per face cell unless a unit is named; "±" is one
standard error.

DRAFT: sections 3 to 9 are written when the runs are in.

## 1. Definitions fixed, and the ambiguities settled

Written down before their programs were opened; the items marked (s) were then settled by reading
`research/blast/b2drift/ruin.py` (`run_plain`) and `compound.py` (`wslope`, `window`).

- **Vessel.** The 8 layers l = i+j+k = 0 … 7 of gump's lattice, periodic under the cube translations (x, y, −x−y)
  with (x, y) in the lattice spanned by (H,K) and (0,D); outside dead. "Loop²" of a lattice vector (x, y) is
  x² + xy + y² (half the squared length of (x, y, −x−y) in cubes): (2,2) → 12, (4,0) → 16.
- **Axial coordinate.** s = (jH − iK)/gcd(H,K) mod (DH/gcd): j − i on (2,2),(0,D) (6 face cells a unit), j on
  (4,0),(0,D) (12 cells a unit). It depends on the cube only, not on the layer or the orientation of the cell.
- **Skin chain, L = 5.** Layers 0 … 4 follow B45/S345; every generation each cell of layer 5 is a fresh coin of
  bias 1660/4096 and of layer 6 one of bias 1778/4096; layer 7 is dead. The face is layer 0. L = 8 is gump itself
  (no coins), which I also ran.
- **Protocol of the reviewed curve** (s): every real cell a 0.35 coin; the face is held dead on s < 3 (the wall)
  from the first generation; 70 generations; the face is emptied on s ≥ 45 (the layers beneath are left as they
  are); 20 generations later the starts begin. Front r_t = the largest s that carries a live face cell.
  A start is every generation t0 with 20 ≤ t0 ≤ 100 after the cut (theirs: 81 starts a replica); depth = the
  largest r_t0 − r_t over t0 < t before the first t with r_t ≥ r_t0 + a, a = 3 units, looked for up to 60
  generations; ψ(x) = share of starts with depth ≥ x.
- **"Slope over 18–48 cells"** (s): least squares of ln ψ on x = 3 … 8 units **weighted by the counts**, so the
  number is fixed almost entirely by x = 3, 4, 5 (18–30 cells); error by a delete-one jackknife over 10 groups of
  replicas. I give this estimator (W) with a jackknife over 32 groups of lanes, and beside it the unweighted fit (U)
  and the chord (C). Their column "local slope (x−1…x+1)" is not the central difference of their ln ψ column (at
  x = 2, 3 it reads 0.2669, 0.2363 where the column gives 0.2625, 0.2245): it is a count-weighted three-point fit,
  i.e. nearly the slope between x−1 and x. Mine are central differences.
- **Band of two independent fronts** (their PSI2) (s): lanes are paired; the width changes by −(r¹ + r²); depth =
  the largest widening before the width has shrunk by a = 3 units; x is the widening in units of s (6 cells each).
- **Fresh edge** (s): the start is the generation of the cut itself (t0 = 0), same a and horizon.
- **Ambiguity I settled myself.** Tube length: theirs is D = 160 with 140 recorded generations; mine D = 200 with
  200 recorded (D = 248 with 340 for the long runs), so that horizons of 100 and later starts are possible. The
  front never comes within 3 units of the far end in the D = 200 runs (0 lanes); in the D = 248 runs 0.09% of the
  lanes do at the last generation and are left out.

## 2. Programs and validation [measured]

`sw.c` (512 lanes bit-sliced; geometry from doubled coordinates as in `reference/oracle.py`; the full-adder rule
and the coin generator are taken from the earlier reviewer's `research/audit/blastskin/sk.c`). Validation,
`sh research/audit/blastsweep/validate.sh` → `validate_out.txt`: at every generation the program's whole state
(real layers and the coins it drew) of 4 lanes is lifted onto a covering cubic torus, `reference/oracle.py` steps
once, the wall and the cut are applied, and layers 0 … L−1 are compared cell for cell with the program's next state;
the recorded fronts are recomputed from the dumped states; coin shares within 5σ; layers ≥ L+2 dead.

| vessel | L | protocol | generations × lanes | result |
|---|---|---|---|---|
| (2,2),(0,20) | 5 | wall 3, cut 10, both orientations of s | 1000 × 4 each | equal |
| (4,0),(0,12) | 5 | wall 3, cut 7, both orientations | 1000 × 4 each | equal |
| (1,3),(0,20) | 5 | wall 12, cut 16 | 1000 × 4 | equal |
| (2,2),(0,20), (4,0),(0,12) | 8 (gump) | with and without wall and cut | 1000 × 4 each | equal |
| (2,2),(0,30) | 5 and 8 | band of 14 units, two fronts (A_t, B_t recomputed) | 600 × 4 each | equal |
| negative controls (one neighbour entry replaced; `SW_BREAK=1`) | 5, 8, 5 | | 60 × 4 | **fail** at generations 3, 12, 15 |

The counting program `an.c` equals a slow direct recount in Python on small files for every protocol used below
(`check_an.py`, `check_an_out.txt`: 11 histograms equal). Not validated on the long tubes themselves (D = 120–248),
as theirs is not; the same geometry code builds them.
First sanity numbers against theirs [measured, `results/c12.txt`, last lines]: front speed 0.5183 units a generation
(theirs 0.5187), variance per generation 0.584 at lag 1 and 0.2117 at lag 20 (0.58, 0.2117), one-generation retreats
of ≥ 1 … 6 units with probability 0.0559, 0.00943, 0.001421, 0.000388, 0.000103, 0.0000299 (theirs 0.0556, 0.0092,
0.00147, 0.00042, 0.00010, 0.00003); bulk face density 0.5154 (0.5154).
