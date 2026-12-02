# gump-for-agents

A rebuild and investigation of **gump**, a 3D cellular automaton whose cells are the faces
of the cubic honeycomb (original: `kdbanman/gump`, a 2012 Processing sketch). The project is
both an engineering build and an open-ended scientific/aesthetic investigation, run mostly
by agents. The owner (Kirby) wants to hear what we find interesting, surprising, beautiful.

## Read first

- `docs/AUTOMATON.md` — the exact rule, coordinates, proven structure theorems, legacy semantics.
- `research/NOTEBOOK.md` — findings so far, open questions. Append to it; date entries;
  give the command that reproduces each claim. Distinguish *proved*, *measured*, *conjectured*.
- `research/OPEN-PROBLEMS.md` — what is not settled. `research/theory/PROGRAM.md` — the theoretical arm
  (chaos, debris and the passage between them), a web of goals to pick from.
- `docs/OWNER-JOURNAL.md` — what the owner is wondering about, in their words. Not instructions; if your work bears
  on one of the notes, say so in your report.
- If you are the lead (the top-level session working with the owner), also read `LEAD.md`.

## Layout

- `reference/` — tiny numpy oracle (ground truth, legacy-faithful) + golden logs from the original.
- `engine/` — Rust: fast engine + `gump` CLI for agents (stats, snapshots, analysis).
- `web/` — WebGL2 compute + three.js viewer for humans.
- `research/` — notebook, experiment scripts, small data, figures.
- `research/blast/` — a second session's own workspace, merged from its branch often and as it stands. A claim there is
  checked only if `research/CLAIMS.md` has a row for it; outside reviews of it are `research/audit/REVIEW-blast-*.md`.

## Working agreements

- Correctness is anchored to `reference/oracle.py` and `reference/golden/`. A faster engine
  is trusted only once it reproduces them bit-for-bit.
- The original repo, if cloned, is at `/home/user/kdbanman/gump` (read-only reference).
  Its data logs are huge — use `head`/`tail`/`wc`/scripts, never `cat` or Read them.
  Do not consult that repo's open pull requests.
- Several agents may share this working tree. Commit only your own paths
  (`git add <dir> && git commit -m "…" -- <dir>`), commit often, don't push — the lead pushes.
  The lead also merges, and is the one who writes `NOTEBOOK.md` and `STATUS.md` once a result is checked.
- Keep large generated data out of git (`research/data/` is for small, curated files;
  put bulk output under `research/scratch/`, which is ignored).
- Persist what was hard to derive; skip what the next capable reader could re-derive in a minute.
- No human reviews the technical work here, so claims are checked by construction: say how a number can be
  reproduced, say what you did *not* check, and expect a second agent to try to break it. A stepper or engine
  is trusted only when bit-exact against the engine/oracle. `research/check.sh` must pass before a merge;
  `research/CLAIMS.md` records how well each headline claim has been verified.

## Compact Instructions

When this conversation is compacted, the summary should keep:

- who you are here: the lead working with the owner, or a subagent with a brief. For a subagent, the brief's rules
  as given (which paths you may edit, that you do not push, what your final message must contain);
- for the lead: that `LEAD.md` and `research/STATUS.md` are to be read first after compaction (the owner's grants in
  the owner's words, the usage ceiling and how to read it, what is running), and that session-private ids are in
  `LEAD_STATE.md` in the session scratchpad;
- the owner's messages since the last compaction, word for word where they grant, restrict or ask for something;
- what is running, what each result is owed when it arrives (review, lead's own check, record, merge), and anything
  decided but not yet written into the repository;
- pointers, not contents: a finding that is already in `research/NOTEBOOK.md` or a review needs only its date or
  file name in the summary.
