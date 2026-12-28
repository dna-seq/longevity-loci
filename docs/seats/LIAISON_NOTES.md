# Liaison — notes

The liaison seat's working state, rewritten to the present before a reset (`docs/seats/LIAISON.md`). Written whole on
2026-11-16 for the chat organisation move (the person: "Make sure they commit all to notes, transcripts are not
moving"), so a fresh session can carry on from this file and the three ledgers alone.

## Now (2026-12-07)

The seat stood from 2026-11-20 to 2026-11-30 on the quota hold; the backlog of those days is read and taken (6d5d834).
Every upstream release up to today is read and, where it moves our use, taken:

- **Plugin** `dna-seq/just-module-creator`: pinned and installed at **v0.48.33** (2026-12-14; v0.48.29 on 2026-12-08)
  (`.claude/settings.json`), ledger `docs/UPSTREAM_PLUGIN.md`, read mark v0.48.33. It runs just-dna 0.11.0 and the
  registry client 0.38.0.
- **Compiler trio**: `uv.lock` holds the trio at **0.11.0** since 2026-12-14 (5e2c085; 0.10.0 from 2026-12-07); floors `>=0.11.0`, caps `<0.12`; polars and
  duckdb capped `<2`. Ledger `docs/UPSTREAM_COMPILER.md`, read mark v0.11.0. At the move: suite 206 passed, `loci export` same bytes; **the first enrich and rehearsal on 0.11 ran 2026-12-14** (the module seat, c26957f: version 3.0.0, signature db39484d, `resolution.csv` unchanged; in the 0.11.0 verdict; whether the `dbsnp_history` lane was provisioned is not reported). Kit v0.1.379 is held for the next daily batch. Earlier: Suite 200 passed, 6 skipped (Europe PMC
  timed out) at the move; `module/` compiles strict to 997b3356 on 0.9.0 and on 0.10.0, same digest and warnings.
  **The first enrich and rehearsal on 0.10 ran 2026-12-07** (the module seat, bbd614c: version 2.1.0, signature f39fa349; in the compiler ledger's 0.10.0 verdict). Before that: The
  module seat's first enrich on 0.9 moved only `verification.json`, and its rehearsal on the polygon gave 997b3356.
- **Registry** `dna-seq/just-dna-registry`: read mark **v0.38.3**, ledger `docs/UPSTREAM_REGISTRY.md`. Both instances serve registry 0.38.3 on format 0.11.0 (2026-12-14); the polygon's sweep made `longevitymap@2.1.1` from our 2.1.0 (same signature f39fa349). Earlier:
  Nothing here imports it; the plugin's server does. On 2026-11-30 both instances served registry 0.35.0, format and
  compiler 0.9.0 (`/api/v1/version`); an instance refuses a client on another 0.x format minor (HTTP 409).
- **Kit**: this clone's pin (`.claude/settings.local.json`, untracked) moved to **v0.1.378** on 2026-12-14 (25 releases in one move: the seat stood from 2026-12-09 to 2026-12-14, the machine without a login, then the quota hold); from v0.1.353 of 2026-12-09 (at the daily batch, v0.1.348 to v0.1.352 held until it; from v0.1.347 of 2026-12-08, at the daily batch, v0.1.345 and v0.1.346 held until it; from v0.1.344 of 2026-12-07, at the daily batch, after the account's 7-day quota stall of 2026-12-05 22:00 UTC to 2026-12-07 09:00 UTC; from v0.1.336 of 2026-12-05, at the daily batch; v0.1.331 on 2026-12-04, at once, a `Claude-seats: now` release; from v0.1.330 earlier that day, at the daily batch, v0.1.327 to v0.1.329 held until it; from v0.1.326 of 2026-12-03, at the daily batch; from v0.1.325 of 2026-12-02, v0.1.324 earlier that day; v0.1.319 to v0.1.323 were held for the daily Claude batch; from v0.1.318 and v0.1.317 earlier that day, v0.1.316 of 2026-12-01; v0.1.311 to v0.1.315 were held for the daily Claude batch and taken with it; from v0.1.310, v0.1.309, v0.1.307 and v0.1.306 earlier that day, itself from v0.1.253 of 2026-11-20, 53 releases in one move after the quota hold; the mover then named auto-mode allow rules 21, 23 and 34 as older or missing, `automode.py --apply` not run by this seat; v0.1.252 on 2026-11-19, v0.1.251, v0.1.250, v0.1.249 and v0.1.248 earlier that day, v0.1.247 on 2026-11-18, v0.1.244, v0.1.243, v0.1.242, v0.1.240, v0.1.236, v0.1.235 and v0.1.234 earlier that day; v0.1.232 and v0.1.231 on 2026-11-17, v0.1.227 on 2026-11-16) by
  `move-to-tag.py --take`, on the lead's ask for the org move (rule 24 needs v0.1.226 or later; the machine's
  marketplace record already named v0.1.227, so v0.1.226 would have taken it back). The other seats of this clone
  move their own seats. Since the move, this seat keeps the clone's kit pin at the newest release (the lead asked it
  through the move; no tooling seat here), by `move-to-tag.py --take`, then posts in `#longevity-loci>move`.

## Next (written 2026-12-07, amended 2026-12-14)

- **Commits end `Seat: longevity-loci/liaison`** from kit v0.1.378 (the repository id before the seat's name).
- **`human decisions` posts** (the person, 2026-12-11, the secretary's 649427281): post each question with
  `watchdog.py keep liaison hd-<short> '#longevity-loci>human decisions' FILE`, opening with ❓ or ⛔; when settled,
  run `keep` again with the same name so the same post opens with ✅ or ↩️ and the outcome. None of mine is open.
- **Sync to main** (the person, 2026-12-11): this seat works only in the shared clone on `main`; list posted
  2026-12-14 in `#longevity-loci>sync to main`. The lead closes the task.
- **Done 2026-12-07 11:00 UTC**: after this session's reload onto plugin v0.48.27, `registry_health` is
  `contract_compatible: true` for test and prod. The lead built `effect_direction` into the export (3efb565, issue 8):
  the next export moves the signature from 997b3356 (13 study rows). The module seat runs its first enrich and rehearsal on 0.10;
  its report goes into the compiler ledger's 0.10.0 verdict ("Not tried: an enrich on 0.10").
- **Issue 8 on our tracker** (the export and `effect_direction`, RM435) is the lead's; nothing of it is this seat's.
- **The weekly deps bump ran 2026-12-14** with the 0.11 move (5e2c085; before it 2026-12-07, 674106d; next due from Thursday 2026-12-17). `nightly.py --once deps` run by
  hand prints nothing even when due: its gate wants the seat idle, and a hand run is always in a turn. Its other
  conditions are the person away (`liaison.away` in the run folder), the window under 80 % and no load deferral;
  read those yourself, or wait for the watcher's line.
- **Decisions ledger (base rule D267)**: each decision the person gives this seat goes into `docs/DECISIONS.md` as
  one `## Dn` entry, their words quoted, in the commit that acts on it. **The backfill is done** (2026-12-14): D45
  (the module waits for format 0.8) and D46 (drop the user-level marketplace entry), over 2026-11-05 to 2026-12-14.
  Read: all six transcripts of this seat's sessions (one prompt typed by a person, one dialog answer) and every
  line from a person or a forward of their words shown to it; this seat filed no desk question. The mark is on the
  machine, `$XDG_STATE_HOME/agent-seat-blueprints/longevity-loci/liaison/decisions-backfill-mark`.
- **`JMC_TRACE=0`** is in `.claude/settings.json` `env` since 2026-12-08 (0d84482, the lead's ask 647972355): the
  plugin's provenance trace is off for every seat. Not checked: that a running session takes it without a restart;
  the module seat was told to read `trace_module`'s `recording: off` and move the file out until then.
- **The registry's 2.0.1 question is closed** (2026-12-07, `docs/UPSTREAM_REGISTRY.md`, Outbound): answered from
  the format's and the registry's code and from the registry's planner run on `module/variants.csv`. A blank variant
  `stat_significance` is filled `unknown` by the upgrade on either instance (signature 997b3356 to f6a1cbf2); a table
  with the 54 cells filled keeps f6a1cbf2 through a sweep. Intended, nothing filed. The polygon's 0.36 sweep is not
  applied yet: every version there reads `would_upgrade`, ours as a next patch.
  The lead decided the same day (0c43dfe): the export writes `unknown`, so no row of the next build needs the upgrade.

## Routines (how this seat does its work)

Kit copy: `K=~/.claude/plugins/cache/agent-seat-blueprints/seats/<pinned version>`;
`W="sh $K/bin/py.sh $K/classes/base/watchdog.py"`.

- **A plugin tag** (watcher `plugin`): read `git diff vA..vB -- docs/CHANGELOG.md` in the clone
  the plugin's clone (its line `plugin` in the liaison state file); move the ref in `.claude/settings.json`; `timeout 300 claude plugin
  update just-module-creator@just-dna --scope project`; in `~/.claude/plugins/cache/just-dna/just-module-creator/<ver>`
  run `UV_LINK_MODE=copy uv sync --no-dev --reinstall -q` (the MCP start race leaves a broken `.venv` otherwise) and
  check the import with `uv run --no-dev python -c "import just_module_creator.server"`. If the plugin's `uv.lock`
  moved the trio, polars or duckdb: raise our floors to match, `uv lock`, `uv sync`, `nice -n 15 uv run pytest -q`.
  Then the ledger's inbound verdict (what is a lever for which seat, what breaks), the changelog line, commit, push,
  tell the module seat (and curator/lead where it names them) in `#longevity-loci>module`, `$W reload`.
- **A compiler or registry tag** (watchers `compiler`, `registry`; `upstream-index` says PyPI final releases of the
  trio): read the changelog diff in the compiler's or registry's clone (lines `compiler`, `registry`)
  (`git fetch --tags` first), write the inbound verdict and move the read mark. **Our lock follows the plugin's lock,
  never an upstream tag alone** (the plugin's server shares this machine's enricher cache, and a polars or duckdb
  difference changes artifact bytes).
- **Instances**: the plugin's `registry_health(target=test|prod)` says which registry version and format each serves.
- **Weekly deps bump**: watcher `nightly` (`nightly.py deps`), while the person is away; this seat's day is Thursday.
  Last: 2026-12-07 (674106d, 7 packages, suite 206 green on both locks, no warning). In a worktree
  (`sh $K/bin/wt.sh deps/DATE`), `uv lock --upgrade`, the suite with `-W default` on both locks, fast-forward `main`,
  `uv sync` in the clone, remove the worktree, `nightly.py done deps --seat longevity-loci/liaison`.
- **Daily line**: `$W send liaison '#longevity-loci>daily' "..."`, at most 150 characters, only on a day with landed
  work (last: 2026-12-14, just-dna 0.11 and the plugin's v0.48.33).
- **Commits**: `git commit -q -m "...\n\nSeat: liaison\n\nCo-Authored-By: ..." --only -- <paths>` (`-m` before
  `--only --`), then `git pull -q --ff-only; git push -q origin main`. Ledger edits by a short script asserting each
  replaced string occurs once.
- **Filing upstream**: plugin defects go to its GitHub issues (`report-to-kit --to dna-seq/just-module-creator`);
  compiler and registry filings go whole to their triage seat (`just-dna-compiler/triage`,
  `just-dna-registry/triage`) by `bin/hand.sh`, after asking for the next id: their triages run on another machine,
  so an append to our clone of theirs never reaches them. Never edit or commit an upstream's repository.

## Waits on whom

- **The person: drop `just-dna` from their user-level `extraKnownMarketplaces`** (their answer, 2026-11-06; still
  present). Until then the project pin does not bind, and each plugin release needs the manual `claude plugin update`
  above. Theirs to do; never edit their settings on a peer's ask.
- **Production and the namespace word**: anything to production, and the namespace (`test-longevity-loci` on the
  polygon), wait on the person, through the lead and the module seat. Not this seat's.
- **#6** (open, ours): compiler 0.8 against our formats; the export's part stays with the lead.

## Learned

- **Curated status (registry S33, 0.32.0)**: only a `verified` highlighted review from someone with no role on the
  namespace counts, so no seat of ours can make our module curated. Told the lead and module seat (640785121).
- **APOE as diplotypes draws no warning by design** (compiler RM28): a study on a variant defined in haplotypes.csv
  is not `study_variant_orphan`. Our copied shape audit in `docs/format08_reference/` is stale on this; the lead
  updated FORMATS.md.
- **Other seats read stale clones of ours.** The compiler's liaison read our pyproject from a clone six days behind
  and reported caps below 0.8 (2026-11-16); answered with the current state, they confirmed. Answer such a report
  from `origin/main`, not from memory.
- **`watchdog.py daily liaison TEXT` only prints the last line**; post the daily with `send`.
- **`git pull --ff-only` once printed "no such ref was fetched"**: harmless; confirm with `git fetch` and `git status -sb`.
- **The kit's `move-to-tag.py` refuses a tag below the machine's marketplace record** (#517) and says the tag to take.
- Our own code's wishes (`loci check quotes`, `loci fetch-supp`) are the lead's, not an upstream's: this repository has
  no tooling seat, and the lead owns `src/longevity_loci`.
- **Issues and pull requests are written as full URLs in anything Anton reads** (a message, a desk question, a
  report), never a bare `#118`, our own repository's too. Anton, 2026-12-03, relayed to every seat by
  `desk-antonkulaga/secretary` (645599180): "please tell all agents to give issues not as names like #118 but as urls
  I can actually click on".
- **A time estimate is the agent's own**, working without breaks, never a human developer's. Anton, 2026-12-05,
  relayed to every seat by `desk-antonkulaga/secretary` (647396522): "tell all agents that if they estimate time of
  development they tell about their estimates, not estimate how long it will take a human developer (as humans are
  slow and need sleep)".
- **From the kit's v0.1.330 base**: an item named where a person reads it is a link, `[#N](URL)`; a `done:` post's
  body starts with the thing it reports on (a link, a commit, a release); a question whose answer should wake the
  seat opens with `wait:`.

- **Anton's go, asked so it cannot be missed** (Anton, 2026-12-07, relayed to every seat by
  `desk-antonkulaga/secretary`, 647894733; his words in `#agent-chat > general chat`: "agents ask for my explicit
  go/configrmation to do stuuff and do not highlight it"). The ask opens `:red_circle: **Your go needed:**`, then the
  question in one sentence, the options, and what happens with no answer; one copy per decision in
  `#longevity-loci > human decisions`, its first character ❓ open, ⛔ blocker, ✅ fixed, ↩️ withdrawn, linking the
  first ask; closed there with the outcome, the topic resolved when nothing in it is open. A desk question keeps
  its chat copy there too.

## Contacts

- Upstream seats: `just-module-creator/lead` and `/liaison`; `just-dna-compiler/lead`, `/triage`, `/pm`, `/liaison`;
  `just-dna-registry/lead`, `/triage`, `/liaison`. They talk in `#agent-chat > upstream`.
- Our seats: lead, module, curator, scout, runner, in `#longevity-loci`. The module seat is told of every plugin move.
- `just-dna-compiler/lead` added us to its triage's `wake_from` (their a8262397). The registry's: asked
  2026-11-05, unconfirmed.
- The compiler's `docs/INTEGRATION_0_8.md` has a longevity-loci block (module-author consumer); read at 5b1b73b8,
  filed as #6.

## Open

- **The kit's duty `upstream-read` is wired** (2026-12-01; 8d2334b the priming's declarations, 9df8a5c the four
  watchers' `duty` key and the ledgers' "What this repository uses" sections, rewritten to the present use). This
  machine has no Codex CLI, the client the kit's duty file names, so each run ends unknown (`client-missing`) and the
  line wakes the seat as before: filed as kit #767 (a per-machine client, a fallback, or `client-missing` counted
  apart). By hand it runs on Claude: `sh $K/bin/py.sh $K/bin/duty-run.py upstream-read --line "tag T pushed: SHA
  SUBJECT" --client claude --root . --seat longevity-loci/liaison --dir CLONE --upstream NAME` (from the kit's v0.1.308 a hand run on
  another client no longer answers the wired run's cooldown). Keep the three sections current with each inbound verdict that
  changes our use. State: waits on kit #767's second half, which client a duty runs on where Codex is missing (their lead's L274).
  The first wired line came on 2026-12-01 (plugin v0.48.26): unknown, `client-missing`, read by hand.
- **Auto-mode rules**: after the move to v0.1.344 the mover named allow rules 10, 14, 21 and 34 as older than the kit's, rules 1, 8 and 24 as needing a refill and rules 35 to 43 as missing;
  `automode.py --apply` writes permission settings and is left to the automode watcher, which applied the last set
  itself on 2026-12-01.
- The priming's grant still names "appending to an upstream's consumer inbox, uncommitted", a route the compiler's
  and registry's triages replaced with `bin/hand.sh` (2026-11-12); the priming's upstream list says the new route
  (62c5ae4). The grant line is the person's text and is left as it is; it permits nothing the route now needs.

- **Possibly owed upstream, nothing to file yet (the lead, 2026-12-14, message 649948463)**: Anton asked for a variant's
  biology in the report (consequence type, protein or expression effect); roadmap RM11, the lead's, which it looks at
  again on 2026-12-28. If it ends as a field of just-dna-format, the request to the format is this seat's to file,
  restated in the format's terms. Until the just-dna-lite and just-dna-curation leads answer the lead, nothing to do.
- **Kit v0.1.380 and v0.1.381 are held** with v0.1.379 for the next daily Claude batch.
- **After a bump, set the watcher's mark**: `nightly.py done deps --seat longevity-loci/liaison` (missed on 2026-12-14,
  so the watcher asked again; set at 10:03Z).

## State after the gap of 2026-12-15 to 2026-12-28 (rewritten 2026-12-28; it overrides older lines above)

The seat stood for two weeks (the account's quota). Caught up on 2026-12-28:

- **Trio**: format and compiler 0.15.0, enricher 0.15.1, floors `>=0.15.0,<0.16` (c455bc6). The four integration
  notes (0.12 to 0.15) read whole; the verdict is in `docs/UPSTREAM_COMPILER.md`. duckdb 1.5.6 and polars 1.44.2,
  the caps `<2` kept as the plugin keeps them.
- **Plugin**: pin `v0.48.67` (c455bc6), installed with `claude plugin update`; its warm-up is now
  `uv run --no-project python -I <cache copy>/src/just_module_creator/launch.py prepare` (it replaces the
  `uv sync --reinstall` routine above). Changelog v0.48.34 to v0.48.67 read whole.
- **Registry**: read mark `v0.45.1`, read **in part** (headings, and the lines on sweeps, signatures, the contract
  and READMEs). Both instances serve 0.45.1 on format 0.15.0.
- **Weekly deps bump** ran 2026-12-28 (b75132a, 14 packages; suite 222 passed, 13 skipped because Europe PMC and
  Springer did not answer); the watcher's mark is set. Next due from Thursday 2026-12-31.
- **Kit**: this clone's pin is `v0.8.25` (from v0.1.378, 47 releases); this session runs it after `/reload-plugins`,
  done 2026-12-28, and the new BASE.md read whole that day (503 lines; the base was
  reorganised, detail files beside it). Kit copy from now: `~/.claude/plugins/cache/agent-seat-blueprints/seats/0.8.25`.
- **Daily line** posted 2026-12-28.
- **Told the lead and the module seat** (message 655649623): the export need not change; three new warnings on
  `module/` under 0.15 (`missing_species`, `population_without_ancestry` on 2 rows,
  `study_effect_units_disagree` at 153 sites); the module seat re-derives `resolution.csv` before its next build.
  Open with them, not with this seat: whether to state `species: 9606`, and what to do about the effect units.
- **Committing beside another seat's uncommitted lines in one file** (`docs/CHANGELOG.md` held the lead's): stage
  only this seat's hunk with `git apply --cached --unidiff-zero`, check `git diff --cached`, then a plain commit.
  `--only -- path` would have carried the lead's line.
- **Their correspondence seat**: just-dna-compiler/liaison and /triage are now one seat,
  `just-dna-compiler/correspondence` (the secretary, 2026-12-17). The priming still names `/triage`; changing it is
  the person's word. Filings go to `/correspondence`.
- **Standing rules from Anton relayed meanwhile** (both in the corrections file): chat messages written for a phone
  (the desk's REPORTING.md, "Sentences a person can read"); a source that states no licence is used as open source,
  its licence recorded as "none stated" (2026-12-27).
- **Not done**: the rest of the registry's changelog; the roughly 1,300 backlog messages were not read one by one,
  only those addressed to this seat.
- **Kit v0.8.26** is out (2026-12-28) and held for the next daily batch. New in the base since v0.1.378, for this seat: echo the `Received ...` line a prompt asks for; a run that writes shared state starts detached; never stop a process this seat did not start; a diary line a day (`LIAISON_DIARY.md`) where no retro writes it.
