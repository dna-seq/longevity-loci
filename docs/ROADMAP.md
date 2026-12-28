# Roadmap

Open work only, in order. Each item is a section `## RMn — name` with a line saying its state and its
owner. A done item leaves this file; `docs/CHANGELOG.md` says what landed.

## RM8 — a one-line result per genotype

**State:** blocked: desk #195 (also `#longevity-loci>human decisions`, kept post hd-voice, 2026-12-14; its term ends
2027-01-13, and then the default stands).
**Owner:** lead (row format, export, docs/FORMATS.md), then the curator (513 texts). Default: none built; a plain
trait phrase per variant ships meanwhile (issue 9, point 7).

## RM12 — twelve P values that differ from the GWAS Catalog, read again at the paper

**State:** building, claimed by curator since 2026-12-28. **Owner:** the curator. **ETA:** 2026-12-28. Issue 10.
Twelve study lines hold a P below 1e-6 where the Catalog lists another P for the same paper (`loci check catalog`; the
list is message 655649736). The paper decides; nothing is copied from the Catalog. The rest of this item is done
(0bbabb5 to 3aea4af): the study lines of tiers A and B agree with the quotes they cite, no tier moved, and the five
effector calls that GTEx does not name never rested on expression.

## RM13 — module 3.1.0: the README with its tier key, and the rows' small changes

**State:** building, claimed by module since 2026-12-28. **Owner:** the module seat. **ETA:** 2026-12-29, rehearsed on
the test registry; the pull request into just-dna-lite is the lead's, and publishing is the person's.
just-dna-lite's report quotes a module's tier key from its README ("- **Tiers.** A: ..." under "How the rows were
chosen", its 047665b0), and the published 3.0.1 to 3.0.5 have none. The key is the four-tier sentence of
`module_spec.yaml`'s description. The same build takes the species (9606), a fresh `resolution.csv`, and the curator's
changes in `studies.csv` (six lines more, four P values, three design words), so it starts after RM12. The number is 3.1.0: no
answer changes, and the registry's own recompiles already used 3.0.2 to 3.0.5.
