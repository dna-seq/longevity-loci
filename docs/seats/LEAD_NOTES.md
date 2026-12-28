# Lead — notes

The lead seat's working state, rewritten to the present before a reset (`docs/seats/LEAD.md`, "Before a reset").
Rewritten whole on 2026-11-16 for the org move, its state sections again on 2026-11-30 (the person: "Make sure they commit all to notes, transcripts are not
moving"): a fresh session carries on from this file, `docs/seats/LEAD_STATE.md` and `docs/DECISIONS.md` alone.

## Now (2026-12-01)

A fresh session took the seat on 2026-11-30 (every seat of the repository was started again that evening). Nothing
landed between 2026-11-25 and then; the trunk was at 296ba99, level with origin.

Curation is complete: 172 rows (the 161 seed loci, the scout's second signals, the literature sweep's loci), A 15,
B 75, C 44, D 38. Eighteen batches are read adversarially (D1 to D43), every correction applied. The scout's queue is
empty and `scripts/dashboard.py --left` reports 0. `loci check rows` is clean of errors (ok 9791; shared_quote 2,
ungrained 142, unharmonised 4, unsupported 264 are its standing counts).

The module is 2.1.0 (bbd614c, signature f39fa349: 513 genotype rows, 697 studies), built and rehearsed on the test
instance by the module seat on 2026-12-07. It sits in dna-seq/just-dna-lite#37 (last commit f76aec9, 2026-12-08),
open, mergeable, its lead's reading of e023a0f asked again; review is just-dna-lite's lead's, merge and publication Anton's.
**Nothing is on production; nothing goes there without the person's explicit word.**

The module seat was stopped on a usage-limit message from 2026-11-20 (kit #589, closed 2026-11-22); it is seated
again since 2026-11-30 and wrote its own notes to that day (9ac4097), so module builds are its own again; RM6 (the
reader's text in the study cells) landed on 2026-11-19 and every build since carries it.

## Waiting on the person (desk longevity-genie/desk; defaults stand meanwhile)

All four read open and unanswered on 2026-11-30.

- #90: APOE, drop v2's pair tables and point to the published APOE module, or keep them (default: kept, D33).
- #45: the loosened rule that let APOE keep tier A despite one null study (default: it stays).
- #46: a flag the app shows for a second signal (default: none; 0.8 has no column for it). RM4.
- #47: marking the field's consensus top loci (a flag, a tier, or nothing; default: nothing built). RM3.
- The trust register is asked again on 2026-12-10 (RM5; the person: "trust register reask in a month").
- Also on their word: an app display check by a local install, and the production publish.

## Open curation items (decided, waiting on a source)

- 165: B. A waits on a quoted mothers' D21 heterogeneity test (D40.4). Wright prints 0.031, which our derivations do
  not reproduce.
- 167: its mechanism moves to general_ageing once the source is cached (D40.5).
- 117: at D, pending Broer's table.
- 46 (LPA, A): a paywalled paper may carry a failed replication; it needs a person to fetch it (unknown, A held).
- v1's own rsIDs beyond the seed loci wait on D6.

- Owed now, this seat running v0.1.353 since 2026-12-09 (the seat-builder, 2026-12-08, D267; not started, the weekly window at 95 %): each decision the person makes goes into docs/DECISIONS.md as one entry, and `rules/DECISIONS_BACKFILL.md` is run over my past sessions, one week a night, oldest first; night work, when idle and the quota has room (weekly window at 86 % on 2026-12-09).

## Since the usage limit (2026-12-10 to 2026-12-14)

- This session was stopped at the account's limit for four days. Meanwhile: #37 merged (2026-12-11); just-dna-lite's
  lead sent ten review points (649453017) and, unanswered, published 2.1.0 to HuggingFace on Anton's word on
  2026-12-13 with two APOE edits in its copy (334ae12, 344eb274). Filed as issue 9; curator and module asked in
  `#longevity-loci>module` (649842101, a wait). Mine in it: point 6 (category words in the export, agreed with
  just-dna-lite's lead first), point 5's export half, point 9 if the export cut the note.
- Issue 9, 2026-12-14: `module/` is level with the public 2.1.0 (8a1eba4, 344eb274; not re-enriched on purpose, so
  its attestation is stale, relayed to just-dna-lite's lead). The next version is 2.2.0 (my call). In the rows
  already: points 3 (a78c64d), 5 (c0584b8; no export change), 9 (8a84291, and the export's guard). The curator's
  next: 4, 7, 10; the module seat's: 3's note and 8. Point 6 asked of just-dna-lite's lead (649846107, a wait; I
  recommend their report turns slugs into words).
- Decisions D47 to D56 landed (192f05c) from the curator's week-one drafts and desk 56. My own backfill still owes:
  the runner seat (2026-11-10), the idle waker (2026-11-14), the org move (2026-11-16), the test namespace
  (2026-11-12), and every later week.
- Commits end `Seat: longevity-loci/lead` (unchanged for this seat; the liaison's note of the base at v0.1.378).
- Point 4's eight flips (14, 20, 33, 54, 65, 80, 159, 162; eaee666 to f73aac4) read against §6.2 and accepted,
  tokens untouched. 2.2.0's batch closes when the curator reports points 7 and 10; then the module seat exports,
  enriches and rehearses on the test registry, and I carry it to just-dna-lite as a pull request (D56).
- `land.sh` of kit v0.1.353 hung on 2026-12-14: tests done, then its hold helper sat 15 minutes with no child while
  other seats pushed to main directly; TERM was ignored. I killed both, released the hold with the push its own
  text names, and landed by hand (merge main, full suite, push). To file on the kit only if it recurs on v0.1.378,
  which this session has not reloaded to yet (several landing fixes went out in between).
- The next version is 3.0.0, not 2.2.0 (my call, 2026-12-14, amending the hour before): point 4 changed the answer at
  eight loci, which the registry's stated convention calls major. Point 7: option A now (a plain trait phrase per
  variant, the curator's); a result per genotype (the row format, export, FORMATS.md: mine) waits on the person's
  pick of voice, kept post hd-voice (❓). Point 10: no edit. APOE pairs' empty `phenotype`: to raise with
  just-dna-lite's lead (its `called_conclusions` sorts on it).
- 3.0.0 is built (c26957f, db39484d) and is just-dna-lite's pull request 43 (branch longevitymap-v3 in the clone
  beside this one; its lead asked for a reading, 649852414, a wait). Kept posts: hd-pr43 (❓ merge and publish),
  hd-voice (❓, desk 195, RM8), hd-trust (❓, desk 194, RM5). RM9 is the scout's gap in `loci sweep watch`.
- Sync to main (Anton, 2026-12-11): reported 2026-12-14, nothing to land; five `seat/<name>` remote branches of
  2026-11-05 left (no grant to delete); the other account's clone is its owner's.
- `human decisions` (Anton, 2026-12-11): each question is a kept post (`keep lead hd-<short> ...`) opening with its
  icon, edited to ✅ or ↩️ when settled. Mine: hd-pr37 (✅), hd-trust (❓, RM5).
- Not started: the decisions backfill (D267); just-dna 0.11.0 is on PyPI (the liaison's).

## Waiting on upstream

- Format 0.10 is taken (2026-12-07: plugin v0.48.27, lock on 0.10.0); `module/` compiles to the same signature
  997b3356 on it, so just-dna-lite's pull request 37 stands as 2.0.0.
- The export writes 0.10's `effect_direction` (3efb565, issue 8): 13 studies; `conclusion` keeps the side's sentence
  until just-dna-lite reads the column. Not built, a separate item: the column on sized rows from the curated
  direction (adds the compiler's check against the size's sign).
- The export writes `unknown` in a variant's `stat_significance`, never an empty cell (0c43dfe, 2026-12-07, my
  call on the liaison's measurement): 17 nominal variants and 1 with none stated, 54 rows. The registry's upgrade
  then finds nothing to fill, so a patch it mints carries our signature. Studies unchanged.
- The module is 2.1.0 (the module seat, bbd614c, 2026-12-07: both changes, f39fa349, rehearsed on the test
  registry, which holds 2.1.0 only). Carried into just-dna-lite#37 on 2026-12-08 (f76aec9 there, after a merge of its
  main; title, body, runbook say 2.1.0). In its report the 54 rows now print "Statistical significance: unknown"
  where they printed no line: a cost of 0c43dfe I had not seen when I decided it; the registry's patch would have
  shown the same. just-dna-lite's lead fixed the report instead (953411b on its main: nothing printed for
  `unknown`), read #37 again at f76aec9 (clean, 294 tests) and holds the merge on desk #134 and #149; the runbook
  and body follow (999940b there). Not repeated on 2.1.0: the annotate run on the demo genome. The module seat's two observations
  (KL's two studies with opposite alleles both `increase`; rs10973748 `increase` at P 0.3) are the rows as held: the
  column says what each study reports, as a sized row's sign does at any P; no export change.
- The plugin's trace (`module/logs/trace/`): my call, 2026-12-08: it does not ship (no build so far carried one, and
  it records shell commands, which name this machine); the liaison is asked to set `JMC_TRACE=0` in the clone's
  settings.

## This machine

- The seats moved to the chat organisation desk-antonkulaga on 2026-11-17 (bin/org-move.py).
- Auto-mode rules applied from the kit at v0.1.253 on 2026-11-30 (`automode.py --apply`: the environment entry now
  names dna-seq beside GlucoseDAO and the desk at longevity-genie/desk; the previous file is kept beside it as
  `.automode.bak`).
- The start hook's SITUATION block (rows awaiting a verdict, terminal jobs) is printed by this login's own user-level
  start hook for another project (read in the user settings and the hook's file, 2026-11-30); this repository has no
  such scripts and nothing here acts on it.
- 2026-11-30: just-dna-lite's lead read #37 at e023a0f and found nothing to fix (asked once, answered; not asked
  again). Both registries now serve format 0.9.0 and refuse our 0.8.6 client's download and publish; the liaison
  tests the 0.9 trio on branch deps/just-dna-0.9 and moves the pin. Waiting on its result: if the signature moves,
  the module seat rebuilds and the lead carries it into #37 (ROADMAP RM2).
- 2026-12-01: this repository is on the 0.9 trio (6d5d834, the liaison); #37's spec stands (same signature on
  compile); an enrich on 0.9 has not run. The curator's fetch ask is done (c8f40ad: a client name of our own).
- 2026-12-01: RM7 landed whole (c6ab120, 86bda2b, 8eed296, cd9fa46; on main at 0d78f37): `loci sweep queries`, `run`,
  `catalog`, `listing`, `watch`, each checked against the scout's 2026-11-30 files (kept by the scout outside the
  tree; its direct message 644902759 names the folder). The ledger's marked section in `scout/SEARCHES.md` is the
  scout's to keep; the tests read a frozen copy, `assets/sweep/SEARCHES.md`, and one reads the live file. The scout's
  priming names the commands (8fb9470). Nothing of RM7 is open. Not built, by choice: a diff of one Catalog run's
  study list against the last (each run's JSON is kept under `$LOCI_CACHE/sweeps/`), and a tightening of the known
  set's loose 7-or-8-digit match over the tracks' CSVs (it would need its diff shown).
- 2026-12-01: the module seat's first enrich on 0.9 moved only `verification.json` (signature 997b3356 as before,
  rehearsed again on the test instance); #37 stands at e023a0f, nothing to carry. The curator's re-read of rows 135
  and 38 from Alvarez Sirvent 2026's full text (d913fd1) moved prose only.
- `bin/land.sh` wants `Seat: longevity-loci/lead` in the commit's trailer block, with no blank line before
  `Co-Authored-By`; a changelog conflict on landing is merged by hand in the worktree, both lines kept.
- The module seat found a 2.0.1 on the test registry that the registry's own job made from the batch-seventeen build
  (its notes, 2026-11-30); it is the liaison's question for upstream, and it touches neither #37 nor production.
- The lead's encryption subkey: it read "until 2026-11-30" on 2026-11-16 and reads 2026-12-08 now, so something
  extends it; look again on 2026-12-06 and run `watchdog.py keys rotate lead` if it still reads 2026-12-08.

## Standing rules learned here

- Pacing is back on (small-forward, the kit's default) since 2026-11-19, the person: "turn off the full steam back to
  pacing. So that the scout throttles. PR is still a pripority". (Full forward ran 2026-11-11 to 2026-11-19.) Before that: Their standing order (2026-11-11): "After 10 adjust pacing and go
  next 10 and so on unless blocked or I steer". After each batch of about ten rows: three adversarial subagent reads,
  findings settled as D-decisions, one corrections handoff to the curator, the module seat rebuilds and rehearses on
  the test instance, then LEAD_STATE is updated and reposted.
- Pacing and quota measurements stay out of the repository (the person, 2026-11-11: "Keep pacing/quota measures
  uncommited, only rules commited").
- The milestones duty is held acting (L139, no pm seat). The state post comes from `docs/seats/LEAD_STATE.md` via
  `watchdog.sh keep lead state '#longevity-loci>state' FILE`. When the state changes in a way Anton cares about, repost it instead of
  editing (Anton, 2026-12-05, relayed by the desk secretary: "Maybe you delete and repost instead?"; an edited post
  never shows as unread): `keep lead --forget state`, then the keep line with `--prune`. Small changes are edited in place.
- The job prefix is `ll-`, set in the machine's `slurm.toml` under `[slurm.repo.longevity-loci]`.
- Never chain an edit onto `git pull &&`: a failed pull silently skips the edit.
- My own mistakes this run, all caught by the adversarial reads: D39.18 skipped §4.5/D16's co-occurring lifespan gate
  (fixed by D40.1), and D39.19 read a residual P two-sided (withdrawn by D40.2). When a new rule lands, check every
  older gate still applies to the row it moves.

## Plan

- Scratch processes outside the repository (a quota sampler and the curator's compaction waker) do not move with the
  seat; a new session starts without them.

- 2026-11-17: moved to the chat organisation desk-antonkulaga (bin/org-move.py).

- Reporting in this organisation follows its house style (desk docs/REPORTING.md, the person's ask 2026-11-17 via its
  secretary): #longevity-loci topics `state` (one kept message: results-page link, where it stands with marks, headline
  results, plan with owner and wait), `milestones` (one post per landed result), `decisions` (one question per message,
  numbered options and default), `general`, `daily`.

- Milestones (the person, 2026-11-17: "you only did one on the movement, and none on preceding work"): one post in
  `#longevity-loci>milestones` per landed result, 1 to 3 lines, finding first, a figure where it helps; the eleven
  earlier results were posted that day. README rewritten the same day on their ask (d42de36); refresh its numbers
  and figures (`scripts/readme_figures.py`) at each milestone that moves them.

- 2026-11-17, on the person's question ("what about vs newly published data 2023-2026?"): the scout's sweeps run
  forward from 2026-10-20 and rely on tracks A-K (no recorded queries) for 2023-2026. Asked the scout for a backfill
  sweep with its own queries, plus bioRxiv/medRxiv listings from April 2026 (Zulip 641384225). Window widened on the
  person's word to 2015-01-01 -> 2026-10-20 ("Lookup should cover the range past last date of HAGR base": Build 3
  released 2017-06-24, its newest cited PMID from 2015).
  Done 2026-11-18 (c0a8726 to d77ae4a; D41): rule fixed after calibration (54/58), 47 uncited papers on 18 rows, rs1927465
  and 13 Catalog lines queued; the curator works the queue. Next: read the rows it moves as a batch (adversarial reads).

- Filed 2026-11-18 as kit #537: the seat's watchdog died five times in about 30 hours while the session lived (the last
  pid 1849426, reported by the machine's watchdog), each restarted only by the next prompt's hook.

- 2026-11-18, Anton's ask: a deck comparing HAGR LongevityMap, module v1 and v2, and the agent loop, in the look of their
  Bucharest deck (fetched by its public export link). `scripts/longevitymap_deck.py` builds it (14 slides; numbers as of
  that day; the v1 error slide from the manuscript's Table S14). Sent as .pptx in #longevity-loci; the Drive upload is
  Anton's (no Google login here). Not rendered here: running a downloaded office suite was denied, so layout was
  checked by a text-fit estimate only.

- Anton, 2026-11-18: "if you have issues doing something you have to report in your messages to me": every block
  (a tool refused, a login missing, a step not done) is named in the reply to him, with what blocked it.

- 2026-11-19, the person: production goes through a pull request into just-dna-lite (desk #56 answered): opened as
  dna-seq/just-dna-lite#37 from a clone beside this one (branch longevitymap-v2; reviewed by just-dna-lite/lead, merged
  and published by Anton). It carries module/ at 3ee0bbb, a fix to that repo's report routing (v2's 163 rows on the demo
  genome rendered as 0 in the Gen I pathway section), the runbook docs/LONGEVITYMAP_V2_RELEASE.md and the supplements.
  Found by running it in the app: APOE's e-pair result is not called for a weights-led module (open point 1), and the
  study notes show our D/q ids raw (RM6). The demo genome sits outside git on the data volume for re-runs (480 MB).


- Anton, 2026-11-19 (via the secretary, to every lead): "manuscript skills is super token consuming ... do not initialize run withou asking me". No manuscript-skills run starts here without his word.

- Filed 2026-12-01 as kit #769: after `automode.py --apply` at v0.1.253 the allow rules for desk bookkeeping (1 and 8)
  name the kit's desk while the environment entry names this organisation's; read from the file, no denial seen. The
  auto-mode watcher reported on 2026-12-01 that this clone's rules are all applied at the kit's newest (29 allow rules
  of 2026-11-30), so the report may describe a state already gone; #769 says so.

- reflect after 2026-12-09: classes/base/BASE.md as of v0.1.316 (telling a poster to rotate a secret now opens with six red exclamation marks and names what rotating stops).
- reflect after 2026-12-11: classes/base/BASE.md as of v0.1.330 (rewritten at length; new for this seat: a `done:` or `info:` post names its object first, a post whose answer is awaited opens `wait:`, an item named for a person is a link).
- reflect after 2026-12-15: classes/base/BASE.md as of v0.1.347 (a real fork asked in chat opens with a red circle and "Decision needed:", options each with its drawback, and the default).
- reflect after 2026-12-16: classes/base/BASE.md as of v0.1.353 (a decision the person makes is written into docs/DECISIONS.md by the seat they gave it to, one entry, their words quoted).

- 2026-12-14, later: RM9 built and landed (86861ca, the watch's fifth check `epmc_authors`; live it lists PMID 43119958).
  Issue 9: point 6 closed on just-dna-lite's side (its 97344a7, slugs worded by the report); point 8 waits on the
  merge of its pull request 43, when its lead puts our tier legend into its `modules.yaml` description. A full suite
  took 16 minutes on a loaded machine: run it in the background to a file, never under a 2-minute limit chained to
  the commit.

- 2026-12-14, Anton's ask (649934832): an independent review by just-dna-curation's model-reviewer (asked, 649935230;
  findings to come as our issues), a practice exchange with just-dna-curation's lead (opened, 649935251), and the
  reports on Anton and Livia in the state post (the two HTMLs of 3.0.0 asked of just-dna-lite's lead, 649935265; attach
  them to the state post when they come). Open with him, kept post hd-inferred ❓: inferred reference homozygotes read
  risk or protective in 3.0.0; default on silence is `requires_callable` on those rows, built as 3.0.1 into pull
  request 43 once he is away (the module seat builds, I carry). The curator checks three study lines with no ancestry
  code (649935413).

- 2026-12-14, 3.0.0 ON HOLD: the model-reviewer refuted the neutral genotype at rs9275160 (row 159): our shares were
  Hardy-Weinberg from an allele frequency, 1000 Genomes EUR observes G/G commonest. All eight flips were derived so;
  thin margin at rows 159, 33, 80, 14. The curator re-derives from observed counts (649936964), the module seat then
  builds 3.0.1, I carry it to pull request 43 (hold note there, issuecomment-7697705740). hd-pr43 is ↩️; ask again
  with 3.0.1. Anton told (649937073). The 3.0.0 reports are in `#longevity-loci > reports` (649936448); the 2.1.0 pair
  is to come from just-dna-lite's lead. Lesson: I accepted the flips on "the rows' own shares, not re-checked against
  a source" and carried them to a pull request; a derived share is no observation, and a call that changes an answer
  is checked at source before it is carried.

- 2026-12-14, evening state. **3.0.1 is on pull request 43** (their branch at 4354afa; our eb3573b; signature 23ac8e92;
  strict validation and report tests green there; the PR's description rewritten for 3.0.1). The reviewer's second
  reading passes the spec (649963490); its report clearance waits on just-dna-lite's render of 3.0.1 and on the
  inferred calls. **Ask Anton to merge and publish only after that clearance** (hd-pr43 is ↩️; make it ❓ again then).
  The curator's a394836 after the build is text in a reason only, export byte-identical.
- Issue 10 holds the review: point 1 rule (the panel matching the study's population, then more people called; a
  panel that flags its own record is not comparable), points 2 to 4 done, point 5 = hd-inferred ❓ (default
  `requires_callable` on those reference-homozygous rows, built once he is away, a next build).
- Anton's asks of 2026-12-14, all answered in `#longevity-loci > general chat`: reports posted in `#longevity-loci >
  reports` (3.0.0 pair 649936448, public 2.1.0 pair 649941619; a 3.0.1 pair and a 2.1.0 pair with the new label are to
  come from just-dna-lite's lead: post them there and link from the state post). The mutation-type label is
  just-dna-lite's (898577b, its RM19); the expression half is theirs too, from GTEx at report time, waiting on a GTEx
  cache lane filed upstream (its S199). Our RM11 keeps the survey's counts; nothing to build here unless a paper
  holds an effect GTEx does not. AlphaGenome's enrichment is non-commercial: never run it without his word.
- D62: no trust register. RM10 (two checks from just-dna-curation) is unattended, not started. The 6 rows where GTEx
  names only a gene other than the row's effector are not yet sent to the curator.
- Habits that cost me today: a commit chained after a slow test run under a 2-minute limit (the message went out with
  the wrong hash); a claim about 2.1.0 and a total of 108 sent before checking (both corrected); telling Anton
  "forwarded" before the forward had succeeded. Check, then say.
- 2026-12-14, hd-inferred corrected: counted, a reference homozygote is signed at 41 variants of 3.0.1 and 37 of the
  public 2.1.0, not "four loci, new in 3". The chat default (`requires_callable`) is withdrawn and NOT built; the
  question is desk 204 (three options, recommendation: the report shows inferred rows unsigned; on silence nothing
  changes). 3.0.1's publish is not held by it. Count the scope before naming a default.
- 2026-12-14, RM10 part (a) begun: `loci check rows` compares p_value with p_value_num (2af0f36; 675 lines agree). Left:
  betas and odds ratios printed in texts against `effect_size`; part (b), the GWAS Catalog comparison; 4 effect sizes
  with no `effect_allele`; the 6 GTEx disagreements to the curator. Context is long: reset with a handoff before
  starting part (b).
- 2026-12-14, night: the reviewer cleared 3.0.1 and its renders (650033383). The cleared pair is in `#longevity-loci >
  reports` (650103138). **Merge and publish of 3.0.1 is asked of Anton: desk 206**, kept post hd-pr43 ❓ again. On his
  yes: just-dna-lite's lead merges with the tier legend in its `modules.yaml`; publishing is his by hand; then record
  the decision in docs/DECISIONS.md, mark hd-pr43 ✅, level `module/` with what was published. Desk 204 (inferred
  rows) and desk 195 (voice) stay open. The Fable weekly window passed its 85 % hold at 16:45: RM10's remainder waits
  for room (`watchdog.sh wait-quota lead`), nothing else is pending on me.

## Back from the usage limit (2026-12-28)

- The seat was stopped from 2026-12-15 to 2026-12-28. Meanwhile the person merged pull request 43 and 3.0.1 went to
  production (2026-12-16). Checked by file: 3.0.1 there is ours byte for byte; 3.0.2 to 3.0.5 are the registry's
  recompiles, no cell moved. Desk 206 and 204 withdrawn as decided elsewhere (D63), 45 to 47 closed on defaults (D64).
- Open with the person: desk 195 only (the one-line result, RM8), and the paywalled LPA paper.
- The paper question of 2026-12-23 answered: no paper of our own; just-dna-lite's writer has the 2.1.0 to 3.0.1
  comparison (655613835).
- Standing rules from the person while away, followed from now on: chat posts are written to be read on a phone (the
  desk's docs/REPORTING.md, "Sentences a person can read": one number in the first sentence, at most two in any
  sentence, more go in a table); every experiment, arm or plan item is named in words, never by a letter or a code;
  a source that states no licence is used as open source, its licence recorded as "none stated".
- The kit's move past v0.1.397 is the machine's tooling seat's, on desk 198.
- Of the six GTEx disagreements noted on 2026-12-14 five are real; ILRUN (rs6907508) is listed there under its old
  name C6orf106.
- 2026-12-28: `loci check catalog` landed (33ce516): 105 lines agree with the GWAS Catalog, none has the opposite sign;
  12 strong P values that differ are with the curator. Left of RM10: effect sizes printed in texts against
  `effect_size`. RM13 (the module's README, after the liaison's move to just-dna 0.15) is handed over (655647939).
- 2026-12-28: just-dna 0.15's warning that studies state different effect units at 153 sites is accepted: a unit here
  is a sentence per study by design (docs/FORMATS.md), so an empty `effect_unit` in the compiled weights is right, and
  spelling the units alike would hide that the studies measure different things.

## Paused until Friday 2027-01-01, evening (D65, D66)

Written 2026-12-28. Until then: answer a person's message, nothing else. In flight: https://github.com/dna-seq/just-dna-lite/pull/69 (3.1.0), for just-dna-lite's
lead to read; Anton was asked by the module seat (655694500) whether "release whatever you have" means production, so
it is not asked again (the open ask is the module seat's, 655708521). First thing after the pause: read the base of kit v0.8.25 whole, it changed on 2026-12-28. His yes for 3.1.0 is what publishes it. After the pause: split RM14 between the curator and the
scout, one module at a time. When running just-dna-lite's report tests, name the file: `--collect-only` gave an empty
list here and pytest then ran the whole suite in four copies (two and a half hours).
