# The 84-cell skin rows on a second program (nzd.c)

Subagent of the lead, 2026-12-02. Question: do the eight-face rows d = 4, 5, 6 at 84 cells (R = 13) of
`research/audit/REVIEW-blast-skin.md` §3 (one program, `blastskin/sk.c`) stand on an independent program?
Program used: the original authors' `research/blast/density/nzd.c` (commit 7c64966, unmodified), run as
`NZD_FULL=1 nzd 13 brute SEED GENS 0 d d BIAS` (N = depth ≥ d under every face, every cell of N a fresh coin each
generation; ln τ = nzd's `lntau_any8`, all eight faces counted). Configuration, biases and files: `blastskin84/README.md`.
The referee's `rd.c` cannot express column B (its region is fixed at depth ≥ 3 under the other seven faces) and was not used.
Errors are counting errors 1/√deaths, in quadrature with the control's.

## Validation [measured]

- `python3 research/audit/blastskin84/validate84.py 1200` (`validate84_out.txt`): coins off, nzd = `reference/oracle.py` on
  every cell at R = 13 for 1,200 generations (3 lanes), with face bookkeeping; a swapped neighbour fails at generation 1.
  N = {depth ≥ d under all eight faces}, 114 / 36 / 6 cells for d = 4 / 5 / 6; full replacement gives the bias (±1.1 σ),
  touches nothing outside N, successive draws independent, and stepping + coins = oracle outside N for 600 generations;
  coins read as bias + 0.02 fail (−23 σ).
- 63 cells (`r11.sh`): gump 13.6403 ± 0.0058 (review 13.6337 ± 0.0021, +1.1 σ); eight faces d = 3: Δ +0.3107 ± 0.0063
  (review +0.3181 ± 0.0047; row difference −1.0 σ); d = 4: Δ +0.0239 ± 0.0047 (review +0.0222 ± 0.0028; +0.4 σ).

## 84 cells [measured]

Chunks of 20 × 10⁶ generations (+ 200 warm-up), 512 hulls each; seeds 51001–51015 (d = 5), 61001–61017 (d = 6),
41001–41006 (d = 4), 73001–73006 (gump). `settled` = 0 in every chunk; chunk χ² in `blastskin84/table.txt`.

| row | deaths | ln τ (nzd) | Δ vs review anchor 18.1386 ± 0.0040 | Δ vs own nzd gump | review's ln τ | nzd − review |
|---|---:|---|---|---|---|---|
| gump | 6,570 | 18.1305 ± 0.0123 | −0.008 ± 0.013 | | 18.131 ± 0.010 | −0.0005 ± 0.016 (0.0 σ) |
| d = 4 | 6,144 | 18.1975 ± 0.0128 | **+0.059 ± 0.013** | +0.067 ± 0.018 | 18.195 ± 0.010 | +0.003 ± 0.016 (+0.2 σ) |
| d = 5 | 16,023 | 18.1553 ± 0.0079 | **+0.017 ± 0.009** | +0.025 ± 0.015 | 18.176 ± 0.010 | −0.021 ± 0.013 (−1.6 σ) |
| d = 6 | 18,280 | 18.1486 ± 0.0074 | **+0.010 ± 0.008** | +0.018 ± 0.014 | 18.168 ± 0.010 | −0.019 ± 0.012 (−1.6 σ) |

Pooled with the review's rows (inverse variance on ln τ), Δ against the anchor 18.1386 ± 0.0040:
d = 4 +0.057 ± 0.009 (6.5 errors); **d = 5 +0.025 ± 0.007 (3.3 errors); d = 6 +0.017 ± 0.007 (2.4 errors); d = 5 and 6
together +0.021 ± 0.006 (3.5 errors)**. nzd alone, d = 5 and 6 together: +0.013 ± 0.007 against the anchor (2.0 errors),
+0.021 ± 0.014 against its own gump rows. Against sk's own gump row (18.131 ± 0.010) instead: pooled d = 5 +0.032 ± 0.012,
d = 6 +0.025 ± 0.012.

## Reading

- d = 4 and gump are reproduced exactly (0.2 σ and 0.0 σ): at 84 cells four real layers under every face leave
  +0.06, on two programs. **That claim stands.**
- d = 5 and d = 6 come out lower on nzd than on sk, each by 1.6 σ (together about −2 σ: nzd d5+d6 18.1517 ± 0.0054 against
  sk's 18.1717 ± 0.0073). Not significant as a disagreement, but it pulls the excess down: the "3 to 4%" left by a fifth and
  a sixth layer becomes about 2% (pooled +0.025 and +0.017), and on nzd alone the d = 5 + 6 excess is 2.0 errors from zero.
- So: a nonzero excess beyond four layers survives pooling (3.5 errors for d = 5 and 6 together), but its size is about
  half the review's, and the second program by itself does not establish it. "Four layers are not a threshold" stands
  on the d = 4 row; "a fifth and a sixth still leave 3 to 4%" should read "about 2% (+0.021 ± 0.006 pooled, two programs;
  the second program alone +0.013 ± 0.007)".

## Not checked

- nzd's biases are by depth under face 0 only; the review's orbit biases were averaged per depth (spread ≤ 2·10⁻⁴ at
  d = 5, none at d = 6, ≤ 10⁻³ at d = 4); taken from the review's density measurement, not re-measured with nzd.
- Chunks are 20 M generations (the review's 60 M); lives are censored at chunk ends. The gump control on the same
  chunking agrees with sk to 0.0005, so no chunk-length bias is visible at ± 0.016, but it is not excluded below that.
- No bit-exact comparison of nzd and sk with coins on (different generators); no age-resolved hazard; the 63-cell d = 5
  row was not rerun.

## Reproduce

```
python3 research/audit/blastskin84/validate84.py 1200
sh research/audit/blastskin84/r11.sh
UNTIL=<epoch> sh research/audit/blastskin84/run.sh chunks B13_d5 5 5:0.41552,6:0.41547,7:0.41547,8:0.41552 51001 15 20000000
UNTIL=<epoch> sh research/audit/blastskin84/run.sh chunks B13_d6 6 0.41532 61001 17 20000000
sh research/audit/blastskin84/run.sh chunks B13_d4 4 4:0.41693,5:0.41604,6:0.41604,7:0.41604,8:0.41604,9:0.41693 41001 6 20000000
sh research/audit/blastskin84/run.sh chunks gump_R13 0 - 73001 6 20000000
python3 research/audit/blastskin84/collect.py
```
(each chunk ~9 core-minutes; d = 4 and gump were run alternately, one chunk each, on one core.)
