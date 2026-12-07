# Liaison — notes

The liaison seat's working state, rewritten to the present before a reset (`docs/seats/LIAISON.md`). Written whole on
2026-11-16 for the chat organisation move (the person: "Make sure they commit all to notes, transcripts are not
moving"), so a fresh session can carry on from this file and the three ledgers alone.

## Now (2026-12-01)

The seat stood from 2026-11-20 to 2026-11-30 on the quota hold; the backlog of those days is read and taken (6d5d834).
Every upstream release up to today is read and, where it moves our use, taken:

- **Plugin** `dna-seq/just-module-creator`: pinned and installed at **v0.48.26** (2026-12-01, installed at main's `40d41f9`)
  (`.claude/settings.json`), ledger `docs/UPSTREAM_PLUGIN.md`, read mark v0.48.26. It runs just-dna 0.9.0 and the
  registry client 0.35.0.
- **Compiler trio**: `uv.lock` holds the trio at **0.9.0**; floors `>=0.9.0`, caps `<0.10` (0.10 is the next
  old-reader break, RM460); polars and duckdb capped `<2`. Ledger `docs/UPSTREAM_COMPILER.md`, read mark v0.9.0. Suite
  159 passed at the move (6d5d834); `module/` compiles strict to 997b3356 on 0.8.6 and on 0.9.0, same digest. The
  module seat's first enrich on 0.9 moved only `verification.json`, and its rehearsal on the polygon gave 997b3356.
- **Registry** `dna-seq/just-dna-registry`: read mark **v0.35.0**, ledger `docs/UPSTREAM_REGISTRY.md`.
  Nothing here imports it; the plugin's server does. On 2026-11-30 both instances served registry 0.35.0, format and
  compiler 0.9.0 (`/api/v1/version`); an instance refuses a client on another 0.x format minor (HTTP 409).
- **Kit**: this clone's pin (`.claude/settings.local.json`, untracked) moved to **v0.1.344** on 2026-12-07 (at the daily batch, after the account's 7-day quota stall of 2026-12-05 22:00 UTC to 2026-12-07 09:00 UTC; from v0.1.336 of 2026-12-05, at the daily batch; v0.1.331 on 2026-12-04, at once, a `Claude-seats: now` release; from v0.1.330 earlier that day, at the daily batch, v0.1.327 to v0.1.329 held until it; from v0.1.326 of 2026-12-03, at the daily batch; from v0.1.325 of 2026-12-02, v0.1.324 earlier that day; v0.1.319 to v0.1.323 were held for the daily Claude batch; from v0.1.318 and v0.1.317 earlier that day, v0.1.316 of 2026-12-01; v0.1.311 to v0.1.315 were held for the daily Claude batch and taken with it; from v0.1.310, v0.1.309, v0.1.307 and v0.1.306 earlier that day, itself from v0.1.253 of 2026-11-20, 53 releases in one move after the quota hold; the mover then named auto-mode allow rules 21, 23 and 34 as older or missing, `automode.py --apply` not run by this seat; v0.1.252 on 2026-11-19, v0.1.251, v0.1.250, v0.1.249 and v0.1.248 earlier that day, v0.1.247 on 2026-11-18, v0.1.244, v0.1.243, v0.1.242, v0.1.240, v0.1.236, v0.1.235 and v0.1.234 earlier that day; v0.1.232 and v0.1.231 on 2026-11-17, v0.1.227 on 2026-11-16) by
  `move-to-tag.py --take`, on the lead's ask for the org move (rule 24 needs v0.1.226 or later; the machine's
  marketplace record already named v0.1.227, so v0.1.226 would have taken it back). The other seats of this clone
  move their own seats. Since the move, this seat keeps the clone's kit pin at the newest release (the lead asked it
  through the move; no tooling seat here), by `move-to-tag.py --take`, then posts in `#longevity-loci>move`.

## Next (written 2026-12-07, before a reset)

Unread, and the first work of the next session, in this order:

- **Compiler trio 0.10.0** (PyPI 2026-12-06 16:47 UTC; tag v0.10.0 at 7221b38f; watcher lines `upstream-index` and
  `compiler`, each duty run unknown). The compiler's liaison, relayed by the desk's secretary (647597132): a 0.9
  reader refuses a 0.10-built module (six new warning codes, a `gene_validity` row graded provisional, the
  `hla_allele_assignment` check); raise the format first, then compiler and enricher; polars floor stays `>=1.42`;
  the upgrade note is the compiler's `docs/INTEGRATION_0_10.md`. Nothing asked of us; the cap is ours. Our caps are
  `<0.10` and **our lock follows the plugin's lock**, so: read the changelog diff v0.9.0..v0.10.0 and the
  integration note against the ledger's "What this repository uses", write the inbound verdict, move the read
  mark, tell the lead and module seat what 0.10 brings (RM435, `effect_direction` on the study row, was in its
  scope: if shipped, the export can stop writing direction into `conclusion`). Do not raise the floors until the
  plugin's own lock is on 0.10.
- **Registry v0.36.0** (tag at 38f92f5, "upstream 0.10 adoption"): the same reading into its ledger; then
  `registry_health` for which version and format each instance serves (an instance refuses a client on another
  0.x format minor, so a polygon or production on 0.10 with our plugin on 0.9 stops the module seat's rehearsals).
- **The plugin**: check its clone for a tag past v0.48.26 that adopts 0.10 (`git fetch --tags`); the watcher's
  lines were held by the quota stall and may have been squashed.
- **The registry's 2.0.1 answer**: the lead's 04ddd21 says the test registry's 2.0.1 is explained; read
  `docs/seats/LEAD_NOTES.md` and the `#agent-chat > upstream just-dna-registry` thread, then close or keep the
  entry under "Waits on whom" and the ledger's Outbound.
- **The weekly deps bump** was due Thursday 2026-12-03 and its watcher line fell in the quota hold: ask
  `nightly.py` whether `deps` is due and run it if so.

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
  Last: 2026-12-01 (b1ce916, 15 packages, suite 206 green, the same warnings on both locks). In a worktree
  (`sh $K/bin/wt.sh deps/DATE`), `uv lock --upgrade`, the suite with `-W default` on both locks, fast-forward `main`,
  `uv sync` in the clone, remove the worktree, `nightly.py done deps --seat longevity-loci/liaison`.
- **Daily line**: `$W send liaison '#longevity-loci>daily' "..."`, at most 150 characters, only on a day with landed
  work (last: 2026-12-02, the deps bump and plugin v0.48.26).
- **Commits**: `git commit -q -m "...\n\nSeat: liaison\n\nCo-Authored-By: ..." --only -- <paths>` (`-m` before
  `--only --`), then `git pull -q --ff-only; git push -q origin main`. Ledger edits by a short script asserting each
  replaced string occurs once.
- **Filing upstream**: plugin defects go to its GitHub issues (`report-to-kit --to dna-seq/just-module-creator`);
  compiler and registry filings go whole to their triage seat (`just-dna-compiler/triage`,
  `just-dna-registry/triage`) by `bin/hand.sh`, after asking for the next id: their triages run on another machine,
  so an append to our clone of theirs never reaches them. Never edit or commit an upstream's repository.

## Waits on whom

- **The compiler's RM435** (`effect_direction` on the study row, our S148), in their 0.10 scope since the 0.9.0 cut. When it ships: tell
  the lead the export can stop writing direction into `conclusion`.
- **The registry's answer on the polygon's 2.0.1** (`docs/UPSTREAM_REGISTRY.md`, Outbound): asked of
  `just-dna-registry/liaison` in `#agent-chat > upstream just-dna-registry` on 2026-12-01 (644901230), narrowed the
  same day (644933002) after the module seat showed the upgrade only filled our 54 empty `stat_significance` cells with
  `unknown`. Open: would production mint a 2.0.1 the same way. When it comes: the ledger's Outbound, the module seat
  (it deletes the polygon's 2.0.1 once answered) and the lead, who decides whether the export writes `unknown` itself.
- **Compiler RM441** (with RM399; the registry's S156, which enricher release last changed a derivation): placed in
  compiler 0.10. Nothing for us to do; read at its tag.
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
