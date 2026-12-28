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
study's `statistical_test` or a conclusion against `effect_size`.

## RM12 — small points left from the review of 3.0.0

**State:** unattended. **Owner:** the curator, then the module seat at the next build. Issue 10. Independent replication
read again per tier A and tier B locus: the reviewer's screen showed a genome-wide hit at each and could not show the
replication. Six tier D rows keep an `effect_unit` with no `effect_size` (the export, the lead's). Five effector-gene
calls where GTEx v8 names only other genes (rs11591147, rs13132853, rs142158911, rs2736099, rs7705526).
