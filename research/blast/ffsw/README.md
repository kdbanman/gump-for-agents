# research/blast/ffsw: wrapped faces and tubes by rare-event splitting on the skin chain

Agent `ffsw`, 2026-12-02. Forecasts and their scores: `PREDICTIONS.md`. (This file is being filled in; the method
sections are final, the result sections carry what is measured so far.)

## The chain [exact statement]

Vessel: 8 consecutive `{111}` layers l = 0 … 7 of gump's lattice (cubes (i,j,k) with l = i+j+k; a cell is the +a face
of a cube, doubled coordinates 2(i,j,k)+e_a), periodic in the plane under the cube translations (x, y, −x−y) with
(x, y) in the lattice spanned by (H,K) and (0,D); A = 3HD cells a layer; everything outside the 8 layers dead (T2).
Cell id = (l·HD + i'·D + j')·3 + a, i' = i mod H, j' = (j − ⌊i/H⌋·K) mod D (the ids of `density/slabgeom.py`).

**Skin chain with L real layers.** State: the configuration X of layers 0 … L−1 (L·A bits). One step: draw every
cell of layers L and L+1 as an independent coin (layer L+1 only if it exists), bias = gump's own mean density of
that layer on the same slab (mirror layers l and 7−l averaged; 12-bit thresholds, so a bias is a multiple of 1/4096),
then apply B45/S345 synchronously to layers 0 … L−1, which read layers ≤ L+1 only. Death: layer 0 empty (absorbing:
a dead face cell with no live face neighbour has at most 3 live neighbours). L = 8 is gump itself on the slab.
Gump's layer densities on (1,4),(0,21) (63 cells): 0.5172, 0.4345, 0.4056, 0.4157 for layers 0/7, 1/6, 2/5, 3/4
[measured, `data/dens_1_4_21.txt`, `data/gumpbrute_1_4_21*.txt`]; so L = 4 uses coins 0.4157, 0.4056; L = 5 uses
0.4056, 0.4345; L = 6 uses 0.4345, 0.5172.

The chain has a second absorbing class besides death **[proved for the counting, seen in the runs]**: if layers 1 … L−1
are dead and the face holds a still life of its own layer, nothing is ever born again (a cell of layer L−1 has at
most 3 coin neighbours, a cell of layer L−2 at most 1, and birth needs 4), and the face never dies. Brute-force
runs meet it about once in 3 × 10⁹ lane-generations at 63 cells (10⁻⁴ of the death rate): `ffsw … brute` restarts a
lane whose face population has not changed for 2,000 generations and removes that stretch from the exposure. Gump
on the slab has the same trap when the whole slab freezes (`dens` restarts a lane whose state repeats after 840
generations).

## The program and its validation [measured]

`ffsw.c`: 512 lanes bit-sliced (AVX-512 through gcc vector types), geometry built in the program, rule as a
full-adder network, coins from 8 xoshiro256++ streams turned into biased bits bit-serially. Modes: `dens` (gump on
the slab: layer densities, deaths of either face, optional band-hole statistics), `brute` (the chain by plain
running; optional death-aligned layer populations and movies), `ffs` (the splitting estimator below).

`python3 research/blast/ffsw/validate.py 1000 1,4,21 1,12,28 6,0,6:1 1,18,40:1` (`data/validate_1000.txt`,
VALIDATION PASSED):
- gump on the slab against `reference/oracle.py` on a covering cubic torus (N = HD cubes a side), every cell, every
  generation, 1,000 generations: (1,4),(0,21) and (1,12),(0,28) with 3 lanes, (6,0),(0,6) and (1,18),(0,40) with
  1 lane: all equal. Negative control (one neighbour entry replaced): fails at generations 1, 6, 1, 3.
- the skin chain, L = 4, 5, 6 on (1,4),(0,21): at every generation the program's full state (real layers and the coins
  it drew) is lifted into the oracle, the oracle steps once, and its layers 0 … L−1 equal the program's next real
  layers, cell for cell, 1,000 generations × 3 lanes. Negative control (one neighbour of a cell of layer L−1
  replaced): fails at generations 1, 2, 3. Coins: each coin layer's share within 5σ of its bias, no correlation
  between successive draws of a cell or between lanes, layers ≥ L+2 stay dead.
- lane tools: bit-sliced population counts and comparison masks against direct counts; store/load of a lane.

Speed on one core: 3.7 × 10⁷ lane-generations per second for gump at 63 cells (504 cells), 6.8 × 10⁶ at 240 cells.

## The estimator [exact; unbiased for the flux-times-probability form]

Progress coordinate g(X) = the population the face will have at the next generation, a function of the present
state (layers 0 … 2 of X). It is the earliest coordinate available: the face at t+1 is fixed by X_t, the face at t+2
by X_t and the coins of time t.
Basin 𝒜 = {g ≥ λ_A}; interfaces λ_0 > λ_1 > … > λ_m = 0 (λ_0 < λ_A, spacing DLAM).
1. Basin run: 512 lanes from a 0.35 soup, 200 generations of ageing, then G0 generations. A lane is *armed* when it
   is in 𝒜; an armed lane with g ≤ λ_0 is a *crossing*: its state is stored (reservoir of 400,000) and the lane is
   disarmed. Flux Φ = crossings / lane-generations (all lane-generations after ageing; a lane that dies is
   restarted and aged again).
2. Stage i = 0 … m−1: M trials. Each draws a stored state of interface i uniformly with replacement, loads it into a
   free lane (fresh coins) and runs until g ≤ λ_{i+1} (success: the state is stored for interface i+1) or g ≥ λ_A
   (failure). A stored state already at or below λ_{i+1} succeeds at once. Exactly M trials are launched and all
   are run to their end. P̂_i = successes / M.
3. 1/τ̂ = Φ̂ · Π P̂_i.

Why this is right: in the stationary chain with restarts every death has a last visit to 𝒜, after which it crosses
each interface once without returning; so deaths per generation = (first crossings of λ_0 since 𝒜 per generation) ×
P(reach 0 before 𝒜 | such a crossing), exactly, whatever the coordinate. The product Π P̂_i with a fixed number of
trials per stage and uniform resampling is the unnormalised Feynman–Kac particle estimate, which is unbiased for that
probability given crossing states drawn from the stationary crossing law (Del Moral's theorem for fixed-effort
splitting; a stage with no success returns rate 0). Φ̂ is a ratio of a count to a fixed time. ln τ̂ then carries the
Jensen bias −var/2, negligible when the error is small. Errors: REPS independent replications of the whole estimate
(own basin run each); the program prints the mean and standard error of ln τ̂ and ln of the mean rate.
The program also prints, per stage, the number of distinct λ_0-ancestors ("roots") of the stored states.

`research/blast/ffsw/run.sh H K D L REPS G0 M [SEED ZA Z0 DLAM]` measures gump's layer densities for the lattice
and runs the estimator (λ_A = μ − ZA·σ, λ_0 = μ − Z0·σ of the face population, or absolute values written `=N`).
