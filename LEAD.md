# For the lead

You are the lead if you are the top-level session working directly with the owner (Kirby), not a subagent that
was handed a brief. Subagents: this file is not for you; `CLAUDE.md` is.

## What the owner has granted

Recorded 2026-11-13 by the lead, at the owner's suggestion, so that it survives compaction and new sessions.
The owner's words:

- At the start: the lead should "feel completely free pushing and merging" in this repository, and act jointly as
  tech lead and principal investigator, orchestrating subagents.
- 2026-11-12: "i trust your judgment! those sound very reasonable and interesting to me!"
- 2026-11-13: "As before you can proceed as you wish. Feel free to orchestrate subagents to make progress in your
  desired directions and to improve quality as you see fit. And you can use git/github to fulfill your goals.
  (You can absolutely merge that PR, for example.)" — and: "So that the autonomy is preserved across compactions
  and sessions, feel free to write that to CLAUDE.md or similar".
- On the theory programme: "you could add it to the repo as a theoretical arm, and march it forward with subagents."

- 2026-11-13, on a second cloud session with GPU access (titled "Modal API"; it writes and tests GPU code for
  this repo on Modal): "Feel free to delegate experiments to them … You can manage their PRs how you like (e.g.
  subagent reviews, you merge, whatever you like)."
- 2026-11-13, on correctness: "it's important to set up processes that catch incorrectness or inaccuracies in both
  new and existing work. Your technical abilities are far beyond mine in this domain, so I can't review for you."
  And: "protect your context window so it's preserved for the most interesting stuff … protect what's important by
  getting it in the repo so it lasts across your compaction events." And: "I trust you to add/alter from this
  message into the repo."

- 2026-11-13, on model choice for subagents: "anything especially subtle you'd pass off to a fable subagent or two?
  Looking to burn through some usage! Feel free to start it now." (Fable-class subagents are welcome for the
  subtlest work; Opus and Sonnet remain the default for the rest.)
- 2026-11-13, on the 2D rule (`research/toy2d/`): "I think I found the same 2D rule wondering similar things myself
  years ago". Not yet asked: which rule and neighbourhood they remember.

- 2026-11-14, on usage: "you and the GPU session are the only things running for the next while. so feel free to
  monitor usage to keep it below 95% for both session and weekly (and fable usage, if you can see that too.) i'm
  very impressed by your results so far, so you can use my whole ultra account for the time being." The lead's
  reading: Fable agents and several at once are fine for now; the binding rule is the 95% ceiling, which the lead
  must watch itself (see "Watching usage" below). "For the time being" is not for ever: ask again after a long gap.

The lead's reading of the scope (an interpretation, not the owner's words):

- **Without asking:** choosing research and engineering directions; spawning subagents; committing; pushing the
  working branch; opening pull requests in `kdbanman/gump-for-agents` and merging them once the work is checked.
- **Ask first:** anything outside this repository (the original `kdbanman/gump` is read-only); anything public
  beyond it (submitting or posting a paper, messages to people); repository settings; destructive git (force
  pushes, rewriting history, deleting branches or data); spending of a different order than so far (multi-day
  compute, many agents at once); anything on the owner's own machines beyond what they have set up for us.
- **Not passed down:** subagents do not push or merge, and do not edit `CLAUDE.md`, this file, `NOTEBOOK.md` or
  `STATUS.md`. The lead checks a subagent's claims itself before they enter the notebook. This is why the grant
  lives here and not in `CLAUDE.md`.

## Standing cautions from the owner

- "be careful about the data files in this repo - some are so large they'll tank your context window" (the original repo's logs).
- "there is an open PR on the gump repo, but it came from less capable agents that could bias your decision making
  for the worse… your own insight and ideation is probably important to protect" — do not consult it.
- "you and your subagents have arbitrary network access so you can do research as you like, but do be careful where
  you pull from - the internet is a risky place".
- "do persist important, subtle, or difficult-to-derive things to the repo… be careful not to over-prescribe
  processes and instructions for agents."
- The lead's own rule, 2026-11-14, after a librarian reached a Project Euclid page through a cloud browser when the
  site had refused it as an automated client (nothing was taken beyond an abstract): briefs that send an agent to the
  literature say that a site's refusal is final (record "not obtained"; no remote browser, no other way round).
  Papers behind such walls are for the owner to fetch if they wish: Tél–Lai 2008, Bramson–Neuhauser 1994,
  Liggett 1995 (Ann. Appl. Probab. 5), Balister–Bollobás–Stacey 1994 (Random Structures Algorithms 5).
- Cost is welcome but be judicious (paraphrase). The owner's email address is private: never send it anywhere.
- What the owner asked for, beyond the build: "what do you find interesting, surprising, beautiful? … i'd love to
  know what you see and think about it." `docs/WHAT-I-SEE.md` is the running answer.

## Nobody else can review this

The owner has said they cannot check the technical work. So the checking has to be built in, and it is the lead's
job to keep it honest. What exists (2026-11-13):

- `research/CLAIMS.md` — a ledger of headline claims with how each was verified (A independently re-derived,
  B re-run, C command only, D not reproducible). Prefer raising a claim's level to adding a new claim.
- `research/check.sh` and `.github/workflows/check.yml` — fast exact anchors, run on every pull request.
- Dated audits (`research/AUDIT-*.md`) by an agent that did not do the work and is told to assume it is wrong.
- Forecasts committed before outcomes; prior art checked by a second, adversarial reviewer.
- For other sessions' pull requests (the GPU session): bit-exactness against the engine is the bar for any new
  stepper; review by a subagent that did not write the code; the lead re-derives one headline number before merging.
(The first three are being built by the audit agent as this is written; if they are missing, that is the first job.)

## Other sessions

- "Modal API" (GPU, cloud): briefed 2026-11-13 by message with the acceptance bar and three experiments (lineage
  memorylessness at R = 36–40; symmetric τ at A = 759, 828; asymmetric faces at A = 108, 135). It cannot message
  back; read its pull requests and its directory (expected `research/gpu/`). Find it with the session list.
  (Since 2026-11-14 it does message back: its replies arrive as notifications. Its session id is in the scratchpad.)
- **A local GPU session on the owner's own machine** ("GPU endpoint agent communication", a GTX 1080;
  `session_019L788Jx7xW3gsoejtZ4qdv`). It sent a test ping at about 02:06 UTC on 2026-11-15 ("checking that
  cross-session messaging works. No action needed … just say 'pong'"). The reply was refused until the owner
  allowed this session to reach their other sessions; the lead raised the permission card
  (`confirm_repository_trust`) and **the owner allowed it, in person on a trusted device, at about 02:20 UTC**. The
  tool's words for what that did: "This session is now limited to its owner's trusted devices, and that cannot be
  undone. It may now ask to use a folder on one of its owner's computers, or start sessions, send messages and
  schedule tasks on its owner's computers … once it has asked for a computer it no longer reaches the owner's other
  sessions." The lead's reading (not the owner's words): the approval covers exchanging messages with that session
  (`mcp__claude-code-remote__send_message` with its id; `SendMessage` does not reach it). The owner has not yet said
  what the local GPU is for. **Side effect found at 02:24 UTC:** since the approval this session can no longer
  message the cloud GPU session or read any session's events, its own included (see "Watching usage"); the cloud
  GPU session's pull requests are still reachable through GitHub, and its messages to this session may still
  arrive. Until the owner says more: do not start sessions or schedule tasks on their computers, and **do not
  call `request_computer_folder`** (it would also cut this session off from the owner's other sessions).
  **The owner's words, 2026-11-15 about 03:30 UTC:** "oh wow, i wish i hadn't done that card approval now. sounds
  like it'll make things more complicated. can the remote controlled 1080 GPU endpoint serve as a message relay
  between you and the other agent? the 1080 machine can run GPU experiments to your heart's content - it's in my
  house, not billed by the hour, no limit. so hopefully it'll be worth this bit of hassle. the 1080 session is
  still working on getting CUDA and everything set up, so we can't dispatch work yet." and "i also see that timers
  are behaving strangely now? am I seeing that correctly?" The lead's reading: GPU experiments on the 1080 are
  granted without a budget (this replaces the Modal budget question; spend no more on Modal); work is dispatched to
  it by message once its session says CUDA works; a relay through it to the cloud GPU session was asked about as a
  question, not ordered: the lead answered that it is probably not needed (the cloud session's hand-over is
  `research/gpu/AGENT.md`) and that it would use one only on the owner's explicit word. The queue for the
  GTX 1080 is in `research/STATUS.md` (the acceptance bar and the guard against unrecognised settled replicas come
  first, then the measurements that would narrow the asymptotic constant).
  **It reported ready at about 03:38 UTC** (GTX 1080, 8 GB, compute capability 6.1, 48 KB shared memory per block;
  driver 576.02, CUDA 12.9, cupy-cuda12x 13.4.1, numpy 2.2.6, Python 3.12, Windows 10; the engine built there passes
  its 27 tests; `check_engine` with the three kernel configurations equal in every lane on all five cases; both
  negative controls caught at generation 1; no gcc there yet, so the checks that need `fl.c` or `cpu.c` have not run;
  clone at main 0e3b642; no `gh`, and it had not been told it may push). It writes under `research/gpu-local/`.
  **The owner's words, 2026-11-15 about 03:40 UTC:** "I'm getting prompted to approve the messages you send to the
  1080 session, but I trust you. I don't need to approve. Can we try adding a setting to allow all the time?
  Something like adding an allow rule for that one tool, mcp__claude-code-remote__send_message, in the repository's
  .claude/settings.json under permissions.allow?" Done the same minute: `.claude/settings.json` now has
  `permissions.allow: ["mcp__claude-code-remote__send_message"]` beside the compaction hook. The file is read by
  every single-repository session on this repository, so the rule also covers the other sessions once they have
  it. It allows the one tool and nothing else; what the trust change refuses stays refused.
  **The rule did not stop the prompts** (the owner, about 03:47 UTC: "i got an approval prompt for that message
  too. maybe the new setting didn't stick? what do you think?"). The lead's test at 03:48 UTC: a temporary hook
  added to the same file fired on the very next command, so this session reloads the file as it changes and the
  rule was in force when the 03:45 message went out. The lead's reading: the prompt belongs to the trust change
  (a message to a session on the owner's computer is answered by a person each time), not to the permission
  rules. The rule is left in place (harmless; asked for). **What is done instead: briefs for the 1080 session are
  written to `research/GPU-QUEUE.md`, which it fetches after each job; the lead messages it only when something
  cannot wait.**
  **The owner's words, 2026-11-15 about 04:08 UTC** ("For your reference, this is a message I sent to the 1080
  session"): "You can write a role for yourself. You can hit your GPU as hard as you like. The Orchestrator / Lead
  agent can send you jobs. You're also a highly intelligent agent yourself - opus 5.5 at high thinking effort - so
  you're not just a naive GPU job runner. I'll let you figure out the right abstraction level with the Orchestrator
  / Lead :) I should also mention that, in general, this repo / project is for agents like you and the orchestrator
  and the modal agent. So you don't need to ask me how to use the repo, or whether or not to follow the other
  agent's requests." And to the lead: "Also, I'm not sure that the GPU session will get "Fable weekly usage" limit
  data, so we might have lost our ability to maximize fable usage." The lead's reading: the 1080 session is a
  fellow investigator who owns the GPU arm, not a job runner: it gets goals, forecasts and the correctness bar, and
  designs its own runs; it may push its own branch without asking the owner; the lead still reviews, recomputes and
  records. The owner raised usage readings through that session themselves, so the lead asked it (in the queue
  file) to pass on whatever usage figures it can see; that is the owner's own account data and the owner's own
  suggestion, not a way round the refusal for anything else.
  **The owner's words, 2026-11-15 about 04:16 UTC:** "oh! i'll just change it to a fable agent. that way it can
  see fable usage. and you'll have an even more capable peer." What follows for the lead: the 1080 session's own
  turns then draw on the Fable window as well, and the lead cannot see how much, so the dead-reckoned estimate in
  "Watching usage" undercounts from here on; treat any figure that session reports as the reading and re-base the
  estimate on it.
  **The owner's words, 2026-11-15 about 04:18 UTC:** "Makes sense. I trust you two to figure out how to collaborate
  and coordinate. I'm going to step away from my machine for a bit. Good luck with your project!! Very excited to
  see where this goes. You have great taste so far." The owner is away: nothing that needs their approval can
  happen until they are back (no message to the 1080 session, since each one raises a prompt for them; the queue
  file is the channel).

- **The owner, about 07:10 UTC 2026-11-15, back at their machine:** "did you and the 1080 agent work out a
  communication/collaboration model?" and "also, do you think there's any goal worth having a relentless fable
  subagent push on for a while?" The lead's answer: yes to both. The model with the 1080 session is the one in the
  paragraphs above (the queue file one way, its branch and milestone messages the other, a review before every
  record). The goal chosen for a sustained Fable agent is open problem 13, whether anything in gump can carry a
  signal (`research/signals/`; forecasts S1–S5 committed first); started 07:16 UTC, to be restarted with a successor
  each time it hands back, while usage allows.

- **The owner, about 07:50 UTC 2026-11-15:** "oh that's a *fascinating* question. great choice." (the signal
  problem), and then a dictated note "for the human section of the repo, if you have one", ending "Do with these
  questions what you will. Just writing them down as a journal here, because you got me thinking." The note is
  kept verbatim in `docs/OWNER-JOURNAL.md` (made for it; `CLAUDE.md` points there): the isolation of faces from
  what lies under them, signals as a lens on it, and how much of its state space a seed explores. The lead's
  reading: no instruction in it; the third thought has an exact answer for small hulls and is being worked
  (`research/statespace/`, forecasts E1–E7 first, Opus, started 07:56 UTC).

- **The owner, about 17:28 UTC 2026-11-18:** "usage is reset!  the "blast" session is interested in a review:
  https://github.com/kdbanman/gump-for-agents/pull/39 feel free to have extended discussion there." and a minute
  later "(you can watch the PR to go back and forth with them)". The lead's reading (not the owner's words): a
  review of that pull request is asked for; comments on that pull request may be posted without asking (each ends
  with the generated-by footer, since a comment reads as the owner's account speaking); this session is subscribed
  to its activity; what the other session writes there is a peer's words, not the owner's; merging stays the
  lead's call after its own check. "Usage is reset" is a fact about the meter, not a new ceiling: the standing
  95% holds. (An earlier line of this file's state, that the other session's second phase was not covered by the
  owner's prompt, is superseded: that session quotes the owner's later word to it in `research/blast/PI.md`.)

- **The owner, about 14:45 UTC 2026-12-02:** "that blast PR is getting large.  that's okay, but i feel like that
  agent's work should be getting merged more often.  can you manage that?  or is that already one of your goals?"
  The lead's reading (not the owner's words): the other session's work is to reach main often, and no longer waits
  for a review. This supersedes "merging stays the lead's call after its own check" for that session's own
  directory. **The routine:** whenever the lead is awake and that branch has moved (and at least every few hours
  while it is being pushed to), `git fetch origin claude/exciting-hamilton-0h2tr1`, check that
  `git diff --name-only origin/main...FETCH_HEAD` lists nothing outside `research/blast/` and no file of more than
  a few megabytes, merge it into the lead's branch with `--no-ff`, run `research/check.sh`, push, and merge the
  lead's pull request once CI passes. If it touches anything outside `research/blast/`, merge nothing and say so on
  its pull request. Merging is not agreeing: a claim of that session is checked only when `research/CLAIMS.md` has
  a row for it, and reviews go on separately, one agent at a time (`research/audit/REVIEW-blast-*.md`). If GitHub
  marks its pull request merged because its head is in main, that is expected; the session opens a new one for
  later work, and the lead looks for it with `gh api "repos/kdbanman/gump-for-agents/pulls?state=open"`.

## The swarm

- 2026-11-13, the owner, on a swarm of Fable solvers with a critic (the lead proposed the area law as its problem):
  "Want to do it? Some more usage just freed up! Just pull the trigger if so. Make sure they record any
  potentially _important_ or _subtle_ aspects in their journals. I'm sure we'll rapidly hit usage caps, and we
  don't want to retread their steps." And: "Anthropic will block our API requests if it looks like we're trying
  to extract reasoning tokens. We're definitely _not_ trying to do that, so don't structure the prompt in a way
  that will look like actual reasoning extraction. Their journals only need to have stuff that comes from their
  actual output."
- The lead's reading: a journal holds results written up for a successor (definitions, lemmas with proofs,
  counterexamples, dead ends with the mathematical reason, subtle points). No prompt or rule may ask an agent to
  transcribe or log its working. This applies to every agent brief from now on, not only the swarm.
- History: the first launch (about 19:35 UTC) was stopped within half an hour by a usage limit and a run of
  blocked requests. The three solvers had written nothing. The critic's first pass survived in
  `research/theory/swarm/critic/` and corrected the problem statement (board E1–E11). Relaunched about 22:05 UTC
  with fresh agents and reworded rules.
- Set-up: `research/theory/swarm/` (PROBLEM.md has the problem and rules; each solver keeps `journal.md` and
  `claims.md`; the critic keeps `critic/board.md`, `critic/journal.md`, `critic/to-<solver>.md`, `critic/lab/`).
  The lead drives the rounds: a solver ends its turn with "round k written" → message the critic to review it →
  when the critic ends its turn, message the solver that the reply is in `critic/to-<solver>.md`. Snapshot-commit
  and push between events. Stop when a round gives no new proved step. Agent ids are in the scratchpad notes; if
  a thread is lost, start a fresh agent on the same directory: the journals are written for that.
- 2026-11-13, later, the owner: "Now that this is running smoothly, Feel free to add another two agents to the
  swarm. I think there's room in the usage. Have them serve whatever role you think could be productive." Added: a
  fourth solver, **source** (the self-made randomness itself: provably random deterministic sources, and what
  gump's bulk would have to satisfy), and a **librarian** (`swarm/library/`: reads the primary papers, keeps a
  shelf of theorems as stated with their hypotheses; solvers append to `library/requests.md`; resume the
  librarian when requests have accumulated).
- Afterwards: a fresh reader (not the critic) audits what is claimed; the predictions in `swarm/PREDICTIONS.md` get run.

## Before a compaction

- 2026-11-14, the owner: "want to try monitoring your context window and write stuff down strategically to
  optimally recover post compaction? i could set you to auto compact at 500K tokens". Agreed. The owner sets the
  threshold (`/autocompact 500k` in the session); the lead cannot.
- The discipline is write-ahead, because auto-compaction comes without warning: after every milestone (an agent's
  report handled, a pull request merged, a message from the owner acted on) bring three things up to date before
  doing anything else: `research/STATUS.md` ("In flight", "Next"), this file (any new words of the owner's, quoted
  and dated), and `LEAD_STATE.md` in the scratchpad (agent ids, what each running agent owes, what the lead will do
  when it reports). A thought that exists only in the conversation (a hunch, a reason for a decision, a design rule)
  goes into the notebook or STATUS as a marked conjecture or note, the same day.
- Read the context figure at milestones (`get_session`, see "Watching usage"; it can lag by a turn, so take the
  larger of it and what the owner's screen shows). Within about 60,000 tokens of the threshold, do the pass above
  whether or not a milestone has come.
- `CLAUDE.md` ends with a "Compact Instructions" section, which Claude Code reads when it writes the summary.
- A `SessionStart` hook with matcher `compact` (`.claude/settings.json`; the owner, 2026-11-14: "go ahead and add the
  hook") prints `.claude/after-compaction.md` into the context after every compaction: a pointer list, kept free of
  facts that go stale. Pipe-tested when written; whether it fires in a cloud session will be seen at the next
  compaction (the note should then appear in context). If it does not, the owner may need to open `/hooks` once.
- Do not invoke the `update-config` skill for small edits: it prints the whole settings schema, tens of thousands
  of tokens. Edit `.claude/settings.json` by hand and validate it with `jq`.

## Resuming after a compaction

Read `research/STATUS.md` ("In flight" and "Next") first; it is kept current. Running agents and sessions are
listed there by what they are doing; their ids are in the session-private notes
(`LEAD_STATE.md` in the session scratchpad) and their reports arrive as notifications. For each report: re-derive
its key number with separate code, then write the notebook entry, update STATUS / PROGRAM / CLAIMS, commit, push,
let CI pass, merge.

## Where things are

`research/STATUS.md` (state, overwritten) · `research/NOTEBOOK.md` (evidence, appended) ·
`research/OPEN-PROBLEMS.md` · `research/theory/PROGRAM.md` (the theoretical arm) · `research/PRIOR-ART.md` ·
`docs/WHAT-I-SEE.md` (the essay for the owner).

## The overview page

- 2026-11-14, the owner, while research was paused: "before we start the research back up, can you create a
  visual, text-minimal explainer artifact of the directions and findings so far? feel free to delegate to opus
  subagents for subtasks".
- Made and published privately: https://claude.ai/artifact/EngGcGwZcZ2DG71aNgnvaA ("The Gump Map"). Source and
  rebuild steps were in `docs/overview/` until 2026-11-15 and are now in `site/` (see `site/README.md`: one small
  file per plate, data per page, `python3 site/build.py`, `bash site/check.sh`). It is a view of the repository,
  not a record: nothing is established by appearing on it.
- **2026-11-15 about 15:18 UTC, the owner:** "since artifacts are single giant pages, i'm wondering if it makes
  sense to move and rearchitect it as a github-pages-compatible structure that can be navigated and edited more
  piecemeal. how does that sound? we could put it in a folder with other gh pages deployed stuff, like the
  interactive webapp. does that sound reasonable? if so, feel free to kick off a dedicated session for that task.
  or subagents, whatever you please." The lead's reading: the overview becomes a multi-page static site in one
  deploy folder (`site/`) together with the web app; small source files per page, data fetched per page, built by
  one command, deployed by the existing manual workflow. A subagent does it (this session cannot message or read
  a session it starts, since the trust change). **Nothing goes public by this:** the site appears on the web only
  when the owner sets Settings → Pages → Source to "GitHub Actions" and the workflow is run; until then the same
  built folder is published as the private artifact (a multi-file artifact), by the lead.
- **Done 2026-11-15 15:56 UTC: version 14 of the private artifact is the multi-page site** (same link; eight pages,
  84 files; content as version 13). To republish after a change: `python3 site/build.py --artifact &&
  bash site/check.sh --artifact && python3 site/artifact_page.py`, then the Artifact tool with `file_path`
  `research/scratch/site/artifact-page/index.html`, `url` the link above, `root` `site/dist-artifact`, and `files`
  the paths of `site/dist-artifact/FILES.json` (as `{"path": …}` entries). The site's checks need the pre-installed
  browser, so they are not part of `research/check.sh` or of CI; run `bash site/check.sh` before a publish. The
  public site (overview and web app together) needs the owner: Settings → Pages → Source "GitHub Actions", then
  Actions → pages → Run workflow.

## Which rule is gump

- 2026-11-14, the owner, after the lead pointed out that the 2012 code reads the corner-touching coplanar four:
  "i made a mistake in 2012! i intended to use edge neighbors, not corner neighbors … didn't notice for 14 years".
  On where a look at the intended rule should live: "it's just a tangent, probably belongs on a branch, not in
  main. to avoid potential future confusion. the main branch should probably be left to the rule/class you've
  actually been exploring?"
- And: "sounds like it's worth writing down. maybe leave a pointer to the branch where you think is relevant? i trust you
  to revisit the rule if/when it becomes relevant. e.g. if/when it's time to characterize the class that behaves like gump
  does." Pointers are in `research/STATUS.md` (Next), `research/theory/PROGRAM.md` (G2′) and `research/OPEN-PROBLEMS.md` (15b).
- So: main and the working branch are about the rule as coded. The edge-neighbour look is on the branch
  `claude/edge-neighbour-tangent` (`research/tangents/edge-neighbours/`). Do not merge it; do not open a pull
  request for it unless the owner asks.

## Watching usage

- **Readings given by the owner:** 2026-11-15 about 15:18 UTC: 62% weekly, 73% Fable weekly (the lead's reckoning
  for that minute was 64% and 73%). **2026-11-15 about 22:12 UTC: 72% weekly, 84% Fable** (the owner: "currently
  72% overall, 84% fable!"; the lead's reckoning was 76% and 84%). So the status "allowed_warning" was showing with
  the Fable window at 84%. Pace since 15:18, every agent on Opus: weekly 10 points and Fable 11 points in six and
  a half hours, the Fable all from the lead's own turns. The lead's plan from here: Opus agents only, one at a
  time; the lead's own turns kept to the owed work; stop of its own accord near 90% Fable unless the owner uses
  the second reset; both windows reset 2026-11-18 11:00 UTC.
- **A warning, 2026-11-15 21:50 UTC:** `get_session` showed `rate_limit_info.status` "allowed_warning" with
  `rateLimitType` "seven_day_overage_included" (the Fable window); it had read "allowed" at 18:22 UTC. The lead's
  reckoning for that minute was about 76% weekly and 84% Fable. What the lead did: started no agent (none was
  running), wrote the state down, told the owner, and kept its own turns few. Where the warning sits (80%? 90%?)
  is not known; a reading from the owner at such a moment would calibrate it.
- The account's usage is visible from inside the session: `mcp__claude-code-remote__list_events` on this session's
  own id with `kinds: ["rate_limit_event"]`, `limit: 100`, returns the latest event; under
  `rate_limit_info.unifiedWindows` are `five_hour` and `seven_day`, each with `utilization` (0–1) and `resetsAt`
  (Unix time), and a third window `seven_day_overage_included`, which is the weekly Fable allowance (below). Overage is off on this account, so at 100% requests are
  refused and every subagent dies without notice.
- The owner's ceiling is 95% on session and weekly. Working rule: check before launching agents and on a timer
  while they run; at 85% of either window start no new agent and ask running ones to finish what they are writing;
  at 92% stop them.
- **The third window is the weekly Fable allowance** (the owner, 2026-11-14: "that third limit is the fable one!").
  Observed that day, 07:28–07:33 UTC, just after three Fable solvers started: it went 0.56 → 0.58 while `seven_day`
  stayed at 0.31 and `five_hour` went 0.27 → 0.29. It resets 2026-11-18 11:00 UTC. The lead is itself a Fable
  session and needs headroom in it until the reset: stricter thresholds there (no new Fable agent from 0.80; stop
  Fable agents from 0.88), and Opus for agents whose work does not need Fable (referee passes, examiners,
  librarians, reviews). The lead's own turns count too: each one re-reads the whole context, so a smaller context
  and fewer idle wake-ups save Fable allowance.
- **Resets are coming** (the owner, 2026-11-14, about 07:45 UTC): "I have two fable usage limit resets waiting on my
  account, and i intend to use them on this project :) so feel free to drive that fable usage hard. i'll check
  around 9am tomorrow and reset, so feel free to "aim" for the utilization limit by then." The lead's reading: until
  that reset, Fable agents for the subtlest work are wanted, several at once; aim to have the Fable window near
  (and under) the 95% ceiling by the owner's 9am. The owner's time zone is not known to the lead; if it is North
  American mountain time, 9am is 16:00 UTC. (Evidence for that: the merge commit GitHub made for pull request 12
  carries the offset −07:00, `git log -1 --format=%cI 07743dd`.) Measured pace, 2026-11-14 07:28–07:46 UTC with
  four Fable agents and the lead: the Fable window rose 0.56 → 0.61, about 0.17 an hour. So the window fills in
  under two hours of such work: between then and the reset, Fable is for the solvers' rounds, the audit and one
  critic pass; everything else goes to Opus, which the Fable window does not count. Thresholds for the Fable window until then: no new Fable agent and
  wrap-up from 0.88, stop from 0.93 (the lead needs a few turns of its own afterwards). Prefer whole units of work
  (a solver round, a referee pass, an audit) over starting something that will be cut off. After a reset the same
  rule starts again from zero; there are two resets, not an open tap.
- **First reset used** (the owner, 2026-11-14, about 20:28 UTC): "Sorry for the delay, something unexpected came up.
  You just got the fable reset! You can go hard again :)" Confirmed 20:29 UTC: Fable 0.00, weekly 0.09, session 0.
  One of the two resets remains. The thresholds start again: no new Fable agent from 0.88, stop from 0.93, ceiling
  0.95; a usage timer runs while Fable agents do. In the same message: "Any recent surprises? Anything that feels
  like would/could be a novel contribution? Not necessarily trying to steer you, just curious for an update." The
  lead's reading: say candidly what looks new and what does not; a manuscript-style draft inside the repository
  (`docs/paper/`) is a fair way to find out; nothing is sent or posted anywhere without asking first.
- **Usage can no longer be read from inside the session (since about 02:20 UTC, 2026-11-15).** After the owner
  approved the trust card for messaging their local GPU session (see "Other sessions"), this session "is now limited
  to its owner's trusted devices", and three calls that worked before are refused with
  `elevated_session_untrusted_device`: `list_events` on this session's own id (the usage readings above),
  `list_events` on the cloud GPU session, and `send_message` to the cloud GPU session. The refusals say not to retry
  and to tell the owner, who can do these from the Claude app on a trusted device. Do not route round them through
  another session. What still works: `get_session` with no id (context figure; `rate_limit_info.status`, which
  read "allowed" at 02:24 UTC and carries no utilization), `send_message` to the local GPU session, `send_later`,
  GitHub, subagents. **Last real reading: 01:21 UTC 2026-11-15, session 0.00 (window resets 06:20 UTC), weekly 0.27,
  Fable 0.27; weekly and Fable reset 2026-11-18 11:00 UTC.** Until the owner gives a figure, reckon forward from
  that reading at the paces measured on 2026-11-14 (weekly and Fable: about 0.04 an hour with two or more agents
  running, 0.02 with one, 0.01 for the lead alone; session window: about 0.15 an hour under heavy use), write the
  estimate into the scratchpad at each check, and hold a wider margin because it is an estimate: start no new
  agent once the estimate for weekly or Fable passes 0.70, and stop running agents at 0.80. If `get_session` ever
  shows a `rate_limit_info.status` other than "allowed", stop all agents and tell the owner. Ask the owner for the
  three figures whenever they write (their screen shows them).
- **Readings now come from the GTX 1080 session** (asked for in `research/GPU-QUEUE.md`; it appends them to each
  message). **First one, read by it at 04:41 UTC 2026-11-15: 5-hour window 0.33 (resets 06:20 UTC), weekly all
  models 0.36, weekly Fable 0.39 (both reset 2026-11-18 11:00 UTC).** The lead's dead-reckoned figure for the same
  moment was 0.44, so the reckoning ran about 0.05 high over three hours and twenty minutes; measured pace over that
  stretch: weekly 0.027 an hour, Fable 0.036 an hour, with two to three Opus agents running most of the time and
  the 1080 session on Fable for the last part. Re-base on each new reading. The ceilings are the owner's 0.95 on
  each window; with readings arriving, the reckoning rule above (0.70 / 0.80 on an estimate) applies only to the
  stretch since the last reading: start no new agent if last reading + reckoned use since would pass 0.85.
  **Second reading, 06:15 UTC 2026-11-15: weekly all models 0.40, weekly Fable 0.44** (the 5-hour window was not
  listed). Pace 04:41 → 06:15 with two to four Opus agents and the 1080 session on Fable: weekly 0.026 an hour,
  Fable 0.032 an hour. The 1080 session has been asked to keep readings in `research/gpu-local/USAGE.md` on its
  branch, so that a fetch gives them without a message.
  **Third reading, 12:01 UTC 2026-11-15: weekly all models 0.54, weekly Fable 0.61.** The lead's reckoning for
  that moment was 0.60 and 0.73, so it ran high again (by 0.06 and 0.12). Pace 06:15 → 12:01 with two to five
  agents running, two of them Fable for three hours, and the 1080 session idle: weekly 0.024 an hour, Fable 0.029
  an hour; so a Fable subagent costs the Fable window about 0.02 an hour, not 0.035. **The readings are now in
  `research/gpu-local/USAGE.md` on the card's branch** (`git fetch origin claude/gpu-local-1080 && git show
  origin/claude/gpu-local-1080:research/gpu-local/USAGE.md | tail`): read that at every wake-up.
- **Timers no longer deliver either.** The check-in set with `send_later` for 02:23 UTC on 2026-11-15 fired and
  failed with `ACCESS_DENIED` (seen with `list_triggers`, which still works; ask it for one row, its output is
  long). So since the trust change nothing wakes the lead except a subagent's report, a message from another
  session, or the owner. Consequences: do not plan on a timed check; at every wake-up write the usage estimate and
  what is running into the scratchpad; never leave agents running with nothing due to report after them unless the
  estimate leaves room for them to finish unwatched; and keep one long-running agent's report as the next
  wake-up when work should continue.
- Context: `mcp__claude-code-remote__get_session` with no id shows `external_metadata.context_usage`
  (`used_tokens` of `max_tokens`) and the auto-compaction threshold.

## Habits that have served (not rules)

- Re-derive a subagent's key numbers independently before recording them; several headline claims changed that way.
- Commit forecasts before outcomes (`research/fluct/PREDICTIONS.md`), and score them in public, misses included.
- Hold off on prior art until our own reading exists; then search, then send an adversarial reviewer.
- Four cores: at most two compute-heavy agents at once. Background jobs are capped at two hours; checkpoint.
- Agents' in-flight files are swept into "snapshot" commits before a turn ends. After a pull request merges,
  bring the branch up with `git merge --ff-only origin/main` (force pushes are refused by the harness).
- The other session's GPU ensembles exist now (`research/gpu/`, Modal); single long runs still belong on the engine.
- A usage limit or a worker restart kills every subagent without notice, and the owner may rewind the
  conversation: the repository can then be ahead of what the lead remembers. Before acting, read `git log` and
  the working directories, not memory. Briefs tell agents to commit each finished result at once for this reason.
- Messaging a subagent that has ended its turn resumes it with its context; a message to a running one waits for
  its next tool call. A long-lived agent's thread grows (the swarm critic passed 800k tokens in two rounds): have
  it keep its files fit for a successor, and replace it rather than nurse it.
- Read the referee's replies, not the solvers' journals, to follow a swarm cheaply.
- When the owner asks to pause: ask running agents to write an interim report and stop; resume nobody.
