# Audit of three C rows of the signals ledger: SG36, SG41, SG27

2026-12-02. An outside audit of three rows of `research/CLAIMS.md` that only their producer's code had run. Code:
`research/audit/sigc/` (every command below is run from there unless a directory is given). Bulk output:
`research/scratch/audit_sigc/` (ignored by git; `$S` below). Times are wall times of one process on the shared
machine. No file outside this review and `research/audit/sigc/` was changed.

## Verdicts

| row | verdict | grade proposed | in one line |
|---|---|---|---|
| **SG36**, the 34 guns | **stands** | **A** | own stepper, own tests: the same 34 of the 867 and no other; each stands and fires the stream S at every generation from 141 at the latest to 1,000 (234 rakes, each with its hole), and is an exact orbit of period 4 on `reference/oracle.py` itself |
| SG36, "867" and "67" | stands | **A** | own enumeration (873 entries, the same caps as the review's enumerator gives), own dedup key: 867 guns, 67 of them at C ≤ 37; none of the 67 is restored or left firing |
| SG36, the clock | **stands with a correction of wording** | **A** | 4N − 12 at every N tried, 40 to 300, odd N included; "−16, −20" is the same law, period = 4 × (units of train) + 4, for ends one and two units longer, and was run at N = 80 only |
| **SG41** | **stands with one correction** | **A** | the three scenarios equal to the oracle at every generation; the five tables identical line for line. "A call then destroys reader, line and wire" holds in 7 of the 10 inside placements; in 3 the line's cells are all still there (oracle) |
| **SG27**, the divider | **stands** | **A** | 71 standing placements, 1,034 gap runs, 1,021 heal, 13 destroy the oscillator: the same numbers with own stepper and code |
| SG27, the catalogue sample | **stands as a sample, with a note on the count** | **A** for the counts; the negative stays a negative from sampling | the producer's two samples replayed placement for placement with own stepper: every tally equal (31,144 gap runs, 0 listeners). They are 27,754 different runs: for odd periods the two gaps are one hole. A second sample, other placements, 86,821 gap runs: 0 listeners |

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
| the clock at a length the review did not run | `python3 validate.py line 700 96` (17 s) | N = 96: equal to `oracle.step` (264 × 26 × 272) at every one of 700 generations: the onset (312) and one period (372) |
| the same line with S34 | `python3 validate.py linewrong` | differs at generation 1 |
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
**Re-run, the reviewer's code**: `research/audit/signals7/enum7.py` for the two lists (below); both lists were
then enumerated again by own code (`enum_own.py`) and are the same sets of caps. Nothing under
`research/scratch/` outside `audit_sigc/` was read.

## 1. SG36: the guns that survive the echo

### 1.1 The 34

`python3 sg36.py stream` (< 1 s). The stream S is built here as the (5f) train at generation 1 with the kind H
(one cell, (1,2,2) of the odd unit) removed from every rake, on a ring of 96 units: least period 4, period 2 units,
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
- U leaves none of the 34 standing with S (as the review says);
- `python3 sg36.py places` (20 s): E put on at units −10, −30, −44, −60 instead of −18, or at generation 5, 9, 13
  or 41 instead of 1: 34 of 34 standing with S below, each time.

ALL PASS, 34 of 34. The review's "from generation 236 at the latest" is where it started looking; the state is
reached by generation 141.

### 1.2 The other 833, and the count

The list is not in the repository (it is in the review's scratch, which this audit did not read). It was made
twice: with the review's enumerator, `cd ../signals7 && python3 enum7.py 5f 39 --minutes 45 --out
$S/5f_39_enum7.json` (104 s): 873 solutions, complete (UNSAT); and with an enumerator written for this audit from
the definition of the bound, `python3 enum_own.py 39 --compare $S/5f_39_enum7.json` (83 s; the rule as a plain
truth table over each cell's unknown neighbours, 70,789 clauses, no counter, CaDiCaL): **873 solutions, complete,
the same set of caps** (and 1, 1, 6, 68 at C = 31, 33, 35, 37, the review's column). `python3 sg36.py list
$S/5f_39_enum7.json`, own key (the orbit moved so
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
in two generations). The table is by what is below the gun; the gun region itself is not of period ≤ 12 in 124
more guns under E (1 each under N1 and EE). The U row is the review's row number for number. The N1 and EE rows
agree with the review's, taken 260 generations earlier, in "restored", S and "nothing", and the three other columns
have the review's sums (50 and 70). Under E only 0 and 34 can be compared: the fronts are still passing at
generation 338 (157 "nothing" there, 281 here).

Under E, 137 guns were not settled at generation 600 (gun region or the units below not of period ≤ 12).
`python3 sg36.py late $S/5f_39_enum7.json 2400` (4.6 min; train cut at −2,484): **all 137 are periodic on the units
≥ −76 by generation 2,400**, with least periods 5 (101 guns), 10 (29), 30 (2), 1, 15, 20, 24 and 32: remains of the
gun that oscillate, with nothing or standing debris below. The same for the 19 unsettled under EE
(`... late $S/5f_39_enum7.json 2400 EE all_600_N1-EE-U.json`, 39 s: periods 32, 18 guns, and 160) and the one under
N1 (period 36). So under each of E, N1 and EE every one of the 833 other guns ends, on the 76 units below it and
above, as nothing or as standing periodic remains, with no stream. (Units further down are not covered: the front
that eats the train runs on for ever.)

The 13 guns whose remains below were not of period ≤ 12 at generation 2,400 under E, or whose far field (units
−76..−41) was not at 600, were looked at unit by unit at generation 2,400 (cells per unit, and which units change
during a period): standing debris, or a standing wire (in two of them of two alternating units and period 2), with
one or two small oscillators of period 5 or 10 in it. None is a stream.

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

No exception. 423 to 426 cells at N = 80, as the review says. At N = 80 and N = 96 the run is equal to
`oracle.step` at every generation through the onset and one whole period (§0), so those two clocks are exact
orbits on the oracle; the other lengths rest on `tube.py`.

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

**Every end at C ≤ 37.** The list of receiving ends was made again with the review's enumerator
(`cd ../signals7 && python3 enum7.py fb 37 --minutes 30 --out $S/fb_37_enum7.json`, 112 s: 753 solutions,
complete) and with mine (`python3 enum_own.py 37 --frame fb --compare $S/fb_37_enum7.json`, 93 s: 753, complete,
the same set of caps). `python3 sg36.py ends37 $S/fb_37_enum7.json` (101 s): 741 distinct ends, each mirrored and placed as the
review places them; every line with gun 723 and N = 80 has period 4 from generation 0. E alone at unit 32:

| the end | ends | after E alone |
|---|---|---|
| heals a hole (my test on the line: one H, the run equal to the line alone within 300 generations) | **599** | **a clock, 599 of 599**: period 300 (318 ends), 304 (249), 308 (32) |
| does not | 142 | wire B between the caps with units of B′ (12, the caps that do not heal); debris under 100 cells (55); a standing object of period 1 (40), 2 (10), 5 (1), 6 (12), 40 (1); no period up to 520 by generation 1,680 (11) |

In all 599 the period is **4n + 4, n = the number of units of the line alone that are the plain train at all four
generations** (n = 74, 75, 76; 167 ends that are 4 units long by their cells at generation 0 leave 75 such units,
not 76, and have period 304). 599 is also the census's number of ends that heal a hole (REVIEW-signals-7 §4), found
here by another test. The review ran 153 healing ends (113 caps and a sample of 40); this is all of them at this
bound. `python3 sg36.py cross $S/fb_37_enum7.json` (89 s): each of the other 33 guns with 24 healing ends drawn
at random (seed 5), 792 lines: every one a clock of period 4n + 4 (n = 74, 75, 76), no exception.

### 1.4 What differs from the row

- "of period 4N − 12 (or −16, −20), N = 80 to 120": 4N − 12 holds at every N from 40 to 300 tried, odd ones
  included. The −16 and −20 were only ever run at N = 80 and are the same law for longer ends. Suggested wording
  in §4.
- "left standing, and from then on firing a hole with every rake": true as stated; the onset can be given (by
  generation 141 after an E put on 24 units down the stream at generation 1).
- "measured (exact orbits on the oracle)": true for the 34 changed guns and for the clock (N = 80 and 96 here,
  every generation through one period; five lengths in the review). The count "34 and no other" rests on steppers
  checked against the oracle (the review's fast7, and now `tube.py`), not on oracle runs of all 867.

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
- *but a call then destroys reader, line and wire*: **true in 7 of the 10; in 3 the line is not destroyed.** At
  (k, j) = (5, 4), (6, 5), (7, 6), the reader on the last `d` of the stretch, the state after the CALL has 479, 510
  and 505 cells, reader and store wire gone, and **all 162 cells of the line present** at generations 400, 402 and
  800 after the CALL (the rest is not yet periodic at 800, so what finally stands was not seen). At (4, 3), the
  same place for k = 4, the line is destroyed. The three rows are in the review's own committed table ("line ok;
  reader changed"); its prose and the ledger row generalise from the oracle scenario (5, 3). All three were then
  put to the oracle: `python3 sg41.py inside 5 4`, `inside 6 5`, `inside 7 6` (57, 62, 56 s; array 216 × 146 × 216,
  margins dead): my stepper = `oracle.step` at every generation 0..402, and at 400 and 402 all 162 cells of the
  line are present, the reader is not, and no unit of the store wire is a unit of the family.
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

Beyond the row, the same scan at other lengths (`python3 sg27.py divider 12`, `20`, `24`; 3, 11, 19 s): 51, 91 and
111 standing placements; 534, 1,694 and 2,514 gap runs; 525, 1,677 and 2,493 heal; 9, 17 and 21 destroy the
oscillator; **0 listeners** at each. "Exhaustive for the divider at one N" can read "at N = 12, 16, 20, 24".

### 3.2 The catalogue sample

**The producer's sample, placement for placement.** `python3 sg27.py replay --K 150 --seed 3 --out
$S/replay_mid.jsonl` (187 s) and `python3 sg27.py replay --K 100 --seed 4 --zone 0,2 --out $S/replay_end.jsonl`
(103 s) reproduce the random stream of `research/signals/gapstream.py` (the same generator, the same draws in the
same order, the same acceptance test), so the placements are the producer's, and run them with my stepper and my
code. (On a small part, `--K 3 --part 0/30`, the replay and `gapstream.py` itself print the same tallies.)

| | README §28, as relabelled by its review | replay, own stepper |
|---|---|---|
| mid-wire: placements / lost within 2P + 8 / gap runs | 14,850 / 4,190 / 21,320 | 14,850 / 4,190 / 21,320 |
| healed within 200 generations | 20,813 | 20,813 |
| no rake to remove (gun already disturbed) | 412 | 412 |
| the gap destroys the oscillator | 58 | 58 |
| oscillator kept, gun dead in the gapped run | 28, one of them with the gun dead in the plain run too | 28, one of them |
| oscillator lost later in the plain run | 9 | 9 |
| oscillator and gun alive in both runs, states different | **0** | **0** |
| beside the receiving end: placements / lost / gap runs | 9,900 / 4,988 / 9,824 | 9,900 / 4,988 / 9,824 |
| healed | 9,483 | 9,483 |
| no rake | 285 | 285 |
| the gap destroys the oscillator | 11 | 11 |
| the gap kills the gun, oscillator kept | 18 | 18 (38 with the gun dead in the gapped run, 20 of them dead in the plain run too) |
| gun or oscillator lost in the plain run later | 21 + 2 | 21 (those 20 and 1 more) + 2 |
| labelled `LISTENER?` by the script's gun test | 4 (C20.29a, C20.33a, two gaps each): not listeners | 4, the same; in none of the four do rakes still reach units 10, 11 in the plain run: the line is already burnt, as the README says |

Every number is the README's. So the row's counts no longer rest on one code: 31,144 gap runs, the same placements,
a different stepper and different bookkeeping, the same tallies.

**One thing the counts hide.** For an oscillator of odd period the script's two gaps per placement are one
experiment. The first is `hole_start` removed at unit 11 at generation 2P + 9, the second `hole_start` removed at
unit 10 two generations later, and that is the same rake: four generations after the first gap the two runs are the
same state (`python3 sg27.py dup --K 40 --seed 9`, 11 s: 583 of 583 kept placements of the 21 odd-period
oscillators; and in the replay's records the two gaps of an odd-period placement have the same verdict in 11 of 11
placements with two records). For even periods the two gaps are on consecutive rakes, 4 generations apart, as the
README says. The kept placements are 2,325 odd and 8,335 even mid-wire, 1,065 and 3,847 beside the end, so **the
21,320 and 9,824 gap runs are 18,995 and 8,759 different runs**. Nothing in the verdicts changes.

**A different sample.** `python3 sg27.py sample` draws its own placements (numpy's generator, other seeds; the same
rule for what a placement is) and puts the hole on each of up to four consecutive rakes at unit 11 (four arrival
times, 4 generations apart). The runs that do not heal within 200 generations are then judged again by
`python3 sg27.py recheck $S/*.jsonl` (67 s) with a test that debris cannot pass: the gun counts as alive only if
units 9..11, between every oscillator and the gun, are cell for cell the free line's stream over 2 lcm(4, P)
generations, 1,400 generations after the hole.

| sample | placements | lost early | gap runs | healed | no rake | plain run already without the oscillator / without the stream | the gap destroys the oscillator | the gap kills the stream, oscillator kept | **listener** |
|---|---|---|---|---|---|---|---|---|---|
| mid-wire, `--K 16 --seed 11` (47 s) | 1,584 | 443 | 4,562 | 4,424 | 116 | 6 / 4 | 4 | 8 | **0** |
| end, `--K 10 --seed 12 --zone 0,2` (18 s) | 990 | 472 | 2,072 | 2,016 | 48 | 0 / 4 | 0 | 4 | **0** |
| mid-wire, `--K 200 --seed 21` (556 s) | 19,800 | 5,595 | 56,792 | 55,458 | 1,128 | 23 / 58 | 101 | 24 | **0** |
| end, `--K 120 --seed 22 --zone 0,2` (204 s) | 11,880 | 6,022 | 23,395 | 22,553 | 728 | 5 / 57 | 28 | 24 | **0** |

34,254 placements and 86,821 gap runs in all (about 85,300 different: for the periods 8 and 12 the four arrival
times repeat), against the producer's 24,750 and 31,144. The proportions are the producer's (lost early 28 % and
48 to 51 %; healed 96 to 98 %; a fraction of a percent destroyed or with the stream killed). **No run of either
sample leaves the oscillator and the stream alive in a state different from the plain run's.**

One warning for whoever runs this next: the first pass of `sample` labelled two runs `LISTENER?` (C17.30a beside
the cap, seed 22), with a gun test that only asked for the hole cell to be live at unit 10 or 11 now and then. They
are the README's false positives again: in the plain run that placement has already burnt the line (units 3..8
empty from generation 84, debris of period 204 at units 9..14), the hole is a cell taken out of the debris, and the
oscillator's phase is unchanged. `recheck` classes them "plain run without the stream". A listener test must ask
for the stream, not for a period at the gun's place.

**What the samples cover, and what they do not.** 99 oscillators (periods 8 to 52, 21 of them odd), the line at
N = 12 only, placements whose halo touches the halo of units 4..7 (or of units 0..2 and the cap) and of no other
part of the line, one hole of one cell on one rake, runs judged 1,400 generations after a hole that did not heal
in 200. The README puts the full list of such placements at some 10⁴ per oscillator and zone; the producer drew 150
and 100 of them, this audit 216 and 130 more (seeds 11, 21 and 12, 22). Not covered: placements touching two
parts of the line, other N, other places along the wire, words of holes, two oscillators, oscillators outside the
catalogue. **"None found" is a statement about these samples; it is not "none exists".**

## 4. Wording proposed for the rows

- **SG36.** "Of the 867 guns at C ≤ 39, 34 survive the echo E changed: within 140 generations of an E put on 24
  units down the stream each stands in another state of period 4 and from then on fires a hole with every rake
  (the same after N1 and EE; U kills them). No
  other gun is left firing anything, and none of the 67 at C ≤ 37 survives. With one of the 34 and an end that
  heals a hole, E alone turns the line into a clock of period 4n + 4, n the units of plain train between end and
  gun (4N − 12 with end 70 at every N tried from 40 to 300; all 599 healing ends at C ≤ 37 at N = 80)."
  Tag: measured (the 34 changed guns and the clock at N = 80, 96: exact orbits on the oracle; the counts: two steppers,
  each checked against the oracle). Level: A (this audit: own enumeration, own stepper, own tests).
- **SG41.** Replace "a call then destroys reader, line and wire" by "a call then destroys reader and wire, and in 7
  of the 10 placements tried the line too (with the reader on the last unit of the stretch, k = 5, 6, 7, the line's
  cells are all still there 800 generations on)"; "13 or more units" by "13 to 30 units"; "17 words at 17 offsets"
  by "17 words on the empty wire and at 16 offsets (at offset 0 the store is released and nothing is compared)".
  Level: A (the three scenarios equal to the oracle at every generation with a second stepper; the tables
  identical).
- **SG27.** After the two counts add "(18,995 and 8,759 different runs: for the 21 odd-period oscillators the two
  gaps of a placement are the same hole)" and "a second sample with other placements, 86,821 gap runs, finds
  none either". Level: A for the counts and for the divider (re-derived by other code; the sample replayed
  placement for placement); the claim stays a negative from sampling.

## 5. Not checked

- **SG36.** A certificate of completeness for either list (three encodings and two solvers agree on them; none
  writes an UNSAT proof). What the 833 other guns leave further than 76 units below the gun. All
  867 guns on the oracle itself. Lines with the other 33 guns at N other than 80, and with ends other than 70 at N
  other than 80; ends at C = 39; lines with a gun that is not one of the 34 (the review's "with gun 4: debris").
  The review's `where` on the line (signals at other places and times, U, E followed by holes) and the riders of
  S. Whether anything turns a changed gun back. Why these 34.
- **SG41.** Nothing beyond the review's own arrangements, except the three inside placements followed to 800
  generations. 8b's other 22 placements and its reader b8; readers of wire C; a reader more than 30 units from the
  wall; k above 7. The final fate of the line in the three placements where its cells survive.
- **SG27.** The producer's command itself was not re-run in full (its sample was replayed with other code instead;
  a part of 12 placements was run both ways). The divider at N other than 12, 16, 20, 24 and with gaps other than
  the one-cell hole. Everything listed under "what the samples cover" above.
