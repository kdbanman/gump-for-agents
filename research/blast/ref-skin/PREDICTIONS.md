# ref-skin forecasts (written before the run; scored below it)

## 1. 2026-12-02 06:22 UTC: the lifetime of `ofHull 9 4` (the Lean hull skin, 45-cell face) against gump

The Lean skin `ofHull 9 4` (four real layers under the face x+y+z = 9, every hull cell at depth 4 and 5 a fresh coin
of bias 0.42, no other face; "chain C") differs from the measured column A (depth >= 4 under the watched face AND >= 3
under the other faces; +0.004 +- 0.007 against gump's 9.8177 +- 0.0036) at the rim (REVIEW.md, D1). Protocol of
`density/slab.c`/`nz.c`: soup 0.35 on the real cells, 200 generations of ageing, tau = exposure / deaths of the face.

- F1: ln tau(C, d = 4) within +-0.05 of 9.818: **60%**; within +-0.15: **85%**.
- F2: at least one of 2048 lanes is frozen (face alive, real state unchanged for the last 1,000 generations) at the
  end of the run: **25%**.
