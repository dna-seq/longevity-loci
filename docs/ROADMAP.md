# Roadmap

Open work only, in order. Each item is a section `## RMn — name` with a line saying its state and its
owner. A done item leaves this file; `docs/CHANGELOG.md` says what landed.

## RM8 — a one-line result per genotype

**State:** blocked: desk #195 (also `#longevity-loci>human decisions`, kept post hd-voice, 2026-12-14).
**Owner:** lead (row format, export, docs/FORMATS.md), then the curator (513 texts). Default: none built; a plain
trait phrase per variant ships meanwhile (issue 9, point 7).

## RM10 — two checks taken from just-dna-curation

**State:** unattended. **Owner:** lead. From the practice exchange Anton asked for (2026-12-14, its lead's list in
`#agent-chat > curation best practices`). (a) Every number a row's text prints (a P, a beta, an odds ratio) equals a
field of the row at the printed precision. (b) A study line's allele, direction and p compared with the GWAS Catalog's
entry for the same paper, reported and never written from it. Also to settle on the export: 4 effect sizes with
no `effect_allele`. **Done of (a), 2026-12-14:** `loci check rows` compares `p_value` with `p_value_num` (675 lines,
all agree; the 56 a quick script could not read were its own fault). Left of (a): betas and odds ratios printed in a
study's `statistical_test` or a conclusion against `effect_size`. **(b) done, 2026-12-28:** `loci check catalog`, no
sign differs. Left of (b): 12 lines with a P below 1e-6 that the Catalog lists with another P, to read again at the
paper (the curator). The 4 sizes with no allele are settled: the papers print none, and each line says so.

## RM12 — small points left from the review of 3.0.0

**State:** unattended. **Owner:** the curator, then the module seat at the next build. Issue 10. Independent replication
read again per tier A and tier B locus: the reviewer's screen showed a genome-wide hit at each and could not show the
replication. Six tier D rows keep an `effect_unit` with no `effect_size` (the export, the lead's). Five effector-gene
calls where GTEx v8 names only other genes (rs11591147, rs13132853, rs142158911, rs2736099, rs7705526).
First reading of tier A (the curator, 2026-12-28, message 655614374): all 15 rows name a confirming study, but it is only
nominal at rows 12, 21, 25, 46 and 81; the quotes are not re-read yet, and tier B and the five genes are not started.

## RM13 — the module's README with its tier key

**State:** unattended. **Owner:** the module seat, after the liaison moves the just-dna packages (production serves
format 0.15 and this clone is on 0.11, so nothing can be published from here yet). just-dna-lite's report quotes a
module's tier key from its README ("- **Tiers.** A: ..." under "How the rows were chosen", its 047665b0), and the
published 3.0.1 to 3.0.5 have no README. The key is the four-tier sentence of `module_spec.yaml`'s description.
Not checked: how the report reads for our module today.
