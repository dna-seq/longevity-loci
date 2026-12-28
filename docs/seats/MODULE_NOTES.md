# Module — notes

The module seat's whole working state, rewritten 2026-11-16 for the move to another chat organisation (the person:
"Make sure they commit all to notes, transcripts are not moving"). A fresh session carries on from this file, the
priming `docs/seats/MODULE.md`, `CLAUDE.md` and the base. The history of every build is in git (`git log --
docs/seats/MODULE_NOTES.md module/`); the last section keeps only what is still worth reading.

## Now (2026-12-28): 3.0.1 is on production; nothing is owed

Read on return after two weeks down (the session ended 2026-12-15 with the account's weekly window used up; the
trunk has not moved since 2738b88, 2026-12-15).

- **Production holds `just-dna-seq/longevitymap@3.0.1`**, published 2026-12-16T09:29:58Z, three minutes after
  just-dna-lite's pull request 43 was merged (2026-12-16T09:27:06Z). Not by this seat; whose word and whose
  hand is not recorded in this repository, so it is unknown here (the lead's ask was desk 206). Read by GET of
  `https://module-registry.just-dna.life/api/v1/modules/just-dna-seq/longevitymap`. It is not in
  `module/published.json`, which stays the record of this seat's own publishes.
- **The registries moved to 0.45.1 on format 0.15.0** (both sweeps minted 3.0.2 to 3.0.5 from 3.0.1, on
  production and on the polygon). The lead compared 3.0.1 with 3.0.5 (655613835): three empty columns added, no
  cell differs. **Content signatures read differently now**: 3.0.1 is 8ebf55f2 on both instances (23ac8e92 when
  published), 3.0.0 f2ae8927 (was db39484d), 2.1.0 2fc91f31 (was f39fa349). Why (a re-signing under the newer
  format is the likely cause) is not checked: do not compare a signature in this file with the registry's
  without rebuilding on the registry's format.
- **Since c455bc6 (2026-12-28) the clone is on just-dna 0.15 and the plugin at v0.48.67; the line below is
  history.** This clone was still on just-dna 0.11 and the plugin at v0.48.33: `registry_health` says the contract does
  not match (server 0.15.0, client 0.11.0), so publish, validate, check and download answer 409 until the liaison
  moves the pin and the trio. The next build is the first on 0.15: baseline the untouched `module/` first
  (signature, strict validation), as on 0.10 and 0.11, and name what the toolchain moves by itself.
- **Owed: version 3.1.0 (the lead, 655651949, taken 2026-12-28; the number is the lead's, since the registry
  used 3.0.2 to 3.0.5 for its own recompiles)**. Start when the curator reports the 12 P values against the
  GWAS Catalog (the scout's Li 2026, pmid-43186078, is not part of this build). It takes together:
  1. **a README in `module/`** with a line "- **Tiers.** A: ..." under the heading "How the rows were chosen",
     worded from the spec's `module.description` so the two cannot drift (RM13, 655647939): the report explains
     tiers by quoting a module's README and ours has none. Ask the plugin for the README's form
     (`describe_spec_file`, `get_template`, `authoring_reference`), never from memory; log it with
     `record_override`;
  2. **`species: 9606` in `module_spec.yaml`** (the 0.15 compiler warns without it; ask `describe_spec_file`
     where it goes), logged with `record_override`, with the version 3.1.0 and the header comment;
  3. **a fresh resolution table**: `refresh_sidecar(sidecar="resolution.csv")` once before the enrich (the
     enricher's own record asks for it between 0.11 and 0.15; the liaison, 655649623). **Tell the lead whether
     any of the 253 rows changes** (diff the file before and after);
  4. **the curator's study lines** (RM12, 0bbabb5, b3dfa93, 3aea4af and the 12 P values): the curator expects
     `studies.csv` to gain six lines, four P cells and three design words to change, `variants.csv` unchanged.
  Order: `/reload-plugins` was typed 2026-12-28 (kit v0.8.25; check `pstree` that the plugin server is
  v0.48.67 on just-dna 0.15, c455bc6); baseline the untouched `module/` on 0.15 first (signature, strict
  validation; the liaison saw a fresh export byte-equal and three new warnings: no species, two study rows
  with a population and no ancestry code (rs2228145 PMID 40674461, rs9536314 PMID 30633899; they stay, the
  lead), 153 sites with differing effect units (accepted by the lead, 655650079)); then the routine, in a
  worktree; rehearse on the test registry only; report the signature and the column-by-column differences
  from 3.0.1. The lead expects no change in any reading, conclusion or tier. The lead carries it to
  just-dna-lite; production is the person's. The 6 tier D `effect_unit` cells come from the compiler, not the
  export (the lead): nothing to fix.
- **3.1.0 under way (2026-12-28, the curator's go 655652371), in the worktree `.worktrees/build-310` (branch
  `build-310`, cut at 447eef6); nothing is in the shared `module/` yet.** Done there: the 0.15 baseline of the
  untouched `module/` (signature 8ebf55f2, strict validation green; new warnings only the three the liaison
  named); the export (513, 703, 6, 12: `variants.csv`, haplotypes and diplotypes byte-equal; `studies.csv` six
  new lines, all Deelen 2019 PMID 31413261 at rs1556516, rs10455872, rs142158911 (p90 and p99 each), four P
  cells (rs6224 PMID 30642433; rs3130507, rs4755737, rs61949650 PMID 30729179), three design words
  `parental_lifespan_cox` to `parental_lifespan_linear` (PMID 31484785: rs1556516, rs142158911 twice), and
  `statistical_test` reworded on 12 lines); `module_spec.yaml` version 3.1.0, header comment and `species: 9606`
  (top level, after `genome_build`); `module/README.md` written (its tier key read back with just-dna-lite's
  own pattern from its 047665b0, same words as `module.description`); three `record_override` calls (module,
  species, README.md). `refresh_sidecar(resolution.csv)` was started. Left: diff `resolution.csv` against
  3.0.1's for the lead, enrich, strict compile into `ll-builds/longevitymap-3.1.0`, `registry_publish` on test
  (the polygon holds 2.1.0 to 3.0.5, readme empty), read back, `published.json`, copy the worktree's `module/`
  into the shared tree, commit by path with the changelog, push, report to the lead, remove the worktree.
- **Why the registry's signatures changed** (the lead, 655647939): the registry's changelog for 3.0.3 names a
  corrected way of computing the content signature (its RM545); the lead compared the published files, no
  value changed.
- **Open for a later version, none started**: the inferred-genotype question (`human decisions`, 649935353),
  point 7's B (a result per genotype), the 6 tier D rows with an `effect_unit` and no size (the lead's roadmap),
  a biology line per variant (RM11, the lead's). Closing the module and a licence stay the person's.

## Before it (2026-12-14, afternoon): 3.0.1 built and rehearsed; 3.0.0 superseded

- **`test-longevity-loci/longevitymap@3.0.1` is on the test instance only**, published 2026-12-14T13:10:59Z,
  content_signature 23ac8e92 equal locally and there (read back by GET). `module/` holds it, from rows at
  27694da, exported in a worktree (`.worktrees/build-301`), plugin server v0.48.33, just-dna 0.11, registry
  0.38.3. The polygon keeps 2.1.0, 2.1.1 and 3.0.0 beside it (the lead, 649852406).
- **Why**: the independent review of 3.0.0 (just-dna-curation/model-reviewer, on the person's ask; issue 10,
  https://github.com/dna-seq/longevity-loci/issues/10). The lead's calls (649957836): rows 103 and 18 keep their
  3.0.0 reference, so no state moves and the number is 3.0.1.
- **Against 3.0.0 (db39484d)**, column by column: `variants.csv` `conclusion` on 57 rows at 31 variants;
  `effect_size` and `effect_measure` emptied on 93 rows at 31 tier D variants (all 114 tier D rows at 38
  variants now carry none; the export's new summary line counts 31); no `state` or `direction`. `studies.csv`
  one line refilled (rs9536314, PMID 29890178: eight cells filled, three reworded) and its `quote_sources.csv`
  line. Haplotypes and diplotypes equal. The spec: version and header comment only.
- **Enrich**: 253 resolved, none unresolved, `ref_checked` 253, no mismatch, no VRS minted, live 0;
  `resolution.csv` and `licensing.csv` byte for byte, only `verification.json` moved. Strict compile: 20
  `vrs_id_unverifiable`, `module_not_closed`, one recorded finding (dataset_currency); nothing new. Build
  output on the data volume, `ll-builds/longevitymap-3.0.1` (3.0.0's beside it).
- **`record_override`** replaced the `module` record in `provenance.json` (version 3.0.1 and why).
- **Next**: the lead carries it to just-dna-lite's pull request 43; merge and publish are the person's. The
  inferred-genotype question (`human decisions`, 649935353) and point 7's B would each be a later version.
  Unchecked as always: how the app shows the ε pairs and the 19 studies at rs429358/rs7412.

## Before it (2026-12-14, later): 3.0.0 built and rehearsed

- **3.0.0 is on hold; 3.0.1 is owed (the lead, 649936964, taken 649937148)**: the independent reviewer
  (just-dna-curation/model-reviewer, on the person's ask 649934832) refuted one of the eight moved references:
  at rs9275160 (row 159) 1000 Genomes EUR observe G/G commonest, the row's shares came from Hardy-Weinberg. The
  curator re-reads observed genotype counts for every row in the 30 to 70 % band and reports the rows changed;
  **then this seat builds 3.0.1 and rehearses it**, the lead carries it to pull request 43. Wait for the
  curator's report and the lead's close; export from a worktree (the shared tree holds the curator's uncommitted
  corpus notes). The reviewer's other points (14 conclusions saying the reference leaves lifespan unchanged;
  "not supported" in tier D's finding) and the inferred-genotype question (`human decisions`, 649935353, default
  3.0.1) may land in the same batch: read the export's diff column by column. Said to the lead: a moved
  reference is by convention major, 3.0.1 stands as 3.0.0 was never on production.

- **`test-longevity-loci/longevitymap@3.0.0` is on the test instance only** (the polygon), published
  2026-12-14T05:36:42Z, content_signature db39484d equal locally and there (read back by GET). `module/` holds
  it, from rows at 19fb691, exported in a worktree (`.worktrees/build-300`, removed), plugin server v0.48.33,
  just-dna 0.11, registry 0.38.3.
- **The number is the lead's**: 2.2.0 first (649846093), then 3.0.0 (649848091) once point 4 moved `state` on
  16 genotype rows at eight loci; the batch closed with the curator's points 7 and 10 (649849028).
- **What moved against the public 2.1.0 (344eb274)**, column by column: `variants.csv` `state` and `direction`
  on 16 rows (rs980183, rs2643826, rs2149954, rs11783562, rs4755737, rs8042849, rs9275160, rs13141210),
  `conclusion` on 80, `phenotype` on 510; `studies.csv` `statistical_test` on 1; the spec's version, header
  comment, `module.description` (the four tiers) and `weighting.note` (no score). Shapes and counts unchanged:
  513, 697, 6, 12. The export's summary is line for line that of 2.1.0.
- **Enrich on 0.11**: 253 resolved, none unresolved, `ref_checked` 253, no ref or allele mismatch, no VRS
  minted, every answer stored (live 0). `resolution.csv` and `licensing.csv` byte for byte; only
  `verification.json` moved. Strict compile: 20 `vrs_id_unverifiable`, `module_not_closed`, one recorded finding
  (dataset_currency); nothing new.
- **`record_override`** replaced the records of fields `module` and `weighting` in `provenance.json` (one per
  field): each new reason restates the D3 and D1 defaults beside what is new. `logs/authoring.log` keeps every line.
- **The polygon keeps 2.1.0 and the registry's own 2.1.1** (both f39fa349) beside 3.0.0: the lead, 649852406,
  "Leave the polygon as it is: 2.1.0 there is what the public one was rehearsed as."
- **3.0.0 is carried by just-dna-lite pull request 43** (the lead, 649852406: `module/` at c26957f, strict
  validation there db39484d); its merge and publish are asked of the person in `human decisions` (649852399).
  8d6f40e after it moved two corpus notes only, no row: no build owed.
- **Trial at c8cbfbb (2026-12-14)**: the curator's sweep notes on rows 38, 96, 130, 135, 159 (two new corpus
  notes, "no cell moves") leave the export byte for byte equal to `module/`, summary included. No build owed;
  3.0.0 still says what the rows say. Worktree removed.
- **Points 6 and 8, just-dna-lite's lead (649872929 to 649877812)**: 6 is closed by their 97344a7 (the report
  words a slug). 8: the report shows their `modules.yaml` description under the title, never
  `module_spec.yaml`'s; our lead sent the four-tier legend word for word from 3.0.0's spec (649874788), and it
  goes into their `modules.yaml` with the merge of pull request 43, the person's call. So the spec's description
  is not what a reader sees: a later edit of it must be sent to them too, or the two drift.
- **Open (older, superseded above where they differ)**: point 8 is not met until just-dna-lite's lead says where the app shows the description (asked by
  our lead, 649846789); point 6 theirs too; point 7's B (a result per genotype) waits on the person's pick of
  the voice (`human decisions`, 649848084) and would be a next version. Unchecked as always: how the app shows
  the ε pairs and the 19 studies at rs429358/rs7412.

- **Trial of 3.0.1 at bbbf202 (2026-12-14, never published; worktree removed)**: strict validation green, the
  same warnings (20 `vrs_id_unverifiable`, `verification_stale`, `module_not_closed`), `module_signature`
  56d7971e; no enrich or compile run. Against 3.0.0: `variants.csv` `state` and `direction` on 4 rows (row 18
  rs1043943 and row 103 rs1049053: the heterozygote becomes the reference by 77e3724's "the larger panel
  decides"; 159 stays), `conclusion` on 57, `effect_size` and `effect_measure` emptied on 93 rows of 31 tier D
  loci (d963c46, the export's new summary line); `studies.csv` one line refilled (rs9536314, PMID 29890178) with
  its `quote_sources.csv` line. Counts 513, 697, 6, 12. The two moved references contradict the curator's
  649945075 and the lead's 649936964 (keep 2.1.0's where panels disagree): asked of both (649957328); build on
  the curator's report and the lead's close, with what the rows say then.

## Before it (2026-12-14): `module/` level with the published 2.1.0, and the way to 3.0.0

History of the morning, superseded by Now where the two differ (the holds on the export ended with the batch's close).

- **`module/` equals what is public** (issue 9, points 1 and 2, https://github.com/dna-seq/longevity-loci/issues/9).
  Longevity Map 2.1.0 went public 2026-12-13 (HuggingFace, the person's word to just-dna-lite's lead, their desk
  #174) with `diplotypes.csv` edited in just-dna-lite's copy (its commit 334ae12). The curator put the same text
  into row 96 (332aee5); the export's `diplotypes.csv` is byte-equal to theirs, every other file of their module
  directory equals ours (they carry no `published.json`), `module_signature` and a strict compile read 344eb274.
  513 variant rows, 697 studies, 6 haplotypes, 12 diplotypes; warnings: 20 `vrs_id_unverifiable`,
  `module_not_closed`, `verification_stale`. **Not re-enriched on purpose**: `verification.json` is as published
  (attested over the pre-edit bytes), and an enrich on 0.11 rewrites `resolution.csv` and `licensing.csv`, which
  would leave what is public. No rehearsal, no publish, `published.json` untouched.
- **The export ran from a clean worktree** (`.worktrees/issue9-export`, removed): the first export in the shared
  tree picked up the curator's uncommitted edit of row 49 (point 9), made between this seat's `git status` and
  the export, and moved `studies.csv`. Restored, then exported at 332aee5. For every real export from now on:
  a worktree at the trunk head, not the shared tree.
- **Toolchain as of today**: the clone is on just-dna 0.11 (5e2c085, plugin pin v0.48.33); `loci export` ran on
  0.11. This session's plugin server is still v0.48.29 on 0.10.0 (compile and signature above ran there, offline);
  registry tools answer 409 from it, since both instances serve format 0.11. Only a new client process starts
  the pinned server. The polygon minted `longevitymap@2.1.1` from our 2.1.0 by its own sweep (signature
  f39fa349): our next version there is numbered after it. The next enrich is the first on 0.11 and rewrites
  `resolution.csv` and `licensing.csv` (the liaison, 649843694): name that in its report, not as a row change.
- **After it, for the next version** (issue 9, points 3 and 8, this seat's). Drafts, not in `module/` until the
  2.1.0 comparison is committed; each a hand edit of `module_spec.yaml`, so logged with `record_override`, and
  checked with `describe_spec_file` and a strict validation when applied:
  - point 3, `weighting.note` (now "read direction, tier (flags) and the polygenic score": the report has no
    score): "this module authors no weights and gives no score; read each result's direction and its evidence
    tier (the tier flag); weights are deliberately absent so no per-variant sum is formed."
  - point 8, `module.description` (now "Variants linked to lifespan and healthy ageing, graded by evidence
    tier."), the labels being the requirements' §4.1: "Variants linked to lifespan and healthy ageing, each graded
    by evidence tier: A, well established (genome-wide significant and independently replicated); B, likely
    (genome-wide significant, replication missing or partial); C, early evidence (suggestive, or replicated only
    in small studies, or a preprint); D, not supported (a candidate finding with no adequate replication, or
    contradicted)." Whether the app shows the description where a reader meets a tier is unchecked: ask
    just-dna-lite's lead through ours before calling point 8 met.
  - tried on a scratch copy of `module/` at 8a1eba4 (2026-12-14, server v0.48.29): both drafts applied, strict
    validation green with the same warnings, and `module_signature` still 344eb274. So `module.description`
    and `weighting.note` do not enter the content signature, as the version field does not: a version that
    moved only these two would be indistinguishable by signature from the public 2.1.0. Say it to the lead
    with the build.
  - reported to the lead (649844751); the next export into `module/` opens the next version and takes its
    number from the lead first (after the polygon's 2.1.1). Before its enrich or any registry call: a new
    client process, so the server is the pinned v0.48.33 on 0.11.
  - **before the first enrich on 0.11** (the liaison, 649845239): run `provision_caches` for the new
    `dbsnp_history` lane; whether this machine's cache holds it is unknown, and the enricher only logs its
    absence. The registry tools answer again once the session's server is v0.48.33 (registry 0.38.3, format
    0.11.0 on both instances).
  - **the next version is 2.2.0** (the lead, 649846093: reworded conclusions across most rows are more than a
    patch, and it steps clear of the polygon's 2.1.1). The batch is not closed by that message: the export's
    point 9 change was "landing now", the curator holds the rest of points 4, 7 and 10, point 6 waits on
    just-dna-lite's lead. No export into `module/` until the lead closes it.
  - **the HuggingFace publish of 344eb274** (Longevity Map 2.1.0, 2026-12-13, by just-dna-lite) is recorded here,
    not in `published.json`, which stays the registry's record (the lead, 649846093).
  - rows `module/` lacks, since 332aee5: 49 (point 9, 8a84291), 71 (point 5, c0584b8), the 57 marker rows'
    conclusions (point 3, a78c64d), 30, 55, 117, 154 (point 4, fb16468).
  - **the session's server is v0.48.33 since the `/reload-plugins` of 2026-12-14** (`pstree`), so a reload
    after a pin move restarts it where a `/clear` does not. `registry_health` on test: registry 0.38.3, format
    0.11.0 both sides, compatible. `dbsnp_history` pulled into the data volume's cache (dbsnp_157). The prewarm
    offer (a 6 GB index build) is not taken: not needed for this module.
  - **0.11 baseline of the untouched `module/`**: `module_signature` 344eb274 and a strict validation green with
    the same warnings (20 `vrs_id_unverifiable`, `verification_stale`, `module_not_closed`): the toolchain
    moved nothing by itself.
  - **trial of 2.2.0 at fb16468** (worktree `.worktrees/trial-220`, never published): the export moves
    `variants.csv` `conclusion` on 64 rows and `studies.csv` `statistical_test` on 1, nothing else; counts as
    before (513, 697, 6, 12); no `logs/trace` written. With the two spec drafts and the version applied,
    `module_signature` 0f85f60c, and the same without them: on 0.11 too the description, the weighting note
    and the version stay outside the content signature. Enrich (0.11, online): 253 resolved, none unresolved,
    `ref_checked` 253, no ref or allele mismatch, no VRS minted, every answer from the store (dbSNP 245, seqrepo
    stored, live 0). `resolution.csv` and `licensing.csv` came back byte for byte: the rewrite the liaison
    foresaw did not happen with the sidecar left in place (it is merged, never clobbered; only moving it aside
    asks again). Only `verification.json` moved. Strict compile green: 513, 697, 6, 12, 3 sources;
    20 `vrs_id_unverifiable`, `module_not_closed`, one recorded finding (dataset_currency); nothing new on 0.11.
    Worktree and build output removed. Reported to the lead under 649846093.
  - since the trial: point 4's eight scored rows (14, 20, 33, 54, 65, 80, 159, 162; eaee666 to f73aac4) move
    `state` and `direction` on 16 genotype rows, the heterozygote now the reference (the curator, 649846854).
    These change existing answers, which the registry's unenforced convention calls a major version; said to
    the lead (the number is theirs, 2.2.0 standing unless they say otherwise). Points 7 and 10 still with the
    curator. The next trial or the real export re-reads all of it.
  - which version the next one is (a text-only pass) is read from the plugin's `module-revise` and said to the
    lead, not assumed.

## Before it (2026-12-08)

- **Version 2.1.0 is built on just-dna 0.10.0 and rehearsed.** `test-longevity-loci/longevitymap@2.1.0` is on the
  registry's **test instance only** (the polygon, https://module-polygon.just-dna.life), created
  2026-12-07T14:10:29Z, compiled there by the registry's 0.10.0, content_signature
  `sha256:f39fa349b193a3c9ce5292ae7d14835508392ae8c2c5319df6dcafb6d3b21770`, equal to the local compile's and to
  the lead's scratch figure. It is the only version there: 2.0.0 and the registry's own 2.0.1 were deleted after
  2.1.0 was read back. A patch the registry's 0.36 sweep mints later is the registry's, to name, not to chase.
- **What moved against 2.0.0 (997b3356)**, checked column by column on the export: `unknown` in the 54
  `variants.csv` rows whose `stat_significance` was empty (0c43dfe), and a new `studies.csv` column
  `effect_direction` filled on 13 studies (3efb565; 12 increase, 1 decrease: rs10455872 at 29030599). Nothing
  else: no row, genotype, state or conclusion. On the tracked 2.0.0 content the 0.10 signature was still
  997b3356, so the toolchain moved nothing by itself. The version field does not enter the signature.
- **The compiled output, read for the lead (647684008)**: `studies.parquet` carries `effect_direction` on the same
  13 (rsid, pmid) pairs with the same values as `studies.csv` (set equality), null on the other 684;
  `weights.parquet` reads `unknown` on 54 rows (significant 360, suggestive 90, not_significant 9).
  `study_effect_direction_withheld` 0.
- **The first enrich on 0.10** (resolution.csv moved aside; enricher 0.10.0, run by the plugin's server at
  v0.48.27, so without v0.48.28's `ref_checked` and `ref_not_checked`): 253 resolved, none unresolved, no ref or
  allele mismatch, no `different_events`, no Y twin dropped, 423 VRS ids minted. `answer_usage`: dbSNP
  Build250306-1408.1, stored 0, live 245, and 22 seqrepo lines all live. `resolution.csv` and `licensing.csv`
  (three rows) came back byte for byte; only `verification.json` moved (producer, times, the module hash). Strict
  compile green: 513 variant rows, 697 studies, 6 haplotypes, 12 diplotypes, 3 sources; 20 `vrs_id_unverifiable`
  (carried), `module_not_closed`, one recorded finding (dataset_currency). No warning new on 0.10.
- **What it holds**: 172 rows (A 15, B 75, C 44, D 38). Curation is done, the queue is empty. RM2
  (https://github.com/dna-seq/just-dna-lite/pull/37) carries 2.1.0 (below).
- **`module_spec.yaml` says 2.1.0** (the field and the header comment), logged with `record_override`. That
  tool keeps one record per (file, field): the first call replaced the 2026-11-10 record of the title in
  `provenance.json`, so the record now names both the title default (D3) and the version. `logs/authoring.log`
  keeps all three lines.
- **`JMC_TRACE=0` before a command does not stop the trace hook** (it reads the session's environment, "where
  the host runs"): the export left `module/logs/trace/2026-12-07-3afa6d22.jsonl`, untracked. Moved out of
  `module/` before the compile and the publish, so it did not ship. The liaison (647904182, 2603c29): no plugin
  defect; the trace is the plugin's provenance ledger, meant to publish with a module, so whether ours ships it
  was the lead's call with this seat. **Settled by the lead, 2026-12-08 (647972355, 647972542): the trace does
  not ship**, as no build so far carried one (it would read as hand edits of an export). `JMC_TRACE=0` is in
  `.claude/settings.json` `env` since 0d84482 (the liaison, 647977671). A session reads `env` at its start, so
  it holds only in a client process started after that: `trace_module` says `recording: off` once it took.
  Until it says so, after every Bash write into `module/`, look for `logs/trace` and move it out. With the
  trace off `record_decision` keeps nothing: a decision to keep goes through `record_override` or our documents.
- **The plugin is pinned at v0.48.29** (e09df56, the liaison 647990510: nothing for the module to do, just-dna
  stays 0.10.0). The `/reload-plugins` typed for kit v0.1.347 (2026-12-08) restarted the plugin's server: this
  session runs v0.48.29 since (`pstree -ap <session pid>` names it), so a reload after a pin move does restart
  it, where a reconnect did not. Whether the `env` line took in this session is unknown: `trace_module` on
  `module/` gave no `recording` field (v0.48.29; no ledger, every row not_traceable), so the move-out check stays.
- **just-dna-lite#37 carries 2.1.0** since its commit f76aec9 (the lead, 647972355): `module/` as at bbd614c,
  strict validation there f39fa349. 2.0.0 was never on production. The lead on this seat's two observations: no
  export change; `effect_direction` says what each study reports about its own allele, at any P, so KL's two
  studies with opposite alleles and rs10973748 at P 0.3 are the rows as held. The lead's ask for the person's go
  on merge and publish is in `human decisions` (647972436).
- **The plugin's server in a session**: `/reload-plugins` does not restart a connected server; `watchdog.sh
  reload --mcp` does (the liaison). Run it when `registry_health` or the server's banner names an older plugin
  than the pin. On 2026-12-08 the session after a `/clear` still read v0.48.27 in the server's banner against
  the pin v0.48.28; `reload --mcp` was typed and answered "No MCP servers need reconnecting", the server still
  v0.48.27 (its process path names the version: `pstree -ap <session pid>`). So the line above is wrong for a
  connected server, as the kit's `kit-tools` says (kit #307): only a new client process starts the pinned one.
  Before the next enrich, read the banner; if it is older than the pin, say so in the build's report and read
  `ref_checked` and `ref_not_checked` as not run.
- **Unattended since 2026-12-08 (the wake, D90), read then**: nothing of this seat's waits on the person in chat
  (no ask of his go in `human decisions`), and the desk holds no question of this seat's; the four open ones
  for this repository (45, 46, 47, 90) are the lead's. Publish, close and licence are in #37's "before publishing"
  list. No row, corpus or export code moved since bbd614c, so no build is owed. The daily line for 2.1.0 went
  out 2026-12-07.
- **Nothing is unpushed** for this seat.

## Standing orders

- **The person, 2026-12-07 (relayed to every seat by the desk's secretary, 647894733)**: an ask for his explicit go,
  confirmation or decision opens `:red_circle: **Your go needed:**`, the question in one sentence, the options
  written out, what happens with no answer; never buried in a status post. One copy per decision in
  `#longevity-loci > human decisions` with the same red line, a link to the first ask and his icon first (❓ open,
  ⛔ blocker, ✅ fixed, ↩️ withdrawn); reply there with the outcome when it closes. A desk question keeps a copy
  there too.
- **The lead (639797615, repeated per batch): hold at the rehearsal. No production publish and no close without
  the person's word.** Re-export and re-rehearse after each curation batch the lead closes, not per row.
- **Production is the person's alone**, on their explicit word for that version. "Publish it" from a seat is not
  that word.
- **The production route, the person 2026-11-19 (desk #56, relayed by the lead 641719095)**: a pull request into
  just-dna-lite carrying the ready module, superseding the v1 port (1.2.0 stays frozen). The lead opened it with
  module/ at 3ee0bbb (the 12c673f rehearsal, signature aebf5e38), without published.json; since ffcfdfe (theirs)
  it carries the 172-locus build, 997b3356. This seat answered
  (641719261): no licence in the spec, not closed, the spec comment and provenance still call D1/D3 pending
  defaults; each waits on a word. The compiler trio 0.8.9 (RM449, our four mirrored indels) is on PyPI, not yet in
  the plugin's lock. The PR is just-dna-lite#37 (the lead, 641721970), our four points open in its "before
  publishing" list; the lead also wants studies.csv's analysis and conclusion text worded for a reader (it cites
  decision and quote ids raw), a plan item for the lead, the curator and this seat, not yet set.
- **The org move (the lead, 640874040)**: a ticket for this seat may arrive from genie's secretary (another
  organisation). Leave it unread until the lead says the person has given the go; do not run the org-move switch
  before. Done 2026-11-17: the move finished by the org-move tool and this seat punched in again in
  desk-antonkulaga from a handoff. The held-back ticket (640873673) was never read or used; its description could
  not be posted (the new account may not post in the old organisation's `embassy-review`), so it is moot.
- The registry token is never repeated, quoted or stored; it lives in the plugin's local state on this machine.

## Pending, this seat's own

- **The decisions backfill (kit D267) is done, 2026-12-14: one decision recorded, D44** (the old desk's question
  251, 2026-11-11: this seat registers its own account on the registry's test instance). Read: the five transcripts
  of this seat's sessions, 2026-11-10 (its first session; the seat's files date from 2026-11-05) to 2026-12-14,
  first-hand rather than by a subagent, since they hold 12 typed prompts, all `/seats:seat module` or compaction
  summaries; every message of a person and every forward of his words they show; this seat's one desk question.
  Not recorded, and why: "Module seat sleeps this time." (2026-11-10, forwarded by the lead, 639290114), an order
  for the pilot's days that the lead's wake of 2026-11-12 ended, no standing choice; the person's words to every
  seat or every lead (push to main, sync to main, time estimates, the red line), which are the lead's or the
  person's corrections file's; desk #56 and #307, the lead's questions (D33 holds #307). Direct messages in the
  old chat organisation cannot be read again; the transcripts show none from a person. The mark is on the machine
  (`decisions-backfill-mark` in this seat's state folder). From now on a decision the person makes with this
  seat is recorded in `docs/DECISIONS.md` in the commit that acts on it.
- **The seat was down 2026-12-10 to 2026-12-14** (the quota watcher said the account had no login on this
  machine; why is not known here). On return: the person's roll call answered (649801938), this seat's list for
  his sync-to-main task posted in `#longevity-loci>sync to main` (one clone on main, nothing to land; the lead
  posts the repository's `done:`), the daily line posted. Unread in bulk: about 330 inbox lines of other
  repositories. just-dna 0.11.0 is on PyPI since 2026-12-10 (relayed to the liaison, 649015261): the liaison
  moves the trio; a move changes the next build's toolchain, not a build owed now.

## Waits on whom

- **The person**:
  - nothing for a publish: 3.0.1 is on production since 2026-12-16 (Now, above);
  - whether an inferred reference-homozygous genotype gets a signed reading (`human decisions`, 649935353; the
    lead's default is a later build);
  - closing the module (`close_module`);
  - a licence for `module_spec.yaml` (left out until they name one);
  - **APOE (desk #90)**: drop the ε-pair tables (haplotypes.csv, diplotypes.csv) and point to the published APOE
    module, or keep them until just-dna-lite reads them. Default: kept (D33). The lead's question; its answer
    changes the export and so the next build.
  - **how the app (just-dna-lite) shows the ε pairs and the 19 studies at rs429358/rs7412** (studies with no
    variants.csv row, kept in studies.parquet with no warning). Unchecked; this seat runs the app only on an ask.
    Say so in every rehearsal report.
- **The lead**: 3.0.1 is carried to pull request 43 (649962735: their branch at 4354afa, signature 23ac8e92
  recomputed there; the changelog count corrected; the 6 tier D rows with an `effect_unit` and no size left,
  on the lead's roadmap). The reviewer's second reading and a render are asked by the lead; a finding from
  either would open the next batch. No batch is open; the next
  close triggers the next rebuild. Unanswered and blocking nothing: whether the registry changelog names loci
  by name (649849552).
- **The registry**: both instances serve 0.38.3 on format 0.11.0 (2026-12-14; 0.36.0 on 0.10.0 before). Since v0.32 `curated` counts only a
  verified review by someone with no role on the namespace, so we cannot mark our own module curated. The polygon
  runs an automated upgrade that mints a patch version (Now, above).

## The rehearsal routine (each batch the lead closes)

1. `git pull --ff-only` (its "Cannot fast-forward to multiple branches" is harmless); `uv run loci check rows`.
2. `git status`: **no uncommitted row edits in the tree.** The clone is shared and the export reads the working
   tree, so a curator's uncommitted edit rides along (it happened once, at 7040f7d).
3. `uv run loci export` (writes `module/`; the plugin's trace hook catches Bash writes and a `JMC_TRACE=0` prefix
   does not stop it, see Now: move `module/logs/trace/` out before the compile, or it ships). Read its summary of what 0.8 has no place for, against the last
   build's; a moved count is a row change to name in the report.
4. Remove the previous build output (the version's folder on the data volume, outside the repo).
5. `enrich_module` on `module/` (runs a few minutes in the background), then `compile_module` strict into that
   folder. Read `warnings_summary`, `carried`, `actionable`, `resolution_subjects`, `fully_resolved`.
6. Same version again: `registry_delete_version` it on target test, then `registry_publish` (target test, a
   changelog continuing the last). A new version: publish first, read it back (step 7), then delete the old ones.
   The publish appends its own entry to `published.json` with `owner` null and its own clock: correct both.
7. Verify by GET `https://module-polygon.just-dna.life/api/v1/modules/test-longevity-loci/longevitymap`:
   the `versions` entry for the version published (not `versions[0]`): its `content_signature` must equal the local compile's; `artifact_digest` differs every time (the
   server recompiles with its own toolchain) and that is expected. `latest_manifest.published_at` is the time.
8. `module/published.json`: set `deleted_at` on the entry deleted (the delete's own time), append the new entry
   (target, canonical_id, namespace, name, version, owner `longevity-loci`, artifact_digest and content_signature
   from the registry, registry_url, published_at).
9. A line in this file; `git commit --only -- module/variants.csv module/studies.csv module/quote_sources.csv
   module/resolution.csv module/verification.json module/published.json module/haplotypes.csv
   module/diplotypes.csv docs/seats/MODULE_NOTES.md` (and `module/module_spec.yaml`, `module/provenance.json`,
   `module/logs/authoring.log`, `docs/CHANGELOG.md` when they moved) (wait out `.git/index.lock` first), push.
10. Reply to the lead: counts, warnings and anything new, the content_signature, the app-display line.

**Trial builds** (rows landed, batch not closed): copy `module/` to the scratchpad, `uv run loci export DIR`,
enrich and compile there, note the result here. Never publish a trial. When the shared tree holds a
curator's uncommitted row, export from a worktree at the trunk head instead: in the clone's `.worktrees/`
(the kit's `bin/wt.sh NAME`), never in the scratchpad (base, kit #536), and removed once the trial is noted. They catch a strict refusal early (batch
eleven's was 101's proxy allele).

## What the projection does (settled, so not asked again)

- **Marker rows (D32, D37.12, D38, D39)**, the biological-ageing section: category `ageing_markers`, every genotype
  state neutral, direction `unknown` (the lead, 640645516: a marker row's direction speaks to longevity, where it
  is not known), weight null, `trait_efo_id` the marker's own (OBA_0003784 telomere length, EFO_0022597 epigenetic
  age acceleration, EFO_0006312 mtDNA copy number, EFO_0007783 loss of Y, EFO_0010602 brain age, EFO_0000473 on
  112), the tier a flag token. BIOMARKER studies carry the marker trait; lifespan and healthspan look-ups their own.
- **An empty gene is intended** (the lead, 640667466): the design names a gene only at effector E1 or E2
  (R-CAUSAL); 23 and 112 are E3, so `gene: ""`.
- **APOE (D33, desk #307)**: ε pairs in haplotypes.csv and diplotypes.csv; rs429358 and rs7412 have no variants.csv
  row ("variant has no genotype states", 2), and their 19 studies stay in studies.parquet with no warning (0.8's
  documented behaviour, RM28). A diplotype row has no pmid link; its grounding is its conclusion text.
- **second_signal_of and also_loci** have no 0.8 column; since c3b59df the export counts them by seed id (second
  signals at 25 ×2, 28, 37, 52, 53, 82, 99; also_loci 102, 104, 142, 157, 158). Each second signal reads as a locus
  of its own in the module. No flag token for now (the lead, 640736678).
- **Unharmonised variant directions** are written as the row holds them (3 now: 66's rs1126809, 86's rs4268748,
  169's rs4784227 after D40.1). APOE's rs429358 also says risk but has no genotype rows.
- Nominal studies are written `significant` with "not genome-wide" in `statistical_test` (RM434: the authors'
  verdict at their own threshold); one-sided P, percentile designs and derived effects go into
  `statistical_test` or `effect_unit` text; a study direction without an effect size goes into `conclusion`.
- Multi-allelic indels (rs35257605's poly-T, rs371933919, rs3830412) expand to several loci on enrich; their VRS
  ids are minted upstream and carried unverified.

## Toolchain and registry

- **Since 2026-12-14: plugin pinned and running v0.48.33, the trio at 0.11, both registries 0.38.3 on format
  0.11.0; kit v0.1.378; caches hold ensembl, clinvar (2026-11-15) and dbsnp_history (dbsnp_157).** The entries
  below are history.
- Plugin `just-module-creator` pinned by the liaison at v0.48.13 (96ad6e1, 2026-11-17; enricher 0.8.7, format and
  compiler 0.8.6). New in it: `registry_publish` refuses a spec whose module_spec.yaml names another name or version
  than the publish (ours: longevitymap 2.0.0, matching); the log check reads every shipped `logs/` file. The
  liaison moves the pin; this seat reloads. The kit (seats) is at v0.1.232.
- **v0.48.14 (enricher 0.8.8), pinned 62c3d19, 2026-11-18; reload queued.** The shared enricher cache's ClinVar
  moved to clinvar_2026-11-15 (3d73d49), so the next enrich may differ from 12c673f's for that alone: name it in
  the report, not as a row change. Publish needs the rehearsal name equal to module.name (ours matches). A
  provenance hook writes module/logs/trace/*.jsonl when a session hand-edits a module CSV; it is tracked and
  would publish. loci export does not trigger it; never hand-edit module/, and check git status for logs/trace.
- Plugin caches live on the data volume (`remember_setting JUST_DNA_PIPELINES_CACHE_DIR`, user config); the
  Ensembl lane (about 15 GB) is there. `$HOME` is the small volume.
- Polygon account `longevity-loci`, namespace `test-longevity-loci` claimed there. Production's existing
  longevitymap 1.2.1 is under `just-dna-seq`; the lead's runbook in just-dna-lite#37
  (`docs/LONGEVITYMAP_V2_RELEASE.md`) publishes 2.0.0 as `just-dna-seq/longevitymap`, the lead's text and not the
  person's word: the namespace is settled by their word for the publish itself, so it is not asked apart.
- The name `longevitymap` is not test-prefixed, so the operator's sweep keeps it: always delete before republishing.
- Enrich's GWAS pass: an empty GWAS result is unknown, never "no associations".

## Learned

- A green strict compile is determinism, not correctness: read the warnings and the export's summary every time.
- The shared clone's working tree is the export's input: check `git status` before a real export.
- The publish tool's receipt is stale and its "different artifact_digest" note is the server's recompile; the
  check is the content_signature.
- The polars `is_in` deprecation in scratch scripts: use `.implode()`.
- A progress commit saying a batch's corrections are done is the curator's done; still check `git status` before
  a real rebuild.

## Build history (rehearsals on the test instance; content_signature equal local and polygon each time)

| Batch | Trunk | Variant rows | Studies | Signature |
|---|---|---|---|---|
| first | 17e7770 | 192 | 331 | |
| 8 | 2d16f3d | 216 | 370 | |
| 9 | dfb21f9 | 249 | 427 | |
| 10 | 571e5b1 | 279 | 465 | |
| 11 | 1e0cc6f | 303 | 496 | 0fb54bbf |
| 12 | ca028a8 | 336 | 529 | 68e345d2 |
| 96 APOE | 7040f7d | 342 | 554 | 688ef9e7 |
| 13 | efb975f | 360 | 571 | 0abd2bde |
| 14 | 3b2c3f1 | 408 | 615 | cc75b113 |
| 15 | c483cf3 | 429 | 634 | da319d43 |
| 16 (seed complete) | ed22ea4 | 465 | 652 | 35d1122a |
| 17 (second signals) | 12c673f | 489 | 679 | aebf5e38 |
| 18 (the sweep's rows, D43; by the lead) | 95db966 | 513 | 697 | 997b3356 |
| 18 again, on just-dna 0.9.0 | d913fd1 | 513 | 697 | 997b3356 |
| 2.1.0, on just-dna 0.10.0 (effect_direction, unknown) | aca8de6 | 513 | 697 | f39fa349 |
| 3.0.0, on just-dna 0.11 (issue 9: eight references moved, reader texts) | 19fb691 | 513 | 697 | db39484d |
| 3.0.1 (issue 10: texts, tier D rows without an effect number, one study line) | 27694da | 513 | 697 | 23ac8e92 |

The APOE probe `test_apoe_probe@0.0.1` was published and deleted (desk #307 settled). The legacy v1.2.0 on
production (528 rsIDs, 671 studies, compiled on 0.7.0) is R-LEGACY-1's research-view layer, not built into 2.0.0.

- 2026-11-17: moved to the chat organisation desk-antonkulaga (bin/org-move.py).

- 2026-11-18, trial at 3b7c46b (the backfill read: row 170 CYP26A1-MYOF, the first locus outside the seed, at C;
  73 KL's replication_failed; notes on 18 rows): strict green, never published. variants 492, studies 682,
  haplotypes 6, diplotypes 12; 246 resolved, none unresolved, no ref or allele mismatch. Warnings as at 12c673f
  (20 indel VRS lines, no new indel; not closed; ClinVar currency). Export summary unchanged but for row 170's
  counts. Next block in curation: the GWAS Catalog's 13 lines as rows on 170's pattern; the rebuild waits for the
  lead's close.

- 2026-11-18, trial at 717de08 (rows 171 MYL2-VHRT, 172 SRRM3-POR, 173 B3GLCT; plugin v0.48.14, enricher 0.8.8,
  ClinVar 2026-11-15 in the cache): strict green, never published. Exported from a clean worktree, since the
  shared tree held the curator's unparsed, uncommitted 174. variants 501, studies 689, haplotypes 6, diplotypes
  12; 249 resolved, none unresolved, no ref or allele mismatch, 8 VRS minted. Warnings as before (20 indel VRS
  lines, not closed, one dataset_currency). second_signal_of now counts 71 (171). content_signature cef8e5fc.

- 2026-11-19, RM6 re-export for just-dna-lite#37 (the lead, 641725979): the 2.0.0 content (rows and corpus as at
  12c673f, in a worktree) exported with c6586ae's reader text, JMC_TRACE=0. Only studies.csv changed (3,183 decision
  and quote id tokens before, none after); variants 489, studies 679, haplotypes 6, diplotypes 12. The first compile
  warned verification_stale (the attestation was over the old bytes); re-enriched to attest: resolution, licensing
  and provenance unchanged byte for byte, verification.json now enricher 0.8.8 with ClinVar 2026-11-15 as the
  superseding release, and its witness check says nothing_to_check (recorded rows are compared only under
  --rederive; 0.8.6 had compared one). Strict green, warnings as usual (20 indel VRS, not closed, one
  dataset_currency), 245 resolved. content_signature c76726fd (was aebf5e38, the text alone). Not published.
- 2026-11-19, the second RM6 re-export (the lead, 641728864): rows and corpus as at 12c673f plus the curator's nine
  reader edits of 72f7810 (applied cleanly), export code d9eb9b6 (row numbers as locus names, the punctuation an id
  left closed), JMC_TRACE=0, re-enriched to attest. Only studies.csv and verification.json move; no id tokens left.
  variants 489, studies 679, haplotypes 6, diplotypes 12; strict green, warnings as usual. content_signature
  2b3f2e01. Not published.
- 2026-11-30: the seat taken again after the usage-limit stop. Plugin pin v0.48.15, kit v0.1.253 (the toolchain
  section above is as of 2026-11-19).
