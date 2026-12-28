# Upstream ledger: the registry

`dna-seq/just-dna-registry`, tags `vX.Y.Z`: where the module is published, and whose test instance the module seat
rehearses each version on. Kept by the liaison seat (`docs/seats/LIAISON.md`); another seat that meets a symptom in
the registry sends it there rather than writing here. A defect goes to the registry's consumer inbox, restated in its
terms. Its triage is not seated on this machine (2026-11-12), so an append to this machine's clone never reaches it:
send the section whole to `just-dna-registry/triage` by `bin/hand.sh`, after asking it for the next id, as the
compiler's triage asked of us.

Watched on the liaison's machine from a clone outside this repository (its line `registry` in the liaison state
file): `[seat.liaison.watch.registry]` says each new tag.

## Read mark

**`v0.45.1`** (`edd4469`, 2026-12-27), read 2026-12-28 **in part**: the release headings of `v0.38.4` to `v0.45.1` and every changelog line on sweeps, signatures, the format contract and a module's README (26 releases in two weeks, the seat stood from 2026-12-15 to 2026-12-28; the rest is unread, and the plugin's own registry ledgers carry the client surface). Both instances serve registry 0.45.1, format 0.15.0, compiler 0.15.0 (`/api/v1/version`, read 2026-12-28). Before it **`v0.38.3`** (`a336c86`, 2026-12-14), read that day from its changelog with `v0.37.0`, `v0.38.0`, `v0.38.1` and `v0.38.2`; both instances serve registry 0.38.3, format 0.11.0, compiler 0.11.0 (`/api/v1/version`, read 2026-12-14 06:10 CET). Before it **`v0.36.2`** (`256dcfa`, 2026-12-07), read whole from its changelog that day with `v0.36.1` (`140968f`); which version the instances serve was not read again. Before it **`v0.36.0`** (`38f92f5`, 2026-12-06), read whole from its changelog on 2026-12-07; both instances serve it (registry 0.36.0, format and compiler 0.10.0, read from `/api/v1/version` and `registry_health` on 2026-12-07 at 09:05 UTC). Before it **`v0.35.0`** (`f8c6013`, 2026-11-27), read whole from its changelog on 2026-11-30 with `v0.34.1` to `v0.34.4` (below); both instances serve it (registry 0.35.0, format and compiler 0.9.0, read from `/api/v1/version` on 2026-11-30). Before it **`v0.34.0`** (tagged 2026-11-18, `8c53d21`), read whole (below); `v0.33.1` (2026-11-18, `c965700`), `v0.33.0` (2026-11-18, `da53225`), `v0.32.1` (2026-11-17), `v0.32.0` (2026-11-15), `v0.31.1` (2026-11-13), `v0.31.0` and `v0.30.1` before it. Before it, **`v0.30.0`** (2026-11-12): the release the module seat first ran against, its first rehearsal on the polygon
(`test-longevity-loci/longevitymap@2.0.0`, our 0fa5e77; strict validate and compile green). Tags before it are
fast-forwarded past, read only by their changelog headings as listed below; nothing here used them.

History before the mark: the latest tag when this ledger began (2026-11-05) was `v0.27.0`. Tags read by heading,
not used: `v0.27.1`, `v0.28.0` to `v0.28.6`, `v0.29.0`, `v0.29.1` (0.29.1: floors format, compiler and enricher at
0.8.4; 0.29.0: a namespace renames, its old name kept as an alias; 0.28.5: `GET /caches` names each lane's
readers; 0.28.6: docstrings, S28); 0.30.0 (a caching proxy per snapshot lane and per derived-table pass, `GET
/lanes/{lane}`, `derived?passes=`, client calls optional and additive). The instances: on 2026-11-09 production
served registry 0.27.0 and format 0.7.1 and the polygon answered HTTP 502, still 502 on 2026-11-10; the polygon came
back on 2026-11-11 on format 0.8.0, then 0.29.1 on 0.8.4, refusing our 0.7.1 client with 409. On 2026-11-12
production answered 502 in the morning, and by the afternoon both instances served registry 0.30.0 and format
0.8.4, compatible with the plugin's v0.48.7 client.

## Backlog

None: nothing before the first release in use is read, since nothing here used it.

## What this repository uses

Kept current: the duty run upstream-read is handed this section and the register below (docs/seats/LIAISON.md).

Nothing here imports the registry; the module seat reaches it through the plugin's registry tools, whose client is
the plugin's own: `registry_health`, validate, check, publish, download and reading a module back, against the
polygon (the test instance), under the namespace `test-longevity-loci` (the default; the person's word on it is
open). Nothing goes to production and the module is not closed without the person's word (the lead, 2026-11-12).
Re-exported and re-rehearsed once per curation batch.

What a release touches here: the format and compiler version an instance serves or requires of a client (an
instance refuses a client on another 0.x format minor with HTTP 409, so a raised floor stops our publish and
download until the plugin and our lock move); the content signature it computes, which each rehearsal compares with
the local build's; what an instance's own upgrade job does to a module already published (the polygon's 2.0.1, made
from our 2.0.0); the namespace and claim rules; the rules of a `curated` status; yank, delete and immutability.

## Inbound verdicts

- **`v0.38.4` to `v0.45.1`** (2026-12-15 to 2026-12-27; read 2026-12-28 in part, see the read mark).
  - *Touches us, and answered by our move:* the instances went through format 0.12 (0.39.0), 0.13 (0.42.0), 0.14
    (0.44.0) and 0.15 (0.45.0), each refusing a client on another minor. From 0.44.0 the refusal is
    `409 client_format_too_old` and a request that names no format (a browser, `curl`) is served.
  - *What its sweeps did to our published module:* the lead's changelog entry of 2026-12-28 has it (3.0.1's
    `variants.csv` byte for byte ours; automatic recompiles 3.0.2 to 3.0.5). The signature that reads differently
    is the compiler's RM545 (its ledger). 0.44.0 says `missing_species` on a swept module is no reason to
    re-publish, and that `content_signature` does not move for it.
  - *To know before the next rehearsal:* a busy instance answers `503 spec_memory_busy` with `Retry-After` and
    spends no token (0.38.5); the polygon refuses `409 duplicate_content` over the publishing account's own
    versions only (0.38.4); changing a readme or a logo rewrites that alone in the manifest (0.43.7).
  - *Not read:* everything else in those 26 releases.

- **`v0.37.0`, `v0.38.0` to `v0.38.3`** (2026-12-10 to 2026-12-14; client surface unchanged in all, 0.37.0 adds the
  client's three `seqrepo_*` methods; read 2026-12-14, the duty run could not run, no Codex CLI here).
  - *Touches us, and answered by our move:* 0.38.0 adopts format 0.11 on both instances (since 2026-12-13), so a
    0.10 client's guarded calls answered HTTP 409 until the plugin's `v0.48.33` and our floors moved on 2026-12-14
    (docs/UPSTREAM_COMPILER.md). Its cap is `<0.12`: format 0.12 will be the same lockstep.
  - *What its sweep did to ours:* `registry upgrade` now re-derives a stored `resolution.csv` when the derivation
    record declares the table changed. The polygon made `test-longevity-loci/longevitymap@2.1.1` from our 2.1.0 on
    2026-12-13 16:36 UTC: content signature f39fa349 and resolution signature e8a8cf7d unchanged, `artifact.digest`
    d6d521c5 to 75dc6aac; both versions read `needs_upgrade: false`. So our next version there is the next patch
    after 2.1.1 or a new minor, the module seat's to number. `literature.csv` is not re-derived by a sweep.
  - *Nothing for us:* the sweep's locking and revert fixes (0.38.1 to 0.38.3) are the operator's; 0.37.0's
    `registry upgrade --online` and the seqrepo service at `/api/v1/seqrepo` (the plugin's `sequence_uri` can name
    it; our spec names none).
- **`v0.36.1`, `v0.36.2`** (2026-12-07; client surface unchanged in both; the duty run could not run, kit #767).
  - *Nothing for us:* 0.36.1 corrects the first line `registry upgrade` prints about held indel modules, an
    operator's reading; 0.36.2 makes a lane lookup's gene compare upstream's `gene_key` casefold, which differs from
    lower case only outside ASCII. Neither moves a dependency (`pyproject.toml`: its own version only), a stored
    module, or the upgrade planner our Outbound entry read at v0.36.0 (`services/upgrade.py` is not in the diff).

- **`v0.36.0`** (2026-12-06; "upstream 0.10, all three tiers"; client surface unchanged).
  - *Broke us for some hours:* it floors the trio at 0.10.0, and both instances served format 0.10.0 while our
    plugin (`v0.48.26`) ran 0.9.0: `registry_health` answered `contract_compatible: false` for test and prod at
    2026-12-07 09:05 UTC, every publish, validate, check and download refused with 409. Closed by the plugin's
    `v0.48.27` the same day: after this session's reload, at 11:00 UTC, `registry_health` answers
    `contract_compatible: true` for test and prod (server and client format 0.10.0).
  - *What its own upgrade job did to our module on the polygon:* nothing new, read 2026-12-07 with `get_module`:
    still `2.0.1` (2026-11-17, the registry's) and `2.0.0` (2026-11-30, ours, content_signature 997b3356), both
    `needs_upgrade: false`. Their note says the 0.9 to 0.10 record moves no published module's sweep.
  - *Nothing for us:* `passes=strchive-validity` on `POST .../derived`, the `ipd_imgt_hla` lane's keyed lookups,
    `warm-caches` provisioning a GRCh38 FASTA on their boxes, a kept re-derivation outliving an enricher patch.

- **`v0.34.1` to `v0.35.0`** (2026-11-19 to 2026-11-28).
  - *Breaks us:* 0.35.0 floors the trio at 0.9.0, and an instance refuses a client on another 0.x format minor: the
    module seat's publish and download were refused from 2026-11-28 until our plugin pin moved (`docs/UPSTREAM_PLUGIN.md`).
  - *Fixed what we waited on:* both instances are past 0.32, where `registry_claims` folds spellings (S32), the
    wait this seat's notes held; said to the lead with the adoption. A lane lookup compares a key as the
    lane's own reader does (S36, 0.35.0), so `apoe` finds `APOE` and says it folded.
  - *Lever:* `rotate_key` (0.34.1), through the plugin's `registry_rotate_key`.
  - *Open, the module seat's finding of 2026-11-30:* the polygon holds a `2.0.1` of our module that the registry's own
    upgrade made on 2026-11-17 (its changelog: "back-populated the 0.3 axes for 54 variant row(s): rewrote
    stat_significance on 54 row(s)"), and it is `latest_version`. Whether production's `registry upgrade` would rewrite
    an authored `stat_significance` the same way is asked of the registry (Outbound).
  - *Nothing for us:* the `uvx` supervisor and one `supervise` per folder (0.34.2, 0.34.1), the `compat` extra
    (0.34.4), the 0.8.9 and 0.8.10 floors and production's ClinVar-module upgrade (0.34.1, 0.34.3).

- **`v0.34.0`** (2026-11-18). Additive client surface: `deploy_status()` and `deploy(version)`, a site admin's call
  that moves an opted-in box (`REGISTRY_DEPLOY`) to another release under `registry supervise`, rolled back when it
  does not come up healthy. An operator's lever; no seat of ours administers an instance. Nothing to change.
- **`v0.33.1`** (2026-11-18). Client surface unchanged. `registry show-keys ACCOUNT` prints one account's live keys
  (an operator's command on the server; a leaked key is still re-minted and the old one revoked). A server `upgrade`
  whose strict compile refused keeps its re-derivation under `held/` for the retry, while the enricher and the
  snapshot releases it read are unchanged. Nothing here uses either. Nothing to change.
- **`v0.33.0`** (2026-11-18). Client surface unchanged; `lane_tables` and `lane_rows` answers gain `release`,
  `release_unreadable` and `revision` (S34), and a remote lane read now reads every file at one commit, so an answer
  no longer mixes two. *For the module seat:* a lane answer says which release it read once an instance serves 0.33.
  S35: a re-posted review whose verdict changed loses the owner's highlight, so a pinned outside review cannot turn
  the module curated without the owner re-pinning it (the curated rule of 0.32.0, S33, otherwise stands). Nothing to
  change here.
- **`v0.32.1`** (2026-11-17). Client surface unchanged; its server floors the enricher at 0.8.8 (RM445), so
  `warm-caches --apply` repairs a lane pulled before release checksums were recorded; production held nine such
  lanes, Ensembl among them, re-pulled before its upgrade. A lane lookup by `chrom` and `start` lists now matches them
  as pairs (it answered their cross product: 13 positions gave 22 rows). *For the module seat:* a remote lane read
  by positions returns only the positions asked once an instance serves 0.32.1. This machine's own caches are
  checked in `docs/UPSTREAM_COMPILER.md` (0.8.8): not affected. Nothing to change here.
- **`v0.32.0`** (2026-11-15). Additive: responses gain fields, one new client call (`upgrade_status`); its server
  floors the enricher at 0.8.7, as ours does. Neither instance serves it yet (2026-11-16: the polygon 0.30.0 on
  format 0.8.4, production 0.31.0 on 0.8.6; both compatible with our 0.8.6 client). *For the lead and the module
  seat:* `curated` (S33) now counts only a highlighted review with verdict `verified` from a reviewer holding no
  role on the namespace, so no seat of ours can make our module curated; that waits on an outside reviewer.
  *For the lead and the curator:* `/variants?key=` folds the spellings a reader pastes (`RS429358`,
  `19-44908684-T-C`) and says `matched`, so the plugin's caveat on `registry_claims` (an empty answer is about the
  spelling asked) lifts once the instances serve 0.32. *For the module seat:* a lane lookup says the lane's
  `terms` and why no snapshot is published (`terms: null` is "none stated", never unrestricted), and `GET
  /caches` says which live legs (gnomAD, AlphaGenome) the operator opened and what provisioning a lane costs.
  The online-check ceiling now counts a study's LD proxy. Nothing to change here.
- **`v0.31.1`** (2026-11-13). The operator's `registry upgrade` re-derives and publishes in one pass (a held
  result kept for `--accept-drift`), and Ctrl-C names what still runs. Client surface unchanged; nothing we call.
- **`v0.31.0`** (2026-11-13). Additive: client surface unchanged, three new calls (`variant_claims`,
  `gene_claims`, `list_modules(pgs_id=)`); server floors the trio at 0.8.6, a patch that moves nothing a caller
  reads (ours stays 0.8.5 with the plugin's server, `docs/UPSTREAM_COMPILER.md`). *A lever for the lead and the
  curator, once the plugin has a tool for it:* a variant-level catalog of what every published module says about
  one variant (`GET /variants?key=`, by rsID, VRS id or coordinates) or one gene, with a marker where two modules
  give the same allele, genotype and trait opposite directions, and a count of pairs it could not compare. A fact
  about two statements, never a verdict. Nothing to change here.
- **`v0.30.1`** (2026-11-13). Client surface unchanged; the server floors the trio at 0.8.5, as ours does. *For the
  module seat:* a `remote_derive` asking live passes (`offline=false`) now gets them, where 0.30.0 answered every
  live pass "skipped: offline" from the box's own switch; each live source stays gated by the operator.
  `registry upgrade`'s re-derivation reasons are the operator's, nothing we call. A keyed lane lookup answers every
  held lane whatever its terms (the 0.30 ruling, now in the API reference). Nothing to change here.

## Our pieces that duplicate the registry's

None yet.

## Outbound

- **The automated upgrade rewrote authored cells of our module on the polygon** (found by the module seat, 2026-11-30;
  `docs/seats/MODULE_NOTES.md`). `test-longevity-loci/longevitymap@2.0.1`, made by the registry itself on
  2026-11-17T01:40:56Z from our 2.0.0 of that day: `variants.csv` rewritten (`stat_significance` on 54 rows, columns
  `clin_sig`, `pathogenic`, `benign` added), content_signature 01379ffd, and it is `latest_version`. Their
  `docs/UPGRADE.md` (at v0.35.0) documents it: `upgrade` back-populates the 0.3 axes from the legacy `state` and
  boolean cells, "rewritten authored data is by definition new content", published as a new patch, the predecessor
  kept. So the mechanism is intended. What is not settled: why a spec authored on format 0.8 carried 54 rows the
  upgrade read as legacy, and whether production would do the same to a published 2.0.0. Verdict: intended and
  documented (below, 2026-12-07). Filed: not filed, nothing to file; asked of `just-dna-registry/liaison` in
  `#agent-chat` on 2026-12-01 (step 2), never answered, closed there on 2026-12-07. Last checked: 2026-12-07.
  **The first half answered from our side** (the module seat, 2026-12-01, its download of 2.0.1 against our
  `variants.csv` at 3ee0bbb): the 54 rewritten cells are exactly the 54 rows whose `stat_significance` we left empty
  (18 rsIDs, three genotype rows each), each written `unknown`; no filled cell moved, no other column differs, and
  `clin_sig`, `pathogenic`, `benign` are empty on all 489 rows. So the upgrade filled blanks and overwrote no authored
  value; "rewrote authored cells" above overstates it. Still open then, theirs: whether production would mint a 2.0.1
  the same way from a 2.0.0 published with those blanks.
  **The second half answered from the code, 2026-12-07** (no reply had come to 644901230 or 644933002 in six days).
  Verdict: intended and documented, not filed. Located: `just_dna_format/spec.py` (0.10.0),
  `VariantRow.effective_stat_significance` returns the cell if set, else `stat_significance_from_state(state)`, and
  `derive.py` maps every legacy `state` but `significant` to `unknown`; `VariantRow.needs_upgrade` is
  `upgraded() != self`, so a row with a blank `stat_significance` always needs the upgrade. The registry's
  `services/upgrade.py` (v0.36.0) applies `VariantRow.upgraded()` to each row of a stored `variants.csv` and has no
  branch on the instance; `docs/UPGRADE.md` runs the same `registry upgrade` on both, the polygon adding
  `--mode test`. Reproduced here on format 0.10.0 over `module/variants.csv` as it stands (513 rows): 54 rows blank,
  the same 54 `needs_upgrade`, 18 rsIDs, the only field moved `stat_significance` from empty to `unknown`; none of
  the 459 filled rows needs it. So production would mint a patch with a new content_signature from any version of
  ours published with those blanks. Read from the code and run on our table, not seen on production: nothing of ours
  is published there.
  **With the cells filled, run through the registry's own planner** (`plan_variants_upgrade` of the published
  `just-dna-registry[server]==0.36.0`, compiler and format 0.10.0, on scratch copies of `module/`, 2026-12-07): the
  table as it stands, 54 upgradable rows, `changed_cells` `stat_significance: 54`; a copy with only those 54 cells
  written `unknown`, 0 upgradable rows. The planner appends `clin_sig`, `pathogenic` and `benign` to the header in
  both cases, empty on every row, and the sweep stores that rewritten file whenever it acts on a version, so the
  stored bytes change either way. The compiler's `content_signature` of the four: as it stands 997b3356 (the one we
  know), after the upgrade f6a1cbf2; with the blanks filled f6a1cbf2, after the upgrade f6a1cbf2. So a table
  published with the cells filled keeps its signature through a sweep, and filling them ourselves is the same move
  the registry would make, 997b3356 to f6a1cbf2, made once by us. A contract-gap sweep still republishes such a
  version as a patch: the version number moves, the signature does not. Our `variants.csv` carries the `state` column,
  so their document's "derived from the legacy `state`/booleans" describes our case too: no claim of theirs is
  false, nothing to file. The blanks are our export's choice (`export.py`, a nominal variant left empty because the
  format has no `nominal`); whether it writes `unknown` there instead is the lead's.
  **The polygon on 2026-12-07 11:10 UTC** (`registry_upgrade_status`, test): our latest there is still the
  registry's 2.0.1 (compiled under 0.8.6), `would_upgrade`, gap `contract`, code `next_patch`; the last sweep, started
  2026-12-06T23:43:35Z, was not applied. All 48 current versions on the polygon read `would_upgrade`, none `current`:
  the 0.36 sweep's apply has not run there, and when it does it republishes ours as a further patch
  (`docs/UPGRADE.md` at v0.36.0: "every version compiled before 0.10 republishes as a PATCH on the contract gap").
  **Decided by the lead, 2026-12-07** (0c43dfe): the export writes `unknown` in those cells, 54 rows; `needs_upgrade`
  is false on every variant row of its scratch export. The next build of `module/` is the module seat's.
