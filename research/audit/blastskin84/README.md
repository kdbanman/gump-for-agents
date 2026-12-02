# blastskin84: the 84-cell skin rows on a second program

Replication of the eight-face skin rows of `research/audit/REVIEW-blast-skin.md` (section 3) at R = 13 with the
original authors' program, `research/blast/density/nzd.c` (commit 7c64966, **unmodified**; built here into
`research/scratch/skin84/nzd`). Report: `research/audit/REVIEW-skin-84.md`.

## The configuration in nzd.c

`NZD_FULL=1 nzd 13 brute SEED GENS 0 d d BIAS`: M = 0, DW = DO = d, so N = the cells at depth ≥ d under each of the
eight faces (114 / 36 / 6 cells for d = 4 / 5 / 6), every cell of N a fresh coin each generation (16-bit threshold
round(p·2¹⁶), second splitmix stream hashed from the seed). Life protocol: 512 hulls, soup 0.35, 200 warm-up
generations, a life ends when any face is empty; `lntau_any8` = ln(8 · exposure / lives ended): all eight faces counted.
nzd's coin bias is indexed by depth under face 0 only, so the review's orbit biases (`--key orbit`, from
`research/audit/blastskin/rows.txt`) were averaged over the cells of N at each depth under face 0 (they differ by
≤ 2·10⁻⁴ within a depth at d = 5, are one value at d = 6, ≤ 10⁻³ at d = 4):

- d = 4: `4:0.41693,5:0.41604,6:0.41604,7:0.41604,8:0.41604,9:0.41693`
- d = 5: `5:0.41552,6:0.41547,7:0.41547,8:0.41552`
- d = 6: `0.41532`
- 63 cells, d = 3: `3:0.41490,4:0.41655,5:0.41564,6:0.41564,7:0.41655,8:0.41490`; d = 4: `4:0.41717,5:0.41630,6:0.41630,7:0.41717`
  (the authors' own skinB_d4 biases, 4:0.4171,5:0.4163,6:0.4164,7:0.4172, to 10⁻⁴).

The referee's `research/blast/ref-density/rd.c` cannot express this: its noise region is fixed at depth ≥ 3 under the
seven other faces (column A only), so it was not used.

## Files

- `validate84.py` — nzd (via `-DLIB`) against `reference/oracle.py` at R = 13; output `validate84_out.txt`.
- `run.sh` — `chunks TAG D BIAS SEED0 NCHUNK GENS`: 84-cell chunks, one line per chunk into `rows.txt`.
- `r11.sh` — the 63-cell checks (gump, d = 3, d = 4).
- `collect.py` — pools the chunks of a tag and prints the table.
- `rows.txt` — `TAG D BIAS SEED GENS <nzd BRUTE line>`, one line per finished chunk.
