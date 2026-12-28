# Upstream ledger: the compiler's packages

`just-dna-format`, `just-dna-compiler` and `just-dna-enricher`, released together from `dna-seq/just-dna-compiler`
with tags `vX.Y.Z` (the tag names the cut; each package carries its own version). Kept by the liaison seat
(`docs/seats/LIAISON.md`); another seat that meets a symptom in these packages sends it there rather than writing
here. A defect goes to the compiler's consumer inbox, restated in its terms. Its triage is seated on another machine, so
an append to this machine's clone never reaches it: send the section whole to `just-dna-compiler/triage` by
`bin/hand.sh`, and it appends and commits it (its answer, 2026-11-12). Ask it for the next `Sn`, since this
clone's count can be stale (S130 was taken).

Watched on the liaison's machine from a clone outside this repository (its line `compiler` in the liaison state
file): `[seat.liaison.watch.compiler]` says each new tag. The `0.8` branch closed at the cut (`edf2661c`) and its watcher
was retired; `main` takes the 0.8.x patches, which come as tags. The coming minor (`0.8`) is built on a branch of its own;
the compiler's liaison maps it, and is asked before this seat maps it again. The registry's liaison keeps an
adoption map of `0.8` (rows M1 to M11, in `docs/UPSTREAM_COMPILER.md` of `dna-seq/just-dna-registry`, read from the
compiler's `0.8` branch); reuse it at the cut, and tell that liaison where our use differs (its offer, 2026-11-05).

## Read mark

**`v0.15.1`** (`38568134`; the trio 0.15.0 on PyPI 2026-12-27, the enricher alone 0.15.1 that evening), read 2026-12-28 whole and first-hand: INTEGRATION_0_12 at `v0.12.3`, INTEGRATION_0_13 at `v0.13.1`, INTEGRATION_0_14 and INTEGRATION_0_15 at `v0.15.1`. The seat stood from 2026-12-15 to 2026-12-28 (the account's quota), so fourteen tags (`v0.12.0` to `v0.15.1`) were read in one sitting. In use here since 2026-12-28: format and compiler 0.15.0, enricher 0.15.1. Before it **`v0.11.0`** (`16c0734f`; the trio 0.11.0 on PyPI 2026-12-10 14:49 UTC, read 2026-12-14 from `docs/INTEGRATION_0_11.md` at the tag, whole; the seat stood from 2026-12-09 to 2026-12-14, the machine without a login and then on the quota hold). **In use: `0.11.0`**, the trio, since 2026-12-14, adopted with the plugin's `v0.48.33`. Before it **`v0.10.0`** (`7221b38f`, cut again 2026-12-04; the trio 0.10.0 on PyPI 2026-12-06, read 2026-12-07 from its changelog, `git diff v0.9.0..v0.10.0`, and `docs/INTEGRATION_0_10.md` at the tag, whole). **In use: `0.10.0`**, the trio, since 2026-12-07, adopted with the plugin's `v0.48.27`. Before it **`v0.9.0`** (`93160691`, cut 2026-11-26; the trio 0.9.0 on PyPI, read 2026-11-30 from its changelog and `docs/INTEGRATION_0_9.md` at the tag, with `v0.8.10` (2026-11-19) on the way). **In use: `0.9.0`**, the trio, since 2026-11-30, adopted with the plugin's `v0.48.25`. Before it **`v0.8.9`** (tagged 2026-11-18, `13b3be36`; the trio, on PyPI the same day; read from their `main` changelog before the tag). Before it **`v0.8.8`** (tagged 2026-11-16, `655f1ebc`; the enricher alone, on PyPI 2026-11-17), patches on 0.8.0 read by their changelog headings and "After
upgrading" lines; read whole at our adoption. **In use: `v0.8.8`** (the enricher; format and compiler 0.8.6) since 2026-11-18, `v0.8.7` since 2026-11-16, `v0.8.6` since 2026-11-14 (0.8.5 from 2026-11-13, 0.8.4 from 2026-11-12), the trio in `uv.lock`,
adopted with the plugin's `v0.48.7`; 0.7.3 (enricher), 0.7.2 and 0.7.1 before it. The first mark, `v0.7.3` (3dd8c2a),
was fast-forwarded: no release before it was read.

## Waiting on 0.8

The person, 2026-11-05: "We're waiting on 0.8 release, it is tailored towards longevitymap v2 specs from -lite's
draft". The `0.8` branch carries entries made for this repository's design (`docs/longevitymap_v2/`):
`reference_examples/longevity_studies/`, `studies.csv`'s `phenotype_class`, `tradeoff` reserved for a computed
column, APOE scored only as diplotypes (R-APOE-1). At the cut, read the 0.8 changelog against
`docs/longevitymap_v2/` and `docs/FORMATS.md`, reusing the registry liaison's map for what both repositories use,
and tell the module seat what changes for the module.

## 0.8, read before the cut

`docs/INTEGRATION_0_8.md` on `origin/0.8` at `5b1b73b8` (2026-11-05), its longevity-loci block (§3) and the
`studies.csv` columns (§1.6), read against `docs/FORMATS.md`. Filed for the lead and the module seat as #6. The
read mark stays at `v0.7.3` until the cut; the cut is read again in full.

- **Blocks us: the plugin caps the trio below 0.8**, at `v0.48.0` and on its `main` (`pyproject.toml`, the S20
  decision): it moves only once both registry instances serve format 0.8. A 0.8 table or column is refused until
  then. Order: compiler cut, registry deploy, plugin release, our pin. Waits on upstream; no filing.
- **Breaks the export as written:** `population` (free text) against 0.8's closed `ancestry`; `age_band` against
  `age_min`/`age_max`/`age_of`. #6.
- **Levers to adopt:** `sample_size`/`sample_unit`/`n_cases`, `stratum`/`stratum_level`, `proxy_rsid` per study,
  `effect_unit`, `model_organisms.csv` for the `animal:` flags. #6. The study fields landed in 433a1d0 (the lead); the export's part of #6 stays open.
- **Ours the compiler now does:** `tradeoff` (computed in `meta.csv`, refused when authored) and
  `eur_only_evidence` (derived into `weights.parquet` from `ancestry`). Our tokens stay curation; the export
  never authors them. #6.
- **Fits:** `phenotype_class` (v2's twelve), a preprint as `pmid=NONE` with `doi`.
- **Guide moved to `a4a401e7`** (2026-11-05): our block gains the plugin-cap point (its item 3); new §1.35 to §1.40
  and §4, known issues. For the module seat: enrich online, since offline cannot left-align an indel (RM385, fixed
  in 0.9) and an offline and an online fill can differ (RM376); an rsID no link can host now has no
  `resolution.csv` row, where 0.7 wrote `not_found` (RM382). No git dependency here to move: nothing imports the
  trio, so there is no suite to run against the branch.
- **Release candidate at `c90e6d98`** (2026-11-05): audit round 3 found no blocker; new §1.41 to §1.43 (RM395,
  RM393, RM394: the `--rederive` drift report's seven arms, and its remedy per source). What remains is the cut.
- **Cut as 0.8.0** (2026-11-05, `edf2661c`; `main` at `e97339a3`): no behaviour change since `c90e6d98`. Tagged
  `v0.8.0` the same day. Read; not adopted: it waits on the plugin (its cap below 0.8), and our cap holds it out.

## 0.8.1 to 0.8.3, for the adoption

- `cache pull` with no `--only` now also fetches the Open Targets lane (~5.5 GB, RM408): at adoption pull
  `--only ensembl`, as the upgrade order says.
- Gene-metrics rows from the live gnomAD API are labelled `gnomad_api_constraint`, no longer `gnomad_v2.1.1_constraint`
  (RM417); the constraint snapshot is gnomAD 4.1.2 (RM410).
- `cache rebuild --dry-run` no longer writes (RM411); `--pin` is taken or refused (RM416).
- 0.8.3 (a patch, no recompile, no public name added): floors `>=0.8.3` across the trio; one `cache pull` or
  `cache prepare` moves a pulled lane to the hub's release (constraint 4.1.2, STRchive 2.28.0), and a STRchive pulled
  before it is moved aside first. A `verification.json` from 0.8.2 or earlier over edited bytes may carry stale
  records (RM423): re-run its checks at adoption. A `resolution.csv` row no table names now warns
  `derived_row_orphan` (RM422); `enrich` never removes it.
- 0.8.4 (a patch, no recompile; its release record shows no move on 22 reference modules): floors `>=0.8.4`. It
  carries RM428's fix (the GWAS pass asks for pages of 500, and asks a refused first page once more with no size)
  and three wording fixes (RM425 `effect_size` is the single strongest track, RM426, RM427). At adoption, run the
  GWAS pass (`just-dna-enricher gwas <spec-dir>`) on the module again: every pass run here on 0.7.3 filled nothing.
- 0.8.5 (a patch, no recompile; nothing moved on 22 reference modules): floors `>=0.8.5`. RM434 (S147, ours: the
  description of `stat_significance`), RM432 (two snapshot readers raise `FileNotFoundError` where they returned
  empty), RM436 (enricher's tenacity floor down to 9.0), RM438 (a coordinate-only row's back-filled rsID narrowed by
  its alleles; re-derive a module with such rows). For us: no coordinate-only row (all 192 variant rows carry an
  rsID, 2026-11-12), and `src/longevity_loci/export.py` calls neither changed reader nor `resolve_variants`, so no
  re-derive and no code change. Held at 0.8.4 beside the plugin's server until its v0.48.9 locked 0.8.5; **taken
  2026-11-13**, floors `>=0.8.5,<0.9`, suite 136 passed (its six `ResourceWarning`s are our export tests' unclosed
  files, not 0.8.5's).
- 0.8.6 (a patch, no recompile; nothing moved on 22 reference modules; no public name, field, code or raise added):
  floors `>=0.8.6`. RM439 (S147's residual: a *variant's* `stat_significance` is the module author's verdict across
  its evidence, no threshold of its own; each study's grade and `p_value_num` in `studies.csv` give the common
  scale), RM440 (`enrich --rederive` logs which rows lost a back-filled rsID; a log line only), RM437's doc half (the
  `ensembl` lane carries the core only until 0.9). For us: RM439 matches our export, which writes the variant's own
  level and leaves `nominal` empty (`export.py`, `VARIANT_NOMINAL`); we run no `--rederive` and have no
  coordinate-only row. No code change. Held at 0.8.5 beside the plugin's server until its v0.48.10 locked 0.8.6; **taken
  2026-11-14**, floors `>=0.8.6,<0.9`, suite 136 passed.
- 0.8.7 (the enricher alone; format and compiler stay 0.8.6; text only, no release record): enricher floor `>=0.8.7`.
  RM444 (`recover_rsid`'s text says no more than it matched; the plugin's `lookup_old_assembly` wraps it, the
  `outcome` field unchanged) and RM442 (the AlphaGenome licence rows' `notice` and `license`; a module re-enriched
  takes the new text and its digest moves). For us: our module carries no AlphaGenome row (`module/`, 2026-11-15),
  so nothing to re-enrich; no code change. Held at 0.8.6 until the plugin's v0.48.12 locked 0.8.7; **taken
  2026-11-16**, enricher floor `>=0.8.7,<0.9`, suite 146 passed.

## Caps

- **`just-dna-enricher`, `just-dna-compiler`, `just-dna-format` `>=0.15.0,<0.16`** (2026-12-28): the plugin's range from its `v0.48.67`. Lifted that day: `<0.12`, which cost every guarded registry call an HTTP 409 once the instances left format 0.11 (they serve 0.15.0, read 2026-12-28). `duckdb<2` and `polars<2` stay: the enricher supports duckdb 2 from 0.12.3 (its RM629), but the plugin still constrains both below 2 for the shared cache's 1.x readers, and our lock follows the plugin's (1.5.6 and 1.44.2 in both). Our lock holds the enricher at 0.15.1 where the plugin's holds 0.15.0: the patch changes CPIC drafting only, which this repository does not use.
- *Lifted 2026-12-28:* the `>=0.11.0,<0.12` entry below.
- **`just-dna-enricher`, `just-dna-compiler`, `just-dna-format` `>=0.11.0,<0.12`** (2026-12-14): the plugin's range
  from its `v0.48.33`. Lifted that day: `<0.11`, which from 2026-12-13 (both instances on format 0.11.0) until this
  move cost every guarded registry call an HTTP 409. The registry's 0.38.0 says format 0.12 was previewed and will
  break an old reader again; the cap holds it off until the plugin takes it.
- *Lifted 2026-12-14 (the cap `<0.11`; what 0.11 breaks for an old reader is in its verdict below):* **`just-dna-enricher`, `just-dna-compiler`, `just-dna-format` `>=0.10.0,<0.11`** (2026-12-07): the plugin's range
  from its `v0.48.27`. Lifted that day: `<0.10`, which from 2026-12-06 or 2026-12-07 (both instances on format
  0.10.0, first read here 2026-12-07 09:05 UTC) until the plugin's tag cost every guarded registry call an HTTP 409.
  Whether 0.11 breaks an old reader is not read yet; the cap holds it off until the plugin takes it.
- *Lifted 2026-12-07 (the cap `<0.10`):* **`just-dna-enricher`, `just-dna-compiler`, `just-dna-format` `>=0.9.0,<0.10`** (2026-11-30): the plugin's range
  from its `v0.48.23`. Lifted that day: `<0.9`. The next minor, 0.10, is the one their INTEGRATION_0_9 § 1.0 names as
  an old-reader break (a new warning code, RM460): the cap holds it off until the plugin takes it.
- *Lifted 2026-11-30 (the cap `<0.9`):* **`just-dna-enricher`, `just-dna-compiler`, `just-dna-format` `>=0.8.4,<0.9`** (2026-11-12): the plugin's
  `v0.48.7` range. The two caps below 0.8 that follow are lifted that day. The enricher cache on this machine held
  no lane (`cache status`: every lane absent), so nothing was moved aside; the first `cache pull --only ensembl`, or
  the plugin's `provision_caches`, writes the 0.8 lane fresh. The module is a header-only scaffold (no artifact, no
  `verification.json`, no GWAS sidecar), so the recompile, `enrich --rederive`, verification and GWAS re-run steps
  of the upgrade order have nothing to act on yet.
- *Lifted 2026-11-12:* **`just-dna-enricher<0.8`** (2026-11-05, the liaison's). 0.8.0 is cut (`edf2661c`) and goes to PyPI on the
  maintainer's publish; the weekly bump would then take it. Its enricher pulls the Ensembl lane from a new
  repository (`ensembl_variations_split`) into the same `<base>/ensembl_variations` directory, re-pulling a cache
  that names the old one, and a cache holding both releases resolves to nothing (§1.29, upgrade order step 3). The
  plugin's server, capped below 0.8, reads that directory on this machine. **Lift when** the plugin moves to 0.8;
  then the upgrade order is the guide's §2: floors, `uv lock`, `cache pull --only ensembl` once, recompile,
  `enrich --rederive` online, validate.
- *Lifted 2026-11-12:* **`just-dna-compiler<0.8`, `just-dna-format<0.8`** (2026-11-12, the liaison's). Enricher 0.7.3 does not cap
  them, and the weekly bump took both to 0.8.4 beside it, out of the plugin's 0.7.2 and 0.7.1. **Lift with** the
  enricher's cap.
- **`duckdb<2`, `polars<2`** (2026-11-05, the liaison's). The lock had moved to duckdb 2.0.0 and polars 2.1.0
  through the enricher, which caps neither. The module-creator plugin's server (`v0.48.1`'s lock) runs duckdb
  1.5.5 and polars 1.44.2 and shares this machine's enricher cache. From the compiler's liaison (their
  `docs/UPSTREAM_POLARS.md`, `docs/UPSTREAM_DUCKDB.md`): a `.duckdb` written by 2.0 is refused by any 1.x, and
  0.7.3's resolver crashes on it rather than falling back (RM344, open); polars 2 writes other parquet bytes, so
  `artifact.digest` differs between two polars releases, even a patch (0.8's RM342 names the toolchain). Capped,
  the lock holds polars 1.44.2, the plugin's own, and duckdb 1.5.6. **Lift when** the plugin's lock moves to 2;
  re-read RM344 then.

## Backlog

None: nothing before `v0.7.3` is read, since nothing here used it.

## What this repository uses

Kept current: the duty run upstream-read is handed this section, "Caps" and the register below (docs/seats/LIAISON.md).

- **The three packages in `uv.lock`** (`just-dna-format`, `just-dna-compiler`, `just-dna-enricher`), at the range
  "Caps" gives, which follows the module-creator plugin's lock.
- **Imports, all in `src/longevity_loci/export.py`** (and `tests/` for the two row models): from `just_dna_format.spec`
  `VariantRow` and `StudyRow`; from `just_dna_format.pgx` `HaplotypeRow` and `DiplotypeRow`; and two private functions
  of the compiler, `just_dna_compiler.compiler.allele_checks._check_p_value_num` and
  `just_dna_compiler.compiler.table_checks._distinct_study_rows`, which a release may rename or move without notice.
- **The authored shape `loci export` writes** into `module/`: `variants.csv`, `studies.csv`, `haplotypes.csv` and
  `diplotypes.csv` (APOE as diplotypes), beside `module_spec.yaml`. A change to a column, a vocabulary, a required
  field or a validation code of these tables, or of the spec file, touches it. The study row's `conclusion` carries
  the effect's direction, and since 2026-12-07 the export also writes format 0.10's `effect_direction` on
  `studies.csv` (RM435) where a study has a direction and no effect size.
- **Enrich and strict compile of `module/`**, run by the module seat through the plugin: `resolution.csv`,
  `licensing.csv`, `verification.json`, `provenance.json`, and the artifact's content signature, which a rehearsal
  compares with the registry's. A change to what the enricher derives, to its Ensembl or ClinVar lanes and their
  cache on this machine, to a warning or error code of the compile, or to the bytes of the artifact touches it.

## Inbound verdicts

- **0.12.0 to 0.15.1, the trio (tags `v0.12.0` to `v0.15.1`, 2026-12-20 to 2026-12-27).** Read first-hand on
  2026-12-28, the four integration notes whole (read mark above). Adopted that day with the plugin's `v0.48.67`:
  floors `>=0.15.0,<0.16`; the suite 225 passed, 6 skipped; `loci check rows` ok; a fresh `loci export` gives
  `variants.csv`, `studies.csv` and `quote_sources.csv` byte for byte as `module/` holds them. Our two private
  imports (`_check_p_value_num`, `_distinct_study_rows`) still exist at 0.15.0.
  - *Does the export have to change? No, to validate:* `just-dna-compiler validate module` on 0.15.0 answers valid.
    It prints three warnings 0.11 did not, each somebody's to weigh, none a refusal:
    `missing_species` (0.14, RM652: `module_spec.yaml` states no `species`; a module published before 0.14 reads as
    human, a new compile warns until the spec says `species: 9606`; the module seat's file);
    `population_without_ancestry` (0.12, RM557: 2 of 697 `studies.csv` rows state a population and no ancestry code,
    rs2228145 with PMID 40674461 and rs9536314 with PMID 30633899; the rows' or the export's);
    `study_effect_units_disagree` (0.13, RM605: 153 sites whose studies state different `effect_unit` texts, so
    `weights.parquet` leaves the unit null there; our units are sentences per study by design, the lead's to weigh).
    `variant_without_study` (0.12) did not fire.
  - *Old-reader breaks:* every minor adds closed members (warning codes at each step; `VerificationRecord.drafted_copies`
    at 0.13 and `missing_ref_count` at 0.14, which an older format refuses on every record). Nothing here reads a
    manifest with an old format: the three packages move together.
  - *The content signature moved with no edit of ours, as the module seat saw (3.0.1 reads 8ebf55f2 where it was
    published as 23ac8e92):* 0.13's RM545 part 1 hashes a DOI and every CURIE cell in its key form. The reference
    example `longevity_studies` is among the seven that moved. The authored cells are untouched.
  - *The two release questions, asked of the installed packages:* `needs_recompile("0.11.0", "0.15.0")` declares
    every axis moved (manifest fields, `content_signature`, parquet schema and bytes, warnings), complete over the
    span. `needs_rederive("0.11.0", "0.15.1", table)` answers True for `resolution.csv`, `sources.csv` and
    `licensing.csv`, False for `literature.csv`. So the module seat's next build re-derives `resolution.csv`
    (the plugin's `refresh_sidecar(sidecar="resolution.csv")`) before a strict compile. What a re-derive may move
    for a human rsID module: a dbSNP withdrawal recorded beside a kept Ensembl placement (0.12, RM546: a warning
    `rsid_retracted_but_placed` where 0.11 refused); the placement check's keys (0.14.2, RM643); off-primary
    contigs dropped at compile (0.15, RM707, `resolution_off_primary`). Not checked here: whether our 253 rows
    carry any of these; the module seat's run says.
  - *Not ours:* prediction models, CPIC and PGx tables, species other than human, structural-variant extents,
    the GWAS summary-statistics pass. *A lever, the lead's RM11:* the `gtex_eqtl` lane and `lookup_eqtl` (0.14,
    RM555), which just-dna-lite already used for the biology line.
  - *0.15 behaviour to know:* a cache resolver no longer exports the nearest `.env` into the process (RM710);
    `content_signature` raises on a spec that does not load instead of hashing it (RM693).

- **0.11.0, the trio (an odd minor: fixes and decided work; tag `v0.11.0`, PyPI 2026-12-10; both registry instances
  on it since 2026-12-13).** Read first-hand on 2026-12-14: INTEGRATION_0_11 whole, at the tag. Adopted that day
  with the plugin's `v0.48.33`: floors `>=0.11.0,<0.12`, the suite 206 passed with no warning on the old lock and
  the new, and `loci export` writes `variants.csv`, `studies.csv` and `quote_sources.csv` byte for byte as
  `module/` holds them. The four imported names and the two private compiler functions are where they were.
  - *Breaks an old reader, not us once moved:* a 0.10 format reader refuses a manifest counting the new warning
    code `rsid_ambiguous_one_variant`, and a `resolution.csv` or `literature.csv` row filling the new optional
    fields `dbsnp_history_release` or `supplementary_files`. Both instances moved first, so from 2026-12-13 our 0.10
    client was refused (HTTP 409) until this move.
  - *The one behaviour change, read against our table:* an rsID dbSNP lists as unsupported is now placed offline
    from the new `dbsnp_history` lane and marked `withdrawn`, which refuses in both modes. The lane is asked only
    for an rsID the Ensembl snapshot lacks. Our `module/resolution.csv` (written by enricher 0.10.0) has 253 rows,
    all `resolved`, `rsid_status=live`, `authority=ensembl`, from the snapshot; none was a miss, so the lane has
    nothing to place for the module as it stands. Not run here: an enrich on 0.11 (the module seat's). **Unknown:
    whether the `dbsnp_history` lane is provisioned in the cache the plugin's server reads.** `cache status` in this
    repository's own environment shows every lane absent, Ensembl included, while our table says `source=cache`, so
    the server reads another cache base, not looked at here. The registry's 0.38.0 notes that the enricher only
    logs the lane's absence and a table re-derived without it is final: the module seat provisions it
    (`provision_caches`) before its first enrich on 0.11.
  - *The two release questions, asked of the installed packages:* `needs_recompile("0.10.0", "0.11.0")` declares
    `parquet_schema` and `parquet_bytes` moved (placement structs gain `dbsnp_history_release`,
    `literature.parquet` gains `supplementary_files`) and `content_signature`, warnings and manifest fields not: a
    recompile moves `artifact.digest` and keeps the signature. `needs_rederive("0.10.0", "0.11.0", table)` answers
    True for `resolution.csv`, `sources.csv`, `literature.csv` and `licensing.csv`.
  - *Seen on the polygon:* its 0.38 sweep made `test-longevity-loci/longevitymap@2.1.1` from our 2.1.0 on
    2026-12-13: content signature f39fa349 and the resolution signature unchanged, `artifact.digest` d6d521c5 to
    75dc6aac, as the record declares.
  - *The first enrich and rehearsal on 0.11* (the module seat, 2026-12-14, its reports 649846763 and 649849552;
    plugin server v0.48.33): 253 of 253 resolved, 253 references checked with no mismatch (the plugin's
    `ref_checked`, read for the first time on our module), strict compile green with 2.1.0's warnings (20 indel VRS,
    not closed, one `dataset_currency`). `resolution.csv` and `licensing.csv` came out byte for byte, so the
    re-derivation `needs_rederive` declares did not change our rows; only `verification.json` moved. Version 3.0.0
    (c26957f) rehearsed on the polygon, content signature db39484d locally and there. Not reported: whether the
    `dbsnp_history` lane was provisioned for that run.
  - *For the module seat:* nothing forces a rebuild. The next enrich and compile run on 0.11 and give another
    digest for the same content; `literature.quotes_checked` counts a fulltext miss only where the article has no
    supplementary files, so that number may fall after a literature pass. An ambiguous rsID is settled by two
    `overrides.csv` rows the strict refusal names, not by editing `resolution.csv`.
  - *Not ours:* the enricher's `LANE_STATES` gains `unreadable` and `DRIFT_CASES` `lost_placement` (we pin
    neither); `MirroredSettlement` removed (not imported here); HLA, CPIC, FASTA and answer-store changes.
- **0.10.0, the trio (a minor; tag `v0.10.0`, PyPI 2026-12-06; both registry instances on it by 2026-12-07).**
  Read first-hand: the changelog's headings from RM471 (2026-11-27) to the cut of 2026-12-04, and INTEGRATION_0_10
  whole.
  - *Breaks an old reader, not us once moved:* a 0.9 format reader refuses a 0.10 manifest that counts one of six
    new warning codes, a `provisional` gene-validity grade or the `hla_allele_assignment` check, and a 0.9 compiler
    refuses the new authored fields. Both instances moved to format 0.10.0 before the plugin did, so from our
    plugin `v0.48.26` every publish, validate, check and download was refused (HTTP 409) until `v0.48.27`.
  - *Tried here, 2026-12-07, on the 0.10.0 lock* (polars 1.44.2 and duckdb 1.5.6 on both sides, the answer store
    off, `JUST_DNA_ANSWER_STORE=`): `module/` as tracked (3e48d05) compiled `--strict` into scratch by 0.9.0 and by
    0.10.0: both fully resolved over 513 variant rows, the same `artifact.digest` (5485d5ff), **content_signature
    997b3356** and `resolution_signature` (e8a8cf7d), the same 22 warning lines and the same `warnings_summary`
    (`module_not_closed` 1, `verification_findings_recorded` 1, `vrs_id_unverifiable` 20). So their record holds on
    polars 1.x too: only the manifest moves, gaining the key `panel_provenance` (null). **RM460's new code does not
    fire** on our four mirrored-indel rsIDs: no `rsid_genotype_reads_as_two_events` in the summary. `loci export`
    on 0.10 writes `variants.csv`, `studies.csv`, `haplotypes.csv` and `diplotypes.csv` byte for byte as tracked.
    The suite: 200 passed, 6 skipped (the six Europe PMC tests, on a read timeout of that hour, not on 0.10), no
    deprecation. **Tried, 2026-12-07, by the module seat** (bbd614c, its report 647758054): an enrich on enricher 0.10.0 with
    `resolution.csv` moved aside resolved 253, none unresolved, no ref or allele mismatch, no `different_events`, no Y
    twin dropped, 423 VRS ids minted; `resolution.csv` and `licensing.csv` came back byte for byte, `verification.json`
    moved in producer, times and module hash only. Strict compile: the warnings of 0.9, none new. The polygon
    (registry 0.36.0, compiler 0.10.0) compiled version 2.1.0 to our signature, f39fa349. Unread, not clean: the
    reference-allele check's `ref_checked` and `ref_not_checked`, its session's plugin server being v0.48.27 still.
  - *Our two private imports* are still there (`allele_checks._check_p_value_num`,
    `table_checks._distinct_study_rows`); the diff of `table_checks.py` adds a direction check beside them and
    does not touch `_distinct_study_rows`.
  - *Re-derive, asked of the enricher's own record* (`needs_rederive("0.9.0", "0.10.0", table)`):
    `resolution.csv` False; `licensing.csv` True, which is their `sources.csv` under our file's name, for RM350
    (the IPD-IMGT/HLA citation written where `allele_function.csv` holds HLA names: we have no such table, so a
    re-derive should write the same three rows; not run here). `verification.json` and `provenance.json` are not
    tables the record knows (`ValueError`), so it says nothing of them: unknown, not clear.
  - *Lever, for the lead:* **RM435 shipped**, our S148: `studies.csv` takes an optional `effect_direction`
    (`increase` or `decrease`). Stating it moves `content_signature`; a direction with no `effect_allele` warns
    `paired_field_half_stated`; one that disagrees with a printed size warns
    `study_effect_direction_disagrees_with_size`, under strict too. Filed on our tracker as #8.
  - *Levers, for the module seat:* the enricher keeps live answers between runs in a host-wide SQLite file under
    the cache base, on by default (RM468; `JUST_DNA_ANSWER_STORE=` turns it off), and the report says per source
    how many subjects came from the store; `conclusion_lay` and `conclusion_concise` beside `conclusion` on
    variants and diplotypes (RM302), which move the signature only when stated; offline left-alignment of an
    indel against a host's own indexed GRCh38 FASTA (RM385), which no lane publishes.
  - *Known issue that names our shape:* RM475, the HLA name check reads `allele_function.csv` only (we carry no
    HLA names). RM481, one mirrored site counted twice under the new code, does not reach us today.
  - *Nothing for us:* `panel_provenance:` (RM265; we draft no panel), STRchive's grades in `gene_validity.csv`
    (RM294, RM498; no repeat loci), the HLA check and its lane (RM350), `fasta index` (S167), RM490 to RM494 and
    RM499 (lookup, PAR twins, heteroplasmy, `clinvar_draft`, the ClinVar-GKM line), RM471, RM487, RM488.

- **0.9.0, the trio (a minor; PyPI and both registry instances by 2026-11-28), with 0.8.10 (2026-11-19) on the way.**
  Read first-hand: the changelog's 0.9.0 and 0.8.10 headings and INTEGRATION_0_9 § 1.0, 1.5, 1.6, 1.10, 1.11, 2 and 4.
  - *Their claim:* no old-reader break (no new warning code, manifest field, parquet column or verification reason);
    the compiler's source did not move; `enrich` without the new arguments writes 0.8.10's bytes, clock fields aside;
    no recompile and no re-derivation for 0.9's sake.
  - *Tried here, 2026-11-30, on the 0.9.0 lock* (branch `deps/just-dna-0.9`): the suite 159 passed, its 8 warnings all
    `ResourceWarning`s from our own tests and none a deprecation; `module/` as tracked (enriched by 0.8.8, 9d87300)
    compiled `--strict` twice into scratch, by compiler 0.8.6 (the old lock) and by 0.9.0: both fully resolved over
    513 variant rows, and both print the same `digest` (5485d5ff), **content_signature 997b3356** (the rehearsed
    build's) and `resolution_signature` (e8a8cf7d). So RM449 and RM453, which we pass over, move nothing in our
    artifact as enriched today. **Not tried: an enrich on 0.9.** `just-dna-enricher cache status` here said every lane
    absent; this repository keeps no `.env` and sets no cache variable, and where the plugin's server keeps its caches
    was not chased. **Run by the module seat on 2026-11-30, through the plugin at v0.48.25** (its report, 644906745): the first
    enrich on 0.9 with `resolution.csv` moved aside resolved 253, none unresolved; `resolution.csv` and `licensing.csv`
    byte for byte as tracked, only `verification.json` moved; rehearsed on the polygon, compiled there by 0.9.0,
    content_signature 997b3356. This seat read `registry_health` after the reload: both instances
    `contract_compatible: true` (server and client format 0.9.0). We pass from enricher 0.8.8 over
    0.8.9's RM448 and RM449 (our four mirrored indels) and 0.8.10's RM453, so a move there would be theirs, not 0.9's.
  - *Levers:* the Ensembl rsID index, a local derived lane built only when named (`just-dna-enricher cache rebuild
    --only ensembl_rsid_index`, about 42 minutes and 6 GB; one rsID in 0.15 s against 6.2 s scanned): our registry
    S145's ask 4, shipped local-only as RM431. For the lead and the runner to weigh; nothing needs it.
  - *Not in 0.9:* RM435 (`effect_direction` on a study row, our S148) is in 0.10's scope
    (`docs/ROADMAP_0_10.md`), so the export keeps direction in `conclusion`. RM441 with RM399 also 0.10.
  - *Nothing for us:* remote reads and `KEY_COMPARES` (RM430), the keyed readers (RM431 asks 5 and 6), `lane_status`
    locations (RM443), the Ensembl column groups (RM437), `enrich(clients=, sequences=)` (RM404), the publish commands
    (RM412), ClinVar-GKM's `v1/1.2` line (RM470), the `compat` extra, the private names gone (we import none: the
    suite is green), 0.8.10's RM455 and RM456.

- **0.8.9, the trio (PyPI 2026-11-18; RM446-RM449, RM451, RM452).** Format 0.8.9 changes only its release record, so a
  0.8.6 reader still reads 0.8.9 manifests; the intra-trio floors are all `>=0.8.9`, no third-party floor moved.
  RM449: an rsID row at a mirrored insertion/deletion site is filled only on the spelling a second source witnessed
  (`placement_verdict`), a declared corrected derivation: recompiling moves `weights.parquet`, `artifact.digest` and
  the `compilation.expanded_*` counts, never `content_signature`. RM448 (online, one ALT of a multi-allelic indel
  no longer withholds the site); a new `--strict` refusal for an rsID row placed on neither spelling, which their
  `main` already relaxes again for 0.8.10 (`unplaced` on every spelling keeps both, under a warning), with RM453 (an
  offline re-derivation of a merged ClinVar rsID) also for 0.8.10. *For the module seat:* our `resolution.csv` has
  four rsIDs at mirrored indel sites, `rs35257605`, `rs3830412`, `rs10610954` and `rs371933919`, every spelling
  `same_event`; a recompile on 0.8.9 may narrow their filled genotypes, so the next rehearsal after the plugin takes
  0.8.9 can differ in digest for that reason alone. Their "After upgrading" says re-derive mirrored sites online,
  not offline, until RM453. **Not taken:** our lock follows the plugin's, which holds 0.8.8/0.8.6.
- **`v0.8.8`, enricher 0.8.8 (2026-11-16; RM445).** A pull no longer places the hub's `release.json` over cached files
  it kept and nothing attests, so old bytes stop carrying a new release's label (their own ClinVar served August
  data as `clinvar_2026-11-01`); `cache pull` repairs such a cache, and a `release.json` that could not be fetched now
  stops a fresh pull instead of reading as "none published". Format and compiler stay 0.8.6. **Taken 2026-11-18** with the
  plugin's v0.48.14, which floors it (suite 154). Then the one `cache pull --only clinvar --only ensembl`
  against the shared cache (`JUST_DNA_PIPELINES_CACHE_DIR`, as the plugin's server reads it): Ensembl unchanged
  (`ensembl-variation-2026_07_13-vep116.0`); ClinVar moved from `clinvar_2026-11-01` to `clinvar_2026-11-15`, the
  hub's newer release (an ordinary update, not the RM445 repair). A module enriched from now reads 2026-11-15. **This machine's caches checked (2026-11-17),
  read-only, by its "After upgrading" step 2:** ClinVar's `pull-record.json` carries `release_sha256` and its parquet
  files date from the record's own day (2026-11-12), so it is not the affected kind; Ensembl's has
  `release_sha256: null`, which is that lane's normal state (its hub repository publishes no `release.json`, 404
  on 2026-11-18), not the marker; and its 25 parquet files match the hub's listing by name and size (pulled
  2026-11-12, after the hub's build of 2026-11-04), checked 2026-11-18 when registry 0.32.1 said production's
  Ensembl lane was among nine re-pulled. No
  other lane is cached here. So no module enriched here needs re-enriching on this account. When the plugin moves to
  0.8.8, ours follows, and one `cache pull` is run then as the step says.
- **RM428, the GWAS pass (2026-11-11, from the plugin's liaison, S143; severity high).** The GWAS Catalog retired
  its v1 API, so enricher 0.7.3, ours and the plugin's, gets HTTP 410 on every rsID; 0.8.3 and their main send
  `size=1000` to v2 `/associations`, which refuses above 500. No installable release has a working GWAS pass.
  For us: the module seat's `enrich_module` / `enrich_gwas_effects` returns no GWAS effects until a fix ships; an
  empty GWAS sidecar is not "no associations". Whether a 0.7.x patch is cut is RM428's ask 4, the compiler's
  person's call: declined (their desk #252, 2026-11-11), so no 0.7.x fix comes; the pass works again only from
  0.8.4 (on PyPI and tagged 2026-11-11, `36cbc20f`; RM428 closed there), i.e. with our 0.8 adoption. Nothing to file
  from here.

## Our pieces that duplicate the compiler's

None yet.

## Outbound

- **S147, S148** (2026-11-12, for the lead, from RM1's export to 0.8.4): format wishes. S147, `stat_significance`
  has no level for a replication at p < 0.05 (D11), or the description should name `p_value_num` as the field to
  read; S148, a study-level direction beside `effect_allele` for a study printing no effect size (D13). Meanwhile
  the export writes `not_significant` with the P kept and "nominal replication look-up (p < 0.05)" in
  `statistical_test`, and the direction in `conclusion`. First appended to this machine's clone as S130 and S131, which its triage, seated on another machine, never
  sees (and both ids were taken: the clone's `--next` read a stale history); sent whole to it by `bin/hand.sh`,
  renumbered, and the local append removed. **Answered the same day** (their history file): S147 is their RM434,
  a description patch likely, since no level states a threshold; meanwhile `significant` is, in their reading, a
  defensible value for a replication that passed its own test. S148 is RM435, a minor: `effect_direction`
  (`increase|decrease`) on the study row, as their GWAS table has it. Their pm sizes both; watched by tag.
  Then: RM434 on their `main` as 5e124dfb, for the 0.8.5 cut; `stat_significance` is described as the authors'
  verdict at their own test's threshold, so a pre-specified look-up that passes is `significant` (the export's
  choice, the lead's, 2026-11-12), and `p_value_num` is thresholded for a common scale; a fifth `nominal` level
  declined. RM435 was on their 0.9 roadmap and is in 0.10's scope since the 0.9.0 cut (read 2026-11-30).
