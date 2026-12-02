# Audit of three C rows of the signals ledger: SG36, SG41, SG27

2026-12-02. An outside audit of three rows of `research/CLAIMS.md` that only their producer's code had run. Code:
`research/audit/sigc/` (every command below is run from there unless a directory is given). Bulk output:
`research/scratch/audit_sigc/` (ignored by git; `$S` below). Times are wall times of one process on the shared
machine. No file outside this review and `research/audit/sigc/` was changed.

## Verdicts

| row | verdict | grade proposed | in one line |
|---|---|---|---|
| **SG36**, the 34 guns | **stands** | **A** | own stepper, own tests: the same 34 of the 867 and no other; each stands and fires the stream S at every generation from 141 at the latest to 1,000 (234 rakes, each with its hole), and is an exact orbit of period 4 on `reference/oracle.py` itself |
| SG36, "867" and "67" | stands | A for what E does to them; the list itself is the review's enumerator re-run (B for this audit, already twice enumerated before) | own dedup key: 873 entries, 867 guns, 67 of them at C ≤ 37; none of the 67 is restored or left firing |
| SG36, the clock | **stands with a correction of wording** | **A** | 4N − 12 at every N tried, 40 to 300, odd N included; "−16, −20" is the same law, period = 4 × (units of train) + 4, for ends one and two units longer, and was run at N = 80 only |
| **SG41** | **stands with one correction** | **A** | the three scenarios equal to the oracle at every generation; the five tables identical line for line. "A call then destroys reader, line and wire" holds in 7 of the 10 inside placements; in 3 the line's cells are all still there |
| **SG27**, the divider | **stands** | **A** | 71 standing placements, 1,034 gap runs, 1,021 heal, 13 destroy the oscillator: the same numbers with own stepper and code |
| SG27, the catalogue sample | **stands as a sample** (PENDING: counts) | PENDING | PENDING |

## 0. Steppers, and what was reused

Two steppers were written for this audit, from `docs/AUTOMATON.md` §2 and the semantics of `reference/oracle.py`.
Neither imports anything from `research/signals/` or `research/audit/signals*/`.

- **`tube.py` + `gstep.c`**: a gather over a neighbour table (a graph of sites; 12 neighbours by brute force over
  offsets from the definition), C core, with a numpy twin. `Tube` is the 5 × 5 tube along (1,0,−1) cut to a range
  of units: exact for the infinite lattice as long as the state starts inside the tube (T2) and the two outermost
  units stay dead (asserted), or, for a train cut at unit `ulo`, on the units u ≥ ulo + t + 3 at generation t.
- **`sparse.py`**: a sparse stepper on the infinite lattice (sorted cell keys, one `np.unique` per generation), for
  objects that are not in one tube (SG41, SG27).

| check | command | result |
|---|---|---|
| random soup against the oracle | `python3 validate.py soup` (1 s) | 30 soups on the array-index torus (H = 12, 16; density 0.1 to 0.5; 3 seeds), 60 generations: C core = numpy twin = `oracle.step` at every generation, whole state; 28 of 30 still alive at generation 60 (up to 721 cells) |
| a wrong rule is noticed | `python3 validate.py wrong` (< 1 s) | B45/S34, B45/S3456, B345/S345 and the edge-sharing neighbourhood each differ from the oracle at generation 1 |
| an object of SG36, open tube | `python3 validate.py gun` (10 s) | gun 723 on 56 units of train, E put on at generation 1: equal to `oracle.step` on the array 406 × 26 × 414, where nothing wraps (margins asserted dead), at every one of 110 generations, every cell |
| the clock itself | `python3 validate.py line 700` (19 s) | gun 723 + 80 units + end 70 with E alone: equal to `oracle.step` (232 × 26 × 240) at every one of 700 generations: the onset (248) and more than one period (308) |
| the same with S34 | `python3 validate.py linewrong` | differs at generation 1 |
| the sparse stepper | `python3 sparse.py` (25 s) | = `oracle.step` at every generation on 8 open soups (471 to 10,371 cells, 20 generations, an array where nothing wraps); B45/S34 noticed at generation 1 on all 8; = `tube.py` on the line with E, 700 generations |
| the exact orbits of SG36 on the oracle | `python3 sg36.py orbit` (3 s) | §1.1 |
| the scenarios of SG41 on the oracle | `python3 sg41.py orc` (92 s) | §2: my stepper = `oracle.step` at every generation of the three scenarios (620, 90, 120) and of the four reads |

`oracle.step` is called unchanged; for rectangular arrays its masks are built by `oracle.masks`' formula.

**Reused, as data** (cells only): the two train bases and the push's line record (`push7/objects7.json`); the cells of
the signal kinds on the (5f) train (`push7/signals7_5f.json`); the 125 receiving caps and their census column
(`push7/wireB_caps.json`); the 34 guns' cells (`research/audit/signals7/guns_changed.json`); for SG41 the caps,
stators, sites, line and CALL of `push9/objects/call9.json` and the reader and probe of
`push8b/objects/read-echo-B-small.json`; for SG27 `signals/objects/line-C.json`, `divider-C8.json` and the 99
`clockwork/objects/C*.cells`. **Reused, as conventions**: unit(p) = p.x >> 1 and one unit = (2,0,−2); a gun given as
its cells of units ≥ 6 with the train below; the names of the kinds in file order (the review's `NAMES`); the mirror
(x,y,z) → (z−4, y, x+4) between receiving end and gun frame; the hex letters of the wire family; the definitions
of each experiment (where a signal is put, what "healed" and "read" mean), rewritten in own code.
**Re-run, the reviewer's code**: `research/audit/signals7/enum7.py` for the two lists (below). Nothing under
`research/scratch/` outside `audit_sigc/` was read.

## 1. SG36: the guns that survive the echo

### 1.1 The 34

`python3 sg36.py stream` (< 1 s). The stream S is built here as the (5f) train at generation 1 with the kind H
(one cell, (1,2,2) of the rake unit) removed from every rake, on a ring of 96 units: least period 4, period 2 units,
two generations = one unit down, 10 cells per two units at every generation (the train: 11, 10, 11, 10). A single H
is one missing cell that travels with its rake. So "S below the gun" is "a hole with every rake" literally.

`python3 sg36.py survive 1000` (83 s). Each of the review's 34 guns, on a train cut at unit −1,580, E (and N1, EE, U)
put on at generation 1 at unit −18:

- **at every generation from 141 at the latest (137 for EE) to 1,000**: the units ≥ 0 repeat after 4 generations and
  the 40 units below them are S, cell for cell. That is "every rake" tested: nothing is sampled.
- at generation 1,000 S fills units −469..−1 (−471 for EE), 234 or 235 rakes, each with its hole, and below it, down
  to the last unit that is exact for the semi-infinite train (−577), the plain train runs on in step;
- **exact orbit**: the changed gun (units ≥ 0 at generation 1,000) on S cut at unit −60, stepped 4 generations, is
  unchanged on units ≥ −24; with S itself of period 4 that is an orbit of period 4 of the semi-infinite tube, so the
  gun stands and fires S for ever. `python3 sg36.py orbit` (3 s) repeats this test **on `oracle.step` itself**
  (array 192 × 26 × 200, margins dead) for the changed gun at generation 240: 34 of 34, and my stepper equals the
  oracle at each of the four generations;
- the changed gun is the same for E, N1 and EE, and is not the gun at any of its phases. At the same generation it
  differs from the undisturbed gun in 1, 2, 5 and 4 cells on units ≥ 6 over the four generations, the same four
  numbers for all 34 guns (for gun 723 every differing cell is in units 4..7: the change is small and at the gun's
  lower edge);
- U leaves none of the 34 standing with S (as the review says).

ALL PASS, 34 of 34. The review's "from generation 236 at the latest" is where it started looking; the state is
reached by generation 141.

### 1.2 The other 833, and the count

The list is not in the repository (it is in the review's scratch, which this audit did not read). It was made again
with the review's enumerator: `cd ../signals7 && python3 enum7.py 5f 39 --minutes 45 --out $S/5f_39_enum7.json`
(104 s): 873 solutions, complete (UNSAT). `python3 sg36.py list $S/5f_39_enum7.json`, own key (the orbit moved so
that the lowest unit that ever differs from the train is unit 0): **867 distinct guns**; by the least bound they fit
in: 1 at C = 31, 4 at 35, 62 at 37, 800 at 39, so **67 at C ≤ 37**. The review's 34 are 34 distinct guns of the
list, all of them at C = 39.

`python3 sg36.py all $S/5f_39_enum7.json 600 E` (109 s) and `... 600 N1,EE,U` (5.6 min): **every one of the 867**,
train cut at unit −684, classified on generations 588..600 by what is on the 36 units below the gun (units ≥ −76
exact):

| signal | restored (the plain train, the gun as before) | the stream S, gun of period 4 | nothing | a standing uniform wire | standing remains, not uniform | not of period ≤ 12 yet |
|---|---|---|---|---|---|---|
| E | 0 | **34** | 281 | 189 | 351 | 12 |
| N1 | 0 | **34** | 783 | 7 | 43 | 0 |
| EE | 0 | **34** | 763 | 21 | 30 | 19 |
| U | 89 | 0 | 55 | 722 | 1 | 0 |

The 34 are the review's 34, the same in the three rows: no survivor outside its list, none of its list missing. No
gun has the plain train below it out of step, and none a third moving stream (tested: any pattern that moves a unit
in two generations). The U row is the review's row number for number; the E, N1 and EE rows agree with the review's
(taken 260 generations earlier) in the columns that do not move (0, 34, and for N1 and EE "nothing") and the other
columns have the same sums.

Under E, 137 guns were not settled at generation 600 (gun region or the units below not of period ≤ 12).
`python3 sg36.py late $S/5f_39_enum7.json 2400` (4.6 min; train cut at −2,484): **all 137 are periodic on the units
≥ −76 by generation 2,400**, with periods 5 (101 guns), 10 (29), 15, 20, 24, 30 (2), 32 and 1: remains of the gun
that oscillate, with nothing or standing debris below. So under E every one of the 833 other guns ends, on the
76 units below it and above, as nothing or as standing periodic remains, with no stream. (Units further down are
not covered: the front that eats the train runs on for ever.)

**C ≤ 37** (`python3 sg36.py c37 $S/5f_39_enum7.json`): of the 67, under E none is restored and none fires; below
the gun 45 leave standing remains, 20 nothing, 2 were unsettled at 600 and are among the 137. N1: 62 nothing, 5
standing. EE: 58, 8, 1 unsettled. U: 11 restored (the eleven that absorb U), 51 standing, 5 nothing. "All 67 die"
stands.

### 1.3 The clock

`python3 sg36.py clock` (3 s) and `python3 sg36.py clock 81 83 91 99 101 119 121 40 50 60 70 76 78 122 130 160 200 300`
(3 s). The line is assembled here from the end as it stands in the push's line record, the train, and gun 723; for
odd N the gun two generations on. For each N: the line alone has period 4 from generation 0 (whole array, states
compared); with E alone at unit 32 at generation 1 the whole array has **least period 4N − 12 from generation
4N − 72 on**:

- every even N from 80 to 120 (21 lengths; the review ran 80, 82, 84, 100, 120);
- odd N: 81, 83, 91, 99, 101, 119, 121;
- outside the row's range: 40, 50, 60, 70, 76, 78, 122, 130, 160, 200, 300.

No exception. 423 to 426 cells at N = 80, as the review says.

`python3 sg36.py clockguns` (30 s), N = 80, E alone: each of the **34 guns with end 70: a clock of period 308**.
Gun 723 with the 125 caps of `wireB_caps.json` (my own mirror and alignment; for end 70 it gives the push's record
cell for cell):

| placement of the end | 113 caps that heal a hole | 12 caps that do not |
|---|---|---|
| the review's: the end's lowest unit at 0, the train from where the end stops | period 308 (31 caps, 4 units long), 304 (82 caps, 5 units long) | wire B between the caps, with units of B′ |
| the train starting at unit 4 for every end (76 units of train) | **period 308, all 113** | the same |

So the review's "308 (31 ends) or 304 (82)" is reproduced, and it is not two kinds of clock: **the period is
4 × (units of train) + 4**, and an end one unit longer leaves one unit less of train under the same N. ("Heals a
hole" is the push's census column; it equals my own test on the line, one H at unit 40, for all 125.)

PENDING-ENDS37

### 1.4 What differs from the row

- "of period 4N − 12 (or −16, −20), N = 80 to 120": 4N − 12 holds at every N from 40 to 300 tried, odd ones
  included. The −16 and −20 were only ever run at N = 80 and are the same law for longer ends. Suggested wording
  in §4.
- "left standing, and from then on firing a hole with every rake": true as stated; the onset can be given (by
  generation 141 after an E put on 24 units down the stream at generation 1).
- "measured (exact orbits on the oracle)": true for the 34 changed guns and for the clock at N = 80 (700
  generations here; five lengths in the review). The count "34 and no other" rests on steppers checked against the
  oracle (the review's fast7, and now `tube.py`), not on oracle runs of all 867.

## 2. SG41: write, read and call on one store

`python3 sg41.py orc` (92 s). My sparse stepper and `oracle.step` in lockstep on the array 180 × 110 × 180
(margins asserted dead after every generation), compared at **every** generation (the review compared every second
one):

| scenario | my stepper = oracle | result | review |
|---|---|---|---|
| (a) reader 14 units right of the wall, line, empty wire; set at 0, add at 180 and 300, CALL at 420 | generations 0..620: True | whole state = `7^32 d f 7^36` + line + reader at 120; `dd f` at 298; `ddd f` at 418; `7^70` at 620: all True | the same |
| (a) the three reads, at 120 (count 1), 360 (count 3), 620 (count 0) | at 30 and 60 generations: True | each: 2 cells of difference from the unprobed run 30 generations on, 0 at 60: echo, three times | the same |
| (b) `d^5 f` armed, reader 3 units after the wall | read: True | stands; the read differs in 0 cells at 30 and 60: "nothing", it tells the stretch | the same |
| (b) then a CALL | 0..90: True | 1,213 cells at generation 90 (start 720); line changed, reader changed; the store wire is no word of the family | 1,213 cells; the same |
| (c) `d^4 f` armed, reader 6 units left of the wall, a CALL | 0..120: True | 406 cells at generation 120; line intact, reader changed | 406 cells; the same |

**The tables.** `python3 sg41.py reader | stand | seq | write | lineread` (1, 2, 21, 5, 13 s) print the review's
five tables with my stepper and my construction of every object, in the format of
`research/audit/signals9/out/coexist_*.txt`. `diff` against the committed outputs (the timing line apart):
**identical, all five**: 10, 8, 187, 43 and 17 data lines, i.e. every standing arrangement, every read, every
state after a CALL (cell counts included), every row of the write sequence, all 306 line-reader entries.

Read against the row, clause by clause (`seq`: 187 standing arrangements of k = 0..7 and reader place j = −12..16
from the wall; `write`: j = −12..30):

- *left of the line, reads plain wire whatever the count, destroyed by a release*: k = 1..7, j = −12..−4: 63 of 63
  read echo, and after the CALL the reader is changed and the line's cells are all there. At j = −3 the read itself
  does not restore (7 of 7).
- *inside the stretch it tells the stretch*: 10 arrangements with the reader on a unit of the stretch (j ≥ 3): 10
  of 10 read "nothing".
- *but a call then destroys reader, line and wire*: **true in 7 of the 10; in 3 the line is not destroyed.** With
  the reader on the last unit before the edge, (k, j) = (5, 4), (6, 5), (7, 6), the state after the CALL has 479,
  510 and 505 cells, reader and store wire gone, and **all 162 cells of the line present** at generations 400, 402
  and 800 after the CALL (the rest is not yet periodic at 800, so what finally stands was not seen). The rows are
  in the review's own committed table; its prose and the ledger row generalise from the oracle scenario (5, 3).
- *13 or more units right of the wall it survives set, add, add, call and answers the same for counts 1, 3 and 0*:
  j = 13..30, 18 of 18: every step leaves the exact word, and the three reads are echo, echo, echo. At j = 3..12
  and −12..−3 the set destroys the reader; at −2..2 reader and line do not stand together. Beyond 30 was not run.
- *the call line is not a reader (zero cells of difference for 17 words at 17 offsets)*: 17 words × (the empty
  wire + offsets −8..8 of `d^3 f`) = 306 runs; store and line are exactly restored in 289, and in all 289 the line
  differs from the free line in 0 cells at both times read. The other 17 are the offset 0, at every word: there
  the store is not restored (it is the offset at which a call releases), so nothing is compared. "16 offsets and
  the empty wire" is the exact count.

Not tried, as the row says: 8b's other 22 placements, its reader b8. Not tried here either: readers beyond 30
units, k above 7.

## 3. SG27: beside the stream no listener was found

### 3.1 The divider (the exhaustive part)

`python3 sg27.py divider 16` (6 s; the definitions of `research/signals/divgap.py` rewritten on the sparse
stepper): **71 standing placements** of C8.24a (the same list of shift and phase: four odd phases and one even at
each shift −9..+1, six at +2, two at +3, eight at +5); each sent every one-cell gap: **1,034 gap runs, 1,021
healed** (550 upstream of the oscillator, 471 beside or below it), **13 destroy the oscillator**, 0 kill the gun
with the oscillator kept, **0 listeners**. Number for number the row's and the README's (§28). 49 placements do
not stand (43 change the oscillator, 6 leave the gun not of period 4).

### 3.2 The catalogue sample

PENDING-SG27

## 4. Wording proposed for the rows

PENDING-WORDING

## 5. Not checked

PENDING-NOT
