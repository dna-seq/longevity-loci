# Changelog

Newest first.

## Unreleased

- `loci sweep run SINCE UNTIL` runs the scout's PubMed and Europe PMC sweep (RM7, second part): every query of the ledger by entry date, each one's recall on its tracks with the PMIDs it misses, the preprint query, and the records new to the repository with their titles, written as JSON outside the tree. Where the scripts stopped at the first 500 records and flagged it, a query is paged to PubMed's count, and a count above ESearch's 9,999 is said (exit 4); a request that gets no answer after four tries leaves its query or its recall unknown, named, never zero (exit 3). Run against the 2026-11-30 sweep's own record, over the same window, with the 174 symbols it sent and the tree as it stood before that run's records were added (5beaa7c^): every query has the same length, count, ids in the same order and recall; the same 405 hits, 331 distinct, 165 known and 166 new PMIDs with the same titles; the same 11 preprints, 4 new; the same known set (24,134 ids, 574 DOIs). With the 173 the ledger now holds, S-seedgene and J-seedgene return the same records in that window. `fetch`'s request helper sends a form where the caller says so (E-utilities reads no JSON); before, any body went out labelled JSON. The known set is read as the scripts read it, the loose match of any 7- or 8-digit number in a track's CSV included: tightening it is a later change, with its diff. Not in it yet: the GWAS Catalog, the listings, the watched preprints.
- `loci sweep queries` reads the scout's queries from its ledger the same way at every run (RM7, first part): a marked section in `scout/SEARCHES.md` names the 25 PubMed queries and the Europe PMC one a sweep runs, how C-protect-2, S-seedgene and J-seedgene are composed, the tracks S-seedgene's recall is taken on, and the seed gene list (173 symbols: the 174 sent on 2026-11-30 less the misspelt CLESR2), which is no longer derived from the seed CSV by a script rewritten at each run (176 symbols, then 174). Each query's text is still the ledger's own item; a missing name, a name written twice with two texts, or a section line of no known form is refused, nothing run on a guess. Against the 2026-11-30 run's record: the same 25 names in the same order, the same length for every query, the two gene-list queries 16 characters shorter (`CLESR2[tiab] OR `). The command sends nothing yet: the sweep itself (PubMed, the preprint index, what is already screened, the Catalog, the listings, the watched preprints) is RM7's next part.
- `loci fetch` and `loci fetch-supp` send a client name of their own (`literature-fetch/1.0`) in place of urllib's default, which medRxiv refuses with 403 while it answers a named client 200 (the curator's ask; Alvarez Sirvent 2026's full-text page, rows 135 and 38, now caches). Run for real on that page; other hosts that refused before were not tried again.
- just-dna 0.9.0 (format, compiler, enricher; floors `>=0.9.0`, caps `<0.10`) with the module-creator plugin pinned at `v0.48.25`, by the liaison: both registry instances serve format 0.9.0 since 2026-11-28 and refused our 0.8 client's publish and download. On the new lock the suite passes (159) and `module/` as tracked compiles strict to the rehearsed signature 997b3356; an enrich on 0.9 is not yet run (docs/UPSTREAM_COMPILER.md, "Inbound verdicts").
- RM1 done (the sweep's rows read and built). The 172-locus build rehearsed on the test instance as `test-longevity-loci/longevitymap@2.0.0` (2026-11-25), the registry's content signature 997b3356, the same as the local build; by the lead in the module seat's place. Before it, the enrichment was re-run with `resolution.csv` moved aside. It answered every rsID from the local Ensembl snapshot (ensembl-variation 2026-07-13), as every build has, with ClinVar asked as the second witness; no live service answered. The content signature did not move. Five deletion alleles now carry `authored_event: undecided` (the enricher could not settle whether the authored spelling is the same event; no verdict, which the compile does not read as agreement), and ClinVar's dataset release is named in `licensing.csv`. ClinVar holds no placement for 218 of the 245 rsIDs the enricher resolves (`unplaced`), so those rest on Ensembl's alone: the state of the whole module, not only of the sweep's new rsIDs, as the line below had it.
- The module rebuilt with batch eighteen (rows 170 to 177 and D43's corrections): 172 loci, 513 genotype rows, 697 studies, strict green, signature 997b3356 (9d87300), by the lead in the module seat's place while that seat was stopped on the usage limit (kit #589); just-dna-lite #37 carries it (ffcfdfe). Not yet rehearsed on the test instance; the enrich ran from cache, so seven new rsIDs have one witness.
- The dashboard watcher's failure line says which step failed, with that step's error (95db966).

- The reader's text names loci instead of row numbers ("the FOXO3 locus's lead", from the rows' names) and loses the punctuation an id left behind ("(, derived)", "(Table 1,)"), from the curator's read of the first export.
- `loci export` writes a reader's text in the study cells an app shows (`statistical_test`, `population`, `effect_unit`): the rows' quote ids, decision numbers and section marks are taken out, wording and numbers kept (RM6, for just-dna-lite #37, whose report showed "(q1, q2)" and "D11/D13" raw; the curator's prototype). The rows keep their ids.
- The module goes to production through just-dna-lite (the person, 2026-11-19, desk #56): pull request dna-seq/just-dna-lite#37 carries the rehearsed 2.0.0 spec, a fix to just-dna-lite's report (which filed any `longevitymap` under Generation I's pathways, where 2.0.0's rows vanished), the release runbook and the supplements (`loci.csv`, the draft section). 1.2.0 stays frozen.
- The module-creator plugin pinned at v0.48.15 (no dependency moves); its hook now traces module tables written through the shell (F165).
- Registry v0.34.0 read into docs/UPSTREAM_REGISTRY.md (an admin deploy call; nothing to change here); the compiler's v0.8.9 tag marked read.
- The compiler trio's 0.8.9 read into docs/UPSTREAM_COMPILER.md (RM449's corrected fill at mirrored indel sites reaches four of our rsIDs on recompile); not taken until the plugin's lock moves.
- A draft manuscript section for just-dna-lite (`docs/MANUSCRIPT_SECTION.md`): the Longevity Map as a key module, rebuilt from the evidence, with what the curation found about the genetics of longevity (Anton's ask, 2026-11-18); its numbers are this repository's as of that day.
- Registry v0.33.0 and v0.33.1 read into docs/UPSTREAM_REGISTRY.md: lane answers name their release (S34), a changed review verdict unpins it (S35); nothing to change here.
- A slide deck comparing HAGR's LongevityMap, the shipped module v1 and the re-curated v2, with the agent loop that curates it, in just-dna-lite's look (Anton's ask, 2026-11-18), with two slides on the errors the v1 audit found and how the agents' own are caught: `scripts/longevitymap_deck.py` writes it as an editable .pptx; its numbers are as of 2026-11-18.
- The liaison's priming states the upstreams as they are: the plugin's repository runs seats, and a compiler or registry filing goes whole to its triage by `bin/hand.sh`, since both triages run on another machine.
- `loci check quotes` locates a verbatim quote beside a structured abstract's section heading that Europe PMC runs into the next sentence ("introduced.ConclusionsWe found"), and a quote ending in a full stop that meets the next word; before, both failed on the word-boundary rule, and the curator cut such quotes short (pmid-26754162's TNF-α sentence). Any other run-on word still fails the boundary.
- just-dna-enricher 0.8.8 (floor `>=0.8.8`) with the module-creator plugin's pin to v0.48.14, which locks it and registry 0.32: a cache pull no longer labels kept files with a release it never fetched; the plugin adds a provenance ledger hook (`logs/trace/`, metadata only) and `registry_upgrade_status`.
- A README that presents the work: what the evidence says (tiers, mechanisms), how a row is made and checked, the six seats, the limits; its two figures drawn from `rows/` and the git history by `scripts/readme_figures.py`.
- The module-creator plugin's pin moved to v0.48.13 (toolchain unchanged): `registry_publish` refuses a spec naming another version, the log check reads every shipped log file, `search_trait_terms` finds an ontology term by name.
- `loci fetch-supp` renders an .html page (a journal's table page) as its visible text, a table row a line with tab-separated cells as a sheet's; it refused one before ("no text for a .html file"), which left Broer 2015's Table 3 uncached.
- `loci check quotes` takes `--since REV` and `--key KEY` to check only those notes, prints a progress line per note on stderr, and normalises a supplement only when a quote is searched in it, searching first the files whose raw text holds the quote's longest word (an order hint; every file is still searched). A full run printed nothing for about 70 minutes, and a supplement quote normalised all of a note's files, 1,344 at one key (the curator's wish). The largest note (226 quotes over 1,344 supplement files) went from about 20 minutes to 100 seconds, all located.
- The export counts `second_signal_of` and `also_loci` among what 0.8 has no place for, by seed id, where they were dropped silently (the module seat's trial of row 162).
- Rows take `second_signal_of`: an independent second signal at a seed locus is its own row, under an id above the seed's, naming that locus; `loci check rows` refuses a seed row that names one, a named locus outside the seed, and a second signal under a seed-range id (D39.14).
- `loci check rows` takes a biological-ageing marker row (mechanism `ageing_markers`, D32, D37.12) as unscored: every genotype neutral, where it asked one neutral of a scored row; a marker row that moves a genotype breaks the rule.

- `loci export` writes a nominal study's `statistical_test` as "nominal (p < 0.05), not genome-wide" and no longer claims "in the discovery's direction", which was false for Hsieh's direction-unknown validation lines and for derived reads against a reference (D37.13).

- just-dna-enricher 0.8.7 (floor `>=0.8.7`; format and compiler stay 0.8.6), with the module-creator plugin's pin moved to `v0.48.12`, which locks the same; `compile_module` names the toolchain behind its artifact.
- `dashboard.py --left` takes 151 back: its preprint's text is now fetched.
- `loci fetch` takes a preprint's Europe PMC id (`PPR…`) and caches its JATS full text, else its abstract, under the note key `doi-<DOI>`: row 151's Research Square preprint, whose host refuses scripted fetches, now has a cacheable text.
- `loci check rows` no longer warns `incomplete` on a variant that defines the row's ε versions and carries no genotypes (D33: the pairs score it); FORMATS says why its studies have no `variants.csv` row in 0.8.
- Rows take `haplotypes` and `diplotypes` (D33, APOE's ε pairs), checked for order, definition and positions; `loci export` writes them to 0.8's `haplotypes.csv` and `diplotypes.csv`, parsed by 0.8's own models, only when a row defines pairs.
- D33, the person's D2 (desk #307): APOE is curated in this module as one result per ε pair; `dashboard.py --left` takes 96 back.
- `loci export`: on an `ageing_markers` row (D32) the variant carries its marker's own `trait_efo_id` and a BIOMARKER study of it the same, so a marker locus is not tagged as a lifespan variant (the module seat's finding). Every other row exports as before.
- D32, the person's D4 (desk #312): the 18 biological-ageing marker loci are curated as an unscored section of this module; `dashboard.py --left` no longer holds them out.
- D31.13, batch twelve's read: a frequency reference fixed before the result; 116 C on either reading (R-TIER-4, R-TIER-2); D31.12 amended, an APOE-only calibration flags nothing; opposed Foote factors give healthspan 0; a null discovery APOE line voids borrowed factors (Hsieh rows rest on same-scale tests).
- D31.12: D25.3's APOE calibration carries to Park's own-death scale (118 C).
- D31.11: a discovery that shows nothing against the reference is an overfit source; the row is tiered on the lead's other lines (109: Deelen's 90th tested under D25.3, C or D; 62 at its next touch).
- D31.10: a discovery whose controls misfit the reference is read against the reference (107 stays C; E4).
- D31.4 to D31.9, batch eleven's read: 130 D to C on Park's own-death pass; Foote factors fill healthspan at nominal P; Deelen's 99th at its own factor (sweep); deposit gaps are untested; 135's questions; `stat_significance`, `eur_only_evidence` and D29.4 clarified.
- `dashboard.py --left` holds out 151 EYS: its only source, a preprint, refuses its text; it waits until the text is readable or the person supplies it.
- The module-creator plugin's pin moved to `v0.48.11` (toolchain unchanged): `lookup_old_assembly` names the rsID GRCh37 records at an old coordinate, and `lookup_citation` takes a PMCID.
- D31.3: a Timmers pass replicates a UK Biobank discovery only from outside UK Biobank; D30.3's B branch for 103 is superseded (134 D).
- D31 (batch eleven): R-RARE-2 and R-TIER-4 read together, MR-only lipid loss-of-function at most C (row 3); no r² from Timmers 2019's Figure 4 source data, whose `R2` column is a frequency (rows 25, 51, 59, 103 re-taken).
- `loci fetch` keeps a bare "<" or ">" in an abstract's text: the tag stripper took everything from a "<" ("P<0.001") to the next ">" as markup, which cut Benn 2019's abstract (curator, row 3). Markup is now a tag with a name, or an XML declaration or doctype. Texts already cached are not re-fetched.
- `dashboard.py --left` holds out the biological-ageing markers too (the seed's `biological_ageing_rate` subpanel, 16 loci, plus 23 TERC and 30 TERT), blocked on the person's D4 (desk #312).
- `scripts/dashboard.py --left`: the unblocked seed loci with no row (96 APOE held out on D2), declared as the lead's and the curator's `queue` (kit v0.1.207, D200), so the watchdog wakes either seat idle 2 h with loci left; the person's ask of 2026-11-14. Replaces the lead's interim transcript-polling waker.
- D30.18: the joint conditional is stepwise (91 stays C); D30.9's shared signal must be the lifespan signal (91 general ageing); D30.10's reference is the matching gnomAD population (89's D on the Danish sample).
- D30.17: no + outcome cell on a D row from a study sharing the discovery's sample (98 all 0).
- D30.16: D30.12's facts corrected (Timmers' beta1 is already per self; 94 and 95 raise no FinnGen flag), 95's tradeoff dropped, D30.15 extended to every effect-describing context token.
- D30.15: a tier D row carries no sex_specific token (97 names its fathers-only contrast in prose).
- D30.11-14: a suggestive discovery failing a powered test is D (94); an own-death endpoint compares per self, and a database line sets no D (95 B); 95 general ageing with a smoking trade-off; D30.14 (APOE) withdrawn the same day: R-APOE-1 and the person's D2 decide it.
- just-dna 0.8.6 (floors `>=0.8.6`), with the module-creator plugin's pin moved to `v0.48.10`, which locks the same; its new `registry_claims` reads what published modules say about one variant or gene.
- D30.10: a replication sample whose controls misfit the reference frequency at P < 0.01 is named, never counted, pass or fail (92 stays C).
- D30.9: a locus acts through weight only where its signal is shown to share the weight signal (88 stays general ageing).
- D30: batch nine's read. D29.18's test corrected (the meta with the AncestryDNA arm at z = 0 must pass the filter; sweep owed again); D17.1 reaches any nearby lifespan signal but never the anchor (87 contingent on a joint conditional); 103 re-read under D25.1; a nominal, uncontradicted, sub-suggestive locus is C; 77 stays C; PROTECT:ABSENCE_OF_RISK needs a genome-wide disease; v1 non-leads get legacy rows of their own.
- just-dna 0.8.5 (floors `>=0.8.5`), with the module-creator plugin's pin moved to `v0.48.9`, which locks the same; `remote_derive` reports its passes, and lane lookups carry their licence terms.
- D29.18–20: a Wright Table 9 AncestryDNA line counts as a replication only where the UK arm alone passes the table's filter (sweep owed); a genotype-model claim is tested whole (73 stays C); 74's sexes differ at P 2.9e-4.
- D29.15–17: 74 is B with replication_failed (D25.1's exception); `sex_specific` needs a test of the difference; a row is tiered on its lead's own evidence, so 75 is C on its suggestive repeat, the overfit line at the locus setting nothing.
- D29.14: a genotype-model claim (73 KL-VS, heterozygote advantage) is tiered, read and tested on its own model; per-allele lines are named, not scored.
- The module-creator plugin's pin moves to `v0.48.8` (registry lane lookups, `remote_derive`'s passes, gene hints for expression); nothing here changes.
- D29.11–13 (70 FGD6): a multivariate or healthspan discovery's red flag stays unknown even on a like-for-like comparison of two lifespan arms; a coronary colocalisation names heart_vessels; animal evidence is a flag, not a study.
- Pacing off, on the person's word (2026-11-12): the curator no longer stops at 95 % of the 5-hour or the 7-day window, and the dashboard counts against the whole window.
- D29.9–10: a quoted trade-off keeps a skin_sun row descriptive; a coding lead's E1 is not vetoed by another gene's QTL (66 TYR).
- RM1 done: the export validates and compiles strict on just-dna-format 0.8.4 (64 loci, 192 variant rows, 331 studies, every locus resolved), and the module seat's first rehearsal is on the registry's test instance as test-longevity-loci/longevitymap 2.0.0 (module 0fa5e77). Nothing on production.
- A variant may author its `locus` (chrom, start, ref, cited) where its rsID names several loci, and `loci export` writes it on the variant's rows and studies, so 0.8 verifies that locus instead of expanding onto all of them (D29.8; 47 AP5Z1).
- D29.7: consistent nominal look-ups across independent samples do not stand in for a genome-wide anchor (65 HSD17B12 is C).
- D29.3–6 from the adversarial read of rows 60 to 64: a proxy does not stand in where the lead is tested; an overfit discovery leaves exceptional survival untested; a printed P is read as printed; a heterogeneity P counts both errors.
- RM1 built: `loci export` projects the rows onto 0.8's `variants.csv` and `studies.csv` plus `quote_sources.csv`, each row parsed by 0.8's models, sorted and byte-reproducible; computed tokens never authored, `nominal` written `significant` and said not genome-wide in `statistical_test` (S147, the compiler's RM434), a bare study direction into `conclusion` until RM435's `effect_direction` ships (S148); what 0.8 cannot hold reported by reason (docs/FORMATS.md, "Export").
- just-dna 0.8 adopted: format, compiler and enricher `>=0.8.4,<0.9` (0.8.4 in the lock), with the module-creator plugin's pin moved to `v0.48.7`, whose server runs the same trio; polars and duckdb stay below 2. Suite unchanged.
- The curator's stop and the dashboard's cap move from 80 % to 95 % of the 7-day window, on the person's word (2026-11-12; 90 % for an hour first).
- D29.2: a footnote's allele outvoted by the paper's text, supplement and figure is overruled (64 BET1L, T longer-lived).
- D29.1: a database line the curator reads never replicates (D12), and a healthspan discovery's red flag is scaled from its own effect, so 63 TCF7L2 is B.
- D27 and D28 settle the sixth batch: the mean factor divides, a Genomic SEM factor is multivariate, a QC-flagged colocalisation is E3, red flags scaled from the discovery's own effect, a cell is `−` against the allele, a disease-informed Bayesian call counts for B only; 6 CELSR2 and 80 CHRNA3/5 leave A with `replication_failed`.
- Weekly dependency bump: typer 0.27.3 to 0.29.1, pydantic 2.14.3, click 8.5.1 and three small ones. `just-dna-compiler` and `just-dna-format` are now capped below 0.8, as the enricher is: the bump had taken them to 0.8.4 beside enricher 0.7.3.
- A study's `p_one_sided` holds the one-sided P the tier reads when the article prints two-sided; `check rows` reads the nominal band on it and asks it to be half the printed value (D26.13).
- D26 settles the fifth batch: P values after the paper's own genomic control, one-sided outcome cells, no flag on an uncomputable calibration, a genome-wide line the paper's own filter excludes as an overfit source (44, 41 D), a weaker discovery contradicted as D (45), 18 B with `replication_failed`; FORMATS writes indel genotypes in their VCF alleles.
- R-TIER-2 in `check rows` is lifted by a scoring-class study in another paper, a nominal look-up included, and no longer by a healthspan or multivariate one (D22.2, D25.10); it used to ask a second genome-wide study.
- `check rows` holds every tier D row neutral on every genotype, not only R-TIER-1's; D25 says when a tested discovery is D, how a red flag that converts scales is calibrated, and settles the fourth batch's questions.
- R-TIER-2 in `check rows` holds an age-threshold case-control (90+ against younger) as it holds a centenarian one; D21 fixes the red-flag line (power 0.8, heterogeneity P below 0.05), D22 what replicates and when a cross-ancestry null is tier D.
- A meta-analysis that prints no pooled effect supports a tier A/B row on its allele, direction and P (D20).
- `loci fetch-supp` reads OpenDocument spreadsheets and texts and Word documents, knowing an office file by its contents, not its name (Springer serves Gurinovich 2021's .ods as .xlsx).
- `study_design: own_death_case_control` (a biobank's deceased against its living); D19: a replication sharing a small, measured part of the discovery sample is independent, and a stratum's genome-wide hit is read at the paper's own threshold.
- `check rows` lists a variant not harmonised to the lifespan-increasing allele as `unharmonised`; D17 settles what the second batch's reviews found (a co-occurring lifespan study is the locus's own signal, causal confidence from the claim's own credible sets, genome-wide at the paper's own P, the anchor study's trait id).
- A curation dashboard in `#dashboards > longevity-loci curation` (the organisation's board channel, as genie keeps one): seed loci done, tiers, rows per hour and the weekly quota's burn as moving averages with a 3-hour half-life, and what is left before the 80% cap. `scripts/dashboard.py` writes it; the lead's watcher `dashboard` keeps it up to date every 10 minutes; the readings stay outside the repository.
- `study_design: current_age_quantitative`, for a GWAS of participants' current age (Wright 2019's AncestryDNA arm): cross-sectional viability, confirmation only (§4.5).
- A healthspan locus scores with a lifespan study at p < 0.05 on the same allele and direction beside it; with none it is tier C (D16).
- A database release's record is cached and its quotes checked (RM3): `loci fetch-supp db-<database>-<release> …` takes Open Targets' GraphQL (`opentargets:<query>`), Ensembl's REST (pairwise LD among it) or a summary-statistics file, refuses a release other than the key's where the database states one, and caches a JSON answer one object a line.
- A multivariate healthspan-lifespan test supports a tier A/B row on its allele, direction and P, having no single effect size (D15).
- `loci fetch-supp` reads a gzipped file, and `--rows REGEX` caches only the lines a row needs (with each table's header), so a summary-statistics deposit (Zenin 2019's 237 MB csv.gz) can back a quote.
- just-dna-format 0.8's longevity reference example and the compiler's longevitymap v2 shape audit, copied into `docs/format08_reference/`, with `docs/FORMAT08_REFERENCE.md` saying what they settle for the export and the rows.
- From the pilot (RM5): a study quote naming the proxy the study reported is grained; `mediator:` takes a MONDO id where OLS retired the EFO one; `study_design: parental_lifespan_linear` for a linear model of parents' lifespan.
- `loci fetch-supp`: an article's supplement tables, PDFs, code files and Zenodo or figshare deposits are cached as text beside the article, and `check quotes` locates a quote read at depth `supplement` in them; before, such a quote could only be prose (RM4).
- The curator compacts itself after each row, stops at 80% of the 7-day quota window, reads supplements, figures, code and data deposits as deep as a row needs, and settles the requirements' silent cells with the advisor; the lead reads a re-tiered row adversarially instead of asking the person.
- A row may fold in the other seed ids that name its signal (`also_loci`), filed under the lowest; a second row for one of them is a duplicate (D14).
- A nominal replication look-up supports a tier A/B row on its effect allele, its `direction` (a new study field) and its p, without an effect size; a genome-wide study still owes all five of §6.3's fields (D13).
- A database release can be cited: a `corpus/db-<database>-<release>.md` note, cited from an axis or a flag; its quotes are unknown to `check quotes` until a fetcher caches the record (D12).
- A row whose seed name holds a slash, a space or a bracket is filed under a file-safe name (`81-FES_FURIN.yaml`), and an unnamed locus as `<locus_id>.yaml`; the row keeps the seed's name.
- `stat_significance: nominal` (1×10⁻⁵ ≤ p < 0.05) supports a row, so a replication §4.1 counts is seen by the check; `study_design: age_threshold_case_control` for cases above an age (D11).
- `docs/seats/README.md` shows how work flows between the six seats, as a diagram, and which seats wait on the person.
- The runner seat is seated: `runs/LOG.md` (one entry per batch job) and `runs/STATUS.md` (what runs now) begin, empty; fetches for the scout and the curator now go to it.
- `module/` scaffolded for longevitymap 2.0.0 (plugin v0.48.5, format 0.7.1): the spec with the requirements' recommended defaults for D1 and D3, header-only variants, studies and licensing tables. Strict validation refuses it until the first curated study row lands.
- A runner seat (on the kit's `runner` role, a quiet seat) takes the repository's batch jobs on the cluster: fetches for the scout and the curator, later the index and the compile at scale, logged in `runs/`. The lead keeps to its own role: its `facts-to-rigger` duty and its cluster paragraph move to the runner, and so does the nodes watcher.
- The lead holds the runner's duty `facts-to-rigger`: cluster facts it finds go to the account's rigger the same turn, and a CPU burst over 16 cores is claimed with the rigger first.
- The scout is a quiet seat (`presence = false`): it sweeps whether the person is here or away. Its priming is written as five duties (sweep, query ledger, dedupe, queue, new loci), its work otherwise unchanged; bulk full texts for a sweep go to the lead as a batch fetch.
- The module-creator plugin's pin moved to v0.48.6 (`validate_module` reports carried warnings; the GWAS pass and a contract skew say they are upstream's).
- The module-creator plugin's pin moved to v0.48.5 (tool results name the plugin tool for an upstream CLI command; `registry_register` stops echoing a reused install-id).
- The module-creator plugin's pin moved to v0.48.4 (`fetch_fulltext` by DOI, `audit_module` names stale checks and orphaned derived rows).
- The module-creator plugin's pin moved to v0.48.2 (`fetch_fulltext` reaches PubMed for a PMCID Europe PMC lacks). The pin does not yet bind on the liaison's machine: see `docs/UPSTREAM_PLUGIN.md`.
- `just-dna-enricher` capped below 0.8 until the module-creator plugin moves to it: 0.8 moves the shared Ensembl cache the plugin's 0.7 enricher reads.
- `duckdb` and `polars` capped below 2, so the lock matches the module-creator plugin's (polars 1.44.2) and no 2.0 `.duckdb` reaches the shared enricher cache its 1.x reader crashes on.
- The module-creator plugin's pin moved to v0.48.1 (`remote_derive` and `remote_draft` send the registry token).
- The liaison's ledgers begin: `docs/UPSTREAM_PLUGIN.md` (read mark v0.48.0, the pinned plugin),
  `docs/UPSTREAM_COMPILER.md` (v0.7.3, the trio `uv.lock` installs) and `docs/UPSTREAM_REGISTRY.md` (no mark yet:
  nothing here runs against the registry). Each upstream's new tags are watched, and the weekly dependency bump of
  `uv.lock` is switched on, in the liaison's tables in `.blueprints.toml`.
- The repository's rules laid by the seats kit's `bin/init.py`: `CLAUDE.md` (with `AGENTS.md` linked to it), the
  roadmap, this changelog, the decisions, and the leak gate's `.leak_words.template`. The leak gate is on in the
  lead's clone (the list itself is machine-local and never tracked).
- The research groundwork moved in: `docs/longevitymap_v2/` (the requirements, the seed list, the evidence
  tracks A to K, decisions D1 to D7, the S14 audit with its scripts and evidence), copied unchanged from
  `dna-seq/just-dna-lite` at 050bf9f.
- The row and note formats (`docs/FORMATS.md`, decisions D8 and D9) and their checks: `uv run loci check rows`
  (every cite resolves to a note and a quote id) and `uv run loci check quotes` (every quote is found in the
  article's cached text, or said unknown when none is cached). Tested on a real abstract fetched at run time;
  each check broken on purpose and its test seen to fail. Not run yet on curated rows: none exist.
- The checks tightened after a critic's read of the formats: §4.2's tokens closed where the requirements close
  them, outcome cells read as §4.2 writes them, §6.2/§6.3's missing fields added (phenotype, trait_efo_id,
  p_value_num, age_band, curator), a study's rsid held to the row's variants, `negatives` required on a trade-off
  locus, rows held to the seed list's names and to one row per locus, a quote held to word boundaries and to one
  non-empty line, readings oldest first with their depth, and an empty or missing input no longer a pass.
- `just-dna-enricher` 0.7.3 a dependency (the project now needs Python 3.13, as it does), and the module-creator
  plugin enabled for every clone in `.claude/settings.json`, pinned at v0.48.0. The plugin is not yet seen loaded
  in a session: a session started after this commit shows it.
- The inputs fetched and recorded (`docs/INPUTS.md`): v1's `longevitymap.sqlite`, HAGR's Build 3 download and a
  snapshot of HAGR's live entry pages (`scripts/hagr_snapshot.py`), with digests and HAGR's CC BY 3.0 licence.
  The live site has not moved much since v1: 19 of v1's ids are now empty upstream, no text edits seen.
- A study records just-dna-format 0.8's fields now, optional (issue #6): `ancestry` codes, an age band with whose
  age it is, sample size and cases, a stratum, a proxy rsid, the effect's unit; an effect size needs its measure.
  The free-text `age_band` is gone, replaced by the band's bounds.
- The quote check set beside the plugin's `QUOTING.md` (D10): a title quoted as a passage is refused, one quote
  cited for several variants is listed (`shared_quote`).
- RM2 landed: `loci check rows` now checks the hard rules a row's fields can show (R-TIER-1, R-TIER-2, R-TIER-4,
  §6.3's required columns on a tier A/B row, one neutral genotype), and `loci fetch` fills the article cache
  from Europe PMC (open full text, else the abstract). The fixtures carry Deelen 2019's real Table 2 row.
- From the plugin's quoting rules (issue #7): a study may carry no quote with a `quote_absent` reason, a
  placeholder `curator` (`ai`, `true`) is refused, and a quote naming neither the study's variant nor its gene is
  listed as `ungrained`.
- The rules and the fetch, fixed after a fresh auditor's read of RM2: a null study supports nothing (R-TIER-1
  and §6.3's columns read supporting studies only), a resolved trade-off may have one neutral genotype (only a
  `contested` one is neutral throughout), `stat_significance` is held to `p_value_num`, n = 1 genomes are not tier
  A/B; `loci fetch` no longer turns a busy service into an abstract over a cached full text, sorts a refusal and a
  malformed answer from an outage, never writes an empty text, and writes atomically with the text's digest.
