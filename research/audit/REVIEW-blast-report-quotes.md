# Does the REPORT entry "The blast of 2026-12-02" quote its sources correctly? (clerical audit, 2026-12-02)

Object: `research/blast/REPORT.md` at HEAD of 2026-12-02 ~23:10 UTC, entry "## The blast of 2026-12-02",
**lines 1098–1440** (the end of the file; the entry includes its addendum of the last referees' verdicts, the
tables "What was claimed during the day and withdrawn", "A correction to the entry of 2026-11-24", "What was not
reached", "What was not checked" and "The check, run for this entry"). Every line of that range was read.

Method: for each number, error bar, count, ratio, range or referee verdict, the cited source (README, PROOF, SWEEP,
REVIEW, data file) was grepped and the surrounding lines read. Nothing was re-run or re-measured. Where two versions of
a review exist, the committed final version (`git log` of the file) is the reference; an earlier version is named
when the report quotes it. A "statement" is one quoted value (a value with its error counts once) or one attribution.

## Counts

| section (lines) | checked | match | rounded | differs | not found in cited source | command, output not kept |
|---|---|---|---|---|---|---|
| What was asked (1098–1118) | 8 | 7 | | | 1 | |
| Proofs and Lean, incl. the row-lifetime theorems (1120–1186) | 62 | 60 | 1 | 1 | | |
| How a face dies (1187–1236) | 76 | 73 | 1 | 1 | 1 | |
| How deep the skin must be (1237–1262) | 44 | 44 | | | | |
| The constant (1263–1293) | 40 | 38 | 1 | 1 (stale) | | |
| The tube's sweep price (1295–1306) | 22 | 22 | | | | |
| Addendum: the last referees' verdicts (1314–1331) | 32 | 31 | | 1 | | |
| What was claimed and withdrawn (1333–1359) | 55 | 54 | | 1 | | |
| Correction to the 2026-11-24 entry (1361–1380) | 16 | 16 | | | | |
| What was not reached / not checked (1382–1429) | 30 | 26 | 1 | 3 (1 + 2 stale) | | |
| The check, run for this entry (1431–1440) | 18 | 1 | | | | 17 |
| **total** | **403** | **372** | **4** | **8** | **2** | **17** |

Counts are a hand tally; ± a few in the "match" column depending on how compound statements are split.

## Every statement that is not a clean match

| line | statement in REPORT | cited source | what the source says | outcome |
|---|---|---|---|---|
| 1227–1229 | literal floor ("everything under four real layers", 312 cells at 45): "the floor has a leverage of **2–4 nats**" | `ref-price/REVIEW.md` (final, commit 5575d4f) | "The floor's leverage, read literally, is **0.8 (coins 0.8) to 3–4.6 (dead)** nats at 45 cells"; summary and verdict: "0.8–4.6 nats" (REVIEW lines 33, 290, 296). "2–4 nats" is the wording of earlier versions (ac4a8b7, a896a78), replaced in 20077cf. The entry's own addendum (line 1328) has "0.8 to 4.6". | **differs** (quotes a superseded version; internally inconsistent with line 1328) |
| 1357 (withdrawn table, row "The floor under four real layers…") | "the leverage is 2–4 nats at 45 cells" | `ref-price`, B | as above: 0.8–4.6 | **differs** (same as above) |
| 1225–1226 | "the extreme cores cost **0.23–0.28** at 63 cells" | `ffs2/README.md` A7, `ffs2/data/is/leverage.sum` | A7's text says 0.23–0.28; A7's own table gives dead 13.382 ± 0.046 and full 13.377 ± 0.046 against gump 13.649–13.659, i.e. 0.27–0.28. (The other codes: `ref-price` 13.337 / 13.309, i.e. 0.31 / 0.34; the lead's `REVIEW-blast-facedeath.md` 0.32–0.34.) | **rounded (looser)**: the known point is **confirmed** — the entry quotes the text's pair, the looser of the two pairs `ffs2` itself gives |
| 1226 | "coins at 0.02 cost 0.48 at 84 (`rs 9 run 4700 200000 1 4 "*:b" -`, `ffs2/data/is/leverage.sum`)" | the cited command and file | `leverage.sum` holds 45- and 63-cell rows only (no 84-cell line); the cited command is the 45-cell run. 0.48 (17.660 ± 0.058 against 18.141) is in A7's text and `ffs2/data/rows/r84_d4_b002.sum` (RESTART, not brute force) | **not found in the cited source** (value correct, pointer wrong) |
| 1271 | V = 0.2110 ± 0.0007 "reproduced exactly by the referee's code on the agent's rows (… its own 84-cell law pending)" | `ref-price/REVIEW.md` A2 | final review: own five seeds **0.2130 ± 0.0007, +2.0σ** (eight seeds 0.2121 ± 0.0005) | **differs (stale)**; superseded by the entry's own addendum (line 1318), which quotes it correctly |
| 1279–1281 | referee's summary: rule P "gives gump's slope to **0.003** and its level 0.13–0.25 low; it beats the trivial extrapolations only at 45 → 63" | `ref-price` A3 verdict | "gives gump's slope to **0.002–0.004** from 63 cells on and its level 0.13–0.25 low; no better than continuing the previous step's slope" | **rounded** (0.002–0.004 → 0.003; the second clause a fair paraphrase of the table at REVIEW line 143–145) |
| 1150 | at gump's densities "these rows ln τ = 0.42 and 0.49" | `b2free/README.md` claim 6 | 0.423 and 0.495 (README line 34; line 81 of the same README itself writes "0.42 and 0.49") | **rounded** (0.495 truncated to 0.49) |
| 1162–1163 | "Monte Carlo lower bounds … 0.1225 ± 0.0073 at u = 12, 0.069 at u = 14 **with the 12-cell players** (`blockmc2.py`)" | `b2tube/PROOF2.md` §4 (lines 284–298), `PROOF.md` §6 table | 0.1225 ± 0.0073 is against the **one-sided optimal players of the 18-cell game** (`train18.py`; `data/mc_u12_tr18.txt`); with the 12-cell players u = 12 gives 0.103 ± 0.007. 0.069 (u = 14) is with the 12-cell players. | **differs** (the qualifier fits only the second number; read naturally it mislabels the first) |
| 1104–1105 | the brief "quotes the owner's word of **2026-11-18**: 'I want us to be _ambitious_…'" | `BRIEF-2026-12-02.md` lines 8–11 | the quote is there, introduced as "And earlier:"; no date in the brief | **not found in cited source** (the date; the words match) |
| 1327 (addendum, `ref-price` final) | `ffs2`'s dead-floor chain is chaotic "**(no settled lanes)**" | `ref-price` B | "2 of 105,767 lives at 45 cells were caught in a cycle of period ≤ 256 … 0 of 10,643" with the tight guard; at 63 cells "no lane caught in a cycle" | **differs** (minor: 2 of 105,767 at 45 cells, none at 63) |
| 1424 | `ref-price`'s "own 63-cell gump runs sit **2.9σ** above the anchor" | `ref-price/REVIEW.md` "Not checked" | final: "13.650 ± 0.006, **2.6 σ** above the anchor 13.633 ± 0.001"; 2.9σ is in early versions only (2e8a03c … aeee2ba). The entry's addendum (line 1330) has 2.6σ. | **differs** (stale; internally inconsistent with line 1330) |
| 1422–1423 | "`ref-price` left runs pending (its own 84-cell law, the 63-cell dead core, the 108-cell law)" | `ref-price/REVIEW.md` final | the 84-cell law is measured (0.2130 ± 0.0007, five seeds) and the 63-cell dead core too (13.337 ± 0.017; full 13.309 ± 0.028); the 108-cell law remains unchecked ("Not checked") | **differs (stale)**: two of the three "pending" runs are in the final review |
| 1408–1414 | `ref-rowlife`'s repairs D1–D3 and two rows of `statements_skin.json` "were not made / not corrected by the time of this entry" | `lean/statements_rowlife.json`, `statements_skin.json` | both files now carry the corrections ("Same statement for rational densities only", the held-dead wall, "Lean does not state E T = ∞", "called \"upstream\" in the notes, though none … leads into the class") | **differs (stale)**; superseded by the addendum's line 1332 ("The rows were corrected the same day"), which matches the files |

Not counted as defects but worth a successor's note:
- Line 1295–1298, "close, but **4.5σ** apart": matches `b2drift/README.md` line 28 (cited as README "Second task"); `SWEEP.md` §7.7 calls the same gap "(4σ)". Both are the author's.
- Line 1223–1224, "ln τ moves by at most **0.13** at 45 cells": matches `ffs2` A7's text. A7's own table spans 9.688 (b = 10⁻⁴) to 9.838 (b = 0.3), 0.150, more than 0.13; the 0.13 is the distance of the lowest row from gump's ≈ 9.82. The REPORT quotes the source correctly; the source's sentence is loose.
- Line 1386, splitting "gains a factor 0.4 to 8": `ffs/README.md` line 85 gives 0.4, 3.4, 8.4 at 45, 63, 84 cells (counted as rounded in the "not reached" row of the count).

## The two known points

1. "0.23–0.28 for the extreme cores at 63 cells is the looser of two pairs its own sources give": **confirmed**.
   `ffs2` A7's text gives 0.23–0.28; its table gives 0.27–0.28 (dead 13.382, full 13.377 against 13.649–13.659).
   Both tighter codes put it at 0.31–0.34 (`ref-price`, the lead's facedeath review).
2. "Sweep exponent 0.1956 ± 0.0014 is correctly quoted from SWEEP.md": **confirmed** (`b2drift/SWEEP.md` line 289,
   "κ_R = 1.174 ± 0.008 per unit of s = 0.1956 ± 0.0014 per cell", over 18–48 cells, 14 runs, table line 385).

## Clean sections (every statement checked matches its source)

- How deep the skin must be (1237–1262): all 44, against `ffs2` README (A9 table, lines 355–375, 461), `ffs` "In
  brief" item 7, `ref-four/REVIEW.md` items 1–6 and `data/scale_final.txt`, `four/README.md`, `ffsw/README.md`
  Result 2.
- The tube's sweep price (1295–1306): all 22, against `b2drift/SWEEP.md` §7 and README.
- The correction to the entry of 2026-11-24 (1361–1380): all 16, against `ref-skin/REVIEW.md` D6.
- Attributions: every "reproduced", "corrected", "confirmed", "found correct", "no counterexample", "no theorem
  broken" checked in `ref-price`, `ref-four`, `ref-b2`, `ref-skin`, `ref-rowlife` reviews is supported by the review's
  verdict table (`ref-rowlife` does not use the words "not broken"; every group of its verdict table reads "holds").

## Not audited

- "The check, run for this entry" (1431–1440): timings (60 s, 330 s, 183 s, 73 s, 44 s, 380 s), module counts
  (57, 124), theorem counts (214, 437, 120), `STATEMENTS.md` 381 rows, 1,307 catalogue objects: the source is a
  command run by the integrator and no log is kept in the tree; only "77 from AxiomsRowLife" was confirmed (in
  `ref-rowlife/REVIEW.md`).
- The archive map paragraph (1308–1312) has no numbers; not audited beyond reading.
- Numbers were checked against the READMEs and reviews the entry names, not against the raw data files behind them,
  except where the entry itself names a data file (`leverage.sum`, `scale_final.txt`); no command was re-run.
- The science (whether the sources are right) was not judged; the lead's facedeath, sweep and rowproof reviews were
  used only to locate overlaps.
