# Review of `research/blast/b2drift/SWEEP.md`: is a tube's free front cheaper to sweep back than the tube is to kill?

Outside reviewer (subagent), 2026-12-02. Programs, commands and small outputs: `research/audit/blastsweep/`
(its `README.md` lists them). Every number marked **mine** comes from `sw.c`, which passed the validation of §2;
numbers marked **theirs** are quoted from SWEEP.md and were not recomputed from their files. Labels: **[proved]**,
**[measured]** (with the command), **[conjectured]**. Slopes are per face cell unless a unit is named; "±" is one
standard error.

## Verdicts

| # | claim (theirs) | verdict | theirs | mine |
|---|---|---|---|---|
| 1 | ruin curve of the free front, loop² 12 tube, slope over 18–48 cells | **stands, with rewording** | 0.1956 ± 0.0014 (2.3·10⁷ starts) | **0.1936 ± 0.0002** by their estimator (chain, 2.0·10⁹ starts), 0.1935 ± 0.0003 in gump itself; as a property of the front **0.192 ± 0.001 at 30–60 cells** (§3, §4) |
| 2 | that slope is below the tubes' 0.2016–0.2020 by 0.0062, "4.5 standard errors" | **stands as a difference of two numbers, with rewording** | gap 0.0062 ± 0.0014 | gap 0.0081 ± 0.0006 against 84–108 cells; 0.0043 ± 0.0025 against the tubes' latest chord (108–132 cells). Not due to the chain, the wall, the barrier or the age of the front; the 18–48 window moves by ± 0.008 with the start law, 30–60 cells does not (§4) |
| 3 | loop² 16: front 0.2053 ± 0.0022 over 24–60 cells "agrees" with the tubes' 0.2072 | **the number stands, the agreement does not** | 0.2053 ± 0.0022 | 0.2065 ± 0.0004 over 24–60 cells, a window with a bend in it; **0.1929 ± 0.0013 over 36–72 cells** (gump itself: 0.2074 ± 0.0005 and 0.1946 ± 0.0016); and this tube has a second, different front, pushed back 0.74 times as often (§5) |
| 4 | "the front's exponent bounds the long-tube price from above" | **not decided: a conjecture, as they label it** | argued | two hypotheses tested and passed (two real fronts = two independent fronts within 0.002 per cell; chain = gump); the one that carries it (die-backs of every length at the marginal price seen at 24–84 cells) is untested. The data support "a different number", not "a bound" (§6) |
| 5 | profile of the front; thinning before a die-back, no boom | **stands** | | reproduced to three digits (§7) |
| 5′ | loop² 13 row of §7.7: front 0.1935 ± 0.0039 over 18–42 cells, 0.012 below its tubes | **stands** | 0.1935 ± 0.0039 | 0.1965 ± 0.0005 over 18–42 cells, 0.1932 ± 0.0019 over 30–60 cells; the tube's other front 0.1876 ± 0.0014 (§5.1) |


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
  (no coins), which I also ran; there too the wall and the cut act on the face l = 0 only, so the band is empty on
  one face while the opposite face (l = 7) keeps its living tube.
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
  front never comes within 3 units of the far end in the D = 200 runs (0 lanes); in the D = 248 runs 0.09% (chain)
  and 0.13% (gump) of the lanes do at the last generation and are left out whole (a selection that favours lanes
  whose front fell behind; it can raise ψ at depth by 0.1% at most).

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
| (1,3),(0,40) | 5 | wall 3, cut 30, both orientations | 600 × 4 each | equal |
| (2,2),(0,20), (4,0),(0,12) | 8 (gump) | with and without wall and cut | 1000 × 4 each | equal |
| (2,2),(0,30) | 5 and 8 | band of 14 units, two fronts (A_t, B_t recomputed) | 600 × 4 each | equal |
| negative controls (one neighbour entry replaced; `SW_BREAK=1`) | 5, 8, 5 | | 60 × 4 | **fail** at generations 3, 12, 15 |

The counting program `an.c` equals a slow direct recount in Python on small files for every protocol used below
(`check_an.py`, `check_an_out.txt`: 11 histograms equal). Not validated on the long tubes themselves (D = 120–248),
as theirs is not; the same geometry code builds them.
First sanity numbers against theirs [measured, `results/c12.txt`, last lines]: front speed 0.5183 units a generation
(theirs 0.5187), variance per generation 0.584 at lag 1 and 0.2112 at lag 20 (0.58, 0.2117), one-generation retreats
of ≥ 1 … 6 units with probability 0.0559, 0.00943, 0.001421, 0.000388, 0.000103, 0.0000299 (theirs 0.0556, 0.0092,
0.00147, 0.00042, 0.00010, 0.00003); bulk face density 0.5154 on a ring (`sw speed 2 2 160 5 1660 1778 1000`) and
0.5157 six to eleven units behind the front (theirs 0.5154).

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
generations). ψ itself moves by 3% between a = 3 and no barrier (ln ψ(8) = −11.455 against −11.420): paths that
first advance three units and then come back are 3% of the events, so the curve is the front's deepest excursion
below a start, whatever the barrier.

**4.2 The start law changes the reviewed number by ± 0.008; it changes nothing beyond 30 cells [measured].**

| starts | W 18–48 cells | W 24–48 | W 30–54 | W 36–60 |
|---|---|---|---|---|
| every generation, 20–100 after the cut (the reviewed law) | 0.1936 ± 0.0002 | 0.1926 ± 0.0003 | 0.1916 ± 0.0005 | 0.1928 ± 0.0008 |
| 20–60 / 61–100 / 101–280 (the last on the long runs, 6.2·10⁹ starts) | 0.1935 / 0.1936 / 0.1938 | 0.1926 / 0.1927 / 0.1931 | 0.1917 / 0.1915 / 0.1923 | 0.1927 / 0.1928 / 0.1929 |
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
−6.8452, −8.0082, −9.1535, −10.3041, −11.4690, −12.632 at x = 1 … 9, i.e. ψ is about 1% lower than on the chain at
1–6 units (and equal within errors beyond, with the long runs of §6.3); **W over 18–48 cells 0.1935 ± 0.0003** (chain 0.1936 ± 0.0002), 24–54 cells 0.1927 ± 0.0005
(0.1926 ± 0.0003), 36–60 cells 0.1929 ± 0.0010 (0.1928 ± 0.0008); front speed 0.5206 units a generation (chain
0.5183); every row of §4.1–4.2 repeats within its error (`results/protocols12_gump.txt`).

**4.5 The wall does nothing: a band with two real fronts in one ring [measured].** See §6.2: the band's ruin curve
equals that of two independent walled fronts to 0.3% in ψ up to 30 cells and lies 1–10% (chain) or 0–2% (gump) above
it at 36–60 cells.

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

## 5. Claim 3: loop² 16, the tube (4,0): reproduced, but the agreement with the tubes is the window [measured]

Mine: the reviewed protocol on (4,0),(0,120), chain L = 5, same coins, 12 cells a unit, seeds 3001–3010, 6.2·10⁸
starts (`./run.sh c16 4 && ./analyse.sh c16`, `results/c16.txt`, `results/protocols16.txt`). The same in gump
itself (L = 8): `./run.sh g16 2`, `./run.sh g16m 2`, seeds 3201–3206 and 3301–3306, 3.7·10⁸ starts a front,
`results/g16.txt`, `results/g16m.txt`. The table is the chain's.

| x (units) | cells | ln ψ, front open towards larger s (the reviewed one) | ln ψ, front open towards smaller s |
|---|---|---|---|
| 1 | 12 | −2.9100 ± 0.0002 | −3.2166 ± 0.0002 |
| 2 | 24 | −5.9616 ± 0.0012 | −6.2623 ± 0.0016 |
| 3 | 36 | −8.4754 ± 0.0048 | −8.7644 ± 0.0057 |
| 4 | 48 | −10.787 ± 0.013 | −11.135 ± 0.016 |
| 5 | 60 | −13.114 ± 0.051 | −13.536 ± 0.062 |
| 6 | 72 | −15.47 ± 0.16 | −15.69 ± 0.19 |

- **Their number is reproduced: W over 24–60 cells 0.2065 ± 0.0004** (theirs 0.2053 ± 0.0022).
- **It is not the slope of the curve.** The curve still bends inside that window: the slope from 24 to 36 cells is
  0.2095, from 36 to 48 cells 0.1926 ± 0.0012, from 48 to 60 cells 0.194 ± 0.004. Over 36–72 cells
  **W = 0.1929 ± 0.0013**: the loop² 16 front has the same slope as the loop² 12 front (0.192–0.193 from 30
  cells). The first unit or two of a front is its ragged fringe (their own remark in §7.7); on a 12-cell unit that
  takes the bend to 36 cells. The window 24–60 cells puts three quarters of the weight on the bend.
  Gump itself: ln ψ = −2.9178, −5.9754, −8.4963, −10.844, −13.135 at 1 … 5 units; W over 24–60 cells 0.2074 ± 0.0005,
  over 36–72 cells **0.1946 ± 0.0016**; chain and gump pooled, 36–72 cells: 0.1935 ± 0.0010.
- So "at loop² 16 the same comparison agrees (0.2053 against 0.2072)" does not stand: read where it is straight,
  the loop² 16 front is 0.014 ± 0.001 below its tubes' 0.2072, a larger gap than at loop² 12 (0.008), not none.
  The reading of §7.7, "the conjecture holds at loop² 16 within 0.002 and fails at loop² 12 by 0.006", is a
  difference of windows, not of girths.
- **Not in their write-up: this tube has two different fronts [proved for the symmetry, measured for the size].**
  The symmetries of the chain that keep every layer are the permutations of (i, j, k). The (2,2) tube (loop
  (2,2,−4), axis s = j − i) is mapped to itself by i ↔ j, which reverses s: its two fronts are mirror images
  (check: `./run.sh c12m`, the front open towards smaller s; see §8). The (4,0) tube (loop (4,0,−4), axis s = j) is
  mapped to itself only by i ↔ k, which keeps s: nothing reverses its axis, and the same holds for (1,3). Measured
  (`./run.sh c16m`, seeds 3101–3110, 6.2·10⁸ starts): the front open towards smaller s dies back 0.74, 0.75,
  0.71 ± 0.01, 0.66 ± 0.05 times as often at 2 … 5 units, advances faster (0.3025 against 0.2981 units a
  generation) and flickers less (variance 0.273 against 0.296 at lag 1). Gump itself repeats all of that (0.74,
  0.75, 0.74 ± 0.02, 0.76 ± 0.07 times as often; speeds 0.3039 against 0.2995; variance 0.273 against 0.296).
  **Whether the two slopes differ is not settled**: over 36–72 cells 0.1975 ± 0.0014 against 0.1929 ± 0.0013 on
  the chain (2.4σ), 0.1950 ± 0.0020 against 0.1946 ± 0.0016 in gump (0.2σ), pooled 0.1966 ± 0.0010 against
  0.1935 ± 0.0010 (2.2σ). A band on this tube has one front of each kind; SWEEP.md measured one of them. (In gump proper the inversion maps one front of one face to the other front of the other
  face, so each face still has both.) At the moment of a fresh cut the two edges are alike (ln ψ(2) = −7.367 ± 0.013
  and −7.349 ± 0.013): the difference grows with the fringe.

**Verdict on claim 3: the number stands (0.2065 ± 0.0004 mine, 0.2053 ± 0.0022 theirs); the comparison does not.**

**5.1 The loop² 13 row of §7.7 (lower priority) [measured; reproduced].** Their protocol (`run_last2.sh`: tube
(1,3),(0,320), s = j − 3i, 3 cells a unit, wall 12 units, cut at 45, a = 6 units, horizon 60, starts 20 … 80); mine
the same on (1,3),(0,248), chain L = 5, seeds 9401–9406 and 9501–9506, 3.75·10⁸ starts a front
(`./run.sh c13 2 && ./analyse.sh c13`, `./run.sh c13m 2 && ./analyse.sh c13m`; `results/c13.txt`, `results/c13m.txt`).

| | theirs | mine: front open towards larger s (the reviewed one) | mine: front open towards smaller s |
|---|---|---|---|
| W over 18–42 cells | 0.1935 ± 0.0039 | **0.1965 ± 0.0005** | 0.1958 ± 0.0004 |
| W over 18–48 cells | 0.1940 ± 0.0042 | 0.1964 ± 0.0005 | 0.1954 ± 0.0004 |
| W over 30–60 cells | | **0.1932 ± 0.0019** | **0.1876 ± 0.0014** |
| W over 36–66 cells | | 0.1927 ± 0.0031 | 0.1874 ± 0.0026 |
| ln ψ at 6, 18, 30, 42, 60 cells | | −3.1152, −6.0999, −8.470, −10.798, −14.17 ± 0.10 | −2.8563, −5.9180, −8.288, −10.557, −13.84 ± 0.10 |
| speed (units a generation); variance at lag 1 | | 1.0816; 2.304 | 1.0694; 2.584 |

- Their number is reproduced (0.8 of its errors below mine), and so is their reading that this front is about 0.01
  below its tubes' 0.2060 (57–75 cells): 0.0095 by their window, 0.013 ± 0.002 at 30–60 cells.
- The curve is not straight below 30 cells (local slope 0.2017, 0.1934, 0.2013, 0.2017 at 18, 21, 24, 27 cells, then
  0.192–0.196 from 30 to 48 cells), so the reviewed window again reads a little high; no barrier and ladder starts
  give the same 0.193 at 30–60 cells.
- **The two fronts of this tube differ too** (§5; nothing reverses the axis of (1,3)): the one they did not measure
  is pushed back 1.14 to 1.4 times as often at every depth and advances more slowly. Its slope at 30–60 cells reads
  lower (0.1876 ± 0.0014 against 0.1932 ± 0.0019, 2.4σ apart), which I would not enter as a finding: chain only,
  and on (4,0) a difference of the same size did not repeat in gump. A band on (1,3) has one front of each kind.
- Their sentence "the fronts' exponents: loop² 12 and 13 alike, loop² 16 higher" is a statement about windows. From
  30–36 cells on, the fronts I measured read 0.192 (loop² 12, both), 0.193 and 0.188 (loop² 13), 0.1935 and 0.1966
  (loop² 16, chain and gump pooled): no ordering by girth, and as much scatter between the two ends of one tube as
  between tubes.

## 6. Claim 4: "the front's exponent bounds the long-tube price from above", read as a referee

**6.1 What the argument is and what it needs.** For a ring of ℓ units: death rate ≥ ν · ℓ · q_ℓ, with ν the rate
per unit of length and generation at which a band of w₀ units opens, and q_ℓ the chance that this band widens to the
whole ring before it closes. If q_ℓ ≥ c·e^{−κ(ℓ − w₀)}, then lim (ln τ)/ℓ ≤ κ, and the local slope of ln τ must come down
to κ somewhere. The logic is sound. The hypotheses, and what I can say of each:

| | hypothesis | status |
|---|---|---|
| H1 | ν > 0 does not depend on ℓ | plausible, harmless (a constant). [measured] a given stretch of 3 units is empty in 7.5·10⁻⁴ of 70-generation-old tubes (574 of 768,000 stretches at the cut, −ln = 7.20 ± 0.04, `results/drop_5.txt`; the −ln ρ(18) ≈ 6.8 that `crossover.py` extrapolates from ffsw's table is 0.4 lower). A band that opens by itself has untypical surroundings; nobody has measured what follows it |
| H2 | a large-deviation lower bound: the width of a band between two real fronts reaches w with probability ≥ c·e^{−κ₂w} for every w | **not proved, and not testable at the depths that matter.** For gump (deterministic) even the probability space is an assumption. Their §6 states the obstruction themselves |
| H3 | κ₂ is the slope read on one walled front at 18–48 cells: (a) the curve keeps that slope at every depth | **measured to 84 cells only** (§6.3): no steepening there. Beyond that it is an extrapolation to tubes of 84–132 cells and to the limit |
| | (b) two real fronts sharing the layers under the band = two independent fronts | **tested, holds** (§6.2), for wide bands and for the nucleus |
| | (c) the two fronts are alike, so that the pair has the root of one | [proved] true on (2,2) (the mirror i ↔ j). On (4,0) and (1,3) the two fronts are different objects (ψ differs by a constant factor 0.74 and 1.2–1.4, the speeds by 1–1.5%; §5), and κ₂ is the root of Λ₊ + Λ₋, between the two fronts' slopes; whether those slopes differ is open at 2σ. Harmless for the logic, but one front alone is then not the measurement needed |
| H4 | the end: the last living stretch of m units dies at a cost ≤ κm + C | bounded cost is automatic for bounded m; measured anyway (§6.4): an isolated stretch dies at 0.196 per cell |
| H5 | the chain's front is gump's front | **tested, holds** (§4.4) |

**6.2 Two real fronts in one tube, layers shared [measured].** `./run.sh b12` (chain, ring (2,2),(0,240), no wall, a
band of 180 units cut 70 generations after the soup; seeds 4001–4012; 7.5·10⁸ starts 20–80 generations after the
cut) and `./run.sh bg12` (gump, seeds 4101–4108, 5.0·10⁸ starts); `./analyse.sh b12`, `results/bands12.txt`. The
width is B_t − A_t (the nearest live face cells on the two sides of the band's centre); depth = the largest widening
before the width has shrunk by 3 units: their PSI2 criterion, applied to one band instead of two replicas.

| widening x (units) | cells | chain: real band | chain: independent pairs (5.2·10⁹) | gump: real band | gump: independent pairs (2.8·10⁹) |
|---|---|---|---|---|---|
| 1 | 6 | −2.6157 | −2.6158 | −2.6255 | −2.6253 |
| 5 | 30 | −7.9985 ± 0.0025 | −8.0015 ± 0.0011 | −8.0155 ± 0.0031 | −8.0151 ± 0.0012 |
| 6 | 36 | −9.160 ± 0.004 | −9.171 ± 0.002 | −9.181 ± 0.007 | −9.181 ± 0.002 |
| 8 | 48 | −11.467 ± 0.013 | −11.502 ± 0.005 | −11.476 ± 0.015 | −11.497 ± 0.007 |
| 10 | 60 | −13.69 ± 0.06 | −13.785 ± 0.014 | −13.81 ± 0.07 | −13.816 ± 0.022 |
| W 18–48 cells | | 0.2038 ± 0.0002 | 0.2043 ± 0.0001 (theirs 0.2049 ± 0.0020) | 0.2041 ± 0.0002 | 0.2041 ± 0.0001 |
| W 30–60 cells | | 0.1926 ± 0.0007 | 0.1944 ± 0.0002 | 0.1933 ± 0.0008 | 0.1937 ± 0.0003 |

Up to 30 cells the band is two independent fronts to 0.3% in ψ (which also checks the band program against the
front program). At 36–60 cells the real band widens a little more often (chain: +1, +4, +10% at 6, 8, 10 units,
2.5σ on the slope; gump: 0, +2, +1%, inside 1σ): its slope at 30–60 cells is 0.000–0.002 lower. **Their figure
0.2049 ± 0.0020 for two replicas is right (mine 0.2043 ± 0.0001), a real band gives 0.2038–0.2041, and the hypothesis
of independence passes; where it errs, it errs on the side of the bound.**
The nucleus, where shared layers should matter most [measured, `./run.sh n12; ./run.sh fp12; ./analyse.sh n12`,
`results/n12.txt`]: a fresh band of 3 units in a ring of 60 (2.05·10⁷ bands) widens by ≥ 1 … 6 units before it
closes with ln P = −3.777, −5.150, −6.378, −7.574, −8.798, −10.02; two independent fresh edges (9.2·10⁶ pairs) give
−3.761, −5.122, −6.341, −7.547, −8.765, −9.96. The narrow band is 2–4% less likely to widen (5σ at 2 units), with
the same slope (0.2030 ± 0.0008 against 0.2023 ± 0.0013 per cell over 12–36 cells). SWEEP.md's `crossover.py`
takes "fresh edges, factor 0.5" for this step; that step is sound to a few per cent.

**6.3 Does the front's curve keep its slope? [measured to 84 cells]** Reviewed protocol; the set c12 and long
runs counted on the fly (tube (2,2),(0,248), 340 recorded generations, starts 20 … 280; `./run.sh c12L 4 7001 7056`,
`./run.sh g12L 4 7501 7530`; `./analyse.sh c12L`, `./analyse.sh g12L`, `./tables.sh` → `results/c12L.txt`,
`results/g12L.txt`, `results/deep12.txt`):

| | chain, c12 + c12L (1.10·10¹⁰ starts) | gump, g12 + g12L (5.8·10⁹ starts) | chain + gump |
|---|---|---|---|
| W over 30–54 cells | 0.1920 ± 0.0002 | 0.1913 ± 0.0003 | 0.1917 ± 0.0002 |
| W over 36–60 cells | 0.1927 ± 0.0003 | 0.1919 ± 0.0005 | 0.1924 ± 0.0003 |
| W over 48–72 cells | 0.1894 ± 0.0009 | 0.1912 ± 0.0020 | 0.1900 ± 0.0010 |
| W over 54–78 cells | 0.1855 ± 0.0018 | 0.1922 ± 0.0035 | 0.1878 ± 0.0019 |
| W over 60–84 cells | 0.1804 ± 0.0032 | 0.1917 ± 0.0055 | 0.1841 ± 0.0029 |
| local slope at 54, 60, 66, 72, 78 cells | 0.1903 ± 0.0008, 0.1871 ± 0.0019, 0.1823 ± 0.0032, 0.1745 ± 0.0045, 0.172 ± 0.008 | 0.1906 ± 0.0019, 0.1928 ± 0.0039, 0.1945 ± 0.0056, 0.188 ± 0.009, 0.178 ± 0.013 | |
| ln ψ at 60, 72, 84 cells | −13.740 ± 0.011, −15.928 ± 0.041, −17.99 ± 0.11 | −13.740 ± 0.027, −16.074 ± 0.082, −18.20 ± 0.19 | |
| starts with depth ≥ 60, 72, 84 cells | 11,826; 1,326; 169 | 6,254; 606; 72 | |

To 60 cells both curves are straight at 0.192–0.193. Beyond, **nothing steepens**. Gump stays at 0.191–0.192 to 84
cells, within errors of 0.002 to 0.006. The chain's slope falls: 0.1894 ± 0.0009 at 48–72 cells and 0.1855 ± 0.0018
at 54–78 cells, 4σ below its own value at 36–60 cells by the jackknife. I would not lean on that fall: the two
systems differ by 1.7σ at 54–78 cells, and at these depths the events are a few hundred clustered die-backs (every
generation before a deep die-back is a start that records it), for which the file-to-file scatter gives errors 1.2
to 1.5 times the jackknife's. Starts 101–280 generations after the cut alone, when the front stands more than 50
units from tube that was never emptied (chain + gump, 9.5·10⁹ starts): 0.1901 ± 0.0013, 0.1886 ± 0.0024,
0.187 ± 0.004 over 48–72, 54–78, 60–84 cells. **So from 48 to 84 cells the slope is 0.188 ± 0.003, not above its
value at 30–60 cells and perhaps still falling; nothing is known beyond.**
What "keeps its slope" buys: the bound needs the *marginal* price 0.193 to persist, i.e. that a die-back, once
started, goes on at 0.193 per cell for ever. If instead long retreats had to be assembled from die-backs that
restart, each restart pays the entry price again, and the data give only κ₂ ≤ −ln ψ(x)/x at the deepest x measured:
**0.214 (chain) and 0.217 (gump) per cell at 84 cells**, which is above every tube price and bounds nothing. The
measured facts on that: a start just after a retreat is 0.77 to 0.91 times as likely to be pushed back a further
3 to 8 units as a typical start (§4.2), paths that advance three units and come back add 3% (§4.1), and the curve
is straight from 24 to 60 cells and no steeper to 84, i.e. at these depths one more unit costs the same or less
whatever the depth already reached. Whether an episode of 40 units exists at that marginal price is the open half.

**6.4 The end of the sweep: an isolated living stretch [measured].** `./drop.sh 5 3 small`,
`python3 dropfit.py results/drop_5.txt 6 4 9`: the face of a 70-generation-old ring is emptied except on M units
(both edges fresh), and the stretch dies or grows.

| M (units) | cells | trials | dead | ln P_die |
|---|---|---|---|---|
| 3 | 18 | 768,000 | 14,186 | −3.992 ± 0.008 |
| 4 | 24 | 1,024,000 | 5,828 | −5.169 ± 0.013 |
| 5 | 30 | 1,536,000 | 2,641 | −6.366 ± 0.020 |
| 6 | 36 | 2,560,000 | 1,391 | −7.518 ± 0.027 |
| 7 | 42 | 6,144,000 | 992 | −8.731 ± 0.032 |
| 8 | 48 | 20,480,000 | 1,077 | −9.853 ± 0.031 |
| 9 | 54 | 20,480,000 | 321 | −11.064 ± 0.056 |

Slope over 24–54 cells **0.1960 ± 0.0010 per cell** (χ² 2.5 on 4; binomial errors; 26 of the M = 9 stretches were
alive but small at generation 30 and are counted alive). Deaths come 3–4 generations after the cut. A stretch that
is cut free dies at the front's price or a little above it: H4 costs nothing, and "price of sweeping the last
piece" is the same number again.

**6.5 What the data support.** "Is a different number": yes, firmly, and for three objects at once: the free front
(0.192–0.194 at 24–60 cells) and the isolated stretch (0.196 ± 0.001 at 24–54 cells) sit below the tubes' 0.2016
(84–108 cells), the fresh edge (0.202 ± 0.0015 at 24–54 cells) sits on it, and the tubes' latest chord, 0.1974–0.1978
(108–132 cells), lies among the three. "Bounds from above": **not shown; it stays a conjecture, with nothing found against it.** Of its
hypotheses, independence of the two fronts and the chain-for-gump substitution pass my tests, the equality of the
two fronts is proved for this girth and false for the others, the end game is free; the two that carry the weight
(H2, H3a) are the same statement, "die-backs of any length exist at the marginal price seen at 24–84 cells", and
the cheapest measurements I could think of do not reach it. Their own caveat ("if the front's curve keeps the slope")
is the right one and should be in any ledger row. Also to be said there: the prediction "the loop² 12 tubes' price
must fall below 0.2016 at some length" was already met by the card's rows of 2026-11-21 (0.1974 ± 0.0012 at
108–120 cells), which do not test the bound: a price that falls to 0.197 is equally what a flash with its own
finite-size drift would do.

**Verdict on claim 4: not decided (conjecture).** Correctly labelled by them; its strongest sentence should be
weakened from "bounds from above" to "would bound from above if die-backs of every length cost what they cost at
24–84 cells".

## 7. Claim 5 (lower priority): the profile and the thinning before a die-back [measured; reproduced]

`./claim5.sh` → `results/claim5.txt` (600 cycles of 512 lanes on the reviewed protocol, seed 9101; 78,751
one-generation retreats of ≥ 3 units).

- Profile, theirs / mine: face density 0.280 / 0.2798 in the leading unit, 0.479 / 0.4788, 0.5615 / 0.5613 and
  0.5373 / 0.5369 two and three units behind; bulk 0.5154 / 0.5157. Layer 1: 0.516 / 0.5167 under the leading unit,
  0.431 / 0.4319 at two units, bulk 0.434 / 0.4340. Mine adds: the overshoot is over by the fifth unit (0.5195,
  0.5148, 0.5150 at 4, 5, 6 units).
- Face density of the four units behind the front k generations before a one-generation retreat of ≥ 3 units,
  theirs / mine: k = 1: 0.156 / 0.1552; 2: 0.302 / 0.3015; 3: 0.412 / 0.4123; 4: 0.469 / 0.4681; 5: 0.496 / 0.4955;
  6: 0.508 / 0.5083; 7: 0.517 / 0.5166; 8: 0.520 / 0.5193; 10: 0.522 / 0.5226; all generations 0.5241 / 0.5241.
  Mine reaches the baseline at k = 11 (0.5238 ± 0.0005). "No boom": the share of over-full states (density ≥ 0.65,
  15.7% of all generations) is never above its baseline before a retreat (15.3–15.6% at k = 7 … 15, falling to
  2.6% at k = 2). Their reading stands; "about six generations" is where half the deficit is gone, the mean is
  below the baseline for ten.
- The loop² 13 row of §7.7 is in §5.1. Not checked: the girth-6 row, the compound model, the surrogate,
  `tubemodel.py`, `crossover.py`.

## 8. Found here and not in their write-up

1. [measured] With 88 times the starts, their estimator on their protocol gives 0.1936 ± 0.0002 (chain) and
   0.1935 ± 0.0003 (gump itself), not 0.1956; their value was a 1.4σ high draw with an honest error.
2. [measured] The reviewed window (18–48 cells, weights on 18–30) is not yet independent of the start law: 0.182 to
   0.199 for different choices of start. From 30 cells on it is: **0.192 ± 0.001 per cell at 30–60 cells** for
   every start law, barrier and age tried, on the chain and in gump.
3. [measured] The curve to 84 cells (they stop at 54), on 1.7·10¹⁰ starts: no steepening; over 48–84 cells the
   slope is 0.188 ± 0.003 (chain 0.186 ± 0.002, gump 0.192 ± 0.004 at 54–78 cells), perhaps still falling (§6.3).
4. [measured] Gump itself (8 layers, no coins) has the same front as the chain: ψ lower by about 1% at 1–6 units,
   same slopes to 60 cells, speed 0.5206 against 0.5183.
5. [measured] The loop² 16 agreement (0.2053 against the tubes' 0.2072) is a window effect: beyond 36 cells that
   front has slope 0.193 ± 0.001, like loop² 12.
6. [proved + measured] The (4,0) tube and the (1,3) tube each have two inequivalent fronts. On (4,0) the one not
   measured by them dies back 0.74 times as often (chain and gump alike) and is 1.5% faster; on (1,3) it dies
   back 1.14–1.4 times as often and is 1.1% slower. Their slopes differ by 2.2σ on (4,0) (pooled 0.1966 ± 0.0010
   against 0.1935 ± 0.0010 at 36–72 cells; no difference in gump alone) and by 2.4σ on (1,3) (0.1876 ± 0.0014
   against 0.1932 ± 0.0019 at 30–60 cells, chain only): not settled. On (2,2)
   the two are mirror images; measured (`results/mirror12.txt`): ln ψ = −2.5151, −5.6656, −7.9926, −11.423 ± 0.02 at 1, 3, 5, 8
   units for the front open towards smaller s (seeds 1101–1110, 8.3·10⁸ starts) against −2.5151, −5.6664, −7.9957,
   −11.455; W over 18–48 cells 0.1933 ± 0.0003 against 0.1936 ± 0.0002; speed 0.51834 for both.
7. [measured] The fresh edge's curve is steeper than the free front's (0.2023 ± 0.0015 against 0.1926 ± 0.0003 at
   24–54 cells), not "the same slope"; the difference is gone two generations after the cut and is not a
   property of old tube.
8. [measured] A band with two real fronts sharing its hidden layers equals two independent fronts within 0.002
   per cell (and is 2–4% less likely to widen than two independent fresh edges when it is 3 units wide).
9. [measured] An isolated living stretch of 4–9 units dies at 0.1960 ± 0.0010 per cell.
10. [measured] A tube that has run for tens of thousands of generations gives the same front as one 70 generations
    from a soup: with no new soup between cycles (`./run.sh o12 2 5001 5004`; every lane is one history of 2000
    cuts over 400,000 generations; 3.3·10⁸ starts) W is 0.1934 ± 0.0004 over 18–48 cells and 0.1925 ± 0.0006 over
    24–54 cells, the start-law rows repeat, and the fresh cut gives 0.1972 ± 0.0019 over 18–42 cells
    (`results/o12.txt`). The 70 generations of burn-in are enough.
11. Their column "local slope (x−1…x+1)" in §7.4 is a count-weighted three-point fit, not the central difference of
    the column beside it; and the comparison in §7.5 uses the tubes' chord at 84–108 cells where the notebook now
    has 0.1974 ± 0.0012 (108–120) and 0.1978 ± 0.0025 (108–132).

## 9. Wording for a ledger of checked claims

- **Front of an empty band, loop² 12 tube (2,2).** "On gump's loop² 12 tube the free front of an empty band is
  pushed back x units of s (6 face cells each) before advancing 3 with a probability whose logarithm falls at
  0.1936 ± 0.0002 per face cell over 18–48 cells by the count-weighted fit (skin chain L = 5; 0.1935 ± 0.0003 in
  gump itself), and at **0.192 ± 0.001 per cell over 30–60 cells whatever the barrier, the start law or the age of
  the front**; from 48 to 84 cells it is 0.188 ± 0.003 (not steeper, perhaps still falling)." Measured; two
  independent codes (theirs: numpy, 2.3·10⁷ starts, 0.1956 ± 0.0014; mine: C, bit-sliced, validated against the
  oracle, 1.1·10¹⁰ starts on the chain and 5.8·10⁹ in gump). Confidence: high (grade A in the ledger's sense:
  reproduced by a second program on fresh seeds, and extended).
- **Against the tubes.** "That slope is 0.008 below the loop² 12 tubes' chord at 84–108 cells (0.2016 ± 0.0005) and
  0.004 ± 0.0025 below their chord at 108–132 cells (0.1978 ± 0.0025). Both are local slopes that fall with size."
  Measured; high confidence in the numbers, none claimed for a limit.
- **Loop² 16.** "On (4,0) the front open towards larger s has 0.2065 ± 0.0004 over 24–60 cells (a window that
  contains a bend) and 0.1929 ± 0.0013 over 36–72 cells (gump: 0.2074 ± 0.0005 and 0.1946 ± 0.0016); the opposite
  front, which is not its mirror image, is pushed back 0.74 times as often and has 0.1975 ± 0.0014 (gump
  0.1950 ± 0.0020) over 36–72 cells. The front's slope does not equal the loop² 16 tubes' 0.2072." Measured, one
  code for the second front; confidence high for the numbers; the difference between the two fronts' slopes is
  not established.
- **Loop² 13.** "On (1,3) the front open towards larger s has 0.1965 ± 0.0005 over 18–42 cells (theirs
  0.1935 ± 0.0039) and 0.1932 ± 0.0019 over 30–60 cells; the opposite front, not its mirror image, has
  0.1876 ± 0.0014 over 30–60 cells. Both are below the loop² 13 tubes' 0.2060 (57–75 cells)." Measured; the first
  front by two codes, the second by one, chain only (the 2.4σ between the two slopes should not be entered). Across the three girths the fronts read 0.188–0.198 from 30–36 cells on,
  with no ordering by girth.
- **The bound.** "Conjectured: lim (ln τ)/A ≤ the front's slope, provided die-backs of every length cost what
  they cost at 24–84 cells. Tested and passed: two real fronts in one tube behave as two independent fronts
  (within 0.002 per cell; the nucleus of 3 units within 4%); the chain's front is gump's. Not tested: the
  large-deviation statement itself." Conjecture; do not enter it as measured.
- **Mechanism.** "Before a retreat of ≥ 3 units in one generation the four units behind the front thin for about
  ten generations (0.5226, 0.508, 0.412, 0.155 at 10, 6, 3, 1 generations before, against 0.5241), with no excess of
  over-full states." Measured, reproduced to three digits.

## 10. Not checked

- The stepper on the long tubes themselves (validated on D = 12–30 of the same families; the long tubes use the same
  geometry code, and every shallow statistic agrees with theirs to 3–4 digits).
- Their files and programs were not run; their compound model (`lundberg.py`), cloning, splitting, the surrogate
  (§4, §7.3), `tubemodel.py` and `crossover.py` (§7.6) and the girth-6 row of §7.7 were not examined.
- The lifetimes are taken from the notebook and the ledger as they stand; I measured no tube lifetime.
- Loop² 16 and loop² 13: no real band (one front of each kind) and no long runs; loop² 13 on the chain only. The
  statement about the band's exponent on those tubes is an inference from the two fronts, whose slopes differ at
  2.2–2.4σ only (the difference in ψ itself and in speed is beyond doubt, on the chain and in gump).
- In gump itself (L = 8) the wall and the cut act on the face l = 0 alone, as on the chain: the band is empty on
  one face and the opposite face keeps its living tube. That tests the chain's coins against gump's real layers;
  a band emptied through all 8 layers was not run.
- Narrow bands that arise by themselves in a living tube (as opposed to bands cut by hand): their surroundings are
  not typical, and neither their rate nor their chance of widening was measured. The band program follows the
  empty stretch that touches the band's centre; a band that drifts off its centre is counted as closed (this can
  only lower the real band's counts).
- Jackknife errors assume independent lanes (they are: separate bits of independent generators, a fresh soup every
  cycle); at depths ≥ 60 cells the counts are a few hundred clustered events and two independent sets of mine
  differed by 2–3 of their jackknife errors there, so those errors are probably too small by a factor up to 1.5.
- Everything is for coins 1660/4096 and 1778/4096; no other bias was tried (gump itself, with no coins, agrees).

## 11. Reproduce (from `research/audit/blastsweep/`; seeds are in `run.sh`, bulk under `research/scratch/audit_sweep/`)

    sh validate.sh                                   # oracle validation and negative controls -> validate_out.txt
    ./run.sh c12 4 && ./analyse.sh c12               # claim 1 and §4: seeds 1001-1024 -> results/c12.txt
    ./run.sh g12 4 && ./analyse.sh g12               # the same front in gump: seeds 2001-2012 -> results/g12.txt
    ./run.sh c12L 4 7001 7056 && ./analyse.sh c12L   # long chain runs (counted by pipe.sh, files deleted) -> results/c12L.txt
    ./run.sh g12L 4 7501 7530 && ./analyse.sh g12L   # long gump runs -> results/g12L.txt
    ./tables.sh                                      # cross-set tables (deep tail, bands, protocols) from results/hist/
    ./run.sh f12 4 && ./analyse.sh f12               # fresh cuts: seeds 8001-8012 -> results/f12.txt
    ./run.sh c16 4 && ./analyse.sh c16               # loop^2 16, the reviewed front: seeds 3001-3010 -> results/c16.txt
    ./run.sh c16m 4 && ./analyse.sh c16m             # loop^2 16, the other front: seeds 3101-3110 -> results/c16m.txt
    ./run.sh g16 2 && ./analyse.sh g16; ./run.sh g16m 2 && ./analyse.sh g16m   # the same two in gump: seeds 3201-3206, 3301-3306
    ./run.sh b12 4 && ./analyse.sh b12               # band, two real fronts, chain: seeds 4001-4012 -> results/b12.txt
    ./run.sh bg12 4 && ./analyse.sh bg12             # the same in gump: seeds 4101-4108 -> results/bg12.txt
    ./run.sh n12 2 && ./run.sh fp12 2 && ./analyse.sh n12   # the nucleus: seeds 4501-4504, 8201-8204 -> results/n12.txt
    ./drop.sh 5 3 small && python3 dropfit.py results/drop_5.txt 6 4 9      # isolated stretch: seeds 6011-6091
    ./claim5.sh                                      # profile and wake: seed 9101 -> results/claim5.txt
    ./run.sh c12m 2 1101 1110; ./run.sh o12 2 5001 5004     # mirror front; old tube (then ./analyse.sh c12m, o12)
    ./run.sh c13 2 && ./analyse.sh c13               # loop^2 13, the reviewed front: seeds 9401-9406 -> results/c13.txt
    ./run.sh c13m 2 && ./analyse.sh c13m             # loop^2 13, the other front: seeds 9501-9506 -> results/c13m.txt

The tables `results/protocols12.txt`, `protocols12_gump.txt`, `protocols16.txt`, `bands12.txt`, `deep12.txt`,
`mirror12.txt` are `summary.py` over `results/hist/` (the command lines are in `tables.sh`). The HIST files under
`results/hist/` are the counts themselves (per file and per group of lanes), so every slope can be refitted
without rerunning: `python3 fit.py 6 X1 X2 < results/hist/c12.a3`.
