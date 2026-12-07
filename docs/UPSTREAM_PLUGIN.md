# Upstream ledger: the module-creator plugin

`dna-seq/just-module-creator`, tags `vX.Y.Z`: the tools the module and curator seats build the annotation module
with. Kept by the liaison seat (`docs/seats/LIAISON.md`); another seat that meets a symptom in the plugin sends it
there rather than writing here. The plugin's repository keeps no consumer inbox: a defect goes to its issues,
through the kit's `report-to-kit --to dna-seq/just-module-creator`. Since 2026-11-05 it runs seats (lead, pm,
tester, liaison); its lead wakes on this seat and may wake this seat and our lead (our cdd95d3), for a release or
a change to the tool surface we rely on.

Watched on the liaison's machine from a clone outside this repository (its line `plugin` in the liaison state
file): `[seat.liaison.watch.plugin]` says each new tag.

## Read mark

**`v0.48.28`**, the tag `.claude/settings.json` pins (2026-12-07). Before it `v0.48.27` (2026-12-07). Before it `v0.48.26` (2026-12-01). Before it `v0.48.25` (2026-11-30); `v0.48.16` to `v0.48.25` read in one sitting, the seat having stood from 2026-11-20 to 2026-11-30 on the quota hold. Before it `v0.48.15` (2026-11-19). The first mark, `v0.48.0` (3dd8c2a), was
fast-forwarded: no release before it was read.

**The pin does not bind on this machine.** The person's user settings declare the marketplace `just-dna` with no
ref, and that entry outranks the project's: the client refused `marketplace add 'dna-seq/just-module-creator#v0.48.2'
--scope project` ("its source doesn't match its extraKnownMarketplaces entry in user or managed settings"), and
`plugin update` installs `main`'s head. Seen 2026-11-06: the installed copy was 0.48.0 at `d0f710b` (not the tag)
while the pin named v0.48.1; updated, it is 0.48.2 at `1b622ff`, the tag plus one notes commit, the same code.
The person's answer (2026-11-06): drop the user-level entry, so the repository's pin binds; theirs to do,
since it is their settings file. Still present on 2026-11-09, so the copy is updated by hand to the pinned
release: `claude plugin update just-module-creator@just-dna --scope project` installed 0.48.26 on 2026-12-01 at
`40d41f9`, main's head: the tag `a313e4b` plus three commits of notes and docs, the same code (0.48.25 at `ae4bbb8`
earlier that day, 0.48.15 on 2026-11-19 before it). The
user-level entry was still present that day.

## Backlog

None: nothing before `v0.48.0` is read, since nothing here used it.

## What this repository uses

Kept current: the duty run upstream-read is handed this section and the register below (docs/seats/LIAISON.md).

The plugin `just-module-creator@just-dna`, enabled for every clone and pinned at a tag in `.claude/settings.json`,
loaded by every seat's session. Which single tools each seat calls is not counted here; by seat:

- **The curator and the scout**: the skill `find-evidence` and the server's literature tools (search, a citation or
  an identifier looked up, open-access full text, a paper's supplementary files).
- **The module seat**: the authoring and publishing skills, and the server's tools to describe tables, lint,
  validate, enrich and compile `module/` strict, compute its signature, and the registry tools (health, validate,
  check, publish, download) against the test instance.
- **Its lock sets ours**: the versions of `just-dna-format`, `just-dna-compiler`, `just-dna-enricher`, polars and
  duckdb its server runs are the ones our `uv.lock` follows, since the server shares this machine's enricher cache
  and a polars or duckdb difference changes artifact bytes. A release that moves any of them, or the registry client
  it carries, moves our floors and caps.
- **Its server on this machine** (the section below): how it starts, its `.venv`, its proxy and cache settings.

## Its server on this machine

2026-11-09: after the update to 0.48.4 its MCP server did not connect (`ImportError: FastMCP server support is not
installed`). Ours, not the plugin's: the install's `.venv` held packages with files missing (`mcp/client/`,
`starlette.applications`) that their own RECORD lists; the 0.48.2 install was broken the same way, the 0.48.0
one whole. Likely several sessions starting `uv run` on a fresh `.venv` at once (the kit's #300, the MCP start
race). Repaired with `UV_LINK_MODE=copy uv sync --no-dev --reinstall` in the install directory. Routine after each
plugin update: that sync once, then the sessions reconnect (`watchdog.py reload --mcp`).

## Its move to 0.8 (done)

Done with `v0.48.7` (2026-11-12): the trio `>=0.8.4,<0.9`, `just-dna-registry>=0.29.1`, polars and duckdb still
`<2`. Our side moved the same day (`docs/UPSTREAM_COMPILER.md`, "Caps"). What follows is the state before it.


The plugin caps the compiler's trio below 0.8 until 0.8.0 is on PyPI and both registry instances serve it (read
from `/api/v1/version` on each); its lead will post in `agent-chat > upstream` when it plans the move, so we
switch with it (2026-11-05, their 6c5e4ad). State that day: 0.8.0 on PyPI; both instances (prod and test) serve
registry 0.27.0, format 0.7.1, compiler 0.7.2. Our caps (`docs/UPSTREAM_COMPILER.md`, "Caps") lift with it.

## Inbound verdicts

- **`v0.48.28`** (2026-12-07, read that day from its changelog, `git diff v0.48.27..v0.48.28`; the duty run
  upstream-read could not run, no Codex CLI here, kit #767).
  - *Moves our lock:* nothing. Its `pyproject.toml` and `uv.lock` move only its own version; it runs just-dna
    0.10.0, polars 1.44.2 and duckdb 1.5.6 as before. Installed and its server's import checked.
  - *Levers, for the module seat:* `enrich_module` now says what the reference-allele check did: `ref_checked`
    counts the rows compared, `ref_not_checked` says why it did not run, and upstream's VRS shortfall (how many
    alleles carry no id, and why) stands beside `vrs_minted`. Before, a FASTA left unread read as a clean pass:
    read both on the first enrich on 0.10. With `sequence_uri`, one warning names the contigs the FASTA does not
    supply, grouped by reason. `different_events` calls a Y pseudoautosomal twin one place on two contigs.
  - *Nothing for us:* the same contig warning on `draft_from_cpic` and `draft_from_civic` (we draft from neither).
  - *Reads our file by its name:* `audit_module`'s derivation signal names the licence table as the file on disk,
    `licensing.csv` in `module/`, where it said `sources.csv`.
  - *Breaks:* nothing read in the diff; no tool of ours was run on it yet.

- **`v0.48.27`** (2026-12-07, read that day from its changelog, `git diff v0.48.26..v0.48.27`; the duty run
  upstream-read could not run, no Codex CLI here, kit #767).
  - *Moves our lock:* just-dna 0.10 adopted, the trio at `>=0.10.0,<0.11`, the registry client 0.36.0; polars
    1.44.2 and duckdb 1.5.6 as before. Ours follows the same day (docs/UPSTREAM_COMPILER.md, the 0.10.0 verdict).
    Installed and its server's import checked on 0.10.0.
  - *Fixed what stopped us:* the 409 both instances gave the 0.9 client since they moved to format 0.10.0.
  - *Levers, for the module seat:* `enrich_module` says per source how many answers came from the host's stored
    copy and how many live (`answer_usage`; the lookups and `refresh_sidecar` too);
    `audit_module(enriched_with="0.9.0")` names the derived tables a later enricher derives differently;
    `enrich_module(sequence_uri=...)` reads an indexed GRCh38 FASTA on the host for offline indels.
  - *Nothing for us:* `draft_from_clinvar`'s `panel_provenance:` block, `sequence_uri` on the CPIC and CIViC
    drafters, the IPD-IMGT/HLA wording, `refresh_sidecar` running STRchive's pass, F179's warning dropped, the
    pseudoautosomal line, pytest-xdist in its dev group.

- **`v0.48.26`** (2026-12-01, read that day from its changelog, `git diff v0.48.25..v0.48.26`; the duty run
  upstream-read could not run, no Codex CLI here, kit #767).
  - *Breaks us:* nothing. Its lock keeps just-dna 0.9.0 (all three), the registry client 0.35.0, polars 1.44.2 and
    duckdb 1.5.6, so our lock and caps stand; the weekly bump moved 19 other packages (fastmcp 4.2.6, httpx 0.29.0).
  - *Lever, for the module seat:* `enrich_module` lists in `par_twins_dropped` each Y twin of a pseudoautosomal rsID
    it recorded on X only, where it answered `warnings: []`, and `keep_par_twin=true` records both (F182). Our
    `module/resolution.csv` holds no row on X or Y today, so nothing changes in the build; it matters the day a locus
    in a pseudoautosomal region is curated.
  - Installed and its server's environment rebuilt (`uv sync --no-dev --reinstall`), `import
    just_module_creator.server` passes. No suite run here: nothing of ours moved but the pin.
- **`v0.48.16` to `v0.48.25`** (2026-11-20 to 2026-11-30, read 2026-11-30 from its changelog, `git diff v0.48.15..v0.48.25`).
  - *Breaks us, and the reason the pin moves:* **`v0.48.23` takes just-dna 0.9.0 and the registry client 0.35.0**, since
    both registry instances serve format 0.9.0 from 2026-11-28 and refuse a client on another 0.x minor on every guarded
    call. Our `v0.48.15` server (format 0.8.6) was refused: `registry_download` on the polygon answered "HTTP 409:
    just-dna-format contract mismatch: server 0.9.0, client 0.8.6" (the module seat, 2026-11-30; reads still answered).
    Our lock follows: the trio to 0.9.0, floors `>=0.9.0`, caps `<0.10` (`docs/UPSTREAM_COMPILER.md`). Its lock keeps
    polars 1.44.2 and duckdb 1.5.6, so our two caps below 2 stay.
  - *Levers, for the module seat:* `compile_module` returns `next_step` when strict refuses unplaced rows (0.48.18, F171);
    `enrich_module` lists a row whose rsID and coordinate are two different variants in `different_events`, where it
    answered a clean success (0.48.25, F181); `lookup_variant` by coordinate warns when the ClinVar answer is empty and
    names the rsID to ask by (0.48.25, F179); a table-level `record_override` keeps each move as its own record (0.48.24,
    F175); `registry_lane_lookup` says which lane release answered and how each key column was compared (0.48.16,
    0.48.23); `registry_rotate_key` for a leaked key (0.48.22); `provision_caches` says `fits: null` where the caches
    cannot go, and offers a `stale` lane again (0.48.17, 0.48.23).
  - *Changed under the seats:* fastmcp 4.2.5 and the MCP SDK 2.3.0 (0.48.19): on the wire Claude Code negotiates, a token
    given to `authenticate` is not stored on stdio (the message names the environment variable and the saved account),
    and `record_decision(basis="author")` asks the person through the host's input-required result (0.48.20, F172).
  - *Nothing for us:* 0.48.16's benchmark-identity test (F168), 0.48.24's six table dossiers and the two
    `check_identifiers` fixes for a module without `variants.csv` (ours has one), 0.48.21's and 0.48.17's 0.8.10 and 0.8.9
    floors (passed over: we go from 0.8.8 to 0.9.0).

- **`v0.48.15`** (2026-11-19). Its lock moves no package of ours (trio 0.8.8/0.8.6), so nothing here moves but the
  pin. RM32: `record_decision(basis="author")` asks the person to approve the paraphrase from inside the tool; a seat
  running unattended gets `approved: null` (labelled unseen), never a recorded approval. The provenance hook counts
  questions answered (no text). **F165 is a lever for the lead and the module seat:** the hook now also records a
  module table written through the shell (`Bash`), so `loci export` run in a session that has named `module/` to a
  plugin tool now leaves `module/logs/trace/*.jsonl`, which `module/logs/` tracks and a publish carries; `JMC_TRACE=0`
  still turns it off (see 0.48.14). F164 (`trace_module`'s states described), F94 and F93 (two dead fallbacks gone,
  no behaviour change).
- **`v0.48.14`** (2026-11-18). Its floors move to enricher 0.8.8 (RM445) and registry 0.32.0, so our enricher floor
  follows the same day (`docs/UPSTREAM_COMPILER.md`); format and compiler stay 0.8.6, polars 1.44.2, duckdb 1.5.6.
  **A host hook arrives with it** (RM31, the provenance ledger): on every Write or Edit, and after its literature,
  fetch, lookup and `record_decision` tools, it records metadata (queries, identifiers, article hashes and lengths,
  row hashes; never text or paths) into a per-session buffer, written to `<module>/logs/trace/*.jsonl` only when the
  session edits a top-level CSV beside a `module_spec.yaml` by hand. Our `module/` is written by `loci export`, so a
  ledger appears only if a seat hand-edits a module table; `module/logs/` is tracked, so such a file would be
  committed with the module and published with it. `JMC_TRACE=0` turns it off. *For the module seat:*
  `registry_publish` now requires the rehearsal name to equal `module.name` exactly (F160); `registry_upgrade_status`
  is new; `registry_claims` says `spellings` and `matched`; `registry_review(s)` say `curated` is a `verified`
  review from outside the namespace (S33); `trace_module` and `record_decision` are new. Install synced by hand;
  the import is clean.
- **`v0.48.13`** (2026-11-17). Nothing breaks; toolchain unchanged (format and compiler 0.8.6, enricher 0.8.7,
  registry 0.31.0, polars 1.44.2, duckdb 1.5.6); its enricher floor rises to 0.8.7, where our lock already is.
  *For the module seat:* `registry_publish` refuses a spec whose `module_spec.yaml` names another version, or a
  name differing by more than the rehearsal's `test_` prefix (F158); the pre-publish log check reads every file
  that ships from `logs/`, not only `*.log` (F159); `compare_to_published` names a table on one side only
  (`only_local`, `only_published`; F155). *A lever for the curator and the lead:* `search_trait_terms` finds a
  trait's ontology term (EFO, MONDO, OBA, HP, current and obsolete) by name through OLS4, so a term id comes from
  a search rather than memory (`lookup_identifier` only confirms an id already held). Install synced by hand; the
  import is clean.
- **`v0.48.12`** (2026-11-16). Its lock moves the enricher to 0.8.7 (floors unchanged), so ours follows the same
  day (`docs/UPSTREAM_COMPILER.md`). *For the module seat:* `compile_module` reports `toolchain`, the releases that
  wrote the artifact, and `compare_to_published` lists the published version's beside it, so a digest moved by
  another polars reads as that rather than as changed content; `registry_review(s)` say a highlighted review marks
  `curated` whatever its verdict (F154). *For the curator:* `lookup_old_assembly`'s `next_step` after a `none` now
  names only the neighbouring base, since 0.8.7's own text says the rest (F152). Install synced by hand; the import
  is clean.
- **`v0.48.11`** (2026-11-15). Nothing breaks; toolchain unchanged (the trio 0.8.6, registry 0.31.0, polars 1.44.2,
  duckdb 1.5.6). *Levers for the curator:* `lookup_old_assembly` names the rsID(s) GRCh37 dbSNP records at an hg19
  coordinate, never converting a position and never picking among candidates (an unreachable service is
  unchecked, not absent), for older papers that print only GRCh37 positions; `lookup_citation(pmcid=…)` returns the
  PMID it maps to as withheld, never filled. *For the module seat:* `enrich_module` now reports `build_diagnoses`
  (rows whose reference mismatch reads as hg19 coordinates) and `build_not_diagnosed`; `registry_claims` on a gene
  says it carries no conflict marker (F151); new registry tools for members, profile, reviews, stars, stats, a
  version's changelog and a card's subtitle without spending a version. Install synced by hand; the import is clean.
- **`v0.48.10`** (2026-11-14). Its floors move to just-dna 0.8.6 and registry 0.31.0, so ours follow the same day
  (`docs/UPSTREAM_COMPILER.md`). *A lever for the lead and the curator:* `registry_claims` says what every visible
  module's latest version holds for one variant (rsID, VRS id or `chrom:start:ref:alt`) or one authored gene, with
  the registry's disagreement marker passed through: a fact about two statements, never a verdict. 0.31.0 matches a
  spelling exactly (registry S32, undecided), so an empty answer is about the spelling asked, not the variant.
  *For the module seat:* `registry_search(pgs_id=…)`; account and organisation tools; a renamed namespace now moves
  on the saved account; `audit_module` no longer reports `checks_older_than_the_last_edit` (0.8's
  `verification_stale` covers it). Install synced by hand; the import is clean on 0.8.6, polars 1.44.2, duckdb 1.5.6.
- **`v0.48.9`** (2026-11-13). Its lock moves to just-dna 0.8.5 (floors stay 0.8.4), so ours follows the same day
  (`docs/UPSTREAM_COMPILER.md`). *For the module seat:* `remote_derive`'s `passes_report` is filled (F150, null in
  0.48.8) and no longer crashes on a spec holding `verification.json` (F149); `registry_lane_lookup` carries each
  lane's licence and redistribution terms (F148). Install synced by hand; the import is clean on 0.8.5.
- **`v0.48.8`** (2026-11-12). Nothing breaks; toolchain unchanged (the trio 0.8.4, polars 1.44.2, duckdb 1.5.6).
  *For the module seat:* `registry_lane_lookup` reads one snapshot lane a registry holds, by key, without a
  download (registry 0.30); `remote_derive` takes 0.30's `passes`, `live` (off by default) and an interval, and
  returns `passes_report`; `enrich_expression_effects(rows=true)` names, under `no_gene_candidates`, the MANE genes
  within reach of a position whose rows author no gene (hints only, nothing written). Install synced by hand.
- **`v0.48.7`** (2026-11-12): **just-dna 0.8.** Its server runs format, compiler and enricher 0.8.4 (polars 1.44.2,
  duckdb 1.5.6), so our caps below 0.8 lift with it, and the 0.8 adoption's mechanical half is done here the same
  day. 0.48.6 and earlier get HTTP 409 from both registry instances once they serve 0.8. *For the module seat:* the
  GWAS pass works again (RM428), at one request a second, and `enrich_gwas_effects` names a refused page size;
  `validate_module` is the compile's own pre-flight (0.8 runs the resolution step) and 0.8's eleven new warning
  codes are in the symptom table; `enrich_module` names `allele_mismatches` (0.8 writes no `not_found` row);
  `fetch_fulltext` tells an outage from an absent copy (F133); `lookup_citation(doi=…)` no longer puts a PMID in
  `pmid`; `registry_rename_namespace` is new; `opentargets enrich`, `ld-pairs` and `clinvar-gkm lookup` have no
  tool yet. Install synced by hand; the import is clean on 0.8.4.
- **`v0.48.6`** (2026-11-11). Nothing breaks; toolchain unchanged (trio below 0.8, polars 1.44.2, duckdb 1.5.6).
  *For the module seat:* `validate_module` now returns `warnings_summary` and `carried`; `enrich_gwas_effects` says
  the GWAS Catalog retired v1 (410) and that retrying or editing will not help (F146; the compiler's RM428, its
  fix on their main as f0433de5, not yet released); `remote_derive` and `remote_draft` name a 409 contract skew as
  the instance's (F144), which the polygon on format 0.8.0 now gives. Install synced by hand; the import is clean.
- **`v0.48.5`** (2026-11-10). Nothing breaks for us. *For the module seat:* `validate_module`, `compile_module`
  and the drafters now add `on_this_surface`, the plugin tool that does what an upstream message's CLI command
  names (F132), and `top_expression_effects` explains `gene_not_at_locus` in its result (F140). `registry_register`
  no longer echoes a reused install-id (F126). Its weekly bump moved duckdb to 1.5.6, as our lock has; the trio
  caps are unchanged (below 0.8; enricher 0.7.3, compiler 0.7.2, format 0.7.1), polars 1.44.2. Its install's
  environment synced by hand after the update, the routine above; the import is clean.
- **`v0.48.3`, `v0.48.4`** (2026-11-08, -09). *Levers for the curator:* `fetch_fulltext(doi=…)` finds what a PMID
  would (F122), which covers our `doi-` notes; an empty `fetch_fulltext` with a known PMCID says to call again,
  since Europe PMC refuses some requests at random (F133). *For the module seat:* `audit_module` names recorded
  checks older than the last edit (F139), derived rows nothing authors any more (F137), and no longer decides on a
  stale attestation (F138); `check_pgx`, `draft_from_strchive` and the expression tools say what they did. Nothing
  breaks for us; caps unchanged (the trio below 0.8, polars 1.44.2, duckdb 1.5.5).
- **`v0.48.2`** (2026-11-06): `fetch_fulltext(pmid=…)` falls back to PubMed for the PMCID and DOI when Europe PMC
  lacks them (F31), a *lever* for the curator, who reads full texts through it; an empty open-access answer names
  the DOI asked (F50); the suite is hermetic (F119), and no longer reads a sibling checkout of just-dna-format.
  Caps unchanged (the trio below 0.8, polars 1.44.2, duckdb 1.5.5).
- **`v0.48.1`** (2026-11-05), one entry: `remote_derive` and `remote_draft` send the registry token, and refuse
  before uploading when none is found. *Nothing for us*: neither tool is called here yet. The tag also carries
  RM31's traceability design and F116's note, documents only (`CLAUDE.md`, `docs/ROADMAP.md`,
  `docs/just-dna-format-pending-fixes.md`), no code. Pin moved: a patch, nothing here depends on the old behaviour.
- **`skills/find-evidence/references/QUOTING.md` at `v0.48.0`**, read 2026-11-05 against D9 and `docs/FORMATS.md`,
  with the check it describes (just-dna-enricher 0.7.3's `quote_matches`, `literature.py:654-660`: whitespace
  collapsed and case folded, nothing else, against Europe PMC's body text). Filed as #7 for the lead and the
  curator. *Breaks an assumption:* a quote passing `loci check quotes` can score `quotes_found = 0` upstream (our
  typography forgiveness, our cache against their text, supplements). *Levers:* refuse a quote equal to the note's
  title; per-(pmid, rsid) grain; the four kinds of empty quote; a table row taken by regex; `curator` as an
  identity, never `ai`. *Fits:* `curator` per study row, readings by depth. Landed by the lead: fcbc03f, cba10a6; the
  text-source gap is RM1. #7 closed.

## Our pieces that duplicate the plugin's

None yet.

## Outbound

None yet.
