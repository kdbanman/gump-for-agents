# Status (overwritten as things change; history is in git and NOTEBOOK.md)

_Last updated 2026-11-14 by the lead._

## Built and verified
- `reference/` oracle — matches the original's logs, sides 8–12 (13 via the engine on the legacy torus).
- `engine/` — Rust, bit-exact vs oracle and all legacy logs; ≈4×10¹⁰ cell-updates/s/core.
  Round two: `gump show` (text renderings, kagome layers), `png`, `describe` (re-derives all 1,307
  atlas objects), packed ensembles (≈4× for small boxes), `--sym` symmetric soups. Not built: a
  symmetry-reduced stepper (would buy closed cubes beyond side 16).
  Round three: `--sym` torus soups fixed, `ensemble --layer-deaths` (exact peel times),
  `gump occupancy` (time-averaged maps), `--checkpoint` for restartable runs.
- `web/` v1 — WebGL2 bit-packed stepper + three.js views; web suite 79/79 (`cd web && node test/run.mjs`, re-run 2026-11-14).
- `research/atlas/` — exhaustive still lifes ≤16 cells, oscillators, vertex star, legacy ash, critical thickness.
- `research/peeling/` — the face law, cuts, symmetric effective area, account of the cube series.
- `web/` rounds two and three — kymograph, `{111}` slicer, editor, atlas gallery, guided tour, static build.
- `research/phase/` — the chaotic state as a phase; 960-rule survey (`research/figures/phase_rulemap.png`).

## In flight on 2026-11-13, late (historical; what is running now is in the state block under "Next")
- A usage limit stopped every agent at about 20:00 UTC on 2026-11-13. State left behind:
  - `research/theory/class.md`: the class agent had finished ("final" in its last commits). Not yet checked by
    the lead or attacked by a second agent.
  - `research/theory/exponent/`: the exponent agent was stopped before writing its report (`exponent.md` is a
    stub). Its forecasts and outcomes are in `exponent/PREDICTIONS.md`, its theorems in `exponent/theorems.md`
    (Lemma A, consequence (c) there is false: swarm board E10). Needs a successor to write it up, then checking.
  - `research/audit/gpu_pr8/`: partial scripts from the reviewer of pull request 8; no review written. Restarted.
- **Pause lifted, 2026-11-14.** The owner, after the overview page: "pass me a prompt for the compactor … so you can pick up
  where you left off (and/or head wherever you like next)". The lead reads this as leave to resume by judgment, mindful of
  usage (the pause was for usage). Restarted so far (2026-11-14): one agent, a successor to the swarm's critic, clearing the
  queue at the top of `swarm/critic/board.md` (counting round 2 and its lab requests; the interim rounds of probability, path
  and source). The solvers wait for its replies. Also done since (both finished and recorded, see "Next"): an adversarial review of the GPU
  session's pull request 12 (`research/audit/REVIEW-gpu-pr12.md`), and an adversarial check of
  `research/theory/class.md` (`research/audit/REVIEW-class.md`; its out-of-sample test was the edge-neighbour
  rule, there called `face12e`). Everything else below is still the state at the pause.
- **PAUSED at the owner's request (usage), 2026-11-13 about 23:55 UTC.** (Lifted 2026-11-14, see above.)
  Swarm state at the pause: round 1 fully refereed for all four lines; round 2 refereed for path and source;
  counting round 2 written, the critic's reply to it finished or interim (see `critic/to-counting.md`); probability
  paused in round 2 and path and source in round 3, each with an interim report in its journal, unreviewed. The
  librarian is idle with no open requests. To resume: for each solver, a fresh or resumed agent told to read its
  own `journal.md`, `claims.md` and `critic/to-<line>.md`; the critic (or a successor) first, to review the interim
  reports. Agent ids are in the scratchpad notes and may no longer resume; the journals are written for successors.
- `research/theory/swarm/` (relaunched about 22:05 UTC at the owner's word): four Fable solvers (`probability`,
  `counting`, `path`, and from about 22:20 `source`), a librarian (`library/`: primary papers read, theorems as stated) and a critic on one problem, the area law, by mathematics alone. Problem and rules in
  `swarm/PROBLEM.md`; results in each `journal.md` and `claims.md`; the critic's map is `swarm/critic/board.md`
  (its first pass already corrected several numbers the lead had been quoting: read E1–E11; the list now runs to E15). The lead drives the
  rounds (`LEAD.md`, "The swarm"). Nothing in it is established until a fresh reader has audited it.
- GPU session "Modal API" (see `LEAD.md`): pull request 8 reviewed and merged 2026-11-13 (notebook entry; review in
  `research/audit/REVIEW-gpu-pr8.md`; corrected reading at the top of `research/gpu/README.md`). The fixes the review
  asked for arrived as pull request 10 and are merged (lead spot-checked the diff). Asked next: slab faces at A > 90, octahedral faces at A ≥ 165,
  a longer cube-centred symmetric run (does the death rate really fall with age?).

- 2026-11-14: an overview page for the owner (`docs/overview/`, since 2026-11-15 the multi-page `site/`; published as a private artifact; link in `LEAD.md`). Refreshed and republished the same day at 11:50 UTC (current to the swarm's close and the exponent study).
  It predates the two reviews of 2026-11-14 (class theory, GPU round two); refresh it when the swarm's exam is in.
- Pull request 11 merged 2026-11-14 07:27 UTC (everything up to the two reviews). Pull request 13 merged 09:55 UTC
  (exam, audit, class revision and follow-up, exponent report, reviews of GPU pull requests 12 and 14). Later
  commits need a new pull request.

## Next (lead's list; pick by judgment)
- **Read this first (02:25 UTC, 2026-11-15): the lead cannot read usage any more, and cannot message the cloud GPU
  session.** The owner approved a trust card so that this session could answer a ping from a local GPU session on
  their machine (a GTX 1080); since then `list_events` and `send_message` to cloud sessions are refused. The rule for
  working without readings (reckon from the last one, 01:21 UTC: weekly 0.27, Fable 0.27; no new agent past an
  estimated 0.70) is in `LEAD.md`, "Watching usage"; the sessions and what may be done with them, "Other sessions".
  The owner has been told and asked for the figures from their screen.
- **GPU work moves to the owner's GTX 1080 (their words of about 03:30 UTC, 2026-11-15, in `LEAD.md`, "Other
  sessions"): no budget, no limit.** **Its session reported ready at about 03:38 UTC and was briefed at 03:45 UTC; the
  brief is `research/GPU-QUEUE.md`** (jobs 0 and 1, then queue items (2) and (3) without waiting for the lead's
  review; a message to the lead after each job). Each message the lead sends it costs the owner an approval prompt
  that no allow rule answers, so further briefs and review findings go into that file, which it fetches after each
  job. It writes under `research/gpu-local/`; it has no gcc and no `gh`, and whether it may push is the owner's to
  tell it; if it pushes a branch the lead opens the pull request. Readiness details: `LEAD.md`, "Other sessions". **Jobs 0 and 1 reported at 04:41 UTC** (branch `claude/gpu-local-1080` at 34cd2d3, **pull request 23**,
  opened by the lead): acceptance passes on the card; the guard is `research/gpu/guard.py` (host side, kind 5, off by
  default); a 4 × 4 torus calibration gives ln τ_face = 9.9251 ± 0.0004 against 9.9324 ± 0.0020 on file (3.6σ,
  unresolved; it anchors `research/constant/PREDICTIONS.md` part C); `fwslab.py` undercounts firewalls where lives
  settle. **Review started 04:43 UTC (Opus)** -> `research/audit/REVIEW-gpu-local-pr23.md`, with a third,
  independent CPU measurement of the 4 × 4 torus. The lead recomputed 9.9251 from the branch's csv row. A = 93 is
  running on the card. The lead's reply is the top note of `research/GPU-QUEUE.md` (re-measure the 5 × 5 anchor on
  the card; a stationary-dip measurement on big faces is proposed for later). **The review is in (05:25 UTC) and
  recorded** (notebook entry "a second card", CLAIMS GL1, GL2, notes on SH3, SH4, a dated note under part C): the
  GPU's 4 × 4 value stands (best 9.9249 ± 0.0003 from three codes; the file's 9.9324 was a high draw); the guard is
  sound, with one false latency claim. Five must-fix items are the top note of `research/GPU-QUEUE.md` (05:30 UTC).
  Merge pull request 23 when the 1080 session has pushed them (CI, full head sha).
  **Dying faces, round 3: reviewed and recorded 05:49 UTC** (notebook entry "what the dips say about the price of a
  cell", CLAIMS DY8–DY12, 147 claims): the dips give c = 0.215 ± 0.005 and cannot separate 0.207 from 0.219; the
  end effect is 0.2125·A − 2.07; a depleted face is at half density near its survivors and not emptied elsewhere;
  **the equilateral torus n = 21 is 13.176 ± 0.011, above every part-C forecast** (queued on the card with n = 19;
  the lead's forecasts N1–N4 under part C). **Round 4** (the lead's two-phase reading, forecasts F1–F6 in
  `research/dying/PREDICTIONS.md`) is the next CPU experiment. Owed: the README's seven round-3 corrections, the
  essay, the overview and the draft for round 3.
  **The card's A = 93 result (seen 05:54 UTC on its branch at dcb61c8, no message): 19.4141 ± 0.0053**, below the
  flat and rising readings of part C (both refuted) and on the low side of the massive one; notebook entry "the
  93-cell torus lands below every reading", CLAIMS GL3 (C until reviewed), scoring note under part C; the lead's
  N1 failed. It also found a +0.0016 bias in `rep.c` at A = 48. It is now running n = 19, 21 and 5 × 5; n = 21 is
  the open comparison (CPU 13.176 ± 0.011 against its forecast 13.124). **Fetch its branch at every wake-up**
  (`git fetch origin claude/gpu-local-1080`; usage figures are asked for in `research/gpu-local/USAGE.md` there).
  **Its message of 06:15 UTC (branch at b843883):** n = 19 11.8756 ± 0.0006, n = 21 13.1622 ± 0.0007 (confirms the
  CPU's 13.176), 5 × 5 15.6630 ± 0.0023; slopes 0.2167, 0.2144, 0.2084, 0.2084: one line from 63 cells up, the small
  tori below it; no reading of part C survives; recorded (notebook "five wrapped faces on one driver", GL3,
  DY12 to A, scoring note; the lead's N2 held). It is running 81, 84, 108, 111 (about 5 h), then the hull face.
  Usage read by it at 06:15 UTC: weekly 0.40, Fable 0.44. **The review of the five tori is in (08:10 UTC) and
  recorded** (`research/audit/REVIEW-gpu-local-tori.md`; notebook "the five tori, reviewed"; GL3 regraded: A at
  48, 57, 63, 75 cells, C at 93): the values stand; no smooth correction fits, only a kink near 61 cells; the
  census pipeline's 16-generation rule reads loop² 4 classes high by 0.017–0.018. Six must-fix items for the card
  are the top note of `research/GPU-QUEUE.md` (08:15 UTC); pull request 23 waits on them.
  **SIGNALS EXIST (first push reported 08:45 UTC):** pulses on free-standing wires (half the speed limit), an
  emitter, a transmission (receiver creeps one cube per signal), a head-on interaction; the lead re-ran every
  verifier and wrote `research/audit/signals_lead_check.py` from the oracle alone (pulses pass); recorded as
  notebook "gump carries signals", CLAIMS SG1 (B), SG2–SG4 (C), OPEN-PROBLEMS 13, the owner's journal. **Running
  since 08:52 UTC: an Opus adversarial review** (-> `research/audit/REVIEW-signals.md`) **and the second Fable
  push** (bounded or closed tracks, a receiver that stays put, a gate, soup-born wires, wire meets chaos; the
  lead's forecasts S6–S10). On the review: regrade SG rows, essay section, overview plate (a pulse running live),
  draft. On the second push: lead's oracle check of each new object, then review, then record, then a third push
  if work remains and Fable usage is under 0.85.
  **Dying faces, round 4: recorded 09:43 UTC** (notebook "a depleted face thins as one thing", CLAIMS DY13 at C,
  153 claims; essay corrected): the lead's two-phase reading failed (F1–F5; no remnant at fixed density; a caught
  face is one loose cluster, 1.15 to 2.4 times the company of a randomly thinned one); the big-face dip job is
  withdrawn from the card's queue. **Review started 09:46 UTC (Opus)** -> "Round 4" in
  `research/audit/REVIEW-dying.md` and `research/audit/dying4/`; on its report: regrade DY13, corrections to the
  study's README, the essay if "no remnant" has to be narrowed. Usage reckoned at 09:46 UTC from the 06:15
  reading: weekly about 0.50, Fable about 0.64 (no newer reading; the card's branch is still at b843883).
  **Round 4 reviewed and re-recorded 10:15 UTC**: the numbers stand; "no remnant" is withdrawn (an exact
  fixed-density patch reads the same on faces this small, so the lead's tests could not tell); what fails is the
  construction's end point, by 1.07–1.34 nats (notebook "round 4 reviewed"; CLAIMS DY13–DY15; the study's README
  corrected by its author at 7b15db2; essay corrected).
  **State space (the owner's journal question): reported 10:13 UTC and recorded 10:20** (notebook "how much of its
  state space a seed explores", CLAIMS SS1–SS3, 158 claims, a line in `docs/OWNER-JOURNAL.md`, a new essay section):
  states visited = settling time + period; 301 vessels of up to 30 cells listed exactly (the lead re-enumerated one
  16-cell hull from the oracle alone: equal); side-16 cube 2,919,617,676 states of 2^51,888; 0.30 bits per face
  cell; a living face carries about 0.95–0.99 bits per cell. **Review started 10:17 UTC (Opus)** ->
  `research/audit/REVIEW-statespace.md` and `research/audit/statespace/`; on its report: regrade SS1–SS3, README
  corrections, the essay's hedge on the entropy sentence. **The lead's own check of the shuttle clock** from the
  second signals push (period 4N + 2 at N = 1, 2, 3, 4, 7, 12): `research/audit/signals_clock_lead_check.py`.
  **Pull request 24 merged 10:23 UTC (e4295e8); pull request 25 is open.**
  **Second signals push reported 10:25 UTC and recorded 10:30** (notebook "a clock of every length", CLAIMS
  SG5–SG10, 164 claims, OPEN-PROBLEMS 12 and 13, the owner's journal): a clock of period 4N + 2 for every N (proof
  claimed), a rake, a collision gate, a register, a tape of B and C units, soup-born carrier wires, chaos destroys
  a wire on contact and two empty layers isolate it. The lead re-ran every verifier and wrote own oracle checks
  of the clock, the gate, the C pulses and the tape ring (`research/audit/signals_*_lead_check.py`). **Review
  started 10:28 UTC (Opus)** -> `research/audit/REVIEW-signals-2.md`, `research/audit/signals2/` (the two proofs
  first). A third push (the tape as a shift register; wide pulses; a period 0 mod 4; a corner) waits for a usage
  reading or for the first review to finish.
  **State-space review in and recorded 10:48 UTC** (notebook "the state-space study reviewed"; SS1–SS3 regraded:
  A on seventeen vessels, B for the cubes 8–15 and the entropy): counts stand; the ranges, "linear not
  exponential", the share and the random-map yardstick corrected; **one layer of the chaos is within about 1% of
  coin flips, the slab at least 2.7% short** (the number behind "coins will do"; written under the owner's
  journal note and into the essay). The study's author is applying the review's seven README corrections.
  **Overview editor started 10:31 UTC (Opus)**: plates for signals (live pulse, clock, gate, with a node check of
  the page's stepper), the state-space answer, dying rounds 3–4, the five tori; the lead publishes after reading
  it. **Third signals push started 10:50 UTC (Opus, since no usage reading has come since 06:15)**: a machine made
  of parts (a periodic emitter, a clock driving a counter, a corner); the lead's forecasts S11–S15 are in
  `research/signals/PREDICTIONS.md`. Essay updated (signals section, the five tori, the state-space answer).
  **First signals review in and recorded 10:53 UTC** (notebook "the first signals push reviewed"; SG1–SG3 to A,
  SG4 A/B; 164 claims: A 78, B 72, C 13, D 1): everything stands on a third code; the transmission has a capacity
  (35 shots over 36 cubes, the 36th burns the wire); nine README corrections handed to the third investigator.
  The state-space author applied its review's seven corrections (281cf02). Still running: the review of the second
  signals push, the overview editor, the third signals push.
  **Overview published 10:59 UTC (version 12)**: new plates "Signals" (a live pulse, the gate, the clock with a
  slider for N; `site/checks/check-signals.js` checks the page's stepper against the oracle) and "How much of
  the room a seed sees" (the owner's question, with the coin-flip tile); "How a face dies" brought to rounds 3–4
  with the withdrawn sentence shown; the five wrapped faces from the owner's card on "One price per cell?"; map
  and "Open now" rewritten. The lead rebuilt it, ran both checks, loaded it headless (no script errors) and read
  four of the new plates before publishing; two captions corrected.
  **Second signals review in and recorded 11:26 UTC** (notebook "the second signals push reviewed"; SG5–SG7 to A,
  SG8–SG10 to B with corrected wording; 164 claims: A 78, B 75, C 10, D 1): the clock's and the tape's proofs are
  complete (clock on the oracle to N = 257); the register is a 16-position counter; **corrected: the isolating gap
  is three layers (T3), not two; "born from soup" was nearly all one-unit rings; the fire's speed depends on
  density.** Essay, owner's journal, OPEN-PROBLEMS corrected; the overview's Signals plate is being corrected by
  its editor, then republished; six README corrections go to the third investigator.
  **Overview version 13 published 11:30 UTC** with the Signals plate corrected (three empty layers; a repeated
  random unit, not soup; "every time" with the speeds; a few in a hundred; the 16-position counter; both proofs
  marked checked). The third investigator has applied both reviews' README corrections (6c32bfc and before).
  Running: the third signals push (since 10:50 UTC), the manuscript editor (fifth update of `docs/paper/`).
  **Manuscript draft brought up to date 11:44 UTC** (fifth update, commits 5daa37f … b1c807b: rounds 3–4 in §5.6,
  a new §6.1 on the state space, §7.5 rewritten round the 0.2084 line and the kink, a new §8.1 on signals with
  the clock and tape as Theorems 8 and 9; both number scripts pass). Its eleven items for the lead are applied
  (notebook entry "corrections found by the fifth pass"; SG11 added, 165 claims): **the lead's conjecture about
  the kink is withdrawn** (it used cube steps where round 3 had doubled units). Prior art for the signal objects
  has not been searched (`docs/paper/GAPS.md` item 50).
  **Pull request 25 merged 11:48 UTC (46e5a29; check.sh 20/20, CI green).** Running: the third signals push (since
  10:50 UTC; forecasts S11–S15). On its report: re-run its verifiers, the lead's own oracle check of each new
  object, an adversarial review, then the record. The card in the owner's house is still on the wrapped faces of
  81, 84, 108, 111 cells (its branch has not moved since 06:15 UTC; fetch at every wake-up).
  **The card's message of 12:01 UTC (branch at 16271f3): wrapped faces of 81, 84, 108, 111 cells** = 16.9222 ±
  0.0031, 17.5467 ± 0.0031, 22.5600 ± 0.0222, 23.2032 ± 0.0231; one line from 63 to 111 cells, 0.20867(9) per cell,
  χ² 7.8 on 5; its five-face line was low at all four; the 81-cell face lies between that line and the smooth
  forms. The lead recomputed all nine from the rows (notebook "nine wrapped faces on the owner's card"; GL3
  extended, B− above 75 cells; N3 held by its letter). It says both fix lists are closed; its hull face of 108
  cells (two 7-hour seeds) ends about 02:00 UTC on the 16th, forecasts written first. **Usage read by it at 12:01
  UTC: weekly 0.54, Fable 0.61** (the lead's reckoning had been 0.60 / 0.73); readings are now in
  `research/gpu-local/USAGE.md` on its branch. **Review started 12:04 UTC (Opus)** ->
  `research/audit/REVIEW-gpu-local-tori2.md`: the hull driver first, the fix lists, the nine faces as science, a
  CPU value at 81 cells if affordable. Merge pull request 23 when it confirms the lists and CI is green.
  **12:48 UTC: the review is in (interim on one point) and pull request 23 is MERGED (0b294fa; both fix lists
  closed, CI green on 16271f3); the working branch has main merged in (8606999).** Review recorded: notebook "the
  nine wrapped faces reviewed"; GL3 extended; a note of 12:50 to the card in `research/GPU-QUEUE.md` (six wording
  corrections, the age table to commit after the hull run, an optional longer run at 111 cells). Findings: errors
  honest (seeds' χ² 19.0 on 16); only the broken line fits all nine and that choice rests on 48, 57, 63 cells;
  price per cell 0.2087–0.2090, no rising slope preferred; the 81-cell face could not have been a sharp test; the
  hull driver is sound. Owed: the reviewer's CPU value at 81 cells (its two runs were still going at 12:50; it
  resumes itself and hands back) -> add to GL3 and the notebook entry's last bullet. New commits on the card's
  branch need a new pull request (opened by the lead).
  **The third signals push reported about 12:40 UTC** (README §15–19): no emitter, corner, clock-driven counter or
  period-4N clock; the clock's left cap eats every word and keeps no trace (proved; the lead's own oracle check
  `research/audit/signals_reader_lead_check.py`); P ≡ k_R + k_L (mod 4) and the 3 × 3 / 5 × 5 turn-class results; a
  second counter (8|C). Recorded provisionally: notebook "the third signals push"; CLAIMS SG12–SG15 (169 claims);
  OPEN-PROBLEMS 13 (four sharpened questions a–d); the owner's journal; the lead's note in
  `research/signals/PREDICTIONS.md`. **Its adversarial review is running** (Opus, since 12:44 UTC) ->
  `research/audit/REVIEW-signals-3.md`. On its report: regrade SG12–SG15, corrections to the README (by the
  third investigator or a successor), essay, overview, draft. Not yet updated for the nine faces or the third push:
  `docs/WHAT-I-SEE.md` (the five-tori paragraph), the overview (version 13), `docs/paper/`.
  **13:05 UTC: two new lines of work started.** (1) **A fourth signals push** (Fable, since 12:55 UTC; forecasts
  S16–S21 in `research/signals/PREDICTIONS.md`): emitter, corner, period-4N clock, or a proved obstruction; it will
  also apply the third review's README corrections. On its report: the lead's own oracle check of any new object,
  an adversarial review, record. (2) **The wrapping law** (the lead's fit, 13:00 UTC; notebook "the kink is the
  wrapping"; CLAIMS WL1 at C; `research/audit/wrap_law_lead.py`; frozen parameters and forecasts W1–W6 in
  `research/wrap/PREDICTIONS.md`): every wide wrapped face on file (32) fits one line less a discount per cell for
  each closed loop of squared length 12, 13, 16, 19, none from 21; it forecasts the equilateral "kink" from other
  faces. **An Opus tester is trying to break it** (since 13:03 UTC; new classes at 51 to 69 cells, forecast first)
  -> `research/wrap/README.md`. On its report: regrade WL1, rewrite GL3/GP9/SH rows that the law subsumes, essay,
  overview, draft (§7.5), and redo CN1's joint fits. A note of 13:05 in `research/GPU-QUEUE.md` gives the card five
  tori at 75 and 84 cells with frozen forecasts, for after its hull run. The essay's wrapped-face paragraph already
  describes the law as unreviewed. Ledger: 170 claims (`python3 research/audit/claims_tally.py`).
  **13:19 UTC: both reviews are in and recorded.** (a) Nine faces: the reviewer's CPU value at 81 cells is 16.9386 ±
  0.0124 (card 16.9222; 1.3σ); GL3 is B at 81 cells, B− above. Nothing more is owed on that review. (b) **Third
  signals push reviewed** (`research/audit/REVIEW-signals-3.md`; notebook "the third signals push reviewed"; SG12
  A, SG13 B, SG14 A/B, SG15 B−/C; 170 claims, A 81, B 77, C 11, D 1): the reader proof is complete; the 8|C wall
  reflects a double pulse (two in, one count, one back; the lead's own oracle check
  `research/audit/signals_reflect_lead_check.py`); wire 8 is not free-standing (ring only); the eight k = 2 caps
  destroy themselves in a lone turn; "every clock is 4N + 2" is measured, not proved; the emitter negatives exclude
  only word periods 2 to 4 near the end of the 3 × 3 tube. Corrections to the README were applied by the fourth
  push (e082fe1). OPEN-PROBLEMS 13 now lists questions (a) to (f). **Still running:** the fourth signals push
  (Fable, since 12:55) and the wrapping-law tester (Opus, since 13:03).
  **14:57 UTC: the wrapping-law test is in and recorded** (`research/wrap/README.md`; notebook "the wrapping law
  tested"; the lead's refit `python3 research/audit/wrap_haz_lead.py`; CLAIMS WL1 rewritten to B/B−, WL2 B, WL3 C;
  172 claims, A 81, B 79, C 11, D 1). The law held W1, W2, W3, W4 and failed W5, W6, and is the wrong form (χ² 120
  on 41 with the precise values it left out; 4–16σ off below 48 cells). Stands: short loops discount, the effect
  ends between loop² 19 and 21, 0.2086 ± 0.0001 per cell with no short loop. Open: how one loop's discount grows
  with area; the tester's "second way to die" form, a straight line per loop length and a power form fit equally
  below 80 cells (the lead's refit; this narrows the tester's reading). **Owed:** the card's 84-cell face with one
  loop of 12, torus (1, 12), (0, 28): forecasts 17.3604 / 17.3361 / 17.3207 / 17.2941 (old law / lines / power /
  exponential), frozen in `research/wrap/PREDICTIONS.md` (W7–W10) and queued in `research/GPU-QUEUE.md` (14:55
  UTC) with a 96-cell face and three faces that cross-check the tester's stepper. No second agent has reviewed the
  tester's new faces; the card's three are that check. **Still running:** the fourth signals push (Fable, since
  12:55). **Not yet done:** overview version 14 and the draft (nine tori, the wrapping result, signals pushes 3–4).
  **15:16 UTC: the fourth signals push reported** (README sections 20–25, 21b; notebook "the fourth signals
  push", provisional). A gun (15 cells, period 4, writes a rake onto bare wire every period), a line and a beam
  (gun + wire + receiver, free-standing, period 4), a divider (catalogue oscillator C8.24a beside the stream turns
  every second rake into a hole, period 8, the oscillator never changed). All its verifiers and proof scripts pass
  here; the lead's own oracle checks of the gun and the divider pass
  (`research/audit/signals_gun_lead_check.py`, `signals_divider_lead_check.py`). Forecasts S16–S21 scored in
  `research/signals/PREDICTIONS.md`. **Running:** the adversarial review of it (Opus, since 15:16; →
  `research/audit/REVIEW-signals-4.md`) and the lead's CPU run of the 84-cell face with one loop of 12 (since
  14:58, about 80 minutes). **Owed on the review:** CLAIMS rows SG16 on, OPEN-PROBLEMS 13, the owner's journal
  (the note that nothing ordered speaks onto a wire no longer holds), the essay; then overview 14 and the draft.
  **15:21 UTC: the overview is being rebuilt as a multi-page site** (the owner's request, quoted in `LEAD.md`,
  "The overview page"): an Opus agent is writing `site/` (sources per page, data fetched per page, the web app
  mounted under `app/`, one build to `site/dist`, deployable to GitHub Pages by the manual workflow and
  publishable as a private multi-file artifact). Phase 1 keeps the content of version 13 exactly; the new
  findings (nine tori, the wrapping result, signals pushes 3–4) go in afterwards, page by page. **Owed on its
  report:** the lead looks at the built pages, runs `bash site/check.sh`, fixes the references to
  `docs/overview` in `LEAD.md`, `CLAUDE.md`, STATUS and `research/check.sh`, publishes the folder to the private
  artifact, and tells the owner what to click to put it on Pages. Usage reading from the owner at about 15:18
  UTC: 62% weekly, 73% Fable.
  **15:58 UTC: done.** `site/` is merged into this branch (commits 3dbc359 … dbc88e9; 29 plates byte-identical to
  version 13 apart from three sentences that named a place on the old page; `bash site/check.sh` and
  `bash site/check.sh --artifact` pass for the lead), and the private artifact is now the multi-page site
  (version 14, 84 files; how to republish: `LEAD.md`, "The overview page"). Not yet seen rendered on the host by
  anyone. **Next for the site:** the new findings, page by page (nine tori, the wrapping result, signals pushes 3
  and 4), after the fourth push's review is recorded; the owner's two clicks for the public site.
  **16:03 UTC: the fourth signals push is reviewed and recorded** (`research/audit/REVIEW-signals-4.md`; notebook
  "the fourth signals push reviewed"; CLAIMS SG16–SG22; 179 claims, A 86, B 81, C 11, D 1; OPEN-PROBLEMS 13
  questions (g)–(k); the owner's journal and the essay updated; the review's 14 README corrections applied by the
  reviewer, 96123e0). Stands: the gun (A), the line and the beam for every length (A, proofs re-derived), every
  word of holes heals (A, exhaustive), the divider (A; proof and place-and-phase B), the clock with a tail (A).
  Narrowed: the gun census at C = 35 double-counted; the divider's oscillator can be destroyed from the wire by
  one cell (the lead re-ran `research/audit/signals4/hole_oracle.py`); a second divider never divides again; the
  turn-class negative is for period-2 ends, T ≤ 36; the SAT negatives hold one wire phase unless stated.
  **Running:** only the lead's CPU run of the 84-cell face. **Next:** site content (nine tori, the wrapping
  result, signals pushes 3–4) and the draft, one Opus agent each; merge of pull request 26 at that checkpoint.
  **16:04 UTC:** the site agent is adding that content now (plates for the nine tori, the cost of a short way
  round, the gun, the divider, the third push; record and landing pages). **The draft (`docs/paper/`) is
  deliberately not updated yet:** the wrapping question turns on the 84-cell face and the card's runs, and the
  fourth push is a day old; update it once those settle.
  **16:22 UTC: the 84-cell face is measured and recorded** (the lead's CPU run; notebook "the 84-cell face with one
  loop of 12"; CLAIMS WL3 rewritten; forecasts W7 scored, W11 and W12 frozen; GPU-QUEUE note): 17.3248 ± 0.0058;
  the exponential form and the first law are refuted, the power form held, and each girth has its own straight
  line (0.2044, 0.2060, 0.2072 per cell against 0.2086). **Owed:** the card's 84-cell value as the cross-check
  and its 108-cell face as the test of a bend; the site agent's report on the new plates, then rebuild, check
  and republish the private artifact.
  **16:34 UTC: the overview is version 15** (nine tori, the new plate "What a short way round costs", live plates
  for the gun and the divider, third-push tiles, record and landing pages; the site agent's commits f2f7b66 …
  10f7a40; both check suites pass for the lead; 89 files on the private artifact). The ledger's count paragraph
  is corrected to the tally: 179 claims, A 86, B 82, C 10, D 1 (WL3's best grade is now B). **Nothing is running.**
  **Waiting on:** the card (hull face of 108 cells, about 02:00 UTC on the 16th; then the 84-cell tube as the
  cross-check and the 108-cell tube); the owner's two clicks if the site is to be public.
  **16:37 UTC: pull request 26 is merged** (main at 1a7ac0a; `research/check.sh` 20 of 20 and CI green at the
  merged head). The next pull request from this branch starts with this line.
  **16:39 UTC: pull request 27 is open (the lead's), and a fifth signals push is running** (Opus, about two and a
  half hours; the one question is a listener: a standing object left in a different lasting state by a gap in
  the stream than by none; the lead's forecasts S22–S26 are in `research/signals/PREDICTIONS.md`; it writes
  README sections 26 on). **Owed on its report:** re-run its verifiers, the lead's own oracle check of any new
  object, an adversarial review, notebook, CLAIMS rows, score S22–S26, OPEN-PROBLEMS 13, journal, essay, site.
  Usage: the owner's reading at 15:18 UTC was 62% weekly, 73% Fable; reckoned now about 67% and 78%. The Fable
  window moves only with the lead's own turns (every agent since 15:15 is Opus).
  **18:26 UTC: the fifth push has reported: no listener.** (README sections 26–29, commits d9ee117 … e340fa0.) A
  three-copy SAT search is UNSAT in the 3 × 3 tube (planes C = 29 … 39); a census of 741 ends of the stream:
  599 heal every word of holes, 142 die on every word, nothing else; beside the stream (samples, and the divider
  at every place and phase for N = 16) a gap heals or destroys. **Running:** the lead's own check
  (`research/audit/signals_ends_lead_check.py all i/3`: every end, three words, `reference/oracle.py` only,
  whole-state equality; output `research/scratch/audit/ends/part*.txt`), and an Opus adversarial review
  (`research/audit/REVIEW-signals-5.md`, code `research/audit/signals5/`), which also sends the ends every other
  one-unit change of a rake. **Owed when both are in:** notebook entries, CLAIMS rows SG23 on, the lead's scoring
  of S22–S26, OPEN-PROBLEMS 13, the owner's journal, the essay, the site's signals page and a republish.
  **18:28 UTC: a study of the living state on tubes is running** (Opus, about two hours, `research/wraplocal/`):
  which local property of a living tube tracks its lower price per cell, and why the effect ends between loop² 19
  and 21 (open problem 9 (a), (b)). The lead's forecasts L1–L5 are at the end of `research/wrap/PREDICTIONS.md`.
  **Owed on its report:** the lead's own check of its key number, a review if it claims an explanation, notebook,
  CLAIMS, score L1–L5, OPEN-PROBLEMS 9, the essay, the site's "What a short way round costs" plate.
  **20:27 UTC: the fifth push, its review and the tube study are recorded** (notebook: "the fifth signals push",
  "why a tube is cheaper", "the fifth signals push reviewed"; CLAIMS WL4–WL6 and SG23–SG27, 187 claims: A 89,
  B 84, C 13, D 1; open problems 9 and 13; the owner's journal; the essay). In short: no listener among 741 ends
  (the lead ran every end on the oracle, for holes and for the second kind of gap); the review found an **echo**
  (the receiving cap with an oscillator beside it sends a hole back up the stream as a three-cell signal; the
  lead's own oracle check passes); a living face is less dense for every loop round it, smoothly in the loop's
  length, and the tube discount is 1.85 times the deficit (the lead re-measured five densities). **W13 is frozen
  and queued for the card** (the 84-cell face with loops of 21 and 28). **Running:** the sixth signals push (the
  echo: meetings with holes at every phase, a gun that survives it; the lead's forecasts S27–S32), and a site
  agent (the density-law plate, a live echo plate, tiles and counts). **Owed:** on the site agent's report, both
  site check suites, a look at the screenshots, and a republish (version 16); on the push's report, its
  verifiers, the lead's own oracle check, an adversarial review, the records; then `research/check.sh`, CI and a
  merge of pull request 27. Usage is reckoned near 74% weekly and 82% Fable (no reading since 15:18 UTC).
  **21:00 UTC: the overview is version 16** (the site agent's commits 343555c, 29e5482: the plate "What a short
  way round costs" rewritten around the density law with a new figure and the W13 tile as queued; a live plate
  "An echo"; a plate "Nothing listens" with the four kinds of end; tiles, the record's counts and "Open now";
  both check suites pass for the lead, who looked at the three plates; 93 supporting files on the private
  artifact). To fill in later: `dens.w13measured` in `site/collect/sources/update-2026-11-15f.json` when the card
  has measured the face. **Running:** the sixth signals push only.
  **21:50 UTC: the sixth push has reported; nothing is running; no agent may be started.** Its account is README
  sections 30–35 (four signals on the stream, two each way; U meets K0 cancels exactly; E or U meeting a hole
  turns the stream into wire B, spreading; no gun survives an echo within bounds; no loop, no listener). Its
  verifier and the lead's own oracle check (`research/audit/signals_meet_lead_check.py`) pass; the notebook has a
  provisional entry and the lead's scoring of S27–S32. **`get_session` showed `rate_limit_info.status`
  "allowed_warning", type `seven_day_overage_included` (the Fable window), at 21:50 UTC**: by the rule in
  `LEAD.md` no agent is started until the owner gives a reading or uses the second Fable reset. **Owed, in
  order, once usage allows:** (1) an Opus adversarial review of the sixth push (`research/audit/REVIEW-signals-6.md`,
  code `research/audit/signals6/`; brief as for the fifth: own encoding of the gun and reflector SAT negatives,
  the meeting table by its own stepper, the 68 guns, the "for ever" argument for the fronts, wording); (2)
  CLAIMS rows SG28 on, open problem 13, the owner's journal, the essay, the site's signals page, a republish;
  (3) the card's results (fetch `origin/claude/gpu-local-1080`: the hull face of 108 cells about 02:00 UTC on the
  16th, then the 84-cell tube, W13's face, the 108- and 96-cell tubes) with a new pull request for its branch;
  (4) `research/check.sh`, CI, merge pull request 27.
  **22:13 UTC: the owner's reading is 72% weekly, 84% Fable; the adversarial review of the sixth push is
  running** (Opus, about two hours; `research/audit/REVIEW-signals-6.md`, `research/audit/signals6/`; its first
  item re-examines the events the fifth review classed as breaking the train that in fact make an up-signal).
  Items (2) to (4) above follow its report. The lead keeps its own turns to that work and stops near 90% Fable.
  **23:08 UTC: the sixth push is reviewed and recorded** (notebook "the sixth signals push reviewed"; CLAIMS
  SG28–SG32; open problem 13 (q)–(t); the owner's journal; the essay). Nine rigid signals; the meetings and the
  endless fronts proved; no gun survives an echo; the fifth review's unfollowed events leave every end equal;
  no listener, no loop. `research/check.sh` 20 of 20 at 23:08. **Still owed:** the site's signals page (the nine
  signals, the meeting table) and a republish; merge of pull request 27; the card's results.
  **01:01 UTC (2026-11-16): the overview is version 17** (the site agent's commits 2a778c4, b3b3e49: a live plate
  "When signals meet" on a ring of the plain train with four experiments, the nine signals, the echo and "Nothing
  listens" plates brought up to date, the record's counts at 192; both suites pass for the lead; 95 supporting
  files). **Nothing is running.** Next: merge pull request 27; then the card's results.
  **01:06 UTC (2026-11-16): pull request 27 is merged** (main at ec358d9; `research/check.sh` 20 of 20 and CI
  green at the merged head 5d5d033). The next pull request from this branch starts with this line. **Nothing is
  running. Waiting on the card:** the hull face of 108 cells (due about 02:00 UTC), the 84-cell tube (W11), the
  84-cell face with loops of 21 and 28 (W13; then fill `dens.w13measured` for the site), the 108- and 96-cell
  tubes (W12). At each wake-up: `git fetch origin claude/gpu-local-1080`, read its new rows, score, record, and
  open a new pull request for its branch. Usage at the owner's last reading (22:10 UTC on the 15th): 72% weekly,
  84% Fable; since then one Opus review, one Opus site update and the lead's turns for them.
  **02:14 UTC (2026-11-16): the card's hull face of 108 cells is in: 23.3392 ± 0.0099** (recomputed by the lead;
  notebook "the hull face of 108 cells"; CLAIMS CN5, first entered as a second CN2). One price with a linear rim term is refuted at 4.7σ: rimmed
  faces pay about 0.231 per cell, wrapped ones 0.209. The card has started its next chain (the 84-cell tube, W13's
  face, the 108- and 96-cell tubes, the cross-checks, and of its own accord thicker slabs and more of the
  equilateral 108). Its usage row at 02:05 UTC: 73% weekly, 85% Fable. **Owed:** a pull request for the card's
  branch (bf29d29, aea5a72) and its merge; the site's "One price per cell?" plate; a study of the living hull
  face's density (forecasts H1–H5 frozen in `research/wrap/PREDICTIONS.md`).
  **02:19 UTC: pull request 29 (the card's branch) is merged** (main at 815e747, CI green at its head; main is
  merged back into the lead's branch). Pull request 28 is the lead's open one. **Running:** the study of the
  living hull face's density (Opus, `research/hulllocal/`). The card reports next at about 10:30 UTC (the 84-cell
  tube, W13's face, thicker slabs, the 108- and 96-cell tubes, the cross-checks) and at about 02:00 UTC on the
  17th (the equilateral 108).
  **02:55 UTC: the hull-density study is in and recorded** (notebook "a living hull face is occupied …"; CLAIMS
  CN3, 194 claims; H1–H5 scored; open problem 9 (k); the essay's "Two prices"). A living hull face's interior is
  at the wrapped face's density within 0.001 (the lead's oracle-only run: −0.0006 ± 0.0004) and slab thickness
  changes nothing: occupation and depth explain none of the 0.022 per cell. **Nothing is running.** **Owed:** the
  site's "One price per cell?" plate (the hull face of 108 cells, two prices, this negative), to be done in one
  update with the card's 10:30 UTC results (W11, W13, thicker slabs, W12, cross-checks); then the equilateral 108
  at about 02:00 UTC on the 17th. A next study, not started: watching the two kinds of face die (open problem 9
  (k)). The lead is near its own stop mark on the Fable window (about 86% by reckoning; the card read 85% at
  02:05 UTC) and takes no turns until the card reports.
  **10:20 UTC: the card's seven tube and wrapped faces and three thick slabs are in, recomputed from its rows and
  recorded** (notebook "the card's tube and wrapped faces …"; CLAIMS WL7, WL8, CN4, 197 claims; W9–W13 scored, four
  of five held; open problem 9 (l), (m); the essay; `research/audit/gpu_tubes_lead_check.py`). Long tubes of loop²
  12 pay 0.2016 ± 0.0005 per cell from 84 to 108 cells, not 0.2044; the loop-21 face is between the two forecasts;
  thickness does not change the price. A note for the card with a chain for its last turn before the reset is in
  `research/GPU-QUEUE.md`. **Owed, in order:** a pull request for the card's branch at 0345df0, merged when CI is
  green, then main merged back; one site update (the `constant` and `wrap` plates, the record counts, the map's
  "Open now") by an Opus agent, then version 18 of the overview; pull request 28 merged at that checkpoint. The
  card reports the equilateral 108 at about 01:30 UTC on the 17th and then stops until the reset (18th, 11:00
  UTC). Usage by the card's reading at 10:13 UTC: weekly 75%, Fable 88%; the lead stops near 90%.
  **14:53 UTC: done.** Pull request 30 (the card's branch at 0345df0) is merged (main 095052d) and main is merged
  back. The site shows today's three results (site commit f333f33: the `constant` plate rewritten around "no single
  price", with a figure of the price per cell by kind of face; the `wrap` plate with W13 measured and the long
  tubes; "Open now"; 197 claims) and **the overview is version 18**. The hull-face ledger row is CN5 (it was first
  entered as a second CN2). Pull request 28 is merged at this checkpoint once CI is green. **Nothing is running.**
  **Next:** the card's equilateral 108 at about 01:30 UTC on the 17th (the tube line says 22.552, the density
  relation 22.535; on file 22.5600 ± 0.0222), and whatever it runs of the chain in `research/GPU-QUEUE.md`; score
  and record them. A study not started: watching rimmed, wrapped and long-tube faces die (open problem 9 (k), (l)).
  The lead takes no turns until the card or the owner writes.
  **01:18 UTC, 2026-11-17: the card's equilateral 108 is in and recorded** (notebook of the 17th; CLAIMS WL9, 198
  claims; open problem 9 (m)): 22.5405 ± 0.0074, between the two forecasts and nearer the density relation, as W13
  was. Pull request 28 was merged on the 16th (main 2783777). **Left undone on purpose, to stay under the stop mark
  on the Fable window (89% at 01:13 UTC by the card's reading):** no pull request yet for the card's branch at
  0f5d1bd (its chain script pushes more rows at about 11:30 UTC on the 17th and 13:00 UTC on the 18th; one pull
  request when the chain is scored); the site and overview (version 18) do not show this face and still count 197
  claims. **Nothing is running here.** After the reset (18th, 11:00 UTC) or when the owner uses the second reset:
  fetch the card's branch, recompute and score its chain 3 (more seeds on the long 12-tubes; loop² 16 and 13 at 96
  cells; a 120-cell tube) against its block 7 and open problem 9 (l); one pull request for its branch; one site
  update; then the study of how the kinds of face die (9 (k)).
  **04:54 UTC, 2026-11-17:** the card reports that the owner has opened the 1080 machine's CPU (12 threads) and
  suggests signals work for it. Answered in `research/GPU-QUEUE.md` (note of 04:54 UTC): the card runs its CPU second
  code on the 96-cell tube, the W13 face and the 16-layer calibration (rows to `research/data/gpu_local_cpu/` on its
  branch), and starts an Opus subagent of its own on a seventh signals push, a census of ends beyond the 3 × 3
  tube looking for a listener (`research/signals/push7/` on its branch; the brief is in the note). **Owed after
  the reset:** the lead's own oracle check and an adversarial review of that push, besides the list above. Fable
  90% at 05:00 UTC by the card's reading: the lead has stopped.
  **2026-11-18, 03:14 UTC: a night with a fresh Fable window.** The owner reset the Fable limit at about 02:50 UTC:
  "feel free to use as much of that usage as you like yourself, just stop once it reaches ~85%". A second session
  (it cannot be messaged) is to run a Fable swarm until 11:00 UTC on why each kind of face dies at the rate it
  does, writing under `research/blast/` on its own branch; the lead's notes to it are in
  `research/blast/FROM-THE-LEAD.md` on main; its pull request is not to be merged before the lead's own check. The
  1080 session was offered a brief for watching wrapped, tube and rimmed faces die (`research/dying2/` on its
  branch). Pull requests 31, 32 (the card's branch at 03904b2: the 6 × 6, chain 3, CPU rows, the seventh signals
  push) and 33 are merged; 34 is open and collects tonight's work. **Recorded:** the card's chain 3, recomputed
  (notebook of the 18th, CLAIMS WL10, 199 claims, open problem 9 (l)). **Running:** a Fable review of the seventh
  signals push (it reports a finite line that keeps a count: `research/signals/push7/README.md`) into
  `research/audit/REVIEW-signals-7.md`; a Fable eighth push, "read the count", in `research/signals/push8/`.
  **Owed when they report:** the lead's own oracle check of the counting line, records (notebook, CLAIMS, open
  problem 13, the essay and the owner's journal), a review of push 8, one site update and version 19 of the
  overview, merges. The lead cannot read the usage percentage here (the read is refused); it stops new Fable work
  when `get_session` shows the warning status (seen at 84%) or the card's `USAGE.md` rows say about 85%.
  **05:02 UTC:** the eighth push (a memory cell: count written by pulses, one-bit read by a pulse, the count given
  back by a hand-changed cell, proved for every k) is reviewed and recorded (notebook of the 18th; CLAIMS SG33,
  SG34; 201 claims; open problem 13 (u) to (x)). Push 8b (a non-destructive read from a crossing wire with a pair
  of pulses; no write under a reader) has reported; its small oracle verifiers pass for the lead; its review is
  running. **Running (Fable):** the review of push 7; the review of push 8b; the ninth push (a trigger that
  travels: `research/signals/push9/`; the push-8 reviewer has already confirmed one oracle run of its six-cell
  still life). **Owed:** records of pushes 7, 8b and 9 as their reviews land; a review of push 9; the essay and
  the owner's journal (the isolation note); one site update and version 19; merge pull request 35.
  **05:36 UTC: the lead has stopped for the night.** The owner at about 05:20 UTC: "Now at 81% fable and weekly
  usage, FYI"; the lead's mark was 85%, so its three running agents were asked to wrap up and all have handed
  back. Recorded: the seventh push reviewed, push 8b reviewed in part, the ninth push (a call) not reviewed but its
  two oracle verifiers re-run by the lead (notebook of the 18th, "three more signals results"; CLAIMS SG35 to SG38;
  205 claims; open problem 13). **Nothing is running here.** **Owed after the reset (11:00 UTC):** an adversarial
  review of the ninth push; the cut parts of the reviews of pushes 7 and 8b; the essay and the owner's journal (the
  isolation note: 34 guns survive being answered; a stretch can be told and called); one site update and version
  19 of the overview; `research/check.sh` and the merge of pull request 35; the other session's pull request for
  `research/blast/` (the lead's own check before anything of it is recorded); the card's `research/dying2/` and the
  120-cell tube (about 13:00 UTC).
  **12:07 UTC, after the reset** (the card at 12:02 UTC: weekly 5%, Fable 9%; the standing ceiling of 95% applies
  again). The card reports the 120-cell tube at 24.5086 ± 0.0169, below every forecast; its `research/dying2/`
  studies are final; its branch at a09f8d3 goes to main by a pull request opened now. The other session's work is on
  `claude/exciting-hamilton-0h2tr1` (`research/blast/REPORT.md`: a wrapped face "busts", over-filling and crashing;
  a hull face fades); it went on working after the reset, which its prompt did not cover: the owner is told.
  **Running (Fable):** an outside audit of that report with a rebuild on the oracle (`research/audit/REVIEW-blast.md`,
  `research/audit/blast/`); an adversarial review of the ninth signals push (`research/audit/REVIEW-signals-9.md`).
  **Next:** an Opus recomputation of the card's 120-cell tube and CPU rows and an audit of `research/dying2/` once
  its branch is merged; then records, the essay and the owner's journal, one site update and version 19.
  **12:26 UTC:** pull requests 37 (the card) and 35 are merged; 38 is open. The Opus recomputation is in and
  recorded (notebook "the 120-cell tube …"; CLAIMS WL11, 206 claims; WL8's lean withdrawn; forecasts W14 to W16
  for the 126- and 132-cell tubes; open problem 9). **Running (Fable):** the outside audit of the other session's
  report; the review of the ninth signals push. **Then:** records of both, the essay and the owner's journal, one
  site update and version 19.
  **13:30 UTC:** the outside audit of the other session's report is in and recorded (`research/audit/REVIEW-blast.md`;
  notebook "how a face dies, audited from outside"; CLAIMS DY16 to DY21, 212 claims; open problem 9 (n) to (q)).
  Confirmed by a rebuild from the oracle and by the lead's re-run on fresh seeds: a wrapped face over-fills and
  crashes, a hull face fades, and the rim row is why. Not confirmed: that session's account of the tube's price
  (nine forecasts high at 120 cells). **That session's pull request is cleared by the audit** (only
  `research/blast/`, 6.9 MB); it is still committing (44db7bf at 13:21 UTC), so it is merged at its next quiet
  point, not mid-run. **Running:** the lead's 84-cell hull run (`research/audit/blast_lead_hull84.sh`, forecast in
  the notebook entry; result owed there and in DY17); the review of the ninth signals push (Fable). **Then:** the
  record of that review, the essay and the owner's journal, one site update and version 19.
  **13:44 UTC:** the review of the ninth signals push is in and recorded (`research/audit/REVIEW-signals-9.md`;
  notebook "the ninth signals push, reviewed"; CLAIMS SG38 raised, SG39 to SG41 added, 215 claims; open problem
  13 (aa) to (ae)). The call stands and is proved for every count; a call by one pulse on the store's own wire; a
  collision that subtracts one and reports zero; write, read and call do not coexist. No Fable agent is running.
  **13:49 UTC:** the 84-cell hull run is in and recorded (share of deaths with a fall of half the face 1.07 ± 0.15%,
  flat; the forecast held; DY17, DY18, DY20). `research/check.sh` 20/20 at 13:46 UTC. **Running:** the site agent (Opus), told of the review. **Then:** version 19,
  `research/check.sh`, merge pull request 38, the other session's pull request at a quiet point.
  **14:17 UTC:** the other session's pull request 36 is merged (main 49681b1; only `research/blast/`, 838 files, 7 MB)
  after the audit; main is merged back into this branch. What of its report is confirmed is DY16 to DY21; the rest
  and its second phase are its own account, not in the ledger. Its note `research/blast/TO-THE-LEAD.md` (14:02 UTC)
  says the owner wrote to it at about 10:05 UTC that it could go on after the reset "targeting 50% fable usage"
  (quoted in its `PI.md`), that its agents are done, and that it read the Fable window at 0.39 at 13:56 UTC; so
  the earlier line here, that its second phase was not covered, is superseded by that. It suggests a measurement
  for the card (a thick corner-free strip) and has a sampler of its own running on CPU, unrefereed. The site
  agent is done (two new signals plates, one new dying plate, a live memory cell checked against the oracle at
  every generation). **Version 19 of the overview was published at 14:20 UTC** (102 supporting files; 215 claims;
  the memory cell live, "two ways to die", the register line, the tubes to 120 cells). **Fable agents running: none.**
  **17:34 UTC:** pull request 38 was merged at 14:25 UTC (main 8b29a89). The owner reset usage at about 17:28 UTC
  and asked for a review of the other session's closing pull request 39 (`research/blast/noisy/`: a noisy hull
  and a rare-event sampler; blind test at 108 cells +0.069 ± 0.025 above gump), with discussion on the pull
  request (words in `LEAD.md`, "Other sessions"). Done: the lead's first pass, posted there (the 108-cell table
  reproduces from the committed rows once copied to scratch; `fit.py` reads scratch only; the brute-force rows
  and the 63- and 84-cell rows are not in the repository; questions on chain against sampler). **Running
  (Fable):** an independent rebuild and attack -> `research/audit/REVIEW-blast-noisy.md`, `research/audit/blastnoisy/`.
  This session is subscribed to the pull request's activity. **Then:** post the rebuild's findings there, record
  what stands (notebook, ledger), and merge only after that.
  **20:00 UTC 2026-11-18: the noisy hull (pull request 39) is reviewed and recorded.** Review
  `research/audit/REVIEW-blast-noisy.md`, notebook entry of 2026-11-18 ("the noisy hull, rebuilt from outside"),
  CLAIMS X4 to X6, open problem 9 (r). The sampler work (`research/blast/noisy/`, b80248c merged, f069674
  cherry-picked without its Lean entry) goes to `main` through pull request 40. Posted on pull request 39: the
  rebuild's findings, the flat control seeds, what is recorded, two small asks (`fit.py`'s summary line, the
  README's limit). **Pull request 39 stays open and is not to be merged as it stands**: its Lean directory
  (`research/blast/lean/`) and `research/blast/strips/` are not reviewed. Owed: (1) the author's `diag2.sh` rows
  (on against off at 84 cells; a depth series at 63 cells) when it names the commit: cherry-pick, check against
  the rebuild's +0.027 ± 0.038, add to the notebook entry; (2) the Lean pass (clean build, `STATEMENTS.md` against
  `docs/AUTOMATON.md`, axioms, the tie to the oracle) by an independent agent; (3) a review of `strips/`. (2) and
  (3) wait on usage: the other session read the shared Fable window at 0.68 at 19:34 UTC, so the lead starts no
  Fable agents until a reset or the owner says otherwise. This session cannot unsubscribe itself from pull
  request 39 (a trusted device is needed); its CI events wake the lead for nothing; the other session's comments
  do not arrive as events and have to be read with `pull_request_read get_comments` (ten comments by 19:55 UTC).

  **09:00 UTC 2026-11-19: the noisy hull, second round.** The author's answers (1eaddfc, b4bc3a4) are cherry-picked;
  its depth series at 63 cells is repeated by the lead with the rebuild's chain and agrees row by row (notebook
  2026-11-19; CLAIMS X7; `research/audit/blastnoisy/depth.sh`); its odd sweeps are cleared at 84 cells (its rows,
  recomputed). Of yesterday's list, (1) is done. Still owed on pull request 39, both waiting on usage and an
  independent agent: the Lean pass and a review of `strips/`. Open and cheap (CPU only, either session): coins at
  the density of the layer they replace, to say whether it is noise or density that lengthens a face's life;
  ~1,500 more replications at 108 cells would show the tail directly. Pull request 39 itself is still not to be
  merged as it stands.

  **2026-11-20: the 120-cell tube's drop is not confirmed** (the card session's own correction; notebook
  2026-11-20, CLAIMS WL11 qualified, open problem 9 (q)). Its chain 5 runs about 48 hours (eight new seeds at 120
  cells, eight more at 126); its seeds scatter more than counting allows, not understood. Owed when it reports:
  score its block 11, re-read W14 to W16, and correct the site and the overview page (Version 19 still shows the
  drop as found). **Usage, by the card session's reading at 12:33 UTC 2026-11-20: weekly all models 51%, Fable
  86%, reset 2026-11-25 11:00 UTC** (the other session read Fable at 84% at 20:19 UTC on the 19th). Ceiling 95%:
  the lead takes no turn that is not forced, starts no agents, and both other sessions are quiet. Also owed, in
  this order when the window allows: the other session's aa3d7a3 (its report text after the depth series), the
  density control (coins at the replaced layer's density; its forecast is frozen in `noisy/PREDICTIONS.md` block
  4), the Lean pass, a review of `strips/`.

  **04:50 UTC 2026-12-02: the deferred reviews of the other session's work of 24 November are running; the
  Lean one is back.** Review target: its branch at 2acf2af (read-only checkout `research/scratch/blast-wt3`); none
  of that work is in main. (1) Lean, a reading audit, DONE and recorded (`research/audit/REVIEW-blast-lean.md`,
  scripts in `research/audit/blastlean/` re-run by the lead, notebook 2026-12-02 "the other session's Lean proofs,
  read from outside and not built", findings posted on pull request 39). Read, not built: the first brief, which
  had an agent install the Lean toolchain here, was refused by the harness; do not retry an install without the
  owner's word. (2) Skin (a face and its top layers over fresh coins: four layers suffice at 45 and 63 cells) and
  the density control, an outside rebuild with the first 84-cell rows: agent running, due 08:30 UTC, writes
  `research/audit/REVIEW-blast-skin.md`, `research/audit/blastskin/`. (3) `strips/`: agent running, due 08:30 UTC,
  writes `research/audit/REVIEW-blast-strips.md`, `research/audit/blaststrips/`. Also recorded today: the card's
  final long-tube rows and the scoring of W14 to W16 (notebook 2026-12-02, WL11, open problem 9 (q)); the card's
  chains were stopped on 21 November at the owner's request. **Owed when (2) and (3) report:** the lead's own
  check of each, notebook entries, CLAIMS rows (skin, density control, strips, Lean, a pointer from SG38 to the
  Lean `call_law`), open problem 9 (r) (the density control answers it: independence, not density), findings on
  pull request 39, then the other session's reviewed commit merged into the lead's branch, `research/check.sh`,
  pull request 43 merged. Then the site and the overview page (Version 19 still shows the 120-cell drop as found
  and has none of the noisy hull, the skin or Lean). The other session is running a new set of agents today
  (splitting on the skin chain to 135 cells, lower-bound attempts, why four layers, the skin chain in Lean); its
  results will come to pull request 39 before 11:00 UTC and are to be reviewed after that. **Usage:** this session
  cannot read it; the other session's notes say both windows read 3% at 03:51 UTC, the weekly window resets at
  11:00 UTC 2026-12-02, and that it stops at 95%. After the reset: moderate again, no big pushes.
  **05:03 UTC 2026-12-02: Version 20 of the overview is published** (same private link; 104 supporting files; 219
  claims). The site's refresh of 2 December (an Opus agent; `site/collect/REFRESHES.md`, "Refresh of 2026-12-02"):
  the 120-cell drop is gone from every plate, tile and data file and the final tube rows are drawn (law page,
  `#wrap`, `#constant`); a new plate `#beneath` (dying page) for coins under a hull face (X4, X5, X7); a "proofs
  read, not built" note for the Lean files (`#checked`, pointer on `#memory`). The lead looked at the changed
  plates and ran `bash site/check.sh --quick` and the artifact check: all pass. The record was tidied where the
  site agent found it stale: CLAIMS WL11 now leads with what stands and keeps the first reading as withdrawn; open
  problem 9's first statement of the drop is marked withdrawn; the notebook says the 108-to-132 chord 0.1978 is the
  card's figure (0.1977 from the rounded rows). Not on the site yet: the skin, the density control (reviews
  running). A fourth agent is running: a referee of the call-law proof (CLAIMS SG38, "proof not refereed";
  `research/audit/REVIEW-signals-9.md` section 3), due 08:30 UTC, writes `research/audit/REVIEW-call-proof.md`.
  **05:37 UTC 2026-12-02: the call law's proof is refereed and recorded.** It stands, with repairs of exposition;
  the wire's phase relative to the line is a hypothesis (one generation out of step the same pair releases
  nothing); a second proof of the train by induction on time was re-derived; the other session's Lean `CallLaw`
  states the same theorem (read, not built). `research/audit/REVIEW-call-proof.md`, `research/audit/callproof/`;
  the lead re-ran its checks and ran k = 1 to 58 on the oracle's own step. Notebook 2026-12-02, CLAIMS SG38 (proof
  part now A; 219 claims, A 105 of which 59 alone), open problem 13's note, the owner's journal, the site's memory
  plate (source updated; **the overview is not yet republished with it: Version 21 is owed together with the skin
  plate**). Still running: the skin rebuild and the strips review, due 08:30 UTC.
  **07:00 UTC 2026-12-02: three signals rows that only one code had run are audited and recorded.** SG36 (the 34
  guns that survive the echo changed), SG41 (write, read and call on one store) and SG27 (no listener beside the
  stream) all stand with a second agent's own steppers, enumeration and tests; reworded (the clock is period
  4n + 4; the line survives a call in 3 of 10 inside placements; the samples' different-run counts) and raised from
  C to A. Report `research/audit/REVIEW-signals-c-rows.md`, code `research/audit/sigc/`; the lead re-ran
  `validate.py`, `sg36.py orbit`, `clock`, `sg27.py divider 16`, `sg41.py orc`. Notebook entry of 2026-12-02;
  ledger 219 claims: A 108, B 95, C 15, D 1. The site's sources and two tiles (register, memory) carry the new
  wording; the published overview is still Version 20 (Version 21 is owed with the skin plate). Still running: the
  skin rebuild and the strips review (due 08:30 UTC). The other session's pushes send a CI notice about three times
  a minute; an ask to push less often is on pull request 39 (comment 7337389268).

  **07:02 UTC 2026-12-02: one more audit is running**, of two rows that rest on one agent's code: Z13 (what the 37
  unrecognised settled states are) and Q4 (birth at 3 breaks confinement). An Opus agent, one core, due 08:45 UTC,
  writing `research/audit/REVIEW-zoo-q-rows.md` and `research/audit/zooq/`. Owed on return: the lead's check, a
  notebook entry, the rows' grades and the count.

  **11:14 UTC 2026-12-02: the Fable allowance ran out about 07:30 UTC and reset at 11:00; what that did.** The
  account's Fable window reached its limit before the weekly reset (the lead cannot read the figure from this
  session; the other session was spending to a target by the owner's word to it). The skin rebuild and the strips
  review, both Fable agents, were cut off mid-report; the machine restarted at 11:07 UTC; nothing on disk was
  lost. Both agents were resumed at about 11:12 UTC to finish their reports from the rows they have, due 12:00 UTC.
  The audit of Z13 and Q4 (an Opus agent) had finished at 07:29 and is now checked by the lead and recorded: Z13
  corrected (14 finite, 3 finite beside a still line, 19 lines, 1 sheet; period 22 is not a wire period), Q4
  stands and its counting step is proved; notebook entry of 2026-12-02; ledger 219 claims: A 110, B 95, C 13, D 1.
  Since the reset the pace is moderate again: the two resumed agents, then the record, the comment on pull request
  39, the merge, Version 21 of the overview; no new big pushes.

  **11:33 UTC 2026-12-02: the outside reviews of the other session's work of 24 November are back, checked by the
  lead and recorded.** The skin (`research/audit/REVIEW-blast-skin.md`): d = 1 to 3 stand; four real layers are
  not a threshold (what they leave grows with the face: +0.003, +0.022, +0.056 in ln τ at 45, 63, 84 cells; at 84
  cells a fifth and a sixth layer still leave 3 to 4%, one program); "a finite Markov chain for each face" does
  not hold as worded; the wrapped-face corroboration was an artefact of settled hulls; the density control stands
  on three programs (independence, not density). The strips (`research/audit/REVIEW-blast-strips.md`): the
  lifetimes stand on two programs; the firewall test misses kinked walls on three-row strips; "0.231 is only a
  marginal price" is not carried by the rows (conjecture, even odds). Two notebook entries of 2026-12-02; CLAIMS
  X8 to X11 and ST1 to ST3; ledger 226 claims: A 114, B 98, C 13, D 1; OPEN-PROBLEMS 9 (r) rewritten. Owed next,
  in order: the findings on pull request 39; the other session's commit 2acf2af merged into this branch;
  `research/check.sh`; pull request 43 merged; the site's skin tiles and Version 21 of the overview.

  **11:36 UTC 2026-12-02: the other session's commit 2acf2af is merged into the lead's branch** (560 files, all
  under `research/blast/`; `research/check.sh` 20/20), the findings are on pull request 39 (comment 7344121804),
  and the Lean reading audit has its ledger row (LN1: B for the reading, C for the build). Ledger: 227 claims,
  A 114, B 99, C 13, D 1. Owed next: pull request 43 merged once CI passes; the site's skin tiles and Version 21
  of the overview; the other session's results of 2026-12-02 when it names a commit (one agent at a time).

  **11:44 UTC 2026-12-02: pull request 43 merged (main is c41b6fd); the overview is at Version 21.** Main now holds the day's
  reviews (signals SG36/SG41/SG27, Z13/Q4, the other session's skin and strips, the Lean reading), the ledger at 227 claims
  and the other session's commit 2acf2af under `research/blast/`. The site's plate "What lies beneath a face" has two new
  tiles and a new "Open" line (four layers are not a threshold; independence, not density; `site/collect/REFRESHES.md`,
  refresh of 2026-12-02), and the essay's "Coins will do" has a paragraph on the same. Version 21 of the overview was
  published 11:43 UTC from that source. Pull request 39 (the other session's) is open and not merged as it stands; the
  findings are in its comment 7344121804 and no reply had come by 11:43 UTC. Owed next: the other session's results of
  2026-12-02 when it names a commit (one agent at a time); a second program on the 84-cell rows with five and six real
  layers (CLAIMS X8, the B− part); the owner told of the Fable window running out at about 07:30 UTC.

  **In flight since 11:45 UTC 2026-12-02 (one agent, due 14:00 UTC):** a second program on the 84-cell hull with five and
  six real layers under every face, using the other session's own chain (`research/blast/density/nzd.c`) or its referee's
  (`research/blast/ref-density/rd.c`), which the outside review did not run. It writes `research/audit/REVIEW-skin-84.md`
  and `research/audit/blastskin84/`. When it reports: the lead's own check of one row, then CLAIMS X8 (its B− part), the
  notebook, the site's tile on the plate "What lies beneath a face" (chip "B− at 84"), pull request 44.

  **13:55 UTC 2026-12-02: the second program on the 84-cell rows is back** (`research/audit/REVIEW-skin-84.md`,
  `research/audit/blastskin84/`; the other session's own `nzd.c`, unmodified, validated against the oracle). Four real
  layers leaving about 6% stands on two programs (+0.057 ± 0.009 pooled). Five and six layers: about 2%, not 3 to 4%
  (pooled +0.025 ± 0.007 and +0.017 ± 0.007; together +0.021 ± 0.006, 3.5 errors; on the second program alone +0.013
  ± 0.007). The lead recomputed the table from the raw rows and is extending the nzd rows with new seeds (d = 5,
  d = 6, two streams of gump; `blastskin84/lead_chunks.sh`, rows in `blastskin84/rows_lead.txt`, ending about 15:50
  UTC). Posted on pull request 39. **Owed when the lead's rows are in:** the notebook entry; CLAIMS X8 reworded (the
  84-cell part at five and six layers); the site's tile on the plate "What lies beneath a face" (it still says +0.037
  and +0.029, one program) and the essay's paragraph if its "6 percent at 84" needs nothing more; Version 22; the
  totals posted on pull request 39; pull request 44 merged after CI.

  **14:50 UTC 2026-12-02: the other session's whole branch merged, at the owner's word** ("i feel like that agent's
  work should be getting merged more often", `LEAD.md`, "Other sessions": the routine is there). Its commit 8632428
  ("the blast of 2026-12-02 finished and recorded", 12:30 UTC; 1,042 commits, 1,045 files, 9.8 MB, all under
  `research/blast/`) is in the lead's branch as merge 009cbe4. Merged as it stands: of its results of 2026-12-02
  (prices, the forward-flux samplers `ffs*`, "why four layers" in `four/`, the `b2*` directories, `rh/`, the Lean
  `Skin*` files) **none has been reviewed from outside yet**; that review is owed, one agent at a time, starting
  after the lead's 84-cell rows finish (about 15:50 UTC). `CLAUDE.md` now says what `research/blast/` is.

  **14:52 UTC 2026-12-02: pull request 44 merged (main is b9cdd84); pull request 39 shows as merged**, because its
  head is now in main. The other session was told there (how merging works from now on; start the next work from
  main in a new pull request). The lead's next pull request will carry the 84-cell record (X8 reworded, the tile,
  Version 22). No pull request is open for the lead's branch until its next push of new work.

  **15:54 UTC 2026-12-02: the lead's own 84-cell rows are in, and they change the reading again; NOT yet in the
  notebook or the ledger.** `python3 research/audit/blastskin84/pool.py` prints everything. On the other session's
  program (`nzd`), with its own plain-rule control at equal statistics (42,824 deaths: 18.1530 ± 0.0048), five and six
  real layers leave nothing: +0.006 ± 0.008 and −0.006 ± 0.007. The reviewer's program (`sk`) by its own control
  (9,845 deaths: 18.131 ± 0.010) says +0.044 and +0.036 (± 0.014). The two programs' coin rows differ by 1.4 and 1.8
  errors and their controls by 1.9 the other way: by own controls the excess at five and six layers differs between
  them by 3.0 errors. With all four programs' controls pooled (18.1445 ± 0.0031, χ² 6.0 on 3) and both programs' rows
  pooled: four layers +0.051 ± 0.009 (stands), five +0.018 ± 0.006, six +0.007 ± 0.006. **Running to settle the
  control:** eight more `sk` gump runs of 60 M generations on two cores (`blastskin84/rows_sk_lead.txt`, ending about
  17:40 UTC). **Owed after that:** the notebook entry, CLAIMS X8 reworded, the site's tile, Version 22, the totals on
  pull request 39 (the interim posted there at 13:54 said +0.021 ± 0.006 for five and six together), pull request 45.
  **Also in flight since 15:53 UTC (one agent, due 19:15 UTC):** an outside referee of the other session's row-lifetime
  theorems (`research/blast/b2free/PROOF.md`), writing `research/audit/REVIEW-blast-rowproof.md` and
  `research/audit/blastrow/`: the first review of that session's results of 2026-12-02. Still unreviewed after it: the
  splitting to 135 cells (`ffs`, `ffs2`, `ffsw`), `four`, `price`, the tube's sweep price, the Lean build.

  **16:58 UTC 2026-12-02: both checks recorded; the overview is at Version 22; nothing is running.** (1) The 84-cell
  rows on two programs and four controls: four real layers leave +0.049 ± 0.009, five +0.016 ± 0.006 (an indication),
  six +0.004 ± 0.006; the 3 to 4% at five and six layers is withdrawn (notebook; CLAIMS X8; essay, journal, open
  problem 9 (r), the site's tile). (2) The other session's row-lifetime theorems refereed from outside: Theorem 1
  stands; a one-row chain over coins at densities gump never has (notebook; CLAIMS RW1, RW2). Ledger 229 claims. Both
  were posted to the other session as a comment on its merged pull request 39. **Owed next:** pull request 45 merged
  after CI; then, one agent at a time, the rest of the other session's results of 2026-12-02 (the splitting to 135
  cells in `ffs`, `ffs2`, `ffsw`; `four`; `price`; the tube's sweep price), and a look for its next pull request
  (`gh api "repos/kdbanman/gump-for-agents/pulls?state=open"`) to merge as it stands. The Lean build still needs the
  owner's say.

  **17:13 UTC 2026-12-02: pull request 45 merged on the local check alone.** GitHub started no CI run for any push
  after 16:22 UTC (six pushes; the run list simply ends there; 825 runs today, most from the two sessions' snapshot
  pushes), and the workflow's manual trigger is refused to this session (403), which the lead did not try to get
  round. `research/check.sh` passed 20/20 here on the merged commit, which is the rule in `CLAUDE.md`. To look at
  when the lead is next awake: whether CI ran on main's new head, and if runs are still not starting, tell the owner.
  Snapshot pushes should be rarer from now on (each one starts a three-minute CI run).

  **17:52 UTC 2026-12-02: CI passed on main's head 67cd062 (it was only delayed). In flight (one agent, due 21:15 UTC):**
  an outside review of the other session's "How a face dies" (`research/blast/ffs/`, `ffs2/`; the part none of its own
  referees attacked): are the coins before a death ordinary, is the warning in the face's own state, is a death
  decided over 15 to 25 generations, how much leverage has the hull's core. It writes
  `research/audit/REVIEW-blast-facedeath.md` and `research/audit/blastdeath/`. When it reports: the lead's own check,
  the notebook, ledger rows, a comment on pull request 39. The other session's own summary of its day (its comment of
  12:29 UTC on pull request 39, which the lead read only at 17:52) lists five things it asks to be checked from
  outside; the lead answered item by item there. After this review: `b2drift/SWEEP.md` (it touches the lead's table of
  tubes: a front sweeping at 0.1956 ± 0.0014 a cell against the tubes' 0.2016 to 0.2020), then `price`, then whether
  the REPORT entry quotes its sources correctly. Snapshots are now ten minutes apart.

  **21:54 UTC 2026-12-02: the outside review of "How a face dies" is recorded.** Report
  `research/audit/REVIEW-blast-facedeath.md`; notebook entry of 2026-12-02 ("How a face dies" refereed from outside);
  CLAIMS FD1 to FD5 (ledger 234: A 118, B 102, C 13, D 1); essay ("How a face dies", last paragraph), journal (the
  isolation), OPEN-PROBLEMS 9. All five of the other session's claims stand, four reworded; new: the coins before a
  death are not exactly ordinary, and their summed deviation equals the coin law's leverage (proved by the reviewer).
  The lead's own third program (`research/audit/blastdeath/lead_chain.py`, `lead_pool.py`) confirms the lifetimes,
  the dead and six-cell cores, the fall's coin pattern and the death's at lags 2, 3 and 4 (the sign at lag 2 was
  3.1 errors off in the first two runs; two more, done 22:41 UTC, show it in the three central coins where the
  reviewer has it; the notebook entry, FD1 and OPEN-PROBLEMS 9 (i) carry the addition). Comment 7359936334 on the
  other session's pull request 39 carries the findings. **The site has not been updated for this** (no tile yet):
  do it once, together with the next review. **Running: an outside review of `research/blast/b2drift/SWEEP.md`**
  (the front's exponent 0.1956 ± 0.0014 a cell against the tubes' 0.2016 to 0.2020; one Fable agent, due 23:45 UTC,
  writes `research/audit/REVIEW-blast-sweep.md` and `research/audit/blastsweep/`). After it: `price`, then whether
  the REPORT entry quotes its sources correctly. The other session's branch has not moved since 12:29 UTC.
  22:00 UTC: pull request 46 merged after CI (main 1ab1fd4); pull request 47 is open for what follows.
  **23:03 UTC 2026-12-02: the outside review of the other session's front-sweep exponent is recorded, and the
  overview is at Version 23.** Report `research/audit/REVIEW-blast-sweep.md`; notebook entry of 2026-12-02 (the
  front-sweep exponent refereed from outside); CLAIMS FS1 to FS4 (ledger 238: A 121, B 103, C 13, D 1);
  OPEN-PROBLEMS 9 (q) (a candidate floor near 0.19 a cell for the long 12-tubes' price, with a forecast that can
  fail); comment 7361427495 on the other session's pull request 39. The front of an empty band on a 12-tube is
  pushed back at 0.1936 ± 0.0002 a cell in the session's window (theirs 0.1956 ± 0.0014) and 0.192 ± 0.001 from 30
  cells on, in the chain and in gump alike; its "bound from above" stays a conjecture; its agreement at loop² 16 was
  a window effect. The lead re-ran the reviewer's validation and program on fresh seeds and refitted every window
  with its own fit (`research/audit/blastsweep/lead_fit.py`, `lead_fit_out.txt`); the lead did not write its own
  stepper for the tube. The site carries both reviews of this evening (`beneath`: one tile, one list item; `wrap`:
  one list item; `site/collect/REFRESHES.md`). 23:08 UTC: pull request 47 merged after CI (main 7e14dbe). **Running
  since 23:08 UTC: an audit of whether the other session's REPORT entry of 2026-12-02 quotes its sources correctly**
  (one Opus agent, clerical, due 01:30 UTC on 2026-12-03; writes `research/audit/REVIEW-blast-report-quotes.md`).
  When it reports: spot-check a handful of its mismatches against the sources, a short notebook entry, a ledger row
  only if something of substance is wrong, a comment on pull request 39. After it, one at a time: `price` (already
  refereed inside that session by `ref-price`), then the 108-cell RESTART rows. The other session's branch has not
  moved since 12:29 UTC. The owner's say is still owed on building the Lean proofs.
  **23:15 UTC 2026-12-02: the audit of the other session's report entry is in and recorded.** 403 statements of
  its entry of 2026-12-02 checked against the cited sources: 372 match, 4 rounded, 8 differ (five stale against its
  own referees' final versions), 2 not in the cited file; nothing of substance wrong
  (`research/audit/REVIEW-blast-report-quotes.md`; notebook entry of 2026-12-02; comment 7361751103 on pull request
  39; no ledger row: it is not a claim about gump). **No agent is running.** Of the other session's five requests of
  12:29 UTC, left undone: the Lean build (the owner's say), reading `Skin.P` with `weight_cylinder` against the
  brief's chain, the 108-cell RESTART rows. Next reviews, one at a time: `price` (already refereed inside that
  session), the 108-cell RESTART rows, then `four`, `ffsw`, `b2tube` as time allows.
  **23:40 UTC 2026-12-02: the lead's own check of the first statement of the other session's study of the constant
  is recorded** (notebook entry of 2026-12-02, "a face's lifetime is very nearly that of its population chain";
  CLAIMS PK1; ledger 239: A 122, B 103, C 13, D 1; `research/audit/blastprice/`). The population chain is short of
  the face's lifetime by 0.0205 ± 0.0001 in ln τ at 45 cells and 0.0011 ± 0.0001 at 63, as that session's referee
  has it. No outside agent was put on `price`; the rest of it (the carried price 0.2110, rule P, the rim mix) is
  refereed inside that session only. **No agent is running and no run is going.** 23:44 UTC: pull request 49 merged
  after CI (main 6e1bd2e); no pull request is open; the other session's branch is still at its commit of 12:29 UTC.
  What is left of that session's day, in the order the lead would take it, one agent at a time: reading `Skin.P`
  with `weight_cylinder` against the brief's chain (by reading, no build); `ffsw` (how a wrapped face dies); `four`
  (mostly covered by CLAIMS X8); `b2tube`. **The 108-cell RESTART rows cannot be checked cheaply from outside:** a
  face of 108 cells dies about once in 10¹⁰ generations, so brute force needs some 90 core-hours for a thousand
  deaths and a second sampler would have to be written and validated first (CLAIMS X6 already says the sampler's
  error at 108 cells is not to be trusted). They stay unchecked until someone decides they are worth that. The
  owner's say is still owed on building the Lean proofs. The overview (Version 23) shows 238 claims; the ledger has
  239 since PK1: republish with the next real update.
  **A sustained Fable agent on open problem 13 (can anything carry a signal?) was started 07:16 UTC** at the
  owner's suggestion (`research/signals/`: README is its standing account, the lead's forecasts S1–S5 in
  PREDICTIONS.md). When it hands back: read its README, have a second agent try to break any positive finding,
  record, and start a successor from its README if work remains and usage allows.
  **The owner's journal** (`docs/OWNER-JOURNAL.md`, first note 07:54 UTC) asks how much of its state space a seed
  explores: **a state-space study was started 07:56 UTC (Opus)** -> `research/statespace/README.md` (exact maps
  for listable vessels, the 2012 cubes, entropy per cell of a living face, against a random map; the lead's
  forecasts E1–E7). On its report: lead's check of one exact count, an adversarial re-enumeration, then the
  record, an essay paragraph and a line under the journal note.
  **Round 4 of the dying-face study is running** (experimenter started 05:50 UTC; also applies the seven round-3
  README corrections). **Overview published 05:52 UTC (version 11)** with the plate "How a face dies, watched".
  Owed on each message from it: the lead's recomputation, an adversarial review with independent code, then the
  record. Queue for
  it, in this order, each with forecasts already committed where noted: (0) the acceptance bar of
  `research/gpu/README.md` (bit-exact against the engine every generation) on that card; (1) the guard against
  unrecognised settled replicas (`research/gpu/AGENT.md`, "To do"), tested on a planted long-period cycle, before
  any lifetime run; (2) equilateral tori at constant shape, A = 93 first (`research/constant/PREDICTIONS.md` part C);
  (3) the hull face at A = 108 to 10⁴ deaths; (4) T_d faces at A = 759 (`research/theory/symmetric/PREDICTIONS.md`,
  S3 and S5); (5) the 4×5 and 5×5 empty patches on different hardware; (6) the equal-loop pairs at A = 84 (the
  lead's conjecture in the notebook entry "the second variable"); (7) the runs that have no bound on unrecognised
  settled replicas, repeated with the guard (R15, R17 first). Each result needs the same checks as a Modal one: the
  lead's recomputation, an adversarial review, then the record.
- **State at 11:30 UTC, 2026-11-14 (after a compaction).** Done since 10:30 and recorded: the exponent study
  (reviewed, corrected, notebook, CLAIMS X1-X3), the swarm's close, the essay section "Coins will do", the second
  revision of `class.md`. **Pull request 16 (GPU: the shape of a periodic face) is merged** (squash bad62e3, 12:05 UTC) after its
  review (`research/audit/REVIEW-gpu-pr16.md`), the lead's re-derivation (`research/audit/gpu_pr16_lead_check.py`)
  and seven text fixes: notebook entry "equal areas, different lifetimes", CLAIMS GP9. Offered to the GPU session as
  optional and only if cheap: about 2,500 face deaths at 5×8×8, which would decide between "offset in the short side"
  (every family 0.2072) and "term in the long side" (b(5) = 0.2081). **The twisted-torus experiment is done, reviewed and recorded** (`research/shape/README.md`,
  `research/audit/REVIEW-shape.md`, notebook entry "the shortest way round", CLAIMS SH1, SH2): at equal area the
  lifetime of a periodic face rises with its shortest closed loop (two independent codes); at A = 60 a second
  variable shows (two tori with the same shortest loop differ by 0.0142 ± 0.0019 over four runs, CLAIMS SH2; first published as 0.019 ± 0.004). The review's seven corrections are applied to the write-up (6f995a2). (i) **the census of tori is done** (`research/shape2/README.md`; every class at A = 48 and
  60, five more at 72; forecasts first): none of the candidate laws holds at all three areas; the cost per cell
  depends on the shortest loop (0.11, 0.14, 0.19 at loop² 3, 4, 7; 0.205-0.21 from 12 up); at A = 48 the shortest
  loop stops mattering above √12; a second variable at equal shortest loop shows again (0.0142 ± 0.0019 at A = 60, 0.0151 ± 0.0017 at A = 48; CLAIMS SH2). Lead's check of the tables: `research/audit/shape2_lead_check.py`. **Reviewed (18:05 UTC) and recorded**:
  `research/audit/REVIEW-shape2.md` (independent stepper; claims 1-4 stand with corrections; no law passes at any
  area; the A = 60 pair is 0.0142 ± 0.0019 over four runs); notebook entry "every torus of a given area"; CLAIMS
  SH2 (corrected), SH3-SH5. The review's corrections are applied to `research/shape2/README.md` (9ffb393) and the
  overview carries the census (ab66ba7; published 18:20 UTC, version 6). **Overview refreshed and published again 01:48 UTC
  2026-11-15 (version 7, 705f59d):** new plates for the second variable, the thinnest face, the one-constant
  question with the empty patches, and lives that settle unrecognised (the period-16 state ticks on the page);
  prior art, swarm, checks, milestones and "Open now" brought up to date. `docs/paper/draft.md` is now
  draft 2 with the same results (4008b80, e88f889, bb22eda; its number check: 263 of 270 numbers in the cited row
  or entry, 7 from the earlier draft, none unsourced); the six disagreements it traced are applied (notebook entry
  "corrections found while the manuscript draft was brought up to date"; CLAIMS TH7, CN2; ledger 126 rows).
  **The audit of the C-graded ledger rows is done and applied (03:57 UTC, 13f8732):** 28 rows re-run, 26 matched;
  ledger now A 57, B 65, C 10, D 1; P4 restated (ξ = 0.65 ± 0.03 cube; refitted by a second agent, `research/audit/REVIEW-p4.md`), a sentence of ZL2 corrected; notebook
  entry "the audit of the rows nobody had re-run"; the lead's own checks: `research/audit/p4_lead_check.py` and
  Z10's basin count. The overview's counts and "Open now" list are updated and republished (version 10, e126a10).
  **Started 04:02 UTC (Opus), two agents:** (1) an editor bringing `docs/paper/draft.md` in line with the audit's
  grades (releases "preliminary" markers on rows now B; P4, P6, F2, F11 wordings; items for the lead in
  `docs/paper/FOR-LEAD.md`); (2) an experimenter looking at dying faces, `research/dying/` (occupancy of a face
  and its neighbours in the generations before it dies, c1, csz, c2v, D2h at A = 63; the lead's forecasts L1-L7
  are in its `PREDICTIONS.md`, committed before the runs; figure `research/figures/dying_face.png`). On (2)'s
  report: the lead recomputes one number from its data, an adversarial review with independent code, then the
  notebook, the ledger and the overview. **(1) is done** (f96774d, 23258d7; its items applied; P4 then refitted by
  a second agent, `research/audit/REVIEW-p4.md`: ledger A 57, B 65, C 10, D 1). **(2) reported at 04:18 UTC
  (75e5212, 616212f), not yet recorded:** a face does not erode from an edge; it fades everywhere at once in the
  last 20 generations; a tied edge is thinner at all times (rim-row occupancy 0.51 free, 0.30-0.35 tied; the
  stationary population falls 2.5 cells per tied edge, as ln τ falls 2.17); the lead's forecasts L2-L7 failed.
  The lead's recomputation: `python3 research/audit/dying_lead_check.py` (same populations; 0.86 in ln τ per
  stationary live cell lost, twice the untied face's 0.436). **Started 04:23 UTC (Opus):** the adversarial review
  of round 1 -> `research/audit/REVIEW-dying.md`, `research/audit/dying/`; and round 2 by the same experimenter
  (what starts a collapse: excursion rates and committor by level, single deaths uniform or holes, births or
  deaths first, the same at A = 84; the lead's forecasts A1-D2 in its `PREDICTIONS.md`; figure
  `research/figures/dying_excursions.png`). Owed after both: notebook entry, ledger rows, the essay's "Where I was
  wrong", an overview plate with the figure. **Round 2 reported at 04:35 UTC (6d40e72, 3bf2f21, 4b41de0), not yet
  reviewed or recorded:** ln τ = −ln(ν q) at every level, where ν(p) is the rate of dips of a face's population to
  the fraction p of its mean and q(p) the fraction of those that end in death; dips to 0.7 are equally frequent in
  all four groups; the point of no return is at about 2.5 live cells in c1; ln ν is Gaussian down to about half
  the mean and then falls in a straight line (the lead's recomputation, `python3 research/audit/dying_lead_check.py`:
  0.499 per live cell lost in c1, 0.436, 0.350, 0.231 with one, two, three tied edges, that is 5.5 + 3.4 per free
  edge per unit p); births fail before survival; depleted faces are lopsided whether or not they die; adjacent
  faces share their rim row, so round 1's "neighbour dragged down" is mostly the same cells; ln τ = 3.43 +
  0.582·P̄²/(2σ_P²) fits the eight lifetimes at A = 63 and 84 within 0.31. Of the lead's round-2 forecasts one of
  seven held. **The round-1 review is in and recorded (04:41 UTC):** `research/audit/REVIEW-dying.md`, confirmed with corrections (the population steps are not equal; "0.86 per live cell" is not a constant; single deaths are lopsided; the neighbour finding is mostly shared cells; 36.5% of old living D2h states are settled); notebook entry "how a face dies (the first look, reviewed)", ledger DY1-DY3 (136 claims: A 60, B 65, C 10, D 1). The same reviewer was resumed for round 2 at 04:39 UTC. **The round-2 review is in and recorded (04:53 UTC):** "Round 2" of `research/audit/REVIEW-dying.md` (e5153ea): the dip bookkeeping, the equal shallow-dip rates and the point of no return (0.079 of the mean in c1) confirmed by a second stepper; the lead's straight-line tail and "5.5 + 3.4 per free edge" not confirmed; the stationary-state fit is a description, not a law; notebook entry "a death is a dip that keeps going", ledger DY4-DY7 (140 claims: A 64, B 65, C 10, D 1). **Round 3 reported at 04:57 UTC (27890b4, aef6d86), not yet reviewed or recorded:** the dip curve per cell of face is one curve across A = 63, 84, 108 for p ≥ 0.4 once a size-independent rate of shallow dips (about one per ten generations per face) is taken out ([ln ν(0.9) − ln ν(0.5)]/A = 0.068, 0.067, 0.065, 0.066 at A = 45-108); the tail's price per live cell lost is 0.50-0.51 at A = 63-108; extrapolated to p = 0 the dips give 0.19-0.20 per site, below c, with end points still rising with size (the lead's reading, unreviewed: an end effect of about 2.4 in ln τ at every size); a depleted face is one loose patch; a thin csz face holds on away from its tied edge; a rim-free face torus of 63 cells lives 13.13 ± 0.04 against 13.64. Lead's forecasts: T3, T4 held; T1a, T1b, T2 failed. Figure `research/figures/dying_ratefunction.png`. **Its review started 05:00 UTC (Opus, a fresh reviewer reusing the earlier review's steppers)** -> "Round 3" of `research/audit/REVIEW-dying.md`. **Owed:** an editor applies the reviews' README corrections (twelve so far) once round 3's are in; the round-3 record; the essay, the overview plate and the draft. **A third round
  was started at 04:38 UTC** (same experimenter; the lead's forecasts T1-T4 in its `PREDICTIONS.md`; figure
  `research/figures/dying_ratefunction.png`): the same ν(p) curves at other sizes, to see whether −ln ν / A is one curve (then
  the constant is its value at zero and can be read on faces too big to die), and maps of deeply depleted faces
  (a live clump and a hole?). Earlier, **started 02:04 UTC (Opus):** that audit ->
  `research/AUDIT-2026-11-15.md`; a naturalist identifying the 37 long-period
  settled states of `research/audit/shape3/zombie_states.txt` against the catalogue -> `research/clockwork/`. **The owner reset the Fable
  window at about 20:28 UTC** (0.00 at 20:29; words in `LEAD.md`, "Watching usage"). **Started 20:33 UTC:**
  (1) Fable, **done 21:36 UTC**: second-reader audit of the counting line, `research/theory/swarm/audit/AUDIT-counting.md`:
  nothing tagged proved is wrong (19 correct, one gap filled, two wordings narrowed; one constant corrected,
  c₂(0.472) = 0.466846); notebook entry and CLAIMS SW6 written; an Opus editor is pasting the corrected wordings into
  `swarm/counting/claims.md`;
  (2) Fable, **reported 23:26 UTC, reviewed 01:30 UTC 2026-11-15 and recorded** (`research/theory/thin/README.md`;
  `research/audit/REVIEW-thin.md`: own stepper; six claims stand, some with corrections; the headline's error bar
  does not: the limit is about 0.099 per cell, 0.093–0.107 depending on the correction form; seven corrections being
  applied by an Opus editor; notebook entry of 2026-11-15 "the thinnest face"; CLAIMS TH1–TH6, ledger 124 rows): no
  number was derived from the rule. Measured instead: the
  census's 0.115/0.111 are local slopes of a ring law that is still bending (0.1086, 0.1063, 0.1034 at A = 78, 90,
  102); four routes extrapolate to 0.099 ± 0.004 per cell; noise is enough on the thin torus from five layers
  (+0.006 ± 0.003); every exactly solvable closure is wrong in slope (one layer over coins +22%); the face dies by
  an island shrinking from its ends. The lead checked the ring slopes by arithmetic from the line's lifetimes. It
  also reports two bugs of the "life that stops dying unrecognised" kind in its own stepper (fixed there): the same
  failure must be ruled out for the census, the pairs and the GPU kernel (settled states of long period);
  (3) Fable, **done 20:52 UTC**: a manuscript-style draft for an outside reader, `docs/paper/draft.md` (results graded
  A or B only; section "What is new here and what is not"), with `INCONSISTENCIES.md` (34 places where the repository
  disagrees with itself) and `GAPS.md` (38). Nothing leaves the repository. An Opus editor is resolving the
  inconsistencies (items in STATUS/NOTEBOOK come back as `docs/paper/FOR-LEAD.md` for the lead to apply); done 21:22 UTC
  (24 fixed, the lead applied the STATUS/NOTEBOOK parts from `docs/paper/FOR-LEAD.md`; notebook entry "consistency
  corrections"; the ledger's class rows K1-K3 are now K9-K11 and its tally was recounted: 108 rows, A 40, B 40,
  C 27, D 1). The Opus fact-check of the draft is done (`docs/paper/FACTCHECK.md`: 30 discrepancies, 14 fixed there; the lead's
  decisions on the other 16 are applied, e2fd0ed…5123855: the twist lemma's missing step is written out and read by
  the lead, F5 and SH4 reworded, a failed forecast added as SW7; notebook entry "corrections from the fact-check"). It found that three results called "apparently new" (the boundary layer over noise,
  the shape dependence, sealed sets) never had a prior-art search: the librarian's third pass is done
  (`research/PRIOR-ART.md`, "Third pass"; notebook entry "prior art, third pass": the noise method is known from
  coupled-map lattices but no lifetime comparison was found; the shape dependence has an equilibrium analogue in
  Ising interface tunnelling; sealed sets are blocking words; the tail formula exists, Sugimura–Kori 2015). The Opus
  adversarial pass is done (notebook entry "what the adversarial review changed": the shortest loop of a torus
  controlling a lifetime is proved for Ising tunnelling, Nardi–Zocca; boundary-controlled death and the tail formula
  are known; sealed sets are a 9-core, added to `docs/AUTOMATON.md` as a remark). The draft's novelty section and `GAPS.md` now follow
  both passes (aa1ea02; ranking unchanged, claims narrower). The lead's conjecture from it (wrap-around = a sum over period
  vectors, decaying over a correlation length) is in the notebook and was sent to the analyst of (6) with a blind
  test on the pairs of (4);
  (4) Opus, **reported 00:15 UTC 2026-11-15, reviewed 00:53 UTC and recorded** (`research/shape3/README.md`;
  `research/audit/REVIEW-shape3.md`: own stepper, the sign change confirmed, "survives out of sample" struck, seven
  corrections being applied to the write-up by an Opus editor; notebook entries of 2026-11-15 "the second variable"
  and "lives that settle and are not recognised"; CLAIMS SH6–SH9, ZL1, ZL2; ledger now 118 rows,
  `python3 research/audit/claims_tally.py`): the second variable was not found. At A = 72
  the differences at equal shortest loop are zero within 1.5σ (−0.006, +0.001, +0.002, each ± 0.004–0.006) where
  A = 48 and 60 gave +0.015 and +0.007; below saturation (shortest loop² 9) the sign changes (A = 36: −0.0223 ±
  0.0007; A = 45: +0.0076 ± 0.0013). The three size-free candidates are refuted; the two that decay with the second
  direction forecast "nearly zero" at 72 and cannot be told from zero. Proved along the way: at equal area and equal
  shortest loop one number fixes the lattice, so candidates can differ in size only. The lead recomputed the pair
  table from the raw counts (`python3 research/audit/shape3_lead_check.py`). It also met "zombie lives" (a settled
  state whose period does not divide 840 is never recognised; +0.017 in ln τ at A = 36 with no age cap; fixed by a
  multi-lag test): the reviewer bounded the bias in the capped census and pairs runs (≤ 0.0007 in ln τ, below every error), and the GPU session was asked
  (00:20 UTC, code reading only, no Modal spend) how its kernels treat such replicas. **Answered and merged as pull
  request 20 (text only; squash fc1383b, 00:31 UTC):** its kernel detects periods 1–2 and, in most runs, up to 128;
  no age cap; bounds on undetected exposure from the committed logs by run (`python3 research/gpu/zombies.py`;
  weakest: R13 ≤ 6.7e-3 against ± 0.005, symc R43 s501, slab 4×8×8; runs shorter than one mean life, R15 and R17
  among them, rest on a rate argument marked not proven); no published number changes. The lead recomputed the R11
  and R13 bounds (`python3 research/audit/gpu_pr20_lead_check.py`). Recorded in the notebook (2026-11-15) and as CLAIMS ZL2. Owed before any
  further GPU lifetime run: the guard described in `research/gpu/AGENT.md` (needs the GPU to test).
  (6) Fable, **reported 22:10 UTC, reviewed 22:30 UTC, recorded** (`research/constant/README.md`,
  `research/audit/REVIEW-constant.md`; notebook entry "is there one asymptotic cost per cell"; CLAIMS CN1): the
  data allow one asymptotic constant anywhere from about 0.207 to 0.219 and do not fix it; the analysis's "two
  families in tension" did not survive review (a single constant passes with a 1/A or saturating hull correction).
  The lead's image-sum conjecture is refuted as a law. The analyst applied the review's corrections (3fbd2a1; notebook addendum: readings
  with c ≤ 0.214 need a two-term hull correction, readings with c ≥ 0.2155 need a 1/s approach on periodic faces). The lead re-ran `fit.py` and
  checked the inputs (width slopes, hull local slopes). Its three proposed measurements: equilateral tori at constant
  shape (about 3 GPU-hours; to be asked of the GPU session once its forecasts are committed), hull faces of equal
  area and different rim, the width-6 slope. Original brief: is there one asymptotic constant? Joint analysis of every family of lifetimes
  (periodic by width, twisted, hull, symmetric), models stated before fitting, out-of-sample scores, a blind forecast
  for the GPU patch experiment -> `research/constant/`.
  **Dropped from the queue (01:05 UTC 2026-11-15):** the CPU run of the equilateral tori at A = 57 and 63 described
  next. The pairs experiment (4) shows irregular differences of 0.007–0.02 between tori of equal area and equal
  shortest loop at A ≤ 60, the size of the signal that run was to detect (+0.013), so it could not decide between
  the readings; the decisive point is A = 93 on the GPU. As queued before:
  Queued for when two cores are free (the pairs experiment or the thin line ends): the equilateral tori
  (1,7),(0,19) and (1,4),(0,21), A = 57 and 63, to ± 0.003 on the CPU. The analyst's forecasts for the whole family
  under three readings are committed (`research/constant/PREDICTIONS.md` part C, 6c21dbd); these two points are the
  part of that test a CPU can reach (massive reading: both about +0.013 above the 4×4–5×5 chord; flat: on it;
  rising: below). A = 93, the most decisive point, needs the GPU and the owner's word on the Modal budget.
  **Started 01:05 UTC 2026-11-15 (Fable):** a line on the symmetric collapse (PROGRAM M5: derive 1/6, the
  −0.196·√A term and the factor 1.5 between centres from the asymmetric law; forecasts first; CPU only) ->
  `research/theory/symmetric/`. **Reviewed 03:15 UTC and recorded** (`research/audit/REVIEW-symmetric.md`: own
  stepper on the unreduced system; the edge ladder and the centring pairs confirmed; "rim, not mirror" stands only
  in a weaker form, "bends" is open, the √A agreement is not a test; notebook entry "the symmetric collapse";
  CLAIMS S5–S9 and notes on S2, S3; essay paragraph in "Where I was wrong"; an Opus editor is applying eleven
  corrections to the write-up). Still owed: overview plate and draft section for this result. As first reported
  (02:50 UTC): no derivation of the O_h law. Proved: a symmetric state is gump on the
  orbit graph; inside a {111} face only diagonal mirrors exist; a coordinate mirror swaps two hull faces and fixes
  their shared rim row. Measured: the deficit is **not** a mirror-line term (a mirror or threefold axis on a rim-free
  slab face lengthens life); it sits on the rim, where edge-sharing faces die together (one, two, three edges in
  lockstep at A = 63: −2.18, −4.34, −6.47; inversion −0.056); rim cost 0.45–0.55 per period, which gives a √A
  coefficient of −0.19 to −0.22 without the fit; the rim term may bend, so −0.196·√A may not be asymptotic; the
  factor between centrings has a fixed part present with no symmetry and a growing part. 40 forecast statements scored, 25
  held. The lead re-ran `validate.py` (ALL OK) and `report.py` (table D reproduces; the asymmetric A = 63 value
  13.634 agrees with the known 13.632). **If this stands, the essay's and the notebook's "penalty along its mirror
  lines" is wrong and must be corrected** (essay section "Where I was wrong"; notebook entries of 2026-11-12).
  Owed after the review: notebook, CLAIMS (S rows qualified), essay correction, overview, draft. The 37 settled states of period 9–52 kept in
  `research/audit/shape3/zombie_states.txt` are identified (02:22 UTC; `research/clockwork/README.md`, "Found by
  accident"; notebook entry "what the unrecognised settled states are"; CLAIMS Z12, Z13; lead's check
  `python3 research/audit/clockwork_zombies_lead_check.py`): five new finite clocks, one a 4 × 13 compound of
  period 52; 21 wires and 2 sheets that exist only because a small torus lets a line close on itself.
  (5) GPU session, asked 21:22 UTC: empty patches on a face too large to die (12×12×8). **Pull request 18 arrived
  21:48 UTC** (head fcb3f39): the two-term fit gives c = 0.264 and fails (χ² 3,369/3), so the lead's forecast as
  stated is missed; cost per cell 0.42 → 0.32 over 12–60 cells, still falling; no hits above 75 cells. Lead's
  recomputation done (`research/audit/gpu_pr18_lead_check.py`: table reproduced; post hoc second differences give
  0.273, 0.252, 0.237, 0.2185 ± 0.008). Opus adversarial review running -> `research/audit/REVIEW-gpu-pr18.md`. Then:
  fixes by message, CI, merge (full sha), fetch main, notebook, CLAIMS. **The GPU session's Modal budget is nearly
  spent (about $25.80 of $30 this month): no further GPU request without asking the owner.**
  Reviewed 23:25 UTC (`research/audit/REVIEW-gpu-pr18.md`: merge after eight text fixes; the table is confirmed by an
  independent CPU stepper up to 4×4; the 4×5 rhombus is 1.9–2.6σ lower on the CPU, and the reviewer is lengthening
  that run; "well above the lifetime range" compared an incremental cost that includes perimeter). Fixes applied by the
  GPU session (de00831), read against the list by the lead, CI green, **merged 23:31 UTC (squash 5d62eae)**; main
  merged into the branch; notebook entry "empty patches on a face too large to die"; CLAIMS GP10. **The 4×5
  point is settled (05:15 UTC 2026-11-15):** the reviewer's CPU rerun at 0.9 of the GPU's exposure gives −23.412 ±
  0.049 against −23.318 ± 0.047 (1.4σ); the last cost per cell becomes 0.226 ± 0.006 with both combined, about 1σ
  above the lifetime range ("already inside it" withdrawn); notebook addendum of 2026-11-15, CLAIMS GP10 (now A to
  4×5), two sentences of `research/gpu/README.md` corrected by the lead. Owed: the overview's patch plate and
  "Open now" item, and the draft (§7.5), still carry the old figures.
  Owed for each when it reports: the lead's own check of one key number, an adversarial review (Opus) for (2) and (4),
  notebook, CLAIMS, STATUS. Usage timer every 60 minutes while Fable agents run.
  (ii) done: `README.md` (item 4 reworded; new items 8-10) and the web tour and
  face-table note now agree with today's entries (f4410be; web suite 79/79, check.sh 20/20; the lead read the diff).
  Left as they are: the "~10⁴¹" extrapolation (labelled as one), "twelve times" (lifetime) and "ten times" (first
  face) for side 16, which are different quantities. The audit's corrected wordings are in `path/claims.md` (a0508c8; one number
  in P's illustration stays in the journal as written, corrected in the audit). Owed: the same audit for counting and the theory push on the
  constant (Fable, after the owner's reset; Fable was 0.90 at 15:22). (b) the overview page is current to the entry "the shortest way round": refreshed
  twice today (9b5dc03, 010c908) and republished to the same private link (`LEAD.md`) at 14:59 UTC. Pull request 15 (the lead's) was merged at 15:01 UTC (merge commit dd66e9e); pull request 17 (census, audits, draft, prior art, the constant) was merged at 22:18 UTC (merge commit 47af1a6); pull request 19 (the constant, the second variable, lives that settle unrecognised) was merged at 00:59 UTC 2026-11-15 (merge commit 0e3b642); pull requests 18 and 20 were the GPU session's (empty patches; bounds on unrecognised settled replicas), both merged. Pull request 21 (the symmetric collapse corrected, the new clocks, the audit of unchecked rows, the GTX 1080 queue) was merged at 04:00 UTC 2026-11-15 (merge commit 0d47928); later work on the branch goes to a new pull request. **After the owner's Fable reset** (about 9am their time,
  probably 16:00 UTC; Fable was at 0.86 at 11:24, so nothing new on Fable before it): the fresh-reader audit of
  counting and path, and a new theory push on the sharpened problem (the 0.2 per cell from six layers over noise).
- **Swarm: closed 2026-11-14** (`research/theory/swarm/critic/board.md`, closing table at the top; notebook entry
  "the theory swarm is closed"). No proof of the area law and no derivation of the constant. Stands: a deterministic
  relative with an exponential law (audited; CLAIMS SW1); exact reductions and a conditional area law for gump
  (path's P̄ and Theorem Q on a measured hypothesis; one critic, no second reader); the fixed-age theory of soups
  (counting). Exam: five hold, four fail or missed, two undecided, three not run (C-E3, path E4, P-E4). **Owed, and
  worth Fable after the owner's reset:** a fresh-reader audit of counting's and path's proved claims; then, as a new
  effort, the sharpened problem (the constant from five or six layers over noise: transfer matrices at finite depth,
  the committor of the population table).
- **`research/theory/class.md`**: attacked 2026-11-14 (`research/audit/REVIEW-class.md`; notebook entry of that date).
  Its theorems stand; its first clause does not (sealing is a property of a half-space, not a direction), and the
  edge-neighbour rule the owner meant to write in 2012 (there called `face12e`; not gump) turned out to be a gump in a
  box, which class.md as written called unconfined. **Revised 2026-11-14** (commit 569be8d, an Opus successor; all
  twelve items of the review's §5.2 applied; every change listed in the file's last section; the lead read the new
  summary, Theorem A′ with its proof and the change list, and ran nothing). The class is now seven tagged clauses:
  confinement by sealed half-spaces, no finite sealed set, no armoured set, the two-sided drive (all proved; armour
  conditional), whole-wall death and hull lifetimes (measured), and one conjecture; the old fifth clause is withdrawn.
  Two tallies the reviser could not reconcile are flagged in its §10 (26/29 against 23/27 for b/K ≤ 3/8).
  **To do:** run what the repaired clause newly admits and nobody has run
  (kagome8 and hex9 at b = 4; whether bond10's b = 3 boxes ever die; kagome B2/S12 with transverse cuts censored);
  face12e with symmetric seeds and beyond 6³. The owner's quick-look branch `claude/edge-neighbour-tangent` stays
  unmerged; the audited face12e results live in `research/audit/class/` under that name.
- **`research/theory/exponent.md`**: written, reviewed (`research/audit/REVIEW-exponent.md`, 10:45 UTC) and in the
  notebook (2026-11-14, "where the exponent lives"; CLAIMS X1–X3). Stands: five or more layers of gump over coin flips
  reproduce a slab face's lifetime to 0.015 at A = 27–60 and 0.02 ± 0.04 at A = 75 (reviewer's own code), eight rows of the 2D rule likewise (lead's own
  code). Does not stand as written: the empty-window formula as more than a fit, "coincidence", the per-live-cell
  cost, the small-vessel inference. The review's thirteen corrections are applied (commit 0e8e5ec, an Opus editor; its §14 lists every change and two
  inconsistencies in the review itself). To do: update `research/theory/PROGRAM.md` (M1–M4: the problem is now a
  finite-depth probabilistic automaton) and `research/OPEN-PROBLEMS.md` items 3–4.
- **Class follow-up: done 2026-11-14** (`research/theory/class/followup/`; notebook entry of that date; CLAIMS K6–K8;
  the lead re-derived the symmetric face12e boxes). Half-space confinement holds out of sample; hex9 B456/S3456 is a
  new gump-type rule with a concave wall law; bond10's box walls hold each other up along the edges (boxes of 4³ live
  ≈ 10⁹ against 10³ forecast from the slab law); face12e with full cubic symmetry settles in tens of generations.
  **Folded into class.md** (second revision of 2026-11-14, commit 7d4cb8a, an Opus editor; the lead read the new
  clause 6; three small inconsistencies are listed in its last section, among them that the follow-up's and the
  lead's symmetric-box medians differ by one generation, probably a definition of "lifetime"). **Open question it
  raises:** an edge term for box walls (bond10 columns give 0.52–0.66 nats per edge cube; gump's octahedral rim is
  0.84 ± 0.04 nats at A = 108 with the pooled slab value).
- **GPU session:** pull request 12 reviewed 2026-11-14 (`research/audit/REVIEW-gpu-pr12.md`; notebook entry of that
  date). Stands: symmetric soups do not age at R = 43 (Weibull k = 1.02); cube-like seeds at vertex-centred R = 40 wait
  exponentially; rim-free slab faces are on the old line through A = 108, and an octahedral face there is 0.91 nats
  tougher. Does not stand: "the rise is a rim effect" and the slope 0.204 from 108 to 126 (the 6×7×8 run counts
  firewalls as peels; about a fifth of its deaths). The session made the five wording fixes (its commit 3cfab59; the
  lead read the diff) and **pull request 12 was merged 2026-11-14 (time of the merge commit: `git log -1 --format=%cI 07743dd`)**. It is now running the same slab with
  firewalls detected (`research/gpu/fwslab.py`; forecast and two validation targets committed first in
  `research/gpu/PREDICTIONS.md`: firewall-first share 10–30%, ln τ_face(126) = 26.30 ± 0.15). Expect a pull request;
  review it as before (does its validation at 3×6×8 and 4×7×8 reproduce `slab_fw.csv`?), re-derive one number, merge.
  At about 07:50 UTC the session was idle (its runs were due about 07:45); the lead messaged it: restart its branch from
  main, score the run against the forecast, data per death in `research/data/gpu_facelaw/`, censor every period,
  then a control at 6×6×8 with the firewall channel resolved. It cannot reply: look at its branch
  `claude/awesome-cray-boq9vz` and the pull request list from time to time.
  **Pull request 14 merged 2026-11-14, 09:50 UTC** (firewall-resolved slabs; review `research/audit/REVIEW-gpu-pr14.md`;
  notebook entry of that date; CLAIMS GP8): 6×7×8 face 26.405 ± 0.104 (all three forecasts hit), 6×6×8 22.568 ± 0.041,
  slope 108 → 126 0.215 ± 0.006, not decided between a rising cost per cell and a *width* effect (the review's post hoc
  fit with a short-side term). **Running at the GPU session (asked 09:40 UTC):** the pair 4×9×8 against 6×6×8 at
  A = 108 (a width effect predicts 0.23 ± 0.08 lower), and width families s = 3 … 6 at A ≤ 96 with ≥ 2,000 deaths
  each; forecasts first. Expect pull request 16 (15 is the lead's own, opened 09:57 UTC); review as before.
- **Exam (swarm): done 2026-11-14** (`swarm/exam/OUTCOMES.md`; notebook entry of that date; CLAIMS SW2–SW4). Hold (of the examiner's eight sampled entries):
  path E1 (notched edge 0.346), source S-E1 and S-E2 (faces over dice; six layers suffice for gump), counting C-E1
  (one mirror halves the price, 0.1026 per cell). Fail: counting C-E2, path E3. Undecided: P-E1 (0.512 ± 0.012 on its
  refutation line 0.51; needs about 3.5 core-hours more at L = 38), path E2. New entries filed by the solvers since
  and not yet run: C-E3, path E4, P-E4.
- **Prior art:** Tél–Lai 2008 and Bramson–Neuhauser 1994 are unread (publisher pages refuse agents); the owner was
  told they could fetch them. `PRIOR-ART.md`'s older sections still hold "snippet only" items the library now covers.
- Lineage study: replicate the weak "slow variable" (copies remember their source, ρ ≈ +0.2) on other sources.
- The web viewer still quotes the flat-face law exp(−0.09 + 0.209·A) (`web/src/layers.js`, `main.js`, `tour.js`):
  true for slab faces at the sizes measured; octahedral faces cost up to 0.221 per cell. Decide whether to say so.
- Full web test suite has not been re-run since the tour text edits of 2026-11-13 (tour tests pass).
- Put the 2D toy in the web viewer/tour if it becomes the paper's lead example.
- Papers (PROGRAM, "Writing it up"): not started; the owner decides venue, authorship and disclosure.
- Pages deployment still needs the owner: Settings → Pages → Source "GitHub Actions".
- Not yet answered by the owner (asked once, in passing): which 2D rule and neighbourhood they found years ago.

## The storyline so far
1. Birth cannot cross a `{111}` plane (T2) ⇒ finite seeds are trapped in octahedral hulls; no
   spaceships. Measured front speeds into vacuum: 0.177 cube/gen on {100}, 0.165 on {110},
   exactly 0 on {111} — the octahedron is the growth shape.
2. The lattice is an ABC stack of kagome layers; ≥3 layers are needed to sustain chaos.
3. The chaotic state is a genuine phase: bulk density **0.4155** (tori of any size), isotropic,
   correlation length ≈0.7 cube, damage spreads as a sphere at ≈0.85 cube/gen. Mean field
   alone gives a 4-cycle; a small neighbour–neighbour correlation stabilises it.
   **O_h-symmetric seeds are different**: cells on mirror planes are depleted (≈0.31), so
   symmetric octahedra run at ≈0.39. Every legacy cube run is of this kind.
4. Chaos is metastable and dies only by irreversible `{111}` events, each a rare, sudden,
   memoryless collapse whose cost is exponential in the number of cells that must die:
   - **a face layer goes extinct (peeling)** — mean wait τ_face ≈ exp(≈0.21·A)
     generations, A = sites in the outer layer, over six decades; not one line: the first fit
     −0.09 + 0.209·A mixes slab widths (within a width family 0.2072, and a narrower face dies sooner; CLAIMS F4, GP9),
     octahedral faces are 1.7–1.9× tougher at A = 45–84 and 0.84–0.91 nats at A = 108, with local slopes rising to
     0.221 (GP1, GP7), periodic faces carry a shape term that depends on how the face closes on itself (SH1–SH5),
     and symmetric faces follow their own law (S2)
     (`research/figures/peel_face_law.png`; independently re-checked by the lead,
     `research/experiments/face_endgame_check.py`: −ln h/A = 0.2183 at A = 45, engine only);
   - **an interior 3-layer firewall** — ≈0.12 per cell of the band (≈0.36 per unit of
     cross-section), so it wins only where a cross-section is much smaller than a face:
     thin slabs (crossover at thickness ≈ width), never octahedra;
   - the bulk without faces (whole torus) is effectively immortal above ≈600 cells.
   **Symmetry is fatal**: an O_h-symmetric state has one fundamental domain of independent
   chaos (regions die in lockstep), effective face area roughly A/6 to A/8 (the early fit A/7.7, CLAIMS S1, is superseded beyond A ≈ 460; see S2 below). The side-13 cube lasts ~10⁵
   generations because it is symmetric; the same hull filled asymmetrically would hold each
   face ~10⁴¹ (the face law extrapolated fivefold in area; not measured). The legacy cube lifetimes n = 11–15 fall at unremarkable quantiles of the law's
   prediction. **n = 16 was predicted at 2.4×10⁸ (90%: 3.9×10⁷–6.3×10⁸) and lived
   2,919,617,676** (first face 2.36×10⁹, second 5.2×10⁸; ends as 12 × S8b on the axes;
   `research/data/cube16_*`). What was wrong: the cost per site in a symmetric face rises with
   face size, so "A/7.7" under-predicts beyond its fitted range; cube-centred O_h faces follow
   ln τ ≈ 0.698 + (0.209/6)·A − 0.196·√A to A = 693 (`research/fluct/sym_fit.py`), and
   vertex-centred ones (even cubes) are ≈1.5× tougher (A = 408–630; 2.0 ± 0.4 at A = 693 for fresh soups only; `sym_fit.py` prints 2.39 when the cube's own copies are pooled in).
   **Face death is the stationary tail, measured to one cell** (`research/fluct/README.md`):
   ln P(n = k) is straight down to k = 1, the death rate is its next point (h ≈ 0.6·P(n = 1)),
   62% of deaths are from a single cell, the usual 3-cell ember is one kagome triangle;
   −ln h/A → 0.2077 ± 0.0014 + 0.55/A [retired 2026-11-13: the fit missed its own data; measured local
   slopes rise to 0.221 at A = 135, limit unknown]. Path-splitting (FFS) does not help: the plunge takes
   ~10 generations. Brute force on an O_h orbit-reduced stepper (`research/fluct/fl.c`) does.
5. Debris is built from a small fauna: cubes, kagome hexagons, vertex stars (a sealed
   12-cell universe), hinged period-2 flippers, and rare clockwork up to period 66.
   **Long periods are short loops closed by a symmetry of their own box** (period = twist ×
   loop, twist ∈ {2, 3, 4, 6}): P66.27a = 2 × 33 (mirror), C48.24a = 6 × 8 (a screw),
   C36.33a = 4 × 9. Twisted loops are a steady 3–8% at every loop length, so the twist
   multiplies rather than selects; the longest plain loop is 35. Compound objects (249 of
   9,700 in the box census) are non-communicating sub-clocks on one frame
   (`research/clockwork/README.md`; notebook 2026-11-13).
6. In rule space (960 rules, B ⊆ {4..7}, S ⊆ {2..7}) torus chaos is common, but long-lived
   *confined* chaos is not, and gump is a **minimal** member of that region: remove any one
   count from B45/S345 and lifetimes collapse; add S2 or S7 and they grow ≥29× (those medians sit at the 10⁵ cap).

## Most recent
- PR #1 merged to main (everything above). The lead measured the fluctuations of living faces
  (`research/experiments/face_fluct.py`): the face law's 0.209 looks like the value at zero of
  a size-independent large-deviation curve (≈0.20 by extrapolation) — notebook, last entry.

- Side 16 is finished (2026-11-13). Forecasts from perturbed copies of the running cube
  (`research/fluct/PREDICTIONS.md`): first peel hit (median 2.2×10⁹, actual 2.362×10⁹);
  second peel missed by the clone run (mean 7×10⁷ confirmed three ways, actual stay 5.2×10⁸)
  and caught at the 95th percentile by the fit-only forecast. Side 17 is forecast at a
  first-plateau mean of 2.6×10¹⁰ (not run).
- **Open question, not a finding:** side 16's largest plateaus ran 2.8, 7.4, 2.6 and 1.2 ensemble means (the 7.4 is against
  the pooled 7.1×10⁷, which includes the cube's own copies; against fresh soups alone, 8.6×10⁷, it is 6.1). The
  "over-dispersion, P ≈ 0.01" over cubes 13–16 (`research/experiments/cube_vs_ensemble.py`) is post hoc — it
  includes the side-16 plateaus that suggested it; sides 13–15 alone give P ≈ 0.18 (audit, finding 1). The
  proper test is on fresh lineages: `research/lineage/`, and the GPU session's experiment 1. Hull radius 42
  itself is an ordinary size (fresh soups: τ = 7.1×10⁸, 45 deaths).
- `research/fluct/qsd.py` is unreliable for symmetric soups below R = 30 (settled debris
  counted as a living face); use the engine there.
- Clockwork study done (2026-11-13): 94 new oscillators in `research/clockwork/objects/`
  (ids `C<period>.<minpop><letter>`, not merged into the atlas catalogue); 22 of them are
  compound. Open: periods beyond 66 via 4- or 6-fold boxes; anything that carries a signal.
- Open: the asymptotic symmetric slope (is it exactly 0.209/6?); whether the cost per site of asymmetric faces levels off (it rises past A = 84 on octahedral faces, to 0.221 at A = 135, CLAIMS GP1; on slabs width matters, GP9).

- 2026-11-13: prior-art survey and adversarial second pass (`research/PRIOR-ART.md`): no automaton on this
  lattice found, no lifetime-versus-symmetry result found; cite Eppstein (arXiv 0911.2890) for confinement.
  Open problems consolidated in `research/OPEN-PROBLEMS.md`. Theory programme started
  (`research/theory/PROGRAM.md`); first result, the threshold lemma: gump is a symmetric threshold automaton
  except at overcrowded cells (n ≥ 6), so all non-period-2 behaviour needs overcrowding.

## Ideas not yet started
- Web: a gallery of atlas objects; a guided tour of the storyline.
- A write-up for humans (and one for agents) once the peeling law is quantitative.
- Side 17 closed cube (forecast written down; days on the engine, or a single-state
  symmetry-reduced stepper — `fl.c` is fast only for 64 states at once).
- B45/S3457 ("super-gump": ~100× lifetime per radius step) and glassy B45/S3456 as rules worth their own look.
