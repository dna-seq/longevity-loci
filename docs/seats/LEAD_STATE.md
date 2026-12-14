**1. Results page:** https://claude.ai/artifact/9Ga73vyTsg4ZjwJSg4M7Q4 (tabs: tiers, all loci, by mechanism; from the rows at 96fe362, before the literature sweep's rows).

**2. Where it stands** (2026-12-14)
- 📄 **How the reports look:** Longevity Map 3.0.0 on Anton's and Livia's demo genomes, the two HTML files to download: [the reports post](https://longevity-genie.zulipchat.com/#narrow/channel/655732/topic/reports/near/649936448) (rendered by just-dna-lite's lead, report code 97344a7, 2026-12-14). The **public 2.1.0** pair, what users see today: [the second reports post](https://longevity-genie.zulipchat.com/#narrow/channel/655732/topic/reports/near/649941619) (report code 7d5323b). **With the variant-type label** (missense, intron, near gene …) in the collapsed row: [the third reports post](https://longevity-genie.zulipchat.com/#narrow/channel/655732/topic/reports/near/649973931). **The candidate 3.0.1**: [the fourth reports post](https://longevity-genie.zulipchat.com/#narrow/channel/655732/topic/reports/near/649993774) (superseded). **The cleared 3.0.1 pair, the one to judge by**: [the fifth reports post](https://longevity-genie.zulipchat.com/#narrow/channel/655732/topic/reports/near/650103138).
- 🟢 The independent review Anton asked for is done (just-dna-curation's model-reviewer, 2026-12-14): it stopped 3.0.0, and cleared 3.0.1 and its reports. The 3.0.0 reports above show the module before those fixes.
- ❓ Open with Anton ([desk 204](https://github.com/longevity-genie/desk/issues/204)): the report gives a risk or protective reading to a genotype it assumed and did not read, at 41 variants of 3.0.1 and 37 of the public 2.1.0. Options: show it without a sign (recommended), hide those rows, or leave. On silence nothing changes; 3.0.1 is not held for it.
- 🟢 Curation done: all 161 seed loci, the scout's second signals and the literature sweep's new loci, in 172 rows, each claim citing a quote checked verbatim against its article.
- 🟢 Eighteen batches read adversarially (D1 to D43), every correction applied; no tier of the earlier 164 rows moved in the last read.
- 🟢 Longevity Map 2.1.0 is public: just-dna-lite merged [pull request #37](https://github.com/dna-seq/just-dna-lite/pull/37) on 2026-12-11 and published it to the HuggingFace collection on 2026-12-13, superseding the 1.2.0 port.
- 🟢 Against 2.0.0, which was never on production, two columns differ and no row: `unknown` in 54 variant rows' significance, and format 0.10's `effect_direction` on 13 studies. just-dna-lite's report reads the same as before: it prints nothing for `unknown` (its lead's fix, 2026-12-08).
- 🟢 The literature since HAGR's last data (2015 to Oct 2026) is swept and its loci are in.

**3. Headline results**
- Tiers: A 15, B 75, C 44, D 38 (n = 172 rows). A means a genome-wide hit (N ≥ 100k, P < 5e-8) with an independent replication and no red flag; most loci fall short on the replication.
- 38 rows at D: the discovery failed a powered test in its own ancestry, or its own authors called it anomalous.
- Module: 513 genotype rows (121 protective, 101 risk, 291 neutral), 697 studies from 54 papers, APOE as 12 ε-pair results.

**4. Plan / queue**
- ❓ APOE: drop v2's ε-pair tables and point to the published APOE module, or keep them until just-dna-lite reads them (the person, desk [#90](https://github.com/longevity-genie/desk/issues/90); default: kept, D33).
- ❓ Keep the loosened rule that let APOE keep tier A despite one null study (the person, desk [#45](https://github.com/longevity-genie/desk/issues/45); default: it stays).
- ❓ A flag in the app for a second signal near an existing locus (the person, desk [#46](https://github.com/longevity-genie/desk/issues/46); default: none).
- ❓ Marking the field's consensus top loci: a flag, a tier, or nothing (the person, desk [#47](https://github.com/longevity-genie/desk/issues/47); default: nothing built).
- 🟢 Our module spec is level with the published 2.1.0 again (2026-12-14, same content signature 344eb274).
- 🔴 **Your go needed: merge and publish 3.0.1** ([pull request #43](https://github.com/dna-seq/just-dna-lite/pull/43), [desk 206](https://github.com/longevity-genie/desk/issues/206)). The independent reviewer cleared the module and both rendered reports on 2026-12-14 ([issue 10](https://github.com/dna-seq/longevity-loci/issues/10)). Against the public 2.1.0 eight variants change their reading; no variant is added or removed. On silence nothing is published; 2.1.0 stays public.
- ❓ The voice of a variant's one-line result, where two guides disagree (the person, desk [#195](https://github.com/longevity-genie/desk/issues/195); meanwhile a plain trait phrase).
- 🟢 This repository is on just-dna 0.11.0 with plugin v0.48.33 (2026-12-14); both registry instances serve format 0.11.0 since 2026-12-13 (the liaison, 7860fe6).
- 🟢 The scout's literature sweep is a kept command (`loci sweep`, 2026-12-01) in place of scripts rewritten at every run; it repeats the 2026-11-30 sweep's record exactly. The next sweep, about 2026-12-14, is the scout's.
- 🟢 The export states `unknown` where it left a variant's `stat_significance` empty, so the registry's upgrade job has nothing to fill and a patch it mints keeps our signature ([0c43dfe](https://github.com/dna-seq/longevity-loci/commit/0c43dfe)).
- ⏳ Row 46 (LPA, A): a paywalled paper may carry a failed replication; needs a person to fetch it (default: unknown, A held).
- ⏳ v1's own rsIDs beyond the seed loci wait on D6.
