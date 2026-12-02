# ref-skin forecasts (written before the run; scored below it)

## 1. 2026-12-02, committed 06:15:34 UTC (5e28bc4) before any run: the lifetime of `ofHull 9 4` (the Lean hull skin, 45-cell face) against gump

The Lean skin `ofHull 9 4` (four real layers under the face x+y+z = 9, every hull cell at depth 4 and 5 a fresh coin
of bias 0.42, no other face; "chain C") differs from the measured column A (depth >= 4 under the watched face AND >= 3
under the other faces; +0.004 +- 0.007 against gump's 9.8177 +- 0.0036) at the rim (REVIEW.md, D1). Protocol of
`density/slab.c`/`nz.c`: soup 0.35 on the real cells, 200 generations of ageing, tau = exposure / deaths of the face.

- F1: ln tau(C, d = 4) within +-0.05 of 9.818: **60%**; within +-0.15: **85%**.
- F2: at least one of 2048 lanes is frozen (face alive, real state unchanged for the last 1,000 generations) at the
  end of the run: **25%**.

## 2. 2026-12-02, written before the d = 3 run (d = 4 running, not looked at)

- F3: ln tau(C, d = 3) − 9.818 lies in [+0.10, +0.30] (column A: +0.169 +- 0.008): **55%**; it exceeds +0.30: **25%**.

## Scores

- F1 (06:24 UTC, `clife.py run 9 4 120000 11`, `clife_R9d4.out`): ln tau(C, d = 4) = 9.7971 +- 0.0100, i.e. −0.021 +-
  0.011 from gump's 9.8177: **inside +-0.05 (60%): true; inside +-0.15 (85%): true.**
- F2: one lane of 2048 unchanged for the last 1,000 generations and alive for all 120,000 (a frozen face): **true**
  (forecast 25%).
- F3 (06:31 UTC, `clife.py run 9 3 120000 12`, `clife_R9d3.out`): ln tau(C, d = 3) = 10.5875 +- 0.0094, i.e. +0.770
  from gump, +0.60 from column A's d = 3 (+0.169): **"in [+0.10, +0.30]" (55%): false; "above +0.30" (25%): true.**

## 3. 2026-12-02 06:32 UTC, before the d = 2 run

- F4: ln tau(C, d = 2) − 9.818 > +1.0 (column A at d = 2: +0.342): **55%**; > +0.6: **80%**.
- F4 (06:37 UTC, `clife.py run 9 2 120000 13`, `clife_R9d2.out`): ln tau(C, d = 2) = 10.0262 +- 0.0105, i.e. +0.208
  from gump (column A at d = 2: +0.342): **"> +1.0" (55%): false; "> +0.6" (80%): false.** C is not monotone in d.
- d = 3 repeated with another seed (`clife.py run 9 3 120000 14`, `clife_R9d3_s14.out`): 10.5816 +- 0.0137; no lane
  periodic over its last 64 generations; 277 of 2,048 lanes older than 2 tau (e^-2 of 2,048 = 277): exponential lives,
  no debris.

## 4. 2026-12-02 06:44 UTC, before the d = 1 run

- F5: ln tau(C, d = 1) − 9.818 > +0.5 (column A at d = 1: +0.564; B: +2.338): **55%**.
- F5 (06:49 UTC, `clife.py run 9 1 120000 15`, `clife_R9d1.out`): ln tau(C, d = 1) = 9.0293 +- 0.0042, i.e. −0.789
  from gump (A: +0.564, B: +2.338): **"> +0.5" (55%): false.** Wrong in sign.

## 5. 2026-12-02 07:10 UTC, before the 63-cell runs (`clife.py run 11 4 85000 SEED`, two seeds)

- F6: ln tau(C, R = 11, d = 4) within +-0.10 of gump's 13.633 (column A: +0.016 +- 0.012): **70%**.
- F6 (07:27 UTC; run length changed from 90,000 to 85,000 generations before either run, to stay under ten minutes):
  seeds 21 and 22 (`clife_R11d4_s21.out`, `_s22.out`): 13.5879 (218 deaths) and 13.7685 (182); pooled exposure
  347,260,786 over 400 deaths: ln tau = 13.674 +- 0.050 (Poisson), +0.041 +- 0.050 from gump's 13.633:
  **within +-0.10 (70%): true.**

## 6. 2026-12-02 07:38 UTC, before the wrapped-face run (`tlife.py run 1 4 15 4 120000 31 0.3779 0.3728`)

The Lean wrapped skin `ofTorus 1 4 15 4` with the slab rows' coin biases (layers 4, 5: 0.3779, 0.3728) should be the
chain of `density/README.md`'s wrapped-face row "45 cells, L = 4: +0.003 +- 0.005" over gump's 9.3524 +- 0.0024.
- F7: ln tau within +-0.03 of 9.355: **85%**.
- F7 (07:41 UTC, `tlife_1415_4.out`): ln tau = 9.3229 +- 0.0077 (21,535 deaths) against the slab row's 9.3554 +-
  0.0048 (`density/data/slab/slab_skin45_L4_s7404.txt`): −0.032 +- 0.009, **within +-0.03: false** (3.6 sigma). The
  geometry is the same (`slab_iso.py`: every neighbour list of the 180 real cells of `ofTorus 1 4 15 4` equals the slab's
  under the map, and 252 of 1 4 21), so the difference is in the protocol or chance; a second seed follows.
- Second seed (`tlife_1415_4_s32.out`): 9.3218; pooled with seed 31: 9.3224 +- 0.0048. Cause found: `slab.c` run
  as the row's own command reproduces it bit for bit (9.3554, 43,525 deaths) and, instrumented (`slab_diag.py`), has
  22 of 512 lanes settled (layers 0-3 unchanged for >= 4,096 generations) at the end and 1.156e7 of 5.032e8 exposure
  counted while settled; without it ln tau = 9.3322. slab.c has no guard against frozen lanes.

## 7. 2026-12-02 08:02 UTC, before re-running the other wrapped-face rows with the instrumented copy

- F8: the 45-cell gump row (`slab_gump45_s7002`, L = 8) has at least one settled lane at its end: **55%**.
- F9: with settled exposure removed from both, the 45-cell L = 4 row's Delta ln tau stays within +-0.03 of the
  reported +0.003: **50%**.
- F10: the 63-cell L = 4 and L = 5 rows have settled lanes at their end: **70%**.
- Scores (08:22 UTC; `slab_rows.sh 45`, `63a`, `63b`, `63c`; `slab_diag_*.txt`; every row reproduced bit for bit):
  45 cells: gump s7002 75 lanes settled, exposure 7.5% settled, 9.3508 -> 9.2724; gump s7003 84, 9.3448 -> 9.2626;
  L = 3: 0 settled; L = 4: 22, 9.3554 -> 9.3322; L = 5: 49, 9.3366 -> 9.2877. 63 cells: gump s7001, L = 4, L = 5: 0.
  **F8 (>= 1 settled in the 45-cell gump row, 55%): true. F9 (corrected Delta(L = 4) within +-0.03 of +0.003, 50%):
  false (+0.065 with both corrected; −0.020 with only the skin row corrected). F10 (63-cell L = 4, 5 settled, 70%):
  false.**

## 8. 2026-12-02 08:31 UTC, before `tlife.py run 1 4 15 3 120000 33 0.3781 0.3779`

L = 3 cannot freeze (the slab row has no settled lane), so this is a clean test that the Lean wrapped skin is the
measured chain: the row `slab_skin45_L3_s7403` gives 9.5026 +- 0.0052.
- F11: ln tau(`ofTorus 1 4 15 3`) within +-0.025 of 9.5026: **85%**.
- F11 (08:40 UTC, `tlife_1415_3.out`): ln tau = 9.5035 +- 0.0074 (18,029 deaths) against the row's 9.5026 +- 0.0052:
  **within +-0.025: true** (+0.001).
