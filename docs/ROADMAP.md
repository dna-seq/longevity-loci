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
The first enrich on 0.9 (the module seat, 2026-11-30) moved only `verification.json`: the same signature locally and
on the test registry, the export byte-equal, also after the curator's re-read of rows 135 and 38 (d913fd1, prose
only). Nothing to carry into #37 then.
**2.1.0 carried, 2026-12-08:** the export's two changes on format 0.10 (`unknown` in 54 variant rows, `effect_direction`
on 13 studies) made the module seat's 2.1.0 (bbd614c, signature f39fa349, rehearsed on the test registry). #37 holds
it since its commit f76aec9, after a merge of just-dna-lite's main for the 0.10 floors: strict validation there gives
f39fa349, its routing and report tests pass, title, description and runbook say 2.1.0. Not repeated on this build: the
annotate run on the demo genome. Its lead's reading was of e023a0f and is asked again.

## RM3 — the field's consensus loci, marked or not

**State:** blocked: desk #47. **Owner:** lead. Default: nothing built.

## RM4 — a second signal's link shown in the app

**State:** blocked: desk #46. **Owner:** lead. Default: none (0.8 has no column for it).

## RM5 — the trust register, asked again

**State:** waits until 2026-12-10. **Owner:** lead. The person: "trust register reask in a month" (desk #200, old desk).
