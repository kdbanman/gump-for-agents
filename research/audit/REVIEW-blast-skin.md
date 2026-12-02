# Review of "the skin" (blast branch at 2acf2af): is a face with four real layers over a memoryless bath gump's face?

Reviewer: a subagent of the lead, 2026-12-02 (04:15 to 08:10 UTC). Subject: `research/blast/density/README.md` (third
task, section 2 and the wrapped face of section 4), `research/blast/REPORT.md` ("The last-day blast"), and the
referee's `research/blast/ref-density/REVIEW.md` ("Second review"), read in the read-only checkout
`research/scratch/blast-wt3`. Everything below was computed with this directory's own chain,
`research/audit/blastskin/sk.c`, written from the README's prose and `docs/AUTOMATON.md` before `nzd.c` or `rd.c` was
opened (afterwards only the header comment of `nzd.c` and `slab.c` were read, for the definition of P₁ and for the
wrapped face's life protocol). The bit-sliced rule is the lead's (`research/audit/blast/fd.c`).

**PENDING: this file is being written while the 84-cell rows run; the numbers marked (running) are filled in last.**

## In brief

| claim (theirs) | here | verdict |
|---|---|---|
| see the sections below | | |

## Reproduce

```sh
sh research/audit/blastskin/run.sh check            # validate.py: 2 minutes, ends VALIDATION PASSED
python3 research/audit/blastskin/validate.py darts  # the darts mode; validate.py slab: the wrapped faces
sh research/audit/blastskin/run.sh table            # every number below, from rows.txt (one line per run)
sh research/audit/blastskin/run.sh all              # every row as it was run (tag, vessel, region, seed, generations)
```
