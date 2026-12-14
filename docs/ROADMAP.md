# Roadmap

Open work only, in order. Each item is a section `## RMn — name` with a line saying its state and its
owner. A done item leaves this file; `docs/CHANGELOG.md` says what landed.


## RM2 — our module spec level with the published Longevity Map 2.1.0, then its reviewers' points

**State:** building. **Owner:** lead; the rows are the curator's, the build the module seat's. Issue 9.
just-dna-lite's pull request 37 is merged (2026-12-11) and 2.1.0 is on the HuggingFace collection since 2026-12-13,
on the person's word (desk #174), with two APOE text edits made in just-dna-lite's copy (its 334ae12, content
signature 344eb274) while this seat sat at a usage limit. First: `rows/96-APOE.yaml` takes the same two edits and the
export's `diplotypes.csv` is byte-equal to theirs. Done 2026-12-14 (8a1eba4). Then the reviewers' eight other points as the next version, 3.0.0, since point 4
changed the answer at eight loci (owners in the issue); the category names (point 6) are an export change agreed with just-dna-lite's lead before it lands.
Not known here: whether 2.1.0 is also on the production registry.
**3.0.0 carried, 2026-12-14:** the module seat built and rehearsed it (c26957f, signature db39484d, just-dna 0.11);
it is just-dna-lite's pull request 43, validated strict there with the same signature, its routing and report tests
green. Not repeated on it: the annotate run on a demo genome and the two-reader voice review. Merge and publish are
the person's (kept post hd-pr43). Open with just-dna-lite's lead: the category slugs (point 6), where the tier
legend shows (point 8), the APOE pairs' empty `phenotype`.
**3.0.1 carried, 2026-12-14:** an independent review (just-dna-curation's model-reviewer, on the person's ask) put
3.0.0 on hold: its reference genotypes were derived from allele frequencies, not observed (issue 10). The curator
re-read them from observed counts in two panels, no state moving; 3.0.1 (eb3573b, signature 23ac8e92) is on pull
request 43, validated strict there, report tests green. Waits on: the reviewer's second reading and a render, then the
person is asked again (hd-pr43 is withdrawn until then); the inferred rows' reading (hd-inferred). Point 6 is closed
(just-dna-lite's 97344a7); point 8 lands with the merge. Small and open: 6 tier D rows keep an `effect_unit` with no
`effect_size`; independent replication is not re-read per tier A and B locus.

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

## RM11 — a biology line per variant: what it is, what it changes

**State:** waits until 2026-12-28, when I look whether just-dna-lite has built the expression half (its RM19, on the GTEx lane it filed upstream as S199); nothing to build here. **Owner:** lead.
Anton, 2026-12-14, on the rendered report: "it actually gives zero information what type of the mutation it is, is it
missense, is it coding, do we have any prediction or estimatioion if it effects expresion or protein". Ensembl's
predictor on the module's 171 variants (2026-12-14, one transcript per variant): intron 98, upstream or downstream of
a gene 30, intergenic 20, missense 12, stop gained 1, untranslated ends 7, synonymous 3. For the 13 that change a
protein, the amino-acid change and a damage score are a real statement; for the 158 others the consequence type alone
misleads, and the line is the gene whose expression the signal moves, the tissue, and the row's effector call (held on
about 165 rows, withheld at export today). All of it labelled as prediction, apart from the papers.

Split agreed with just-dna-lite's lead (2026-12-14): the variant type, amino acids and Ensembl's predictors are the
report's, computed at report time for every module (its RM19), the short label visible in the collapsed row as Anton
asked. The expression effect is the module's. Not by the toolchain's `enrich_expression_effects`: that is AlphaGenome's
prediction, licensed non-commercial, and binds the whole module; not run without the person's word. GTEx v8 instead
(measured, open), surveyed 2026-12-14 on the 171 variants: 23 are not in GTEx; of the 148 asked, 95 have at least one
significant single-tissue association and 53 none; 27 of the 95 name one gene, 68 several (up to 45), 4 lists cut at
250 lines. Where the row names a gene (38), GTEx's genes include it in 32 and name only another in 6; 57 rows name no
gene and GTEx gives one or more. Next: a field proposal with just-dna-curation's lead (gene, tissue, direction, source
per variant, the row's gene first, several genes said as several), then the format request through the liaison; the 6
disagreements go to the curator as questions on the effector call.

## RM3 — the field's consensus loci, marked or not

**State:** blocked: desk #47. **Owner:** lead. Default: nothing built.

## RM4 — a second signal's link shown in the app

**State:** blocked: desk #46. **Owner:** lead. Default: none (0.8 has no column for it).
