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
(theirs 0.5187), variance per generation 0.584 at lag 1 and 0.2112 at lag 20 (0.58, 0.2117), one-generation retreats
of ≥ 1 … 6 units with probability 0.0559, 0.00943, 0.001421, 0.000388, 0.000103, 0.0000299 (theirs 0.0556, 0.0092,
0.00147, 0.00042, 0.00010, 0.00003); bulk face density 0.5154 (0.5154).

## 3. Claim 1: the ruin curve of the free front on the loop² 12 tube [measured; reproduced]

Mine: the reviewed protocol (chain L = 5, coins 1660 and 1778, wall 3, cut at 45, 70 generations of burn, a = 3,
horizon 60, every start 20 … 100 generations after the cut) on fresh seeds 1001–1024, tube (2,2),(0,200):
**1,990,656,000 starts** (88 times theirs), no start censored. `./run.sh c12 4 && ./analyse.sh c12` →
`results/c12.txt`. Errors: delete-one jackknife over 32 groups of lanes (lanes are independent replicas).

| x (units) | cells | ln ψ theirs | ln ψ mine | ± | events (mine) | local slope per cell, mine (x−1 … x+1) |
|---|---|---|---|---|---|---|
| 1 | 6 | −2.515 | −2.5151 | 0.0001 | 160,960,868 | |
| 2 | 12 | −4.142 | −4.1405 | 0.0002 | 31,681,118 | 0.2626 |
| 3 | 18 | −5.665 | −5.6664 | 0.0007 | 6,888,356 | 0.2243 ± 0.0001 |
| 4 | 24 | −6.836 | −6.8322 | 0.0011 | 2,146,893 | 0.1941 ± 0.0002 |
| 5 | 30 | −8.011 | −7.9957 | 0.0025 | 670,684 | 0.1922 ± 0.0003 |
| 6 | 36 | −9.188 | −9.1386 | 0.0045 | 213,874 | 0.1915 ± 0.0006 |
| 7 | 42 | −10.377 | −10.2940 | 0.0079 | 67,357 | 0.1931 ± 0.0008 |
| 8 | 48 | −11.508 | −11.4553 | 0.0110 | 21,087 | 0.1930 ± 0.0014 |
| 9 | 54 | −12.732 | −12.6100 | 0.018 | 6,646 | 0.1918 ± 0.0026 |
| 10 | 60 | −13.801 | −13.7563 | 0.036 | 2,112 | 0.184 ± 0.006 |

- **Their estimator on my data: κ_R = 0.1936 ± 0.0002 per cell over 18–48 cells** (W; file by file: sd 0.0009 on 24
  files of 8.3·10⁷ starts, error of the mean 0.0002), against **theirs 0.1956 ± 0.0014**. The unweighted fit gives
  0.1927 ± 0.0004, the chord 0.1930 ± 0.0004. Theirs is 1.4 of its own errors above mine; their ln ψ is lower
  than mine by 1 to 2 of its errors at x = 5 … 9 (nested counts, so these are one fluctuation, not five). Their
  error bar is honest: my file-to-file scatter scaled to their 1.62·10⁶ starts a run is 0.0064 (theirs 0.0059).
- Their second window, 24–54 cells: mine 0.1926 ± 0.0003, theirs 0.1960 ± 0.0020 (1.7 errors).
- The band of two independent replicas (their PSI2; pairs of lanes, starts 20 … 100): mine ln ψ₂ = −2.6159,
  −4.0828, −5.5346, −6.7958, −8.0024, −9.1716, −10.3392, −11.4993 at x = 1 … 8 (12 files), theirs −2.616, −4.083,
  −5.532, −6.803, −8.012, −9.182, −10.344, −11.382; W over 18–48 cells 0.2044 ± 0.0003 against their 0.2049 ± 0.0020.
- The fresh edge: ratios fresh/free 0.495 and 0.586 at 1 and 2 units (theirs 0.49, 0.58); at 3 … 5 units mine are
  0.82, 0.83, 0.80 (6.1·10⁷ cuts), not "about 0.7"; see §4.3 for its slope, which is not "the same".

**Verdict: the measurement stands; the number should read 0.194 with their estimator and protocol** (their
0.1956 ± 0.0014 is a 1.4σ high draw), **and it is not yet a property of the front**: see §4.

## 4. Claim 2: "below the lifetime slope by 0.0062 per cell, 4.5 standard errors": like with like?

The front is measured on a skin chain, behind a wall, with a barrier a = 3 and starts drawn 20–100 generations after
the cut. Each choice was varied. Tables: `results/protocols12.txt` (chain), `results/protocols12_gump.txt` (gump),
made by `summary.py` from `results/hist/`; all on 2.0·10⁹ (chain) and 1.0·10⁹ (gump) starts unless a count is given.
W = their count-weighted slope of −ln ψ per cell over the window named.

**4.1 The barrier a does nothing from a = 2 on [measured].** W over 18–48 cells: 0.1957, 0.1939, 0.1936, 0.1935,
0.1935, 0.1935 (each ± 0.0002) for a = 1, 2, 3, 5, 8 and no barrier at all (the deepest point within 100
generations). ψ itself moves by 3% between a = 3 and no barrier (ln ψ(8) = −11.455 against −11.420): the events
counted are single die-back episodes, and paths that first advance three units and then come back are 3% of them.

**4.2 The start law changes the reviewed number by ± 0.008; it changes nothing beyond 30 cells [measured].**

| starts | W 18–48 cells | W 24–48 | W 30–54 | W 36–60 |
|---|---|---|---|---|
| every generation, 20–100 after the cut (the reviewed law) | 0.1936 ± 0.0002 | 0.1926 ± 0.0003 | 0.1916 ± 0.0005 | 0.1928 ± 0.0008 |
| 20–60 / 61–100 / 101–280 (the last on the long runs, 1.3·10⁹ starts) | 0.1935 / 0.1936 / 0.1937 | 0.1926 / 0.1927 / 0.1930 | 0.1917 / 0.1915 / 0.1924 | 0.1927 / 0.1928 / 0.1930 |
| ladder starts: the front stands above its last 10 generations | 0.1994 ± 0.0002 | 0.1955 ± 0.0003 | 0.1915 ± 0.0004 | 0.1923 ± 0.0008 |
| the generation after an advance | 0.1982 ± 0.0002 | 0.1947 ± 0.0003 | 0.1913 ± 0.0005 | 0.1924 ± 0.0008 |
| the generation after a standstill | 0.1830 ± 0.0003 | 0.1882 ± 0.0004 | 0.1920 ± 0.0007 | 0.1930 ± 0.0012 |
| the generation after a retreat | 0.1824 ± 0.0005 | 0.1896 ± 0.0008 | 0.1942 ± 0.0014 | 0.1975 ± 0.0025 |
| the fresh cut, t0 = 0 (6.1·10⁷ cuts) | 0.1970 ± 0.0006 | 0.2017 ± 0.0012 | 0.2026 ± 0.0020 | 0.1977 ± 0.0030 |
| 1–2 / 3–4 / 5–8 / 9–16 generations after the cut | 0.1851 / 0.1920 / 0.1930 / 0.1937 | 0.1867 / 0.1892 / 0.1915 / 0.1930 | 0.1952 / 0.1886 / 0.1886 / 0.1909 | 0.199 / 0.192 / 0.188 / 0.188 (± 0.003–0.004) |

The reviewed window gives 0.182 to 0.199 according to how the start is chosen, because the weights sit on 18–30
cells, where curves started from different states of the front have not yet merged (the stationary mixture happens
to be straight from 24 cells). From 30 cells on, every law for a front at least three generations old gives
0.191–0.194, and 0.192–0.193 from 36 cells. **The front's own number is 0.192 ± 0.001 per cell at 30–60 cells**,
not 0.1956; it does not depend on the age of the front (20 to 280 generations) or on the barrier.

**4.3 The fresh edge is steeper, and that is the edge, not old bulk [measured].** A cut into a 70- or 90-generation-old
tube (`./run.sh f12`, `results/f12.txt`; 3.7·10⁷ cuts, and the 2.5·10⁷ cuts of set c12) has local slopes 0.1947,
0.1965, 0.2047 ± 0.0015, 0.2035 ± 0.0026, 0.197 ± 0.005, 0.196 ± 0.008 at 18 … 48 cells: **0.2023 ± 0.0015 over
24–54 cells**, against the free front's 0.1926 ± 0.0003. SWEEP.md's "the fresh edge's curve has the same slope
(0.194 ± 0.010)" does not hold at this resolution, and "weaker by a factor of about 2, not by an exponent" should be
"by a factor 0.5 at one unit, 0.8 at 3–5 units, 0.67 ± 0.04 at 8 units". But two generations after the cut the
curve is already the free front's at 36–54 cells (ln ψ(6 … 9) = −9.05, −10.25, −11.43, −12.61 at t0 = 1–2 against
−9.14, −10.29, −11.46, −12.61 for the stationary front), and three to eight generations after the cut, when a
die-back of 6–9 units ends 2–7 units inside tube that has never been emptied, ψ(8) and ψ(9) are no lower than for
the stationary front (−11.37 ± 0.04, −12.50 ± 0.06 against −11.455 ± 0.011, −12.610 ± 0.018; `results/hist/c12.age_*`). So die-backs into old tube cost what
die-backs into the front's own wake cost; the fresh edge is slow to die back because nothing has yet thinned
behind it. (The wake is short in any case: the face density is back to its bulk value 0.5157 five units behind
the front, `results/claim5.txt`.)

**4.4 The chain is faithful: gump itself gives the same front [measured].** The same protocol on gump's 8 layers,
no coins (`./run.sh g12 4 && ./analyse.sh g12`, seeds 2001–2012, 9.95·10⁸ starts): ln ψ = −2.5236, −4.1514, −5.6800,
−6.8452, −8.0082, −9.1535, −10.3041, −11.4690, −12.632 at x = 1 … 9, i.e. ψ is 1–1.5% lower than on the chain at
every depth; **W over 18–48 cells 0.1935 ± 0.0003** (chain 0.1936 ± 0.0002), 24–54 cells 0.1927 ± 0.0005
(0.1926 ± 0.0003), 36–60 cells 0.1929 ± 0.0010 (0.1928 ± 0.0008); front speed 0.5206 units a generation (chain
0.5183); every row of §4.1–4.2 repeats within its error (`results/protocols12_gump.txt`).

**4.5 The wall does nothing: a band with two real fronts in one ring [measured].** See §6.2: the band's ruin curve
equals that of two independent walled fronts to 0.3% in ψ up to 30 cells and lies 1–12% above it at 36–60 cells.

**4.6 Which lifetime slope.** The tubes' chords in the project's own notebook are 0.2023 ± 0.0004 (84→96 cells),
0.2013 ± 0.0008 (96→108), **0.1974 ± 0.0012 (108→120) and 0.1978 ± 0.0025 (108→132)** (entry of 2026-12-02, "the price
per cell falls gently with length"). SWEEP.md compares with 84–108 cells only. Against my front, 0.1935 ± 0.0003 in
gump with their estimator: the 84–108 chord is 0.0081 ± 0.0006 higher (theirs: 0.0062 ± 0.0014), the 108–132 chord
0.0043 ± 0.0025 higher (1.7σ). Both objects have local slopes that fall with size (front: 0.345, 0.263, 0.224,
0.194, 0.192 at 6 … 30 cells; tubes: 0.2044, 0.2023, 0.2013, 0.1974 at 54 … 120 cells), and they are read at
different sizes (front 18–60 cells, tubes 84–132 cells).

**Verdict on claim 2: stands as a difference between two measured numbers, with rewording.** The gap is real and
larger than they say (0.008, not 0.006; more than 10 standard errors) for the reviewed window against the 84–108-cell
tubes; it is not an artefact of the chain, the wall, the barrier or the age of the front. The reviewed window is
sensitive to the start law at ± 0.008 (the size of the gap itself), which a ledger should avoid by quoting 30–60
cells (0.192 ± 0.001, where no such dependence remains). "The free front is cheaper to sweep back than the tubes
are to kill" compares local slopes at different sizes, one of which is still falling; against the longest tubes
measured the gap is 0.004 ± 0.0025.
