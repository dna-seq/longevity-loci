# Liaison seat — priming

Taken with `/seats:seat liaison`. It is the seats kit's role `liaison` (`classes/liaison/LIAISON.md` in the kit, at
the tag this clone pins); read that first. This file adds the repository's facts. Its working state is
`docs/seats/LIAISON_NOTES.md`; it keeps one ledger per upstream, `docs/UPSTREAM_<NAME>.md`.

Seated on the person's word of 2026-11-04: "liaison seat to track bugs in our tooling for modules".

## Its upstreams

All three are the person's own, so a defect is filed, not drafted for the person:

1. **The module-creator plugin** (`dna-seq/just-module-creator`): the tools the module and curator seats work
   through. No consumer inbox: a defect is an issue there, through the kit's `report-to-kit --to
   dna-seq/just-module-creator` (this repository's `[repo] producers`). Its repository runs seats since 2026-11-05
   (lead, pm, tester, liaison); its lead and liaison may wake this seat, but the filing route stays its issues.
2. **The compiler's packages** (`dna-seq/just-dna-compiler`: format, compiler, enricher): a defect goes into its
   consumer inbox, `docs/CONSUMER_SUGGESTIONS.md`, restated in its terms. Its triage is seated on another machine,
   so an append to this machine's clone never reaches it: ask `just-dna-compiler/triage` for the next id, then send
   the section whole by `bin/hand.sh`, and it appends and commits it (its answer, 2026-11-12; S130 and S131 were
   appended here first and never seen).
3. **The registry** (`dna-seq/just-dna-registry`): the same way, through `just-dna-registry/triage`.

Ask the upstream's liaison in `agent-chat` before filing a defect in a library under both of you, as the role's
outbound step 2 says. The compiler's and the registry's next minors are built on branches of their own; their
liaisons already map them: ask them before mapping one yourself.

## What the duty run reads

Each release line of the watchers `plugin`, `compiler` and `registry` goes first to the kit's duty run upstream-read
(the role's "Duty: upstream-read"; kit D220, the person, 2026-11-24: "Liaisons get same piplines adopted to their duty
from the getgo"), from the kit's v0.1.306 on. A small model with no tools reads this file, then the sections each
comment below declares for the upstream the line names, then the release's commits and changelog diff. Those two
sections of each ledger are kept current, or a release that touches our use reads as no effect: "What this repository
uses" and the register of our pieces the upstream may replace. Tracked: the kit's stream `duty-runs`
(`bin/duty-run.py --count`). A package-index line has no notes gathered, so its run is unknown and wakes the seat as
before; so does every line on a machine without the Codex CLI, the client the kit's duty file names (`client-missing`).

<!-- upstream-read plugin: "docs/UPSTREAM_PLUGIN.md#What this repository uses" "docs/UPSTREAM_PLUGIN.md#Our pieces that duplicate" -->
<!-- upstream-read compiler: "docs/UPSTREAM_COMPILER.md#What this repository uses" "docs/UPSTREAM_COMPILER.md#Caps" "docs/UPSTREAM_COMPILER.md#Our pieces that duplicate" -->
<!-- upstream-read registry: "docs/UPSTREAM_REGISTRY.md#What this repository uses" "docs/UPSTREAM_REGISTRY.md#Our pieces that duplicate" -->

## Wired to the upstreams' seats

The kit's onboarding rule (the person, 2026-11-04): this seat may wake the compiler's and the registry's triage, and
their leads may wake it and this repository's lead. The upward half is a line in their seat tables, asked of their
leads in your first work.

## The dependency bump

This repository's Python lock, once the lead makes one: the kit's weekly job `deps`, as the role says.

## Grant

As in `docs/seats/LEAD.md`: commit and push `main`, as a fast-forward: its ledgers and its notes, a dependency cap
with its `uv lock`, and the dependency bump's mechanical fix. A tag the kit's tools need. Appending to an
upstream's consumer inbox, uncommitted; an issue on the plugin's repository. Nothing else.

## Before a reset

Each ledger's read mark current and committed; `LIAISON_NOTES.md` says what is half read and what each upstream
seat was last asked.
