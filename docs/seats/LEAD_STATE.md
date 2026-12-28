**1. Results page:** https://claude.ai/artifact/9Ga73vyTsg4ZjwJSg4M7Q4 (tiers, all loci, and loci by mechanism). It was made before the last literature sweep, so the newest loci are missing from it.

**2. Where it stands** (2026-12-28)
- 🟢 **Our Longevity Map is what users get.** Version 3.0.1 went to production on 16 December, on Anton's word. The registry shows a higher number, 3.0.5, because it recompiles modules by itself. Every value in it is still ours.
- 🟢 The independent review that Anton asked for is done. It stopped version 3.0.0, and it cleared 3.0.1 ([issue 10](https://github.com/dna-seq/longevity-loci/issues/10)).
- 🟢 The report now says what kind of variant each one is, and whether the activity of a nearby gene goes with it. Anton asked for this, and just-dna-lite built it for every module.
- 🟢 Results inferred from missing entries stay visible and are marked, as Anton decided on 23 December.
- 🟢 The curation is complete: 172 loci, and every claim cites a quote that was checked against its article.

**3. How strong the evidence is**

| Tier | What it means | Loci |
|---|---|---|
| A | Well established, and confirmed by an independent study | 15 |
| B | Likely, but the confirmation is missing or partial | 75 |
| C | Early evidence | 44 |
| D | Not supported | 38 |

**4. What waits on Anton**
- ❓ How should the one-line result of a variant be worded? Two guides disagree ([the question](https://github.com/longevity-genie/desk/issues/195)). Until he answers, the report shows a plain trait name.
- ⏳ One paywalled paper on the LPA locus may report a failed confirmation. A person would have to fetch it. Until then LPA keeps tier A.

**5. What is next**
- Reading again whether each locus in tiers A and B was confirmed by an independent study.
- Two new checks: that the numbers in a text match the fields of its row, and that our values match the GWAS Catalog.
- The literature sweep that is due around now. All seats were stopped at a usage limit for up to two weeks, and they are running again since tonight.
