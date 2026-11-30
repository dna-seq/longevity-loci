# Roadmap

Open work only, in order. Each item is a section `## RMn — name` with a line saying its state and its
owner. A done item leaves this file; `docs/CHANGELOG.md` says what landed.


## RM2 — the module into just-dna-lite, superseding the v1 port

**State:** building. **Owner:** lead. Opened as dna-seq/just-dna-lite#37 (2026-11-19, on the
person's word in desk #56): the rehearsed 2.0.0 spec, the report's routing fix, the release runbook and the
supplements. Review is just-dna-lite's lead's, merge and publication Anton's. Its "before publishing" list names
what is open (HF folder for 1.2.0, licence, closing, the study-note shorthand, the report-voice review).
Read by just-dna-lite's lead at e023a0f (2026-11-26, and again on 2026-11-30 against its main: merges clean, its
report suite passes, nothing to fix here); its roadmap looks again on 2026-12-03. The registries serve just-dna-format 0.9.0 and
refuse a 0.8.6 client; this repository is on the 0.9 trio since 6d5d834 (the liaison, 2026-11-30), and `module/` as
tracked compiles strict to the same content signature, 997b3356, on 0.8.6 and 0.9.0 alike, so #37's spec stands.
Not run: an enrich on 0.9; the module seat's next re-enrich is the first, and a move there is unknown until then.

## RM3 — the field's consensus loci, marked or not

**State:** blocked: desk #47. **Owner:** lead. Default: nothing built.

## RM4 — a second signal's link shown in the app

**State:** blocked: desk #46. **Owner:** lead. Default: none (0.8 has no column for it).

## RM5 — the trust register, asked again

**State:** waits until 2026-12-10. **Owner:** lead. The person: "trust register reask in a month" (desk #200, old desk).

## RM7 — the scout's sweep as a kept command

**State:** building. **Owner:** lead. The scout rewrites its sweep scripts from its notes at every run, and one
rewrite moved the seed gene list from 176 to 174 symbols (its ask, 2026-11-30). A kept command runs the named
queries of `scout/SEARCHES.md` over a window, checks truncation and recall, and drops what is already screened;
the screening stays the scout's. Wanted before the next sweep, about 2026-12-14.
Landed: the ledger's marked section and its reader (`loci sweep queries`), which ends the drift; the PubMed and
Europe PMC run (`loci sweep run`), which repeats the 2026-11-30 run's record exactly. Left: the GWAS Catalog, the
bioRxiv and medRxiv listings and the watched preprints, each checked against that run's output.