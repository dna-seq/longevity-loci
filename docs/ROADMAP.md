# Roadmap

Open work only, in order. Each item is a section `## RMn — name` with a line saying its state and its
owner. A done item leaves this file; `docs/CHANGELOG.md` says what landed.

## RM8 — a one-line result per genotype

**State:** blocked: desk #195 (also `#longevity-loci>human decisions`, kept post hd-voice, 2026-12-14; its term ends
2027-01-13, and then the default stands).
**Owner:** lead (row format, export, docs/FORMATS.md), then the curator (513 texts). Default: none built; a plain
trait phrase per variant ships meanwhile (issue 9, point 7).

## RM14 — disease prevalence, odds ratios and the risk timeline (D66)

**State:** parked, until 2027-01-01 (the evening, D65). **Owner:** the lead (the split), then the curator and the scout.
**ETA:** the split by 2027-01-02; the rest is dated in it.
For the disease-linked variants the rows hold: how common the disease is, the variant's odds ratio, and the ages at
which the risk falls, each with its source, for the chart in the cohort report and the paper.

**Start from what exists** (seen 2026-12-28): just-dna-curation already holds 9,402 figures for 338 conditions, by age
and country (https://github.com/dna-seq/just-dna-curation/tree/main/scout/condition_facts), and a table for them is
asked of the format (https://github.com/dna-seq/just-dna-compiler/issues/66). So collect no prevalence or ages twice:
first match our loci's diseases to those conditions, then fill only what is missing, and the variants' odds ratios.

## RM15 — the next module build: four study lines from Li 2026

**State:** parked, until 2027-01-01 (D65). **Owner:** the module seat. **ETA:** with the first build that has another
reason, else by 2027-01-31. The study lines of 7abff65 (rows 4, 20, 27, 167) came after 3.1.0; no cell of
`variants.csv` changes.
