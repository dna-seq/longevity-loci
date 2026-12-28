# Decisions

The calls settled with the maintainer, one section each, `## Dn — the call (date)`, newest last: what
was decided, why, and the alternative it rejected. A call is never edited after the fact; a later one
that changes it says which it amends.

D1 to D7 are the requirements' decisions for the module author (`docs/longevitymap_v2/longevitymap_v2_requirements.md`
§11); this record starts at D8 so the two never share a number.

## D8 — the row and note formats (2026-11-05)

Taken by the lead, reversible, for the person's review. A row is a YAML file per locus carrying the seven axes of
the requirements' summary (tier, mechanism, pleiotropy, age of action, outcome profile, actionability, context) as
fields, each with the quotes it cites; §4.2's other rows (causal, effector, protection type, animal support, LD
redundancy) are `flags` tokens, as the requirements' interim format homes them. Rejected: all eleven §4.2 rows as
fields (heavier rows, and the requirements' own count is seven); Markdown rows with front matter (prose the
check cannot read, where the corpus already holds the prose). A note is Markdown, one per article, quotes as
`> [qN]` lines under dated readings, so a later reading appends and never rewrites.

## D9 — what "verbatim" means to the quote check (2026-11-05)

Taken by the lead. The requirements point to the module-creator plugin's `QUOTING.md` for how a quote is located;
the plugin is not installed on the lead's machine, so the rule is this repository's own (`docs/FORMATS.md`):
compatibility forms, typographic quotes and dashes, soft hyphens and whitespace are forgiven, a line-break hyphen
is tried both ways, case and words must match. To be reconciled with `QUOTING.md` when the plugin is read.
Rejected: case-insensitive matching (it would locate a quote whose meaning changed with case, gene against
protein symbols); exact bytes (every PDF extraction would fail it).

## D10 — the quote check set beside the plugin's QUOTING.md (2026-11-05)

Amends D9, now that the module-creator plugin (v0.48.0) is installed and its `find-evidence` skill's
`references/QUOTING.md` was read. Its `quote_matches` is whitespace- and case-insensitive literal containment;
ours keeps case (D9), so ours is the stricter on case and the looser on typography (quotes, dashes, ligatures,
line-break hyphens). Kept as D9, with two of its rules added: a quote that is the article's title is refused
(its rule 1), and one quote cited for two or more variants is flagged `shared_quote` (its rule 2, whose default
grain is one passage per article and variant). The looser side matters downstream: the plugin matches against
its own retrieved text, so a quote is best copied from the cached text, never retyped (its rule 3c). Rejected:
adopting its case-insensitive match (it locates a quote whose gene or protein symbol changed case).

## D11 — a nominal replication, and a design for an age threshold (2026-11-10)

The curator's first row (46-LPA) held a tier-A replication at p 0.002 (CHARGE-EU, cases aged 90+), which the
vocabulary could only call `not_significant`, so it supported nothing and §4.1's "independent replication (p <
0.05)" was invisible to the check. `stat_significance` gains `nominal` (1×10⁻⁵ ≤ p < 0.05), which supports;
`study_design` gains `age_threshold_case_control`, cases above an age against younger controls, which is neither
a birth-cohort percentile nor a centenarian design. Rejected: a `replicates:` marker on the study, a second field
saying what the p-value already says. Not added: a band on `not_significant` (a row tagged so with p < 0.05 would
turn red at once; the curator re-tags), and a hard rule that tier A needs two supporting articles (a new rule, the
person's to ask for). The module's 0.7.1 vocabulary is closed at significant, suggestive, not_significant and
unknown, so the export (RM1) has no value for `nominal` yet; that is RM1's to settle.

## D12 — a database release is cited like an article, and its quotes stay unknown (2026-11-10)

The curator's first row rested three claims on database releases (Open Targets 26.09 fine-mapping and L2G,
gnomAD frequencies), which no cite could name, so they stood unsupported. A release gets a note,
`db-<database>-<release>`, cited from axes and flags; a study may not rest on one. Its quotes are what the record
shows. `check quotes` finds them unknown (`no_text`, exit 4) until a fetcher caches the release's record, which is
a plan item of its own. Rejected: letting the curator cache the record by hand, since the check would then locate
the curator's quote in the curator's own paste and agree with itself; and a free-text source field on the claim,
which no check could read.

## D13 — a replication look-up supports on its allele, direction and p (2026-11-10)

The curator's 46-LPA holds CHARGE-EU 90+ (Joshi 2017, Table 2), a look-up at P 0.002 that states the allele and
the direction and no effect size, so as `nominal` it failed §6.3 ("required on every row supporting a tier A/B
variant": p_value, effect_size, effect_measure, effect_allele) and was held as `not_significant`. The person,
asked: (a) a replication look-up may support with allele, direction and p < 0.05 only, or (b) keep §6.3 strict;
answered "1a". A `nominal` study on a tier A/B row now owes `p_value`, `p_value_num`, `effect_allele` and a
`direction` (a new optional study field; `unknown` does not count), or an effect size; a `significant` or
`suggestive` one still owes all five. Rejected: (b), which leaves §4.1's "independent replication (p < 0.05)"
invisible whenever the replicating table prints only P. The export (RM1) writes no study direction on 0.7.1.

On the same question the person declined a new rule that tier A needs a second supporting article ("3 no"); D11's
"not added" stands.

## D14 — one signal named by two seed ids is one row (2026-11-10)

The seed list names some signals more than once: IL6R Asp358Ala as 8 and 157 (rs2228145, rs8192284, merged in
dbSNP), HTT as 25 and 158, TERT as 132, 133 and 153. The person, asked: (a) one row under the lower id, the other
ids noted, or (b) a row per id; answered "2a". A row gains `also_loci`, the ids it folds in, each above its own
`locus_id` and each a seed locus; a row for a folded id is a duplicate. Rejected: (b), two rows scoring one
signal twice in the module.

## D15 — a multivariate test supports on its allele, direction and P (2026-11-11)

At 67-TTC12 the curator could not write Timmers 2020's multivariate test (P 4e-10) as a study: §6.3 asks an
effect size of every study supporting a tier A/B row, and a MANOVA across healthspan, lifespan and longevity has
none. The lead settled it under the person's standing word (2026-11-11, "if this is autonomous"): a
`multivariate_healthspan_lifespan` study owes what a nominal look-up owes (D13), the allele, a direction and its P.
Rejected: an effect size from one of its component traits (that is a different study row, with that trait's
`phenotype_class`), and leaving the test in prose (the strongest P at the locus would support nothing the check
sees).

## D16 — a co-occurring lifespan signal is a lifespan study at p < 0.05, same allele and direction (2026-11-11)

§4.5 lets `HEALTHSPAN` and `MULTIVARIATE_AGEING` score "only with a co-occurring lifespan signal", and does not say
what a signal is. At 103 (rs1049053, HLA-DQB1) the curator read it as at least suggestive (p < 1×10⁻⁵) and set tier
C. Zenin's healthspan GWAS is genome-wide there (P 1.4×10⁻¹¹), and the lifespan look-ups are nominal on the same
side (Timmers 2019's summary statistics P 1.4×10⁻⁴; AncestryDNA mothers at a tag, P 3.3×10⁻⁴). The lead settled
it under the person's standing word (2026-11-11, "if this is autonomous"; "Advisor pattern" for the requirements'
silent cells): **a co-occurring lifespan signal is a scoring-class lifespan study (§4.5's first row) at p < 0.05,
on the same allele in the same direction.** That is the bar §4.1 sets for a replication, and D11/D13 already let a
nominal study support. With it, a genome-wide healthspan locus is tiered by §4.1 as any other: unreplicated in
healthspan, it is B ("a single study without independent replication"). With no such lifespan study, it is C, in
the research view, and needs no token of its own to stay out of scoring.

Rejected: the suggestive bar, which no text sets and which would make the healthspan clause of §4.1's tier A
unreachable in practice; and a `HEALTHSPAN_ONLY` token, which the tier already carries. This decides 103 and the
seed's other healthspan loci (35 IRF4, 66 TYR, 86 DEF8). Not a hard rule in the check: which study is the
co-occurring one is the curator's reading.

## D17 — what the second batch's reviews settled (2026-11-11)

The lead's adversarial reads of rows 2, 8, 10 and 103 found four points no rule settled. The lead decided them under
the person's standing word (2026-11-11, "if this is autonomous").

1. **D16's co-occurring lifespan study is the locus's own signal.** At 103, Timmers 2019's P 1.4×10⁻⁴ at
   rs1049053 is about what LD with row 38's lead predicts (conditional z ≈ 0.6 to 1.7), and its AncestryDNA tag
   also tags 38's lead. A lifespan study whose association LD with another row's lead explains co-occurs with
   that row, not this one: one lifespan signal is scored once. 103 is C. Its healthspan replication failed with
   about 0.8 power (heterogeneity P ≈ 0.02), red-flag heterogeneity under the 71/67 rule, which caps it at B even
   with a signal of its own.
2. **Causal confidence is read from the credible sets of the row's own claim.** These are the scoring classes'
   studies (lifespan, longevity, healthspan, multivariate ageing). A variant in sets for other traits only (IL6R
   rs2228145, in 286 sets for CRP, IL-6 and others) is C4 for the row, §4.2's "not assessed" for the lifespan
   claim. The other traits' sets are cited from the mechanism.
3. **"Genome-wide" is read at the P the paper uses for its own significance call**, and the row says which
   correction that is (genomic control, LD score intercept, none) in `statistical_test`. Rows do not re-correct a
   paper's P by another method.
4. **`effect_allele` is the lifespan-increasing allele** (§6.2: "Harmonise `effect_allele` to the
   lifespan-increasing allele"). `check rows` lists a variant with `direction: risk` as `unharmonised`, a warning.
   Its `trait_efo_id` is the anchor study's trait, by §6.2's list (healthspan EFO_0009762, parental longevity
   EFO_0007796, life span OBA_VT0005372).

## D18 — a trade-off, an obesity locus's label, and multivariate ageing at tier A (2026-11-11)

From the curator's row 11 (LINC01875); the lead settled it under the person's standing word.

1. **A `tradeoff` is quoted harm.** The longer-life allele raises a disease, or an established risk factor for one
   (LDL, blood pressure, low bone density for osteoporosis and fracture). With no quote tying it to a harm, it is no
   trade-off.
2. **A locus acting through weight is `modifiable`** with `act_behaviour:weight`, as §4.2's label line says
   ("acts through a behaviour: smoking, weight, sun"). It is not `modifiable` when it is a trade-off or LATE, which
   §4.2 makes unlabelled and descriptive.
3. **A multivariate ageing result does not meet tier A's first criterion.** §4.1 names longevity, lifespan,
   parental-lifespan or healthspan phenotypes; `MULTIVARIATE_AGEING` scores at B only, beside its co-occurring
   lifespan study (D16, D17.1).

## D19 — an overlapping replication, and a stratum's genome-wide hit (2026-11-11)

From the curator's 12 (KCNK3) and 13 (PRKD3), after the lead's adversarial read of 12; settled under the person's
standing word.

1. **A replication sharing a minor part of the discovery's sample is independent** when the shared part is small
   and the papers measure the cross-study covariance as negligible. 12's Deelen 2019 holds the Rotterdam Study
   (6.9 % of its 90th-percentile cases), which is also in LifeGen, and Timmers measured the covariance at about
   0.01. A replication that contains most of the discovery sample, or one the papers do not separate, is not
   independent. So 12 is A on §4.1's letter, and the row says the overlap.
2. **A genome-wide hit in one stratum is a genome-wide study, read at the paper's own threshold** (D17.3). 13's
   men-only P 3.2×10⁻⁸ at the paper's per-GWAS 5×10⁻⁸ stays B, as "a single study without independent
   replication", with `sex_specific:m`. The verdict says the paper did not correct across its three GWAS, and that
   the variant is at the frequency floor (0.1 %). Rejected: re-correcting the paper's threshold here, which D17.3
   already refuses.
3. `study_design: own_death_case_control` is added, for deceased against living in a biobank (FinnGen's Death
   endpoint). A Finnish sample's `ancestry` is `EUR`, the 1000 Genomes superpopulation; `population` names the
   Finns.

## D20 — a meta-analysis that prints no pooled effect supports on allele, direction and P (2026-11-11)

At 21-IP6K1 the genome-wide anchor is Wright 2019's maternal meta-analysis (AncestryDNA with UK Biobank, N about
660,000, P 6.9×10⁻¹⁰), which prints each arm's z-score effect and no pooled one, so §6.3's effect size has no
value to copy. As for a multivariate test (D15) and a nominal look-up (D13), a `meta_analysis` study with no
`effect_size` owes the allele, a direction and its P; the arms' effects go in `statistical_test`. The curator's
option (a), recommended. Rejected: (b), fetching Rosoff's supplement by hand to anchor on the multivariate copy of
the same signal, a manual step that changes nothing the check sees.

## D21 — when a non-replication is a red flag (2026-11-11)

The 71/67 rule caps a row at B on "a powered non-replication in an independent sample". The reads of 103, 12 and 21
put numbers on "powered", and 21 landed between the earlier two (103: power about 0.8, heterogeneity P about 0.02,
red flag; 12: about 0.7, P 0.26, not). The lead fixes the line under the person's standing word: **a non-replication
is a red flag when its one-sided power is at least 0.8 and the heterogeneity P below 0.05.** Power is computed
from the discovery effect without the replicating sample (backed out of a pooled estimate that contains it), at the
replication's standard error. The row says both numbers. 21 (power 0.6 to 0.7, heterogeneity P about 0.055) is no
red flag and keeps A.

## D22 — R-TIER-2's reach, and what replicates (2026-11-11)

From the lead's adversarial read of rows 16 to 19, settled under the person's standing word.

1. **R-TIER-2 covers every old-against-young case-control**, a centenarian design or an age threshold (90+ against
   controls under 75, D11's `age_threshold_case_control`). Its stated reason, cohort and batch confounding, is the
   design's, not the cut-off's. `check rows` holds both to it. A percentile case-control against a birth cohort
   (Deelen's) stays outside it.
2. **A replication is a study in a scoring class** (§4.5's first row: extreme survival, parental lifespan, own
   survival, viability as confirmation). A healthspan or multivariate result replicates nothing on its own. It
   scores only beside a lifespan study (D16), so it does not lift R-TIER-2's "unreplicated".
3. **A cross-ancestry null is not "explicitly contradicted" (tier D) when the locus's proxies lean the discovery's
   way.** It is D when the European look-up is flat, as for §4.1's own IL6 example (Timmers P 0.84). Row 18
   (TMEM43) is not D: a powered European null at Deelen, but its proxies lean to T in Timmers (P 0.05 to 0.14) and
   Zenin's healthspan gives P 0.0035. (C when written; B with `replication_failed` since D25.13 and D26.11.) Where a paper prints a P its own β and SE do not reproduce, the row reads the
   printed P (D17.3) and says the discrepancy.

## D23 — a frailty index is healthspan-class; viability confirms, never replicates (2026-11-11)

From the curator's 24 (NLGN1): Atkins 2021's frailty index is genome-wide at a proxy of the lead. A frailty index
measures accumulated deficits, which the requirements' outcome profile files under healthspan, so it is
`HEALTHSPAN`-class (§4.5): it can anchor §4.1's first criterion, and it scores only beside a lifespan study (D16).
A viability result (`VIABILITY_AF`, a GWAS of current age) is "confirmation only" in §4.5. It does not replicate,
so it cannot carry a row to A. 24 is B: the curator's option (a), recommended.

## D24 — when a second gene makes the effector call ambiguous (2026-11-11)

§4.2's E3 is "ambiguous" and the requirements do not say what makes it so. Once the curator's Open Targets queries
included QTL colocalisations (cis only, H4 ≥ 0.8), four rows had a leading gene and a minor rival, so the letter
read by row 17 (two genes each meeting a criterion) dropped each to E3. The lead's rule, under the person's standing
word: **a rival gene makes the call ambiguous when it meets an E1/E2 criterion of its own (L2G ≥ 0.5, or a cis-QTL
colocalisation) and holds at least a tenth of the locus's cis colocalisations, or passes L2G itself.** A rival with
a stray tissue's eQTL, under a tenth, does not veto. Counts are over the row's lifespan-class credible sets.
Applied: 81 is E1 FES (FURIN 7 of 120 colocalisations); 15 is E3 (the unnamed ENSG00000230393 holds 6 of 24); 71 is
E3 (ALDH2 holds every colocalisation, SH2B3 none); 6 is E3 (SORT1 and CELSR2 both pass L2G). Rejected: the bare
letter, under which one tissue's eQTL vetoes any call; and a looser dominance cut, which no source gives.


## D25 — when a tested discovery is tier D; calibrating a red flag; the fourth batch's questions (2026-11-11)

From the lead's adversarial read of rows 25, 26 and 31 and the curator's questions on 25 to 31, settled under the
person's standing word.

1. **A genome-wide discovery that fails a powered test in its own ancestry is tier D** ("explicitly contradicted",
   §4.1) when the test is a D21 red flag and no independent scoring-class study (D22.2) gives p < 0.05 in the
   discovery's direction. §4.1's own example has this shape: USP42 and TMTC2, genome-wide in one study, null in
   Timmers' powered look-up "at effect sizes originally published" though leaning the same way (P 0.27, 0.11). B's
   "a single study without independent replication" is a hit nobody has tested, not one tested and failed; the
   71/67 rule is a ceiling on A, never a floor under D. A null in another ancestry stays with D22.3, so 18 (an East
   Asian discovery) is not D (B with `replication_failed` since D26.11). Applied: 26 is D (Deelen's own UK Biobank validation, power about 1.00, heterogeneity P
   2e-4 to 9e-4 at half the effect for the parental cut). 31 keeps C: Deelen's 99th percentile gives P 0.012 at an
   r² 1.0 proxy, and whether Deelen is independent of NECS is not yet shown; once the curator has quoted NECS's
   controls from the main text, it is B (capped) if the independence holds and C if it cannot be shown. A smaller
   replicated effect is §4.1's B clause, never a reason for D.
2. **A tier D row is neutral on every genotype**, as R-TIER-1's row is: not supported means no weight. Its
   conclusions say what was reported and that it was not supported. `check rows` holds every D row to it.
3. **A red flag that rests on converting one scale to another** (a parental-lifespan β against a percentile or
   centenarian odds ratio) must hold under both of Timmers 2019's calibrations: the APOE factor (q91's method) and
   the loci's mean factor (Figure 4 source data, "Mean"). APOE's effect grows with age, so its factor overstates
   what a midlife locus should show at the oldest ages, and the mean understates it for a late one; a flag that
   only one of them raises is no flag. The row states power and heterogeneity under both. Applied: 25's Deelen 90th
   percentile flags under APOE only (power 1.00, heterogeneity P 0.0024; mean factor 0.74, 0.36), so 25 keeps A on
   FinnGen with Biobank Japan (one-sided P 0.0011, the size expected at r² 0.67) and Deelen's 99th (P 0.0093 at the
   lead). 31's LifeGen null flags under both. A comparison on one scale (26: Deelen against Deelen's validation)
   needs no calibration.
4. **A folded locus's credible sets count for the effector** (D14, D24): folding says the two seed ids are one
   signal, so every lifespan-class set holding either counts. 25 is E3: in mvAge's set, MSANTD1 passes L2G (0.55)
   and RGS12 holds 4 of 18 colocalisations. Its conclusions may name HTT only to say the SNP is not the
   Huntington's repeat, never as the gene acting (R-CAUSAL).
5. **A healthspan-class credible set the tier does not rest on does not set causal confidence** (D17.2). 27 keeps
   C4/E4; Foote 2025's frailty set (lead PIP 0.043, KLF3 L2G 0.76) is named in prose.
6. **A second, independent signal at a seed locus with no seed id of its own** (28's rs13141210; ADD1 rs16843603,
   found at 25) goes to the scout's queue as a candidate row, curated after the seed list; meanwhile the row names
   it in prose.
7. **A mechanism is named when something shows the effect runs through it.** 29 is `general_ageing`: its lead tops
   three smoking sets at PIP about 0.06, and smoking, adiposity and diabetes are about equally strong; the smoking
   link goes in prose. The curator's default, `smoking_lungs`, rejected.
8. **Vocabulary**: a frailty index stays `meta_analysis` with `HEALTHSPAN` (D23); a look-up whose model the paper
   does not state is written as the paper describes it. Deelen's parental 90th line stays `EXTREME_SURVIVAL_CC`,
   `percentile_case_control_p90`, with `age_of: parent` and the case and control definition in its test.
9. **An arm already inside the discovery's pooled P replicates nothing**, however separate its people (32 and 16:
   Chang 2022's 129 healthy agers and 500 others, the same Singapore cohort and team, genotyped later). The P it
   would replicate already holds it, and §4.1 files "replicated only in small or same-group samples" under C. D19.1
   is about a sample outside the discovery that shares a measured part of it, not an arm within it. The curator's
   default (a); (b), separate people read as independent, rejected.
10. **31 is B.** Gurinovich's main text (quoted, 03d4ef5) gives 306 NECS referents and 2,593 Illumina repository
   controls; neither Deelen 2019 nor Gurinovich names the other's cohorts, so Deelen's 99th percentile (P 0.012 at
   an r² 1.0 proxy, NECS's direction) is independent as far as both papers show (D19.1 asks a measured overlap, and
   none is shown). R-TIER-2 is lifted; LifeGen's red flag under both calibrations (D25.3) caps the row at B with
   `replication_failed`. NECS prints no effect size, so the row enters the crude odds ratio derived from its printed
   allele frequencies, saying it is derived and how (the curator's option (a)); keeping C until an effect is printed
   somewhere, (b), rejected: the effect is the paper's own counts, only not divided out. `check rows` lifted
   R-TIER-2 only on a second genome-wide study; it now follows D22.2 (the lead's fix, with its test). The open
   points, the repository controls' source studies and any LLFS member in NECS, stay in the row.
11. **35 is B, not A.** D16 tiers a healthspan locus with a co-occurring lifespan study by §4.1, and D22.2 says what
   replicates: a scoring-class study. Zenin's healthspan hit replicating in 96,313 other UK Biobank people is
   healthspan replicating healthspan, which counts for nothing toward A; LifeGen (P 0.0016) shares UK Biobank, so it
   co-occurs (D16) but does not replicate; Deelen is flat (P 0.13, 0.15), with no red flag. The curator's default A
   rejected; its own reading of D22.2 taken. **One mechanism, one actionability**: `skin_sun` rows are `modifiable`,
   `act_screen:skin` (§4.2 names sun among the behaviours), so 17 moves from `descriptive` to match 35.
12. **36 keeps B, and is E2 ZSCAN23.** D25.3's second calibration is a mean over loci, not one other locus: scaled
   within FinnGen, APOE flags (power 0.97, heterogeneity P 1e-4) and MUC5B alone is not the mean. If the FinnGen
   look-up holds enough non-APOE leads with both measures to average, the row computes that mean, and A follows only
   if it raises no flag; otherwise "no red-flag heterogeneity", A's last criterion, is unknown, and unknown is not
   shown, so B. Effector: §4.2's E2 is "coloc alone", and Park's own colocalisation (PP4 0.934, one pancreatic
   tissue) meets it; with no Open Targets record, D24's rival check could not run, and the row says so rather than
   reading that as no rival (as 57's single adipose QTL). The curator's default E4 rejected: it would file an
   assessed colocalisation as unassessed.
   The mean is over leads that hold up in the look-up's own cohort: leads that themselves fail there (36's PRKD3 and
   CELF2, rare and sex-specific) pull the factor toward zero and would clear every flag by construction. With only
   MUC5B left, the mean is unknown and 36 is B (the curator's (a)).
13. **A replication's P is one-sided, in the discovery's direction.** §4.1 asks the same allele and direction, so the
   test is directional and a two-sided P counts the wrong tail too; 25 already counted Timmers 2022's one-sided P,
   and D25.1's "p < 0.05 in the discovery's direction" reads so. A row says which it quotes. 37: AncestryDNA mothers
   at rs3130467 (one-sided 0.037) and LifeGen mothers (0.048) replicate, so not D. **`replication_failed` marks a
   sample that fails**, not one that replicates with a smaller effect: AncestryDNA's printed heterogeneity P 0.040
   at power 0.97 makes 37 §4.1's "replication with a much smaller effect", B, and the flag comes off unless another
   sample fails. Mechanism stays `general_ageing` (D25.7) with `mech:autoimmune`; immune_inflammation rejected, no
   route shown.
   It holds back to every row, D16's co-occurring lifespan study included (p < 0.05 one-sided, same allele and
   direction): 2 PABPC4, 4, 17 CASP8, 18 TMEM43 and 93 LDLR, which read a same-direction P of 0.05 to 0.10 as a miss,
   are re-read under it as one sweep, each tier move reported and read adversarially by the lead. A cross-ancestry
   look-up that now passes (18) is §4.1's "ancestry-specific replication only" at most.

## D26 — batch five: corrected P values, one-sided cells, an invalid discovery, a weak discovery contradicted (2026-11-11)

From the curator's rows 40 to 47 and the D25.13 sweep; the lead settled them under the person's standing word.

1. **A P value is read after the paper's own genomic control.** Wright 2019's Table 9 AncestryDNA P is raw; at its
   Supplementary Table 3 λ (1.113 mothers, 1.182 fathers) 27's and 71's fathers (raw 0.0496, 0.0498) become 0.065
   and 39's 0.055, and do not replicate; 37's 0.037 holds either way. The paper's own calls use the corrected P, and
   a raw P counts its inflation as evidence. The curator's default; raw P rejected.
2. **An outcome cell reads one-sided too**, as D25.13 reads a replication: `+` is p < 0.05 in the discovery's
   direction. The curator's default.
3. **A flag that converts scales needs both calibrations shown (D25.3); one that cannot be computed is unknown, and
   unknown sets no token.** 40's FinnGen null flags under APOE's factor (power 0.86) with the within-FinnGen mean
   (D25.12) not computed, and 47's LifeGen and FinnGen nulls flag under APOE's top 1 % factor with no mean factor
   for that phenotype: neither row carries `replication_failed`, and each says the second calibration is unknown.
   The curator's default at 40 (as 39); the default at 47 (flag on APOE's factor alone) rejected. Both stay B.
4. **40 carries no trade-off.** The longer-life C lowers cystatin C eGFR, but the quoted disease sets at the locus
   (acute renal failure at the lead, three chronic kidney disease sets) run with T, so no quote ties C to a harm
   (D18.1). The curator's default; a trade-off by the biomarker alone, as 39, rejected.
5. **`PROTECT:ABSENCE_OF_RISK` needs a disease at the locus**, as §4.2 defines it ("the common non-risk allele at a
   disease locus"). 42 carries no token (the curator's default, as 21), and 28, whose pleiotropy is empty, drops
   its token.
6. **43 FOXO3 stays B.** Broer 2015's P 1.85e-10 pools the candidate SNP with the published samples that proposed
   it, so it is a candidate meta-analysis, not a genome-wide discovery (Timmers 2020: never genome-wide in a scan);
   it does not anchor A. The healthspan cell is 0: Zenin and Timmers 2020 lean G healthier at nominal P, while
   Foote's frailty factor (healthspan class, D25.8) puts G frailer at P 4e-10, and `+` would tell a reader the
   opposite of a genome-wide result. The row says mixed. The curator's `+` rejected.
7. **A genome-wide P the paper's own filter excludes is no discovery: 44 is D**, §4.1's "overfit source". Park
   2025's deposit line (P 8.9e-9) rests on about 28 allele copies, thirty times below the paper's MAF 0.1 % filter,
   and the paper does not report it. The genotypes stay neutral (D25.2), lifespan becomes `untested` (the one test
   is the excluded line), and gene PLN at E2 stands by §4.2's letter (L2G ≥ 0.5 alone). 75 KLF12, from the same
   deposit, is read the same way when reached. The curator's C rejected: C is "suggestive", and this line is not a
   suggestive test but an invalid one.
8. **A sub-genome-wide discovery that fails a powered test in its own ancestry is D, a fortiori of D25.1: 45 is D.**
   Deelen's trans-ethnic P 9.8e-7 meets LifeGen's red flag under both calibrations (heterogeneity P 0.044 and
   0.0011), with no independent scoring-class p < 0.05 its way (LifeGen one-sided 0.088, FinnGen 0.14, Zenin null).
   A genome-wide discovery would be D on that evidence; a weaker one cannot stand above it. The genotypes go
   neutral and the trade-off goes: Kemp 2014's paediatric bone density with no quoted adult harm is not D18.1's
   "low bone density for osteoporosis and fracture". The curator's C rejected.
9. **47's age of action stays UNKNOWN.** Its two contrasts (Deelen's 99th against 90th percentile, Pilling's top
   1 % against the continuous scan) contrast extremity of survival, not the age the allele acts. It carries the
   surviving id rs371933919 with the seed's rs528161076 as a synonym. Indel genotypes are written in the VCF
   alleles (`T/T`, `T/TC`, `TC/TC`), now said in FORMATS.md.
10. **41 PRDM13 is D on 7's ground, not on an r² cut.** NECS's genome-wide P (3.58e-8, its own 5e-8 threshold)
   rests on a control frequency of 0.0004 where every reference sample has about 0.10, which the authors themselves
   doubt: an overfit source, as 44. LifeGen's lean at rs12660804 (r² 0.605, D′ 1; one-sided about 0.02) is
   therefore not weighed as replicating a discovery. Rescaled it fits a tiny common-haplotype effect, consistent
   with Deelen's flat line, not NECS's, and FinnGen leans the other way at the same proxy. The row names it without
   counting it. There is no "r² 0.8 the rows use": 25 counted rs362273 at r² 0.67, and the row drops that phrase. The
   curator's (a); (b), C as row 19, rejected (19's replication is unknown; 41's has been tested, and by D25.1's
   letter a counted replication would give B with the flag, not C).
   Corrections: the heterogeneity uses the Woolf SE from the counts (17.7 case copies, 2.32 control copies; SE
   0.70, z about 4.0, not 0.51 and 5.4); the flag holds. The crude OR (15 to 19 by the one-figure control
   frequency, on about 2 control copies, Wald z 4.0 against the paper's 5.51) leaves `variants[]` and stays only in
   NECS's `statistical_test`: D25.10 entered a crude OR because the counts were the paper's own, and here the paper
   disowns them. Deelen includes LLFS, with a Boston field centre and NECS's authors among its authors, so "no NECS
   among them" becomes "no NECS named; LLFS overlap unknown", as row 31.
11. **The sweep's raises: 2 and 17 are B; 18 is B with `replication_failed`.** 2 PABPC4: Timmers' one-sided 0.035
   is D16's co-occurring study (D16 asks no independence), capped by D18.3. 17 CASP8: B as 35; Zenin's nulls are no
   red flag, being the discovery's own people and unpowered on the lifespan scale (power about 0.4), and the row
   says lifespan `+` rests on one look of three. 18 TMEM43: counting Timmers (one-sided 0.028, independent, European)
   as the replication that lifts R-TIER-2 also counts Deelen's 90th percentile, a powered European look-up in the
   discovery's own phenotype class: Liu's β 0.146 (SE 0.029) against 0.0069 (SE 0.0198), power about 1.0,
   heterogeneity P about 7.5e-5 (99th about 8e-4). Both are log odds of long-lived status, so no scale converts and
   D25.3's two calibrations do not arise; the row states that at half Liu's effect the P is about 0.06. A row cannot
   count one European look-up and set aside the other, so 18 carries the flag, as 31; C (no European look-up
   counts) rejected, being the reading D25.13 replaced. D22.3 and D25.1 are amended to say so. A one-sided pass
   counted as replication is marked `stat_significance: nominal` (as 25), on all three rows.
12. **`check rows` cannot see R-TIER-2 behind a meta-analysis.** Liu's anchor is `meta_analysis` of old-against-young
   samples, and the design field does not carry its parts' designs, so the check passes 18 unchecked. That is a
   limit of the field, said here rather than guessed by the check; the row's prose carries the rule.
13. **A one-sided P derived from a printed two-sided one is its own field, `p_one_sided`.** `p_value` and
   `p_value_num` stay what the article prints; `p_one_sided` holds half of it in the discovery's direction, and
   the nominal band reads it (`check rows` asks it to be half the printed value, within 5 % for rounding). It
   applies to every study that counts a derived one-sided pass (2, 17, 18, 37, 39 and any other), which is then
   marked `nominal`. A source that prints a one-sided P itself (25's Timmers 2022) keeps it in `p_value_num`. The
   curator's (b), the printed value replaced in `p_value_num`, rejected: the field would stop being what the
   article says; (a), `not_significant` with the pass in prose, rejected: the field would read as a non-replication.
   **Row 2 drops `PROTECT:ABSENCE_OF_RISK`** (D26.5): its pleiotropy is broad, but no disease is quoted at the locus.
14. **48 IL6 (rs2069837) is D, on 41's ground before D25.1's.** Zeng 2016's combined P 1.8e-9 rests on genotypes its
   own group later disowned: Liu 2021 says the SNP failed its quality control, and Zeng's southern controls carry G
   at 0.033 against 1000 Genomes CHS 0.143. The authors' own QC rejecting the call is an overfit source (§4.1's D,
   as 41 and 44), and §4.1 names IL6 among its contradicted examples. Deelen 2019's European 90th percentile
   (one-sided 0.019, A's side) is therefore not weighed as replicating a discovery; it is named, not counted, as
   41's LifeGen lean, and the other independent looks lean the other way or are flat (Timmers one-sided 0.84, a red
   flag under both calibrations; the EU 2014 consortium inside Deelen at P 0.90 on G's side; FinnGen death and
   Zenin toward G). The curator's (b), row 18's shape, rejected: 18's discovery is not in doubt, 48's is. (c)
   rejected as the reason: Deelen 2019's 90th is independent of CLHLS, and the D does not rest on it. Genotypes
   neutral, no trade-off.

## D27 — rows 48 to 52: an arm against its own pool, the mean factor's direction, a Genomic SEM factor (2026-11-11)

From the curator's rows 48 to 52; the lead settled them under the person's standing word.

1. **An arm inside a pooled P contradicts it no more than it replicates it (D25.9's mirror), but its heterogeneity is
   the discovery's own.** 49's Liu dataset 2 (β −0.097 against dataset 1's 0.370, heterogeneity P 6.7e-5) is not an
   independent sample, so no D rests on it; it is recorded as heterogeneity inside the discovery, which bars A by
   §4.1's last criterion on its own. 49's D rests on Deelen's 99th and Timmers under D22.3 (Liu is East Asian; corrected by D28.8). The curator's default.
2. **The mean factor divides.** Timmers' Figure 4 sheet defines Alpha as calibrated longevity β over lifespan β, so a
   longevity log OR carried to the parental scale is divided by 0.4175. 48 and 33 multiplied and are corrected;
   48's flag holds. At 33 the flagging test is Timmers itself, which also replicates (one-sided 0.017): a smaller
   effect replicating, §4.1's B, no `replication_failed` (D25.13). 31 and 45 already divided.
3. **A Genomic SEM factor is multivariate, whatever its traits.** Foote 2025's frailty factors are latent factors of
   several traits, which its own deposit calls multivariate: `MULTIVARIATE_AGEING`, scoring at B only beside a
   co-occurring lifespan study (D18.3), as mvAge. 51 is B (the curator's (b)); ABO, IGF2R, POM121C, GBX2/ASB18 and
   HP are read the same way. (a), A on Foote as healthspan-class, rejected: D25.8 made a frailty *index* healthspan,
   not a factor modelled out of other traits; (c), C, rejected: R-TIER-4 is about n = 1 genomes, and D18.3 already
   scores a multivariate hit at B. 43's Foote entry takes the same class; D26.6's healthspan 0 there stands on the
   conflict of directions.
4. **A cell's `+` is set aside only by a genome-wide opposite (D26.6).** 50's lifespan stays `+` (Timmers 0.0016),
   FinnGen's nominal opposite (P 0.035, power 0.50) named. 48's defaults stand (Deelen's 90th a nominal entry,
   exceptional survival 0, healthspan 0, E3 by the letter). 51's trade-off (lumbar disc herniation) makes it
   descriptive (D18.2).
5. **Triglycerides have no `act_test` in §4.2: 52 is descriptive.** The curator's (a). Adding `act_test:tg` changes
   §4.2's vocabulary, which is the design's, not the curation's; it waits for a design pass. (c), stretching
   `act_test:ldl`, rejected: rs268 barely moves LDL.
6. **D25.5 holds for any scoring-class set the tier does not rest on**, multivariate included: Foote's sets at 43
   (PIP 0.065) and 27 (0.043) set no causal confidence, so both stay C4. The curator's (a); (b), D17.2's letter
   giving C3, rejected: D25.5's reason is that causal confidence follows the evidence the tier stands on.
7. **A colocalisation its own source flags for QC names a candidate, not an effector: 53 is E3.** The single-cell
   eQTL study behind GULOP (303 samples, a QC flag, its set led by another SNP, lead PIP 0.058, CLPP 0.05) meets E2's
   letter, but a flag the source itself raises makes the call ambiguous, §4.2's E3, with GULOP named as the candidate
   in prose. 36's E2 (D25.12) stands: its colocalisation carried no such flag. The curator's (a) rejected; (c), E4,
   rejected: the gene was assessed.
8. **53's mechanism is `general_ageing`** (D25.7): no record at the lead shows a route; the tag's lung-cancer set and
   a nearby smoking locus are neighbours, not the lead. The curator's default.
9. **A red flag is calibrated from the discovery's own effect, as D21 says,** here Pilling's 0.0303 (flag under both
   factors at Deelen's 90th), not Timmers' pooled β. Every row whose discovery is Pilling's is swept under it (6 at
   A first), each tier move reported and read adversarially by the lead. The curator's default.

## D28 — batch six: whose effect a red flag scales, a cell against the allele, sweeps (2026-11-12)

From the curator's rows 48 to 59 and the Pilling and A-row sweeps; the lead settled them under the person's standing
word.

1. **A discovery effect that needs a conversion no source prints sets no flag (D26.3).** 42's genome-wide result is
   Pilling's age at death in years; carrying it to Timmers' scale through Pilling's Table 1 SD is the curator's own
   conversion, not a calibration either source gives, so the red flag it raises is unknown and 42 stays B on the
   attained-age column. The curator's (a).
2. **A sex-specific discovery is tested in a sex-combined sample on the discovery paper's both-parents effect**, which
   is that paper's own estimate of the effect averaged over the sexes; a same-sex sample (LifeGen fathers) is tested
   on the sex's own effect. 37 and 56 carry no flag (the curator's defaults); 56's second question falls away.
3. **A cell is `−` when the study it reads gives p < 0.05 one-sided against the longer-life allele and none gives
   `+`** (D26.2's mirror). 56's healthspan (Zenin, against G, one-sided about 0.025) is `−`, and 55's exceptional
   survival (Deelen's UK Biobank parental 90th, against, P 0.021) is `−`. The curator's 0 rejected at both: a cell
   reading one-sided in one direction reads it in the other.
4. **The uncalibrated Deelen nulls are swept where a flag could move a tier**: B rows whose every independent look
   is flat or against (a flag there makes D under D25.1). A row with an independent pass cannot move and is done
   when next opened. The curator's "sweep the A rows" is done (21 holds, 80 moved).
5. **A credible set built on a signal the row does not read as genome-wide sets no causal or effector level**
   (D25.5's reason): 54 is C4/E4, gene empty, WRN in prose (L2G 0.591, computed on that set). The curator's (a)
   rejected.
6. **58 stays B with `replication_failed`.** NECS's twofold control deficit across four haplotype SNPs is R-TIER-2's
   confounding, not 41's disowned genotypes; R-TIER-2 is lifted by Deelen's 99th (one-sided 0.043), a pass in a
   sample independent of NECS. Its 90th being flat does not cancel it: the 99th's cases are the more extreme, which
   is where a centenarian discovery's effect should show. The curator's defaults.
7. **A disease-informed Bayesian scan's call is genome-wide for B, never for A: 59 ABO is B.** Timmers 2019 calls a
   locus genome-wide by its iGWAS Bayes-factor permutation P below 2.5e-8 (q42), with priors drawn from lipid and
   coronary disease GWAS. D17.3 reads "genome-wide" by the paper's own call, so ABO's 1.9e-8 is a genome-wide locus,
   §4.1's B. It is not A's "p < 5e-8 for a longevity ... phenotype": part of its evidence is the disease GWAS behind
   the prior. Rows 6, 11 and 51, which did not count the Bayesian P, are B or A on other grounds and do not move.
   The curator's C rejected: no decision excluded the paper's own call, and this is the first row it decides.
   Foote at the lead is unknown, not untested: factor 3's file is complete for the window, the general factor's and
   factors 2 and 4's are header-only there. D27.3's list (ABO, IGF2R, POM121C, GBX2/ASB18, HP) is checked row by row.
8. **The batch's other moves hold on adversarial reading**: 49 D (on D22.3, Liu being East Asian; D27.1's "D21,
   D25.1" is corrected to D22.3, and the row names Liu's own LD explanation), 54 C (Wright's genomic-control P, as
   D26.1), 55 D (Deelen's UK Biobank validation lies outside its meta-analyses, so it is independent, as 26).
9. **6 CELSR2 and 80 CHRNA3/5 leave A, each with `replication_failed`; both held on adversarial reading.**
   - 6: Timmers' LifeGen-without-UK-Biobank arm is independent of Pilling's UK Biobank discovery (D25.9 does not
     apply) and flat (power 0.92, heterogeneity P 0.0075). The row's "same scale" is wrong as written: Timmers'
     0.0296 is Pilling's effect carried over by APOE's factor. Taking LifeGen out of Timmers' own pooled β (Figure 4,
     0.0218) leaves UK Biobank at 0.0285 on Timmers' scale, and the flag holds there (power 0.91, P 0.010); the row
     says that instead. The flag needs at least 0.81 of the discovery's effect. AncestryDNA's independent arms run
     at 0.63 (fathers) and 1.15 (mothers) of UK Biobank's, and the row states that floor and those ratios, as 80
     states its own. No winner's-curse correction is applied: D21 calibrates from the discovery's effect, and a
     shrinkage method would be a new rule with no source behind it.
   - 80: Deelen's 90th percentile tests cumulative survival against early deaths, a phenotype that carries smoking
     liability (Deelen's genetic correlation with cigarettes per day −0.49). The mean factor 0.4175 already pools
     midlife loci, CHRNA3/5 among them, and leaving it out makes the flag stronger; the 18 loci show no spread in
     the factor (Q 9.0 on 17 df). So the flag is no calibration artefact, and §4.1's "no red-flag heterogeneity"
     bars A whether the cause is fading with age or not. The curator's B; A on Figure 5's 80 to 90 hazard band,
     the reading most favourable to A, rejected.
   Both loci are on the field-consensus list the person asked about (desk #266): the field's consensus and this
   curation's evidence part there, as that question said they would.
10. **On a tier D row, the contradicted discovery gives no `+`.** D28.3's "none gives `+`" counts the studies the
   row stands on, and a D row stands on none: 55's exceptional survival is `−` on Deelen's UK Biobank validation,
   and 49's is `−` on Deelen's 99th (one-sided 0.017 against), Liu's own `+` not counted. The curator's default at
   49 (0) rejected.
11. **A nominal look against with its power unknown sets no flag:** 4 and 20 stay B. Heterogeneity holds at any
   positive factor there, but power needs a factor no source prints (D28.1), and a flag is power and heterogeneity
   both (D21). The curator's default. *Amended the same day:* the premise was a misread (Deelen's entries at 4 and 20 are
   written for the risk allele, so Deelen favours the longer-life C), and an allele-aware rescan finds no row where the
   rule applies today; it stands for the next one.
12. **Sets built on an overfit source set no causal or effector level** (D28.5's reason): 48 IL6 and 44 go to C4/E4,
   gene empty, the candidate (IL6, PLN) in prose. D26.7's "PLN at E2 stands by §4.2's letter" is superseded: its L2G
   rests on the excluded deposit line. The curator's default (unchanged) rejected.
13. **A hit its own authors call anomalous is an overfit source: 60 LINC02907 is D.** Pilling 2016 says its top 1 %
   hit at rs75824829 (P 4.0e-8) "may be anomalous": a lone SNP with no peak of correlated neighbours, the shape a
   genotyping artefact leaves. As at 41 (authors doubting their controls), 44 (below the paper's own filter) and 48
   (its group's QC), the source's own judgment of its call decides (D17.3's spirit), and nothing independent stands
   for it: Deelen has no line at the lead or its proxy, FinnGen death leans against, LifeGen's own cohorts lean
   against. Genotypes neutral, exceptional survival 0 (D28.10), no causal or effector level (D28.12). The curator's
   (a), B as 47, rejected: 47's authors call it suggestive, not anomalous, and Deelen replicates it.

## D29 — batch seven: a healthspan anchor's red flag, a database line as a replication (2026-11-12)

From the curator's rows 60 onward; the lead settled them under the person's standing word.

1. **63 TCF7L2 is B: a curator-read database line replicates nothing, and a healthspan discovery's red flag is
   scaled from its own effect.** Zenin's healthspan hit (T, P 4.2e-30) has one look outside UK Biobank, FinnGen
   R11's death endpoint (T one-sided 0.017), read by the curator from the release. D12 lets a study rest on an
   article, never on a database release: its quotes stay unknown until a fetcher caches the record, so a tier
   resting on it would rest on a value nothing checks. A release line may weigh against a row (D25.12's FinnGen
   nulls, which only ever withhold A) but never lifts one. And D27.9 scales a red flag from the discovery's own
   effect, here Zenin's healthspan hazard, which no source converts to Deelen's or LifeGen's scale; so the flag is
   unknown (D28.1), A's last criterion with it, and the row is B (D25.12). D16's co-occurring lifespan study is
   Zenin's parents' death (one-sided 0.048). The cost is stated: while no source prints a healthspan-to-lifespan
   factor, a healthspan-anchored row reaches A only through a printed scoring-class replication with no flag on a
   one-scale test. 35's B (D25.11) agrees. The curator's default (b); (a), calibrating from the co-occurring
   lifespan study's effect and letting the release line replicate, rejected on D27.9 and D12.
2. **64 BET1L: where a paper's footnote names one allele and its own text, supplement and figure the other, the
   three agreeing win.** Table 1's footnote gives HR 0.92 per C, but the main text's APOE hazard ratios are the
   reciprocals of Supplementary Data 2's printed-allele lines (per reference allele), the proxy rs2280543's minor
   T (C's partner, r² 0.98) is the shorter-lived throughout the text, and Supplementary Fig. 3's genotype effects
   at the proxy (C/T +0.05, T/T +0.21 log HR) settle it: T, the common allele, is the longer-lived, against the
   seed. The row says the footnote's contradiction and how it was resolved, as the format 0.8 reference does for
   Timmers 2019's two effect alleles. The curator's default; direction unknown with every genotype neutral,
   rejected: the paper's own figure is a direct reading, and a footnote outvoted three times is not an unknown.
3. **Where a study tests the lead, a proxy line in the same study does not stand in for it.** 62's lead has its own
   LifeGen line, flat; rs74904474 (r² about 0.5 in TSI, outside the paper's r² ≥ 0.6 list, imputation info 0.86,
   its frequency varying twentyfold across cohorts) reads G's way at one-sided 0.003. A proxy carries the lead's
   signal only diluted by its r², so a proxy stronger than the lead in the same sample measures something else, or
   noise; it is named in prose, never counted toward D25.1's independent p < 0.05. A proxy stands in only where the
   study has no line at the lead (D13). 62 stays D. A line read from a deposit and not yet quoted is named, never
   used (D12's spirit), until a note quotes it.
4. **An overfit source's discovery leaves exceptional survival `untested` when it is the only test at the lead**
   (D26.7's 44, D28.12): the overfit line tests nothing. 60's cell becomes `untested`; a proxy line inside the
   discovery's own pooled sample (LifeGen's rs113450114, which holds Pilling's UK Biobank people) is named, not
   counted (D26.10).
5. **A printed P is read as printed, with no correction of the curator's own** (D17.3, D28.1). 63's co-occurring
   study, Zenin's parents' death at P 0.0952 two-sided (one-sided 0.048), stands, though a genomic-control
   correction Zenin does not apply would push it past 0.05 and the rounded β and SE give 0.046; the row says both
   and that B over C rests on this one cell. A centenarian look-up whose paper prints only allele frequencies
   (Garagnani 2013 at rs7903146, r² 1.0) enters as a study with the crude odds ratio derived from them, saying so
   (D25.13's 31): it sets the exceptional-survival cell, while its overlap with Deelen's Italian arm is unknown and
   it lifts no tier.
6. **A heterogeneity P counts both estimates' errors.** D21's test compares two estimates, each with its own
   error; 63's figures, which left the discovery's out, are recomputed. No flag moves.
   (Items 3 to 6 were settled and handed to the curator on 2026-11-12 in 1fc91f6, whose DECISIONS.md text a failed
   pull dropped; restored here verbatim from the handout.)
7. **Consistent nominal support does not make a tier B anchor.** 65 HSD17B12's lead is Wright 2019's current-age
   hit, genome-wide only before genomic control (raw 3.6e-9, corrected 4.8e-7, read corrected by D26.1); FinnGen
   death, Park, Zenin's healthspan, Timmers and Deelen each lean A's way at one-sided p < 0.05, across three sample
   families. §4.1's B starts from a genome-wide result and R-TIER-4 holds it; pooling the look-ups into a genome-wide
   P of our own would be a meta-analysis no source prints (D28.1's spirit), so it is not done. 65 is C, with the
   look-ups in prose and in its studies; if a published meta-analysis reaches 5e-8 at the locus, it is B on that.
   The curator's default.
8. **A row whose rsID names several loci authors the one it means.** 47 AP5Z1's rs371933919 resolves to three Ensembl
   loci at 7:4,787,883 (T>TC,TCC; TC>T; TCCC>T); 0.8 expands an rsID-only row onto every locus that could host its
   genotype and strict refuses a locus it cannot host, by design (the compiler's resolution code, read by the liaison).
   An authored chrom, start and ref beside the rsID take 0.8's verify path instead. The variant's optional `locus`
   (chrom, start, ref, with cites) states it, and the export writes it on the variant's rows and its studies. The
   coordinate restates the row's own choice (D26.9, from its Ensembl and paper quotes), which the compiler then
   checks is one of the rsID's loci: it is not filled from the enricher's resolution.csv. Only rows whose rsID names
   several loci carry it; every other locus stays the enricher's to resolve.
9. **A quoted trade-off keeps a skin_sun row descriptive.** 66 TYR's longer-life G raises vitiligo (OR 1.50, P 1e-43)
   and, through MTAG, glaucoma: a disease, so a trade-off by D18.1, and D18.2 makes a trade-off descriptive. D25.11's
   "skin_sun rows are modifiable" was written for rows with no trade-off (17, 35) and does not override §4.2's rule;
   the sun advice leaves 66's genotype texts. The curator's default (a).
10. **A coding lead's effector call is not vetoed by another gene's QTL.** §4.2's E1 coding clause names the gene
   whose protein the lead changes (66: TYR R402Q, L2G 0.83). D24's rival rule weighs calls that rest on expression
   (L2G, colocalisation); one NOX4 artery tuQTL colocalisation says the haplotype also moves an RNA elsewhere, not
   that TYR's protein change is not the effector. 66 is E1 TYR, NOX4's colocalisation named in prose. The curator's
   default (a); (b), D24 over coding leads, rejected.
11. **A multivariate or healthspan discovery's red flag stays unknown even where two lifespan arms can be compared on
   one scale.** 70 FGD6's discovery is Timmers 2020's multivariate test (P 8e-9); Wright's AncestryDNA fathers at
   rs11107904 (r² 0.88) are flat (P 0.60) against Wright's UK Biobank fathers (P 3e-5), heterogeneity P 0.035 and
   power 0.975 on the UK arm's β. D21 scales from the discovery's own effect (D27.9), and D29.1 kept 63's flag unknown
   rather than scale from a lifespan arm that is not the discovery; the same holds here, conversion or not. The row
   names the comparison with both numbers, and that the flag would need 0.87 of the UK arm's β, and carries no
   `replication_failed`. Tier B either way. The curator's default (a) rejected for consistency with D29.1; if the
   person wants co-occurring lifespan arms tested against each other, it is one rule for 63, 70 and their kind.
12. **70 is heart_vessels**: the lifespan set colocalises with coronary disease (H4 0.95), G lowers CAD, MI and angina,
   and Timmers reads it as less cardiovascular disease, as at 51. A platelet colocalisation as strong (H4 0.97) names
   a trait on the same road, not a rival route. The curator's default.
13. **Animal evidence is a flag, not a study** (`animal:mouse_qtl`, `animal:worm_rnai`, cited). §4.5's classes are
   human outcomes; a model-organism study class would be a design change, not taken here. The curator's default.
14. **A genotype-model claim is tiered, read and tested on its own model** (73 KL-VS, the curator's four defaults).
   Arking's heterozygote advantage is replicated only in small or same-group samples (Invidia independent but small;
   three meta-analyses significant in abstracts without a model), so C by §4.1. The large per-allele looks (LifeGen,
   Deelen, FinnGen, Park, Zenin) test an additive model the claim does not make; under Arking's own model an additive
   test expects about +0.154 (SE 0.097, heterogeneity P 0.19), unpowered, so no flag and no D. Genotypes stay neutral
   (R-LEGACY-1: a v1 row below A/B), the heterozygote claim said in the conclusions. Mechanism `legacy_candidate`: a
   v1 candidate nothing large carries. The outcome cells read the genotype claim's own tests (healthspan untested,
   lifespan 0 on Arking 2005 against de Vries 2017, exceptional survival + on Arking 2002, Invidia, Revelas), and the
   per-allele lines are named, not read into cells. Rejected: D on de Vries alone (one study, not a powered test of
   the model), and the per-allele cells (they would score a model no one claimed).
15. **74 is B with `replication_failed`.** AncestryDNA's mothers fail the UK arm on one scale (heterogeneity P 7.4e-5,
   power about 1.00), a D21 flag; but LifeGen's sample b (one-sided 0.046) and Deelen's 99th (0.020) each give
   p < 0.05 in the discovery's direction outside its UK Biobank mothers, which is D25.1's exception. Their sharing
   Rotterdam with each other does not matter: each is independent of the discovery. The curator's default (a).
16. **`sex_specific` rests on a test of the difference, not on one sex significant and the other not.** 74's mothers
   (P 2.9e-8) against fathers (P 0.67) is a contrast of significance; Timmers' moderator misses its own legend's
   FDR (Q 0.13), where 37's held (Q 0.0017). The curator computes mothers against fathers from Pilling's β and SE
   (both errors, D29.6): heterogeneity P < 0.05 keeps `sex_specific:f`; otherwise it is dropped and the contrast
   said in prose. The curator's default (a) rejected as stated.
17. **A row is tiered on its lead's own evidence; an overfit line at the locus sets nothing** (D28.12 carried to the
   tier). 75's seed lead rs35257605, a common poly-T repeat, is a suggestive line in Park's deposit (P 4.9e-6), not
   reported, unreplicated and uncontradicted (the looks are flat or co-occur); the genome-wide line is the seed's
   second rsID rs116257533, an allele about 21 times below Park's own frequency filter (D26.7, 44's kind). So 75 is
   C on the repeat, rs116257533 named in prose as an overfit line that sets nothing, genotypes neutral, lifespan from
   Park's suggestive line. The curator's default (a), D for the locus, rejected: the lead never made the overfit
   claim, and D would put the overfit line's verdict on a variant it does not describe.
18. **A replication read from a table filtered on a meta-analysis that holds it is selected, and counts only when the
   other arm alone would pass the filter.** Wright 2019's Supplemental Table 9 prints only representative SNPs whose
   AncestryDNA–UK Biobank meta P is below 2.5e-3 (pmid-31484785#q6). Where the UK arm alone does not reach 2.5e-3,
   a line appears only because the AncestryDNA arm pushed the meta under the cut, so its nominal pass was close to
   guaranteed by the table's own filter and is not an independent replication (§4.1, D25.1): it is named, with the
   filter, and not counted. Where the UK arm alone reaches 2.5e-3, inclusion does not hang on the AncestryDNA arm,
   and its line counts as before. Supplemental Table 8 filters on the AncestryDNA arm's own P (below 3e-3), so a line
   there passes on its own; only its absence is uninformative (68). Found by the lead's adversarial read of 69 (UK arm
   P 0.0056, so 69's AncestryDNA fathers no longer count; 69 stays B, D18.3's cap). The curator sweeps every row
   that counts a Table 9 AncestryDNA line, reports each tier or token that moves, and the lead reads the moves.
19. **A genotype-model claim is tested whole, as the row states it** (D29.14 corrected). 73's model, heterozygote
   advantage with homozygote harm, does draw a powered additive test (power about 1.00); it raises no flag because
   its two terms nearly cancel (+0.307 and −0.152), leaving a large error, not because the test is weak. Arking
   2002's homozygote-only sub-claim alone fails Deelen's 90th with power (heterogeneity P 0.002; 99th 0.006); the row
   names that, but the row's claim is the combined model, which is not contradicted. 73 stays C. Exceptional survival
   reads Arking 2002 only (Revelas has no direction, Invidia is null); `PROTECT:BUFFERING` is set if a quote ties KL-VS
   heterozygosity to lower risk in APOE ε4 carriers (§4.2's own example), else the row says why not.
20. **74 keeps `sex_specific:f`**: Pilling's mothers (T β 0.0251, SE 0.00451) against fathers (+0.00206, SE 0.00449)
   differ at P 2.9e-4, both errors counted (D29.16), from the deposits the curator caches and quotes.

## D30 — batch nine: how far D17.1 reaches, a sub-suggestive locus, the Table 9 test corrected (2026-11-13)

From the lead's adversarial read of rows 76 to 87 and the curator's questions on them, settled under the person's
standing word (pacing off, "full steam ahead"; the advisor pattern for the requirements' silent cells).

1. **D29.18's test is corrected: a Wright Table 9 AncestryDNA line counts only if the table would hold the line
   with the AncestryDNA arm at z = 0.** "The UK arm alone under 2.5e-3" was the wrong test: a meta-analysis with a
   null arm is weaker than the UK arm alone, so a UK arm at 0.0019 (78's rs11855102) still needed the AncestryDNA arm
   to enter the table. The curator computes, per line, the inverse-variance meta from the two printed arms with the
   AncestryDNA z set to 0, deflated by the factor that turns the printed arms into the printed meta P (about 1.17 to
   1.24 at 76, 78 and 79), and counts the line only if that P is below 2.5e-3; at these errors the UK arm needs
   roughly P 1e-4 or less. The row states the number. 76 and 79 pass (0.0013, 1.5e-4); 78's three lines do not. The
   D29.18 sweep is run again under this test, and the moves reported in one message. Rejected: reading a line
   "conditional on inclusion" as a P of its own (no rule sets it, and 76 and 79 count either way).
2. **D17.1 reaches any nearby lifespan signal, a row's lead or not, but only the co-occurring study, never the
   anchor.** A healthspan or multivariate row's co-occurring lifespan study (D16) is the locus's own signal when it
   survives conditioning on the stronger lifespan lines in the window, jointly where there are several, with the LD
   cached and quoted. 87 DHX58: Timmers' lead line passes against each of the two stronger peaks alone (one-sided
   about 0.008 and 0.005) and fails against both together (about 0.11), in a reviewer's approximation from uncached
   LD. The curator caches the LD, computes the joint conditional, reads Park at the two peaks and conditions it the
   same way: if either study stays below one-sided 0.05, 87 is B; if neither, C (D16). B stands until then. The
   anchor is read at the paper's own P (D17.3): 82's MANOVA stays genome-wide although a reviewer's approximate
   conditional on rs4784227 (traits taken as independent) drops it to about 0.002; the row names that. Rejected:
   conditioning the anchor, which would re-correct a paper's call by an approximation of ours; and stopping D17.1 at
   another row's lead, which would score one lifespan signal for two loci whenever the other has no row yet.
3. **103 is re-read at its next touch under D25.1.** Its healthspan replication is a D21 red flag on D21's own
   definition (one-sided power about 0.99, heterogeneity P 0.024; its "about 0.8" was Zenin's power at 0.05/12).
   The curator computes Timmers' line at 103 conditioned on row 38's lead, with phase and both errors (D17.1 gave
   only z about 0.6 to 1.7). One-sided 0.05 or above: no independent pass, so D (D25.1, D25.2, D28.10). Below:
   the row has a lifespan signal of its own, B with `replication_failed` (D16, D17.1's cap). 86 DEF8 is D under
   D25.1 (the curator's (a)); its prose's comparison with 103 is corrected to the same definition. Rejected: (b),
   reading a failed same-scale replication as a cap, which would make "explicitly contradicted" unreachable for
   any healthspan discovery.
4. **A seed locus with nothing genome-wide or suggestive, whose own lifespan lines in the large samples are nominal,
   one-way and contradicted nowhere, is C.** §4.1 is silent: C's "suggestive" is not met and none of D's clauses
   is (the lead is no candidate-gene claim, nothing contradicts it, no meta-analysis is null). C keeps it in the
   research view with no weight, as row 8 IL6R and 84 CETP stand. Rejected: D, which would show consistent nominal
   support as negative evidence.
5. **77 APBA2 stays C (R-TIER-2); LGP's null is named, not counted as a powered test.** LGP is Table 2 with 312
   cases and 638 controls (not the abstract's 480 and about 800). Its printed P (0.4) would give a D21 flag, but its
   controls carry G at about 2 %, some 25 times gnomAD's Ashkenazi frequency (0.08 %), so its calls at this rare
   variant are not shown reliable and its power is unknown (D26.3). That LGP and NECS share one imputation pipeline
   bears on the discovery (R-TIER-2's batch confounding, already the cap), not on whether LGP contradicts it. No
   change to 19, 31, 41 or 58. States: protective for G carriers, as 19 (the curator's (a)). Rejected: D under D25.1
   (the reviewer's), on a test whose own control frequency is out by a factor of 25; D as overfit (the curator's
   (b)), since gnomAD (0.27 %) agrees with NECS's controls (0.45 %) and 1000 Genomes and ALFA are the outliers.
6. **`PROTECT:ABSENCE_OF_RISK`'s disease (D26.5) is a genome-wide disease association at the locus, or a disease
   credible set colocalising with the row's own.** A sub-genome-wide line is named. 79 and 87 (coronary disease
   P 3e-7) drop the token, as 28.
7. **A v1 rsID the seed list holds only as a non-lead gets a legacy row of its own** (R-LEGACY-1), curated in the
   legacy pass: 84's rs5882 (CETP I405V, Barzilai 2003), 57's rs1063192 and the seed's other v1 non-leads (at 43 and
   96). The row format can hold two variants but not two tiers. rs5882's tier tests Barzilai's VV model as stated
   (D29.19), not the per-allele looks. 84 names it in its reason meanwhile. Both of the curator's options rejected:
   (a) left it unreachable, since the legacy pass skipped rsIDs the seed list holds; (b)'s premise, that a row
   cannot carry two variants, is false.
8. **The rest, the curator's defaults:** 76 B with `replication_failed`; 78 B (no proxy anchors A at the lead,
   D29.3, D29.17); 79 A with `sex_specific:m` (D19.2 and D17.3 refuse a correction across Pilling's five scans; the
   first A row with a sex token, which never folds into the tier); 82's lead rs4783780 and its mechanism metabolism,
   modifiable through weight (rs4784227 has no lifespan signal of its own once the lead is accounted for; it goes to
   the scout's queue as a healthspan candidate, D25.6); 83 B (a Genomic SEM factor is multivariate whatever its
   traits, D27.3) with `tradeoff`, descriptive (the lead leads luminal-A breast cancer, P 2.1e-15); 84's He 2016
   set named, not counted (no β, the HDL signal); 87 E1 DHX58 (D24, D29.10). 78's and 87's red flags read unknown
   (D29.11).
9. **A locus "acts through weight" (D18.2) when its lifespan signal is shown to share the weight signal**: a
   colocalisation with body-composition sets (82, 18 sets at H4), or a mediation. An allele that merely goes with
   lower BMI in sets it does not lead is named and stays `general_ageing`, descriptive. 88 B4GALNT2P1 (C lowers BMI in
   17 sets, leads none, no mediation): the curator's (a). Rejected: (b), metabolism through weight on direction
   alone, which would label most lifespan loci by the BMI they correlate with.
10. **D30.5 generalised: a replication sample whose controls misfit their population's reference frequency at the
   variant (P < 0.01, either direction) has calls not shown reliable there; its power is unknown (D26.3).** It is
   named with the misfit, never counted, and the rule cuts both ways: such a sample's pass does not count either.
   92 FBXO15: LGP's controls carry G at 0.006 against gnomAD's Ashkenazi 0.0166 (about 8 copies where 21 are
   expected, P about 0.001), so its null (P 0.9) is not a D21 flag and 92 stays C (R-TIER-2), the curator's (a).
   Rejected: (b), D on a test whose own controls misfit at that level; and a fold-change cut, which says nothing
   about the counts it rests on.
11. **A suggestive discovery that fails a powered test is D, as a genome-wide one is (D25.1, a fortiori), and a pass
   inside the failing sample is no independent pass.** 94 CEP89: Deelen's suggestive discovery (P 1.7e-7 European)
   fails Timmers under both calibrations (heterogeneity P 0.006 and 2e-5). Pilling's UK Biobank parents (one-sided
   0.038) sit inside Timmers, the sample that fails, so they are part of that failure, not D25.1's independent
   exception; at 74 the passing samples sat outside the flagging one. 94 is D, genotypes neutral, lifespan 0
   (D25.2, D28.10). The curator's (a), C with Pilling counted, rejected.
12. **An own-death endpoint is compared on the per-self scale; a database release line neither makes D nor makes A.**
   A parental-lifespan β per offspring allele is half the effect in the carrier, so FinnGen's death endpoint (the
   carrier's own) is compared with the per-self effect (Timmers' Figure 2 scale, twice the per-parent β), under
   both calibrations where a conversion is involved (D25.3). A FinnGen release line is a curator-read database line:
   it never replicates (D12, D29.1), and by D27.1's mirror it contradicts no more than it replicates, so its flag is
   stated and bars A (§4.1's last criterion) but sets no D. 95 (Pilling's fathers, P 8.2e-9): FinnGen on the per-self
   scale flags (power 0.82, heterogeneity P 0.0028), stated; 95 stays B with `sex_specific:m` (option (c)). 45's and
   94's FinnGen tests are re-read on the per-self scale at their next touch, for the statement only. Rejected: (a),
   the per-parent scale, which halves the expected effect in the carrier; (b), D on a database line.
13. **95's mechanism: general_ageing, descriptive, `mech:smoking`, `mech:lipids` (as 29), the curator's (a).** The
   longer-lived A raises cotinine and years smoked (P 1e-12): smoking runs against the lifespan effect, so the locus
   does not act through it, and `smoking_lungs` with `act_behaviour:smoking` (b) would label it by a behaviour that
   goes the wrong way. A raised smoking measure is an established risk factor, so `tradeoff` is set (D18.1) where
   the quote ties A to it; the label stays descriptive.
14. **Withdrawn (2026-11-14, same day): APOE is not settled here.** An earlier text of this item made 96 one row with
   two scored variants. That contradicts the requirements: R-APOE-1 scores APOE once, as an ε diplotype from
   rs429358 and rs7412, with every proxy `ld_proxy_of`, and APOE's ownership is the person's open decision D2
   (§8; recommended there: a diplotype inside v2, `also_in:apoe_epsilon`, after R-APOE-3's render check). 96 stays
   last in rows/PROGRESS.md, waiting on D2, as the curator pointed out.
15. **A tier D row carries no `sex_specific` token; the contrast is named in prose.** A context token describes an
   effect the row supports, and a D row supports none (D25.2): `sex_specific:m` on 97 C20orf187 would be read as a
   property of a real effect. Its conclusions say the discovery was reported in fathers only (P 1.2e-10, mothers
   0.78) and not supported. 97's top-10 % look, the discovery's own parents, gives no `+` (D28.10), as the curator
   has it. Rejected: keeping the token as the discovery's own description, which the prose already carries.
16. **D30.12, D30.13 and D30.15 corrected by the batch-ten read.**
   - **D30.12's facts were wrong; its rule stands.** Timmers' summary-statistics `beta1` is already per self ("the
     log hazard protection per a1 in self", the parental estimate doubled; pmid-30642433 note), so an expectation
     calibrated through it (the APOE and mean factors) is already on the per-self scale and is not doubled again.
     94's restatement doubled it: its FinnGen test goes back to APOE-factor power 0.77, no flag. 45's needs no
     re-read. 95's expectation used the fathers' conversion (2.287) on Pilling's both-parents β, where Timmers' sheet
     converts both-parents results at about 1.97: expected +0.0166, power 0.71, no flag; 95 stays B, nothing
     stated as a flag. The rule (an own-death endpoint compares per self; a database line sets no D) is unchanged.
   - **D30.13's `tradeoff` is dropped** (D26.4, as 40): A raises cotinine and years smoked, but every signed
     lung-disease set at the locus runs with G, and A lowers respiratory failure and chronic bronchitis, so no quote
     ties A to a harm. 95 stays general_ageing, descriptive, `mech:smoking`, `mech:lipids`.
   - **D30.15 covers every context token that describes the effect**: `sex_specific`, `ancestry_specific`,
     `age_dependent`. Evidence-scope tokens (`eur_only_evidence`) and flags (`replication_failed`) stay. D rows 48,
     49 and 72 drop `ancestry_specific:eas` at their next touch and name it in prose. 94's D30.11 reason narrows:
     Pilling's parents are the same parents the pooled Timmers estimate holds, and that estimate does not pass.
17. **On a tier D row no outcome cell is `+` from a study that shares the discovery's sample** (D28.10 read whole:
   a D row stands on no study). An independent pass would have kept the row off D (D25.1); a pass inside the
   discovery's biobank is the discovery's echo, not support. A study against still gives `−`, as 86's Park. 98
   NOL4L (row 86's shape): Atkins' UK Biobank frailty, Pilling's fathers, Timmers and Park all share UK Biobank, so
   healthspan and lifespan are 0, the curator's (b). Rejected: (a), `+` cells on a row whose discovery is
   contradicted, which would show it as supported in the outcome strip.
18. **Batch ten's read, rows 88 to 91: how D30.2 conditions, what D30.9 shares, D30.10's reference.**
   - **D30.2's joint conditional is built stepwise**: from the window's lifespan lines stronger than the lead, add
     the strongest, condition, and repeat while a remaining line stays stronger than the lead conditionally
     (COJO's logic), then condition the lead on the selected set. The row reports the range across other readings
     it tried. 91 MC4R: stepwise 0.054 (CEU) and 0.131 (all Europeans), range 0.02 to 0.16: not shown, C stands
     (D16). Rejected: conditioning on every stronger line at once, which over-conditions on one correlated cluster
     (8 of 91's 13 lines, |r| to 0.92), and on the distant lines alone (0.008), which ignores the cluster.
   - **D30.9's shared signal is the row's lifespan signal; a multivariate anchor's colocalisation does not stand in
     for it.** 91's BMI colocalisation belongs to Foote's disability factor, which holds no lifespan component, and
     the row shows no lifespan signal of its own: general_ageing, descriptive, `mech:adiposity`, `broad`; its texts
     say the lifespan link is not shown. 82 differs: its multivariate set pools lifespan.
   - **D30.10's reference is the gnomAD population that matches the sample** (Ashkenazi for LGP, non-Finnish European
     for a French or Danish sample, Finnish for a Finnish one). 89 FN3KRP: the French controls misfit NFE (P 2e-4),
     so they are named and not counted; D (D26.8) rests on the Danish sample alone (controls fit, P 0.015; power
     0.92, heterogeneity P 0.009).

## D31 — batch eleven: two rule readings from rows 3 and 108 (2026-11-14)

1. **R-RARE-2 and R-TIER-4 agree: a lipid loss-of-function variant whose lifespan evidence is MR alone is at most C.**
   R-RARE-2's "never above B" caps the variant whatever else it has; R-TIER-4's "MR-only results are never tier A/B"
   is the stricter where MR is all there is. A lipid LoF with its own genome-wide lifespan hit and an independent
   replication could reach B under R-RARE-2, never A. 3 PCSK9 R46L: only nominal UK Biobank lines (D30.4) and MR, so
   C under both, the curator's (a). Its trade-off rests on Schmidt 2017's four-variant score, which R46L drives; the
   row names that R46L's own diabetes OR sits in a figure not read. Rejected: (b), R-RARE-2 read as letting
   MR-backed LoF reach B, which contradicts R-TIER-4's MR-only clause.
2. **An r² is never taken from Timmers 2019's Figure 4 source data**: its `R2` column repeats `Freq1` (LPA's lead
   reads 0.918). Each r² comes from Ensembl's LD (or the paper's text where it states one), with the population
   named. Rows that quote a Figure 4 r² (25, 51, 59, 103 as the curator listed them) are re-taken now, as one unit,
   since the r² decides whether a proxy's line counts. Rejected: (a), at each row's next touch, which leaves tiers
   resting on a frequency read as LD meanwhile. 108's FinnGen line is D30.12 as D30.16 left it: a database line,
   its test stated, no D and no `replication_failed`; B stands.
   Checked the same day: all four already took their r² from Ensembl (25 EUR 0.83, 51 CEU 0.94, 59 CEU 0.94, 103 EUR
   0.80); the sheet's values appear nowhere as r². Nothing moved; the rule stands for rows to come.
3. **D30.11 and D30.17 supersede D30.3's B branch: a Timmers pass is independent only outside the discovery's
   sample.** D30.3 (2026-11-13) let 103 stay B with `replication_failed` if Timmers' line, conditioned on row 38's
   lead, fell below one-sided 0.05. Later the same day D30.11 (94) and D30.17 (98) settled that a pass inside the
   discovery's sample is no independent pass. Zenin's healthspan discoveries are UK Biobank, and Timmers' pooled
   lines hold UK Biobank's parents. So a Zenin discovery that fails its own powered replication is D unless a line
   outside UK Biobank passes in its direction: Timmers' LifeGen-only line where one is printed (as at 72), Deelen,
   FinnGen, AncestryDNA. 134 FGFR2 (rs2860197): Zenin's replication fails (power 0.96, heterogeneity P 0.023), and
   Timmers (0.031) and Pilling's mothers (0.0065) are UK Biobank, so D, the curator's (a); the row says whether a
   LifeGen-only line exists at the lead and what it shows. 103's owed re-read follows this, not D30.3. Rejected:
   (b), D30.3 read as governing, which would count UK Biobank's parents as replicating UK Biobank's own discovery.
4. **Batch eleven's read, rows 99, 100, 101, 3, 108, 130, 134, 135 and 1: one tier moves, 130 D to C.**
   - **130 is C, with `replication_failed`.** Park 2025's own-death line has T, the discovery's longer-lived allele,
     with fewer deaths at two-sided P 0.089, one-sided 0.045 (pmid-40021682#q106). That is D25.1's independent pass:
     D30.16 narrowed D30.11's "inside the failing sample" to the parents Timmers pools, and Park's endpoint is the
     participants' own deaths; D30.17 and D31.3 set Park aside only when the discovery is UK Biobank, and Rahmouni's
     samples are French, German, Danish and Italian. Timmers' powered failure stays a red flag, and the failure is
     cited to D26.8 and §4.1's candidate-gene clause, not to D30.11, which is written for a suggestive discovery.
     Exceptional survival `+` (Rahmouni, as 135 and 77), lifespan `+` (Park, its one-sided P stated). The row says
     that Park's pass is one of several looks and nominal. Rejected: keeping D on D30.11's letter, which D30.16
     narrowed the day after.
   - **A Foote frailty or disability factor fills the healthspan cell at nominal P, in its direction**, as rows 51,
     83, 85 and three more already read it; a factor at the lead or at a proxy whose r² the row states. 101's "only
     when genome-wide" contradicts that practice: 101's healthspan is `+` (general factor one-sided 0.017, with F2, F3,
     F5). 108's is `+` at the proxy rs55923716 (r² 0.61, metabolic factor P 1.8e-5), the r² named. 135's is `−`
     (disability factor at the r² 1.00 proxy, G more disabled, P 1.1e-7). D26.6 still decides a conflict.
   - **A Deelen 99th-percentile line is calibrated with the 99th's factor**, 6.22 under APOE (pmid-31413261#q250),
     never the 90th's 4.84; and Pilling's both-parents β converts at Timmers' about 1.97, the fathers' 2.287 only for
     fathers (D30.16). 101, 108 and 99 restate their numbers; none moves (99: APOE power 1.00, heterogeneity P 2.3e-4,
     mean factor power 0.58, P 0.030: a flag under APOE only, so none). The curator sweeps the earlier rows that test
     a Deelen 99th line or a Pilling both-parents β and reports any tier, flag or cell that moves.
   - **A deposit's gap is untested, not unread**: Foote's general factor has no line on chr10 from 123,058,176 to
     127,688,989, its F4 none on chr10 from 119,377,200 to 127,711,500 or on chr1 from 53,723,495 to 57,783,448, both
     files complete (checked whole against the cached checksums). 3 and 134 say so, with the bounds.
5. **135's questions.** Q1, the sex token: none, the curator's (a), on a better reason than the scan's choice of
   stratum (the paper's Bonferroni already counts the sex strata): UK Biobank's mothers pass on their own (P about
   0.001) and AncestryDNA's fathers go the other way. This widens D29.16, whose letter would give (b): a paper's
   sex-split reading takes no token when an independent sample of the other sex passes. Q2, the chained
   conversion: it counts, (b), since rows 6 and 95 chain the same source-printed factors and read the result; the
   flag holds (P about 6e-4 on the men's effect). With AncestryDNA's fathers also against (Table 9 prints the other
   allele, so all three tags at r² 0.78 to 0.82 agree, D26.10), the row takes `replication_failed` and lifespan `−`
   (D28.3). It stays C on the Danish men (one-sided 0.035), outside the flagging sample, who are entered as a study.
   Its effect size and states are made to agree: the both-sexes OR on the variant, the men's in prose.
6. **`stat_significance` records what a line reached, not whether it counts.** A look-up under one-sided 0.05 in
   the row's direction is `nominal` even where it shares the discovery's sample; the reason says why it does not
   count. 134 and 98 stand; 86 is changed only if its own line is under 0.05.
7. **`eur_only_evidence` is not written beside a discovery with non-European samples** (1, 94): 0.8 computes the
   token from the studies' ancestry and would disagree (FORMATS, "Export").
8. **D29.4's `untested` is for an overfit discovery that is the only test at the lead.** 100's exceptional survival
   is `0`: Pilling 2017's top 10 % at the lead is flat (P 0.88), as 97 reads it.
9. **99's coding question is answered: E4.** The splice-site hit falls on a transcript that makes no protein, so
   §4.2's coding clause is not met. 3, now descriptive, drops the preventable row's LDL-test sentence (R-VOICE-4).
10. **A discovery whose controls misfit the matching reference is read against the reference** (D30.10 carried from
    a replication sample to a discovery). 107 SLC16A6, Kolbe 2025's rare synonymous variant: its controls show about
    1 copy where gnomAD NFE expects about 7 (Poisson P 0.007), so the case-control OR (12.1, P 9.8e-7) is named, not
    read as the effect. What the row reads is the long-lived against gnomAD NFE (the paper's own OR 2.36; about 5
    copies against 2.1 expected, P 0.066). It stays C, the curator's (a): unreplicated and untested, but not
    overfit, since D26.10's cases (41, 44, 48, 60) were each disowned by their authors or filters, or were off by
    orders of magnitude. Exceptional survival is `+` only if the paper's own comparison with gnomAD passes its own
    test; otherwise `0`, with both comparisons stated. Effector E4 (D31.9: a synonymous change alters no protein),
    the curator's (a). Rejected: (b), D on a seven-fold control deficit in about 8,000 alleles, which would make any
    rare-variant discovery with a sparse control count overfit.
11. **A discovery read against the reference that shows nothing there is an overfit source; the row is then tiered
    on the lead's other evidence** (D31.10 with D29.17, "an overfit line at the locus sets
    nothing"). 109 PSMF1/RSPO4: Beccacece's Calabrian controls hold about 2.5 T copies where SICS's 2.9 % expects
    23.5 (Poisson P 2e-8), and the long-lived sit at the reference (16.5 against 17.3). The suggestive Beta is the
    controls' deficit and sets nothing; no `replication_failed`, since SICS's and Timmers' flags tested that Beta,
    the curator's (a) on Q1. Q2 is then moot as asked: with the discovery set aside, Deelen's overlap with GEHA's
    Calabrians no longer makes Deelen the discovery's echo. Deelen's 90th (T, one-sided 0.001) is the lead's own
    line, and the row is C by D30.4 if it is contradicted nowhere: test Deelen's own effect against Timmers and
    SICS under D25.3. A flag on it makes the row D (D25.1, D26.8); none leaves it C, nominal, with no weight. 107
    differs: its long-lived sit above the reference, so something is left to read. Row 62 (the same sample) is
    re-read the same way at its next touch.
12. **D25.3's APOE calibration carries to Park's own-death scale**: a discovery's own APOE line, set against Park's
    rs429358 line, gives the factor for an expectation on Park's scale, a stated test like any D25.3 test (D21's
    power and heterogeneity). 118 RPLP0P2: Bae 2022's APOE ratio (0.84 against Park's 0.0129) gives power 0.78 and
    heterogeneity P 0.003, short of D21's 0.8, so no flag; C, the curator's (a). Where such a test crosses 0.8 with
    a heterogeneity under D21's cut, it is a red flag as any other. Rejected: (b), Park as a direction look only,
    which leaves a powered own-death sample untested where its calibration is the same arithmetic as Timmers'.
13. **Batch twelve's read, rows 22, 34, 107, 109, 110, 113, 116, 118, 119, 120: no tier moves; six rules.**
   - **A frequency reference is fixed before the result is seen** (D30.10 made general, after 107, 109, 116 and 120
     each had several candidates): the gnomAD population that matches the sample, on the matching assay (exomes for
     an exome study), or, where gnomAD has no matching group, the nearest 1000 Genomes panel, named before reading.
     Misfit is tested with the reference's own sampling error (about 100 people in a 1000 Genomes panel; gnomAD's is
     negligible) at D30.10's P < 0.01. Never a second reference because the first did not help (120). So: 107 on
     gnomAD exomes misfits (P 0.007) and D31.10 holds, the row stating that genomes give 0.015, near the cut. 109 on
     gnomAD NFE (4.35 %): the long-lived sit below the reference, D holds; the SICS and TSI branches are named. 116's
     Hainan controls against CHS with its error (P 0.14) fit, so the replication is read as printed: C stands, not D.
   - **116 is C on either reading** (R-TIER-4 with D22.1): with Hainan as the replication, the discovery (2.3e-7) is
     sub-genome-wide; with Hainan inside the meta (1.87e-8), the meta is an unreplicated old-against-young
     case-control, which R-TIER-2 caps at C. An exome-wide threshold (1.99e-6) is not a genome-wide call: D28.7
     accepted a paper's own call made on a genome-wide scale, not a threshold set for a fraction of the genome.
     107, 116 and 120 cite R-TIER-4 for this, not D17.3, which does not say it.
   - **D31.12 amended: a calibration from APOE alone sets no flag** (D26.3 asks both calibrations, and rows 7, 37,
     99, 101 and 108 read "a flag under APOE only, so none"). A Park test calibrated from a discovery's APOE line is
     stated, with power and heterogeneity, and flags nothing alone. 110 gains no second flag. A Park line whose
     allele sits under Park's own frequency filter is named and not read (D26.7, D29.17): 118's lifespan `0` rests
     on Bae's UK Biobank parents, and its D31.12 test is stated as resting on a filtered line.
   - **Foote factors at the lead that point both ways at nominal P give the healthspan cell `0`**, each named with
     its P (D31.4 completed; D26.6 governs a lifespan or healthspan study against an opposite, not factors of one
     model against each other). 22 (disability one-sided 0.022 for, cognition 1.5e-4 against) and 119 (F3 0.0027 and
     F4 0.0024 for, general 0.0017 against): `0`, citing this. My 119 reply cited D26.6; it is this rule.
   - **A discovery whose own APOE line is null cannot calibrate a borrowed factor** (D25.3 is study-specific,
     pmid-30642433#q91). Hsieh 2026 prints APOE ε4 OR 0.96, P 0.82 in its 90-and-over GWAS: the Timmers and Park
     tests of a Hsieh discovery are stated as approximate and set no flag (D26.3). 113 and 119 stay D on Deelen's
     same-scale lines (D26.11), the flag's cites moved there. A Hsieh row with no same-scale contradiction and
     nothing independent passing is C (R-TIER-2: 90 and over against deaths at 65 to 75 is old against young). This
     reaches 122, 123, 131, 137, 150, 152 and 156.
   - **Smaller calls.** 107: genotypes neutral (the read effect, one-sided 0.066, is not significant) and no sex
     token (five copies; D29.16, the split never tested); a study row for the gnomAD comparison (OR 2.36,
     `not_significant`). 118: `centenarian_case_control` (Bae's controls are spouses, offspring and the young, not a
     birth cohort). 120: clonal haematopoiesis is no flag (SIK3 is selected in blood for truncating changes; this is
     one inherited-looking missense base); the sentence narrows and quotes Bernstein.

## D32 — the biological-ageing markers: an unscored section of this module (the person's D4, 2026-11-15)

The person answered desk #312 with option 1, in their words: "Current pipline is vcf-based, Telomere length (counts)
are availiable thoug separate counts and are not really a reliable measurement for germline WGS. Scoring of these
depend on auxilary input like calendar age to compare against, so no fixed score can be assigned. The variants still
have a place in the module, place them". So the 18 seed loci of the biological-ageing markers (the seed's
`biological_ageing_rate` subpanel, with 23 TERC and 30 TERT: telomere length, epigenetic clocks, mtDNA copy number,
loss of Y) are curated as rows of the requirements' "Markers of biological ageing (not scored)" section: unscored,
folded by default, worded as a tendency of a measurable marker, with no good or bad colour. No fixed score is
assigned, because a marker's reading depends on input the module does not have (calendar age), and a telomere count
from germline WGS is not a reliable measurement. The curator writes them after the scored loci, in the queue's
order; how the section is carried in just-dna-format 0.8 is the module seat's to settle at export. Rejected:
option 2, a separate module later, which the person declined.

## D33 — APOE lives in this module, as one result per ε pair (the person's D2, 2026-11-15)

The person answered desk #307 with option 1 ("A: 1"). APOE (seed locus 96) is curated inside this longevity module
as the requirements' R-APOE-1 states: scored once, as the ε diplotype read from rs429358 and rs7412, one result per ε
pair, worded for longevity, stating the Alzheimer's implication plainly, and linked to the separate existing APOE
module; nearby stand-in positions are `ld_proxy_of` and not scored. In just-dna-format 0.8 the pairs are the
haplotype and diplotype tables the module seat's probe built (strict compile and the registry's validation pass).
Two limits stand, as the desk's updates said: a pair result cannot link to a study, so its evidence lives in its
written text; and the registry page lists the tables as files without showing their rows. Whether the app displays
them is unchecked (a local install, which waits on the person's word); the module seat says so at the first build
that carries them. Rejected: option 2 (APOE only in the separate module) and option 3 (option 1 with a skip
setting).

## D34 — batch thirteen's first questions: APOE's row (96) (2026-11-15)

From the curator's questions on 96, settled under the person's standing word. Each records the alternative it
rejected; 1 sets a rule's letter aside on the module's headline row, so it goes to the person in the state post.

1. **D21 amended: a powered non-replication sets no `replication_failed` when an independent study in the failing
   sample's own ancestry and phenotype class replicates the locus at genome-wide significance**, at the locus itself
   or at a proxy with r² ≥ 0.8 in that ancestry. The two samples then disagree with each other, not with the locus;
   the row gives the failure's D21 numbers (power, heterogeneity P) beside the replication that outweighs it. A
   nominal or sub-genome-wide pass does not outweigh it (rows 18 and 74 keep their flags: 18's only European pass
   is Timmers' one-sided 0.028, 74's are nominal). Applied: 96 keeps A with no flag. Hsieh's Taiwanese 90-and-over
   ε4 line (OR 0.96, P 0.82; power 0.88, heterogeneity P 0.011 against Deelen's 90th) is outweighed by Liu 2021's
   independent Chinese CLHLS longevity GWAS at rs2075650 (β −0.293, P 6.2e-10; r² 0.81 with rs429358 in CHB). Hsieh's
   95-and-over table is not a ground (a nominal miss, nested in the same cohort, read after the other two) and is
   named only. Rejected: (b) the flag and B by D21's letter and row 18's precedent, which would let one sample's
   null outweigh a genome-wide replication in its own ancestry; (c) the flag on an A row as a named exception, which
   breaks the 71/67 rule without saying when. Sweep, at next touch, reported in one message: any flagged row whose
   flag rests on a sample with an independent genome-wide pass in its own ancestry and class.
2. **Hsieh's 90-and-over APOE line is a powered null of Hsieh's sample**, which D31.13 already reads: it cannot
   calibrate a borrowed factor, and Hsieh rows rest on Deelen's same-scale lines. Item 1 reads the same line the same
   way: a real null of that sample, outweighed for APOE by Liu, saying nothing about APOE itself. Nothing in 131, 137,
   150, 152 or 156 moves beyond D31.13; their re-reads stay owed. The reply on 122 and 123 ("as long as it is
   unpowered") concerned the 95-and-over line, which stays unpowered.
3. **A pair state derived from per-allele effects stands unless the pair's own direct estimate excludes it.** The
   text says it is derived and names the direct estimate. Applied: ε2/ε4 `risk` (derived lifespan OR 0.77; AD odds
   2.23); ε2/ε2 `protective`, its derived lifespan hazard (about 0.92 from Kuo's ε2/ε3 0.96 doubled) inside Kuo's own
   ε2/ε2 interval (HR 1.06, 0.87–1.30), which the text names as null, with the triglyceride and lipid harms in
   `negatives`. Rejected: neutral for a pair whose direct estimate is null but wide, which would set a rare pair's
   state by its sample size.
4. **R-APOE-1's "all proxies `ld_proxy_of`" (and D30.14's withdrawn text) means the positions folded into APOE,
   not scored.** A position that tags ε4 carries `ld_proxy_of:rs429358`, its r² in the comment, as on every row,
   and below r² 0.8 the token says "folded into APOE", never a countable proxy (rs2075650 0.55, rs4420638 0.72,
   rs769449 0.80 in CEU). rs405509 and rs449647 tag neither ε SNP (r² 0.05 to 0.12); they are Rosoff's further mvAge
   leads in the locus, named in prose, no token, and their seed lines are covered by 96. Rejected: a token on all
   five by R-APOE-1's letter, which would claim a proxy relationship the r² denies.
5. **A valid flat line fills a cell with `0`, short of power or not; `untested` stays D31.8's (an overfit discovery
   that is the only test).** 124's lifespan is `0` on FinnGen's release line (P 0.79), said as short of a powered
   test; D30.12 bars a release line from making D or A, not from filling a cell. The curator's `untested` rejected.
6. **§4.2's coding clause reads the MANE transcript, as D31.9 read 99.** 125's insertion is a 5′ UTR change on
   PRAC2's MANE transcript; the frameshift (C34WX) on a minor isoform is named in prose and sets no E1: E4. Rejected:
   E1 PRAC2 by the isoform, which would let any variant inside a gene with many isoforms claim coding.
7. **D31.10 reaches a paper: when its rare rows' controls, pooled, misfit the fixed reference at P < 0.01, every
   rare row of that paper is read against the reference**, whatever each row's own test gave. Kolbe 2025: 120, 124
   and 125, each fitting alone, pool to 1 control copy against 8.3 expected (P 0.0024); the pool was of the rows that
   fit, so it understates the misfit (107's own controls misfit already). Read all three against gnomAD's exome
   reference (NFE as each row fixed it), as 107: each row's OR against the reference, its exceptional-survival cell
   from that reading, the printed figure named. Tiers stay C (R-TIER-4, exome-wide is not genome-wide). Kolbe rows
   to come (126 on) are read the same way. The excess of long-lived men's copies (about 24 of 35 across 107, 120,
   121, 124, 125, 126; men 27 % of the long-lived) is named on each, no token (D31.13). Rejected: (a) the per-row
   reading with the pooled figure named, which keeps an OR from controls shown thin.
8. **A carried figure is read on the fixed reference: 126 carries the derived exome read (OR 25.6), said as
   derived**, as 123. Kolbe's printed 12.16 back-solves to gnomAD's genomes frequency, not the exomes' its other
   rows match; it is named as genomes-based. Rejected: the printed figure, which would read one paper's rows on two
   references. D34.7 covers Kolbe's German controls only; a look-up whose own controls fit (120's Ashkenazi) is read
   as printed.
9. **131 is D (D31.13's Hsieh bullet with D22.3's letter).** D22.3 spares a cross-ancestry null when the locus's
   other looks lean the discovery's way, as 18's did (Timmers 0.05 to 0.14, Zenin's healthspan 0.0035). 131's do not:
   Deelen, Park and Zenin lean C's way but none reaches one-sided 0.05, and Timmers, FinnGen and Foote lean the
   other. Deelen's same-scale lines contradict the read with power 1.00 (heterogeneity P 0.011, 0.025), as at 113 and
   119. Its discovery, read against the reference (D31.10), is P 0.001, sub-genome-wide, so D26.8 reaches it too.
   Rejected: C by D22.3, which would spare any cross-ancestry null whose looks scatter around zero.

### D34, continued — batch thirteen's adversarial read (rows 96, 121 to 126, 131, 136; 2026-11-16)

Every tier holds. The calls below settle what the read found.

10. **D34.1's reason corrected, its rule kept.** Hsieh printed Liu's own SNP (rs2075650, OR 0.99, P 0.97): against
    Liu, heterogeneity P about 0.13, Hsieh's power at Liu's size about 0.5. So the two East Asian samples are *not*
    shown to disagree; Hsieh's null fails Deelen's European size, not the East Asian one, and is unpowered against
    the replication in its own ancestry. The rule stands on that reading: a powered failure against one ancestry's
    effect is outweighed by a genome-wide replication in the failing sample's ancestry when the failing sample is
    not shown to contradict that replication. **Where both report the same SNP, the row gives their heterogeneity P
    and the failing sample's power at the replication's size**; were it powered and heterogeneous there, the flag
    would stand. Liu's genome-wide P is its meta-analysis's (each set alone 6.8e-7, 7.3e-5), which counts; say so.
    The r² that carries it clears 0.8 narrowly (CHB 0.807, CHS 0.83; pooled EAS 0.68): cite both panels and the
    margin.
11. **A pair's figures derive from each version against ε3, solved jointly, never from one SNP's per-allele effect
    whose reference group mixes versions.** rs7412's T is compared against C carriers, ε4 included, so it overstates
    ε2 against ε3. 96 rederives: ε2 against ε3 about 1.19 (90th) and 1.34 (99th), about +0.44 years a copy; ε2/ε2
    about 1.41, ε2/ε4 about 0.72 (D34.3's 0.77 and 0.92 were on the old derivation; the states stand, ε2/ε4 more
    plainly risk). Every derived pair figure says so, ε2/ε3's included, and the frequencies say they are gnomAD NFE
    under Hardy–Weinberg. The D34.3 check uses the same derivation as the text.
12. **One token per relationship.** Identical `ld_proxy_of:rs429358` tokens collapse into one, the positions and r²
    in its comment, as rows 6, 57 and 80 do (D34.4 in form).
13. **A D row's later-look cells are filled as any row's**: D28.10 bars only the discovery from giving `+`.
    122's lifespan is `−` (FinnGen R11, T fewer deaths, one-sided 0.0045 against TTC; D34.5, a release line fills a
    cell); 131's healthspan is `−` (Foote factor 2, C frailer, P 0.017; D31.4, as 119). 131's D rests on D34.9's
    reason (the looks split, Foote nominally against), never on row 18's figures as a threshold.
14. **A selected rare hit's reference read is still inflated**: Kolbe chose its hits from about 98,000 rare variants,
    so a reference OR carries winner's curse uncorrected; each Kolbe row says so. 121 carries the derived exome read
    (OR about 1.12, P 0.43), naming the printed 1.18 as genomes-based (likely, a v4.0/v4.1 gap not ruled out), and
    D34.8's "its other rows match the exomes" reads "107, 120, 124 and 125". 107 and 121 name the men's share (24 of
    35), as D34.7 asks.
15. **136:** D27.2's mean factor divides; done so, Timmers flags under both calibrations and still adds nothing, being
    not independent of the validation; say that, not D25.3. The validation study carries `age_of: parent` (D25.8).

## D35 — batch fourteen's questions: 138, 140, 147 (2026-11-16)

From the curator's questions on 138, 140 and 147, settled under the person's standing word, each with the
alternative it rejected. No tier moves.

1. **D25.1's sparing pass is a printed study's, never a release line's.** A curator-read FinnGen release line fills
   a cell (D34.5, D34.13) but replicates nothing (D29.1, D30.12), so it neither lifts a row nor spares one from D.
   147 stays D, with lifespan `+` on FinnGen R11 alone (one-sided 0.012). 138's FinnGen look-up is printed in Park
   2025's own article and is outside UK Biobank, so it is an independent scoring-class pass: it would keep 138 off
   D even under a flag. The two rows agree. Rejected: counting 147's release line as D25.1's pass, which would let
   a database value nothing checks decide a tier.
2. **138 keeps `sex_specific:m`** (D29.16: the test of the difference, Park's men against women, P 1.4e-4). A second
   sample's difference removes the token only when it is on a shown scale and excludes the discovery's difference
   (D34.10's habit). Pilling's fathers against mothers (P 0.27) is a contrast of parents' sexes on the per-parent
   scale, not Park's own-survival scale, and no source converts the one to the other, so it cannot exclude it. Say
   so beside 0.27. FinnGen's both-sexes pass is consistent with a men's effect. Rejected: (b), prose only.
3. **138's Deelen line is unknown, no token** (D26.3): a ratio taken from APOE alone, with no mean factor on Park's
   scale, is one calibration, not two. The curator's default.
4. **`mech:` is open (§4.2), so `mech:lung` stands.** 63's `mech:t2d` becomes `mech:diabetes`, the value six rows
   already carry, at its next touch, unless its prose shows a type-2-only reading the module needs.
5. **140's lifespan is `0`**, on Park's whole cohort (one-sided 0.059; D28.2, D28.3, D34.5). The discovery is not
   sex-specific, and the women's line (P 0.0011, unpowered, power 0.19) is a stratum picked after the fact. It is
   named in prose with the sexes' difference (P 0.018), and no token. Rejected: (b), `−` on the women's stratum.
6. **The UK Biobank deposits' low frequencies at Kolbe's variants are read as imputation under-calling, pending one
   check, and named on every Kolbe row a deposit holds.**
   - 140's T is 0.18 % in Park's and Pilling's deposits against 0.32 % in gnomAD's exomes, and 121's is 0.15 % against 0.29 %.
   - Kolbe's own note (q12) says gnomAD's NFE is mostly British. If the release the rows read (through Ensembl 116) is gnomAD v4, its NFE exomes are mostly UK Biobank's own sequenced exomes.
   - Then the gap is imputed against sequenced calls in largely the same people, which is under-calling, not a lower true frequency.
   - On that reading D34.7's premise stands, and the deposits' lines at these variants are weak looks, named as such.

   The curator checks two things and quotes them:
   - which gnomAD release and NFE composition the Ensembl note reads;
   - whether the deposits print an imputation-quality value at these variants.

   The finding goes on 121 as well as 140, and on any other Kolbe row a deposit holds. If the release is not mostly UK Biobank, the question returns to the lead. Rejected:
   - (a) as written, which named the doubt on 140 and left 121 untouched;
   - a sweep of every Kolbe row's deposit, wider than the rows the deposits hold.

## D36 — the seed's X rows and the brain-age loci (2026-11-16)

From the curator's questions on 111, 139 and 146 and on the queue, settled under the person's standing word, each
with the alternative it rejected.

1. **Hsieh's Table 4 validation ORs that cross 1 for 111, 139 and 146 are read as direction unknown, named, no
   token.** Each printed figure is close to the reciprocal of what the discovery implies (0.31 against 3.055, 0.55
   against 1.963, 2.25 against 0.554). The text says every replicated locus kept its direction, and Table 4's other
   lines do. The counted allele is not printed, so a coding flip is the likelier reading, but it is not shown. The
   validation is not independent anyway (D19.1), so reading it either way sets no tier. Rejected: (b), a same-design
   reversal turning 111 and 139 to D, which lets a sample that cannot confirm its discovery overturn it; (c), a note
   on the seed's X, since the seed is a starting list that carries no claim the rows rely on.
2. **146 is D, as 131 (D34.9, D22.3).** Foote's factor 5 at two-sided 0.0502 leans A's way, but four sister factors
   lean the other way, and Timmers, Pilling and Park lean A's way short of one-sided 0.05. The looks scatter, so
   D22.3's sparing, which needs the looks to lean the discovery's way, does not apply. Rejected: (b), C spared on
   one borderline factor of six.
3. **D32 reaches the seed's three brain-age loci (115 KLF3, 129 KANSL1, 142 MAPT).**
   - What they are: Jawinski 2025's brain-age-gap loci. The design lists brain age with the clocks, telomere length, mtDNA copy number and loss of Y as biomarker loci, reported as tendencies and never summed into lifespan (docs/longevitymap_v2/evidence/D_healthspan_synthesis.md, implication 1).
   - Why D32 fits: its reason holds for them too. The gap is read against calendar age, which the module does not have.
   - What follows: they are rows of the unscored markers section, curated with the markers after the scored loci.
   - This extends the person's D32 beyond the subpanel it named, so it goes to them in the state post for veto.

   Rejected:
   - (b) scored rows resting on borrowed lifespan look-ups, against the design's "never summed";
   - (c) dropping them, which loses seed loci the design places.

## D37 — batch fourteen's read, rows 111, 138 to 156; the markers' pattern (2026-11-16)

Three adversarial reads of 111, 138, 139, 140, 146, 147, 148, 150, 151, 152, 154, 155 and 156. No tier moves. Settled
under the person's standing word, each with the alternative it rejected.

1. **An allele-frequency comparison reads Fisher's exact test on both samples' counts.** The reference's own count is
   used as printed, so its sampling error is always counted. D31.13's "gnomAD's is negligible" is withdrawn: at gnomAD
   EAS it is not, and ignoring it would make 150's long-lived nominal (0.046 against 0.12). A normal approximation may
   stand beside the exact P, never in its place. This settles the two variance forms the rows used (150 and 152
   against 123 and 156). The rows restate their P values at their next touch, and say so where a call moves.
2. **A Han Chinese sample keeps the reference its row fixed first; the Hsieh rows read gnomAD EAS** (D31.13). CHS and
   1000 Genomes EAS are named branches on each Hsieh row, with each branch's call stated. 116's CHS stays, as fixed
   for Hainan before its result. Rejected: moving every Hsieh row to CHS now, which would move 150 to C and 123 to D
   after both results are known, the choice D31.13 bars. 150's D is fragile (Fisher one-sided 0.054 to 0.065 across the printed
   frequency's rounding, by D37.1; a normal test gives 0.048 at the low end), and the row says so.
3. **A sex stratum of a discovery that is not sex-specific is not D25.1's independent pass** (D35.5 carried over).
   154 stays D. Park's men (one-sided 0.0045, 0.013 corrected for three files, power 0.73) are named. 130's pass was
   Park's whole cohort, so the two agree. Rejected: (b), C with `replication_failed` on a picked stratum.
4. **Foote fills the healthspan cell at nominal P in its direction** (D31.4, D34.13). 146's healthspan is `+` (factor 5,
   one-sided 0.025; the other factors flat, so D31.13's "both ways at nominal P" is not met). 155's is `+`: D27.4 sets a
   `+` aside only for a genome-wide opposite, and Foote's factor 5 at 0.014 is not one. 97 is re-read on this rule at
   its next touch.
5. **146's D rests on D22.3's own words**: Deelen's European look-up at the variant is flat (P 0.29, 0.37), so the
   cross-ancestry null is not spared. "The looks scatter, as 131" is replaced, since the scoring-class looks all lean
   A's way, weakly. The inflated SE (1.47 times) is named.
6. **147's mean factor at Deelen's 99th percentile is Timmers' 0.4175 times the 99th's APOE factor, as row 34 and D31.4
   read it.** D26.3 at 47 refused a mean for a phenotype with no Timmers factor at all, which is not this case. 147 stays D.
7. **D35.1's reason restated, its outcome kept.** A FinnGen line now cached is still a database release, not an
   article's analysis: D12 is the ground. A deposit printed with an article (Park's at 130) is the article's.
8. **148 keeps R-TIER-2's cap, and its printed P is read as printed** (D17.3, D29.5). The derived count bound (no
   allele count the printed MAF allows reaches −log10 P 8.3) is named as derived, with the anchor split into the
   printed P and the gnomAD read (OR 1.84, P 0.041). Rejected: setting the printed P aside on a derived bound.
9. **151's supplement is reachable** (Europe PMC's supplementaryFiles for the preprint). The curator caches and quotes
   it. Table 2's genome-wide meta (P 3.48e-8) is adjusted and heritability-weighted, while the crude arms are flat
   (0.32, 0.066). The row names that, R-TIER-2's confounding made visible, and stays C.
10. **155's Deelen line against Hoque's healthy-ageing discovery** needs a conversion no source prints, so it sets no
    flag (D26.3), and the row says so.
11. **The seed's X rows (111, 139, 146) say "tiered from the seed's X"**, one wording for all three.
12. **The markers' rows (D32) are tiered by §4.1 on the marker's own GWAS evidence, the marker in place of lifespan.**
    Every genotype is neutral, each conclusion is a tendency of the marker with no colour, and `trait_efo_id` is the
    marker's. The outcome cells come from the usual lifespan look-ups, unscored. Each row says its tier grades the
    marker association, not longevity. The curator's default (a), with 23 TERC as the pattern, and no D14 fold for
    TERT's conditionally independent signals. Rejected: (b), tiering by the lifespan evidence, which tells the reader
    nothing about the marker; (c), a fixed tier for the section.
13. **Export:** a `nominal` study whose direction is unknown, or a derived reference read, is not written as "p < 0.05
    in the discovery's direction" (the lead fixes `export.py`).

## D38 — batch fifteen's read: 117, 127, 159 and the markers 23, 30, 105, 106, 112, 114 (2026-11-16)

Three adversarial reads. Settled under the person's standing word, each with the alternative it rejected. Tiers
that move: 106 A to B, 112 C to B, 23 B to A once its line is quoted.

1. **106 LONP1 is B, by §4.1's "replication with a much smaller effect".** Koller's effect is 0.58 times
   Longchamps' (heterogeneity P 0.034, power 1.00), and Zaidi 2023's is 0.39 times (P 1.4e-4). Both pass on the
   same side, so the heterogeneity is the smaller-effect clause, not a failure: no `replication_failed`. TFAM's lines
   in the same two tables do not shrink, so the platform does not explain it. Rejected: keeping A.
2. **Koller's equivalence test shows nothing about effect size** (a 0.5 SD margin that 113 of 115 SNPs pass). 106,
   114 and the note on pmid-38267512 drop that claim, and name Longchamps 2022 (UK Biobank plus CHARGE) as Koller's
   comparison, not UK Biobank alone.
3. **114 TFAM keeps A**, with Zaidi 2023 added as a second independent replication (P 1.14e-5, A −0.0389), and
   Longchamps' TFAM P given as Koller's Table S11 prints it (4.4e-89; 1e-55 is Chong's).
4. **A P back-solved from the article's own printed interval is the article's figure, marked derived**: D12 asks an
   article, not a database, and this is arithmetic on an article's numbers. 112 IBA57 is B: Lin's abstract's 95 %
   CI (1.0748 to 2.1138) gives P 1.8e-9, agreeing with the Catalog's 2e-9. Name the sample size, the subset method
   and the winner's curse. Rejected: C until the PDF is read. Under C, D28.5 would also have asked C4/E4.
5. **§4.1's tag clause reads the credible set the row's causal level cites.** A lead inside a 95 % set (C1 to C3)
   is not "a tag outside the credible set". 23 TERC's lead is in Codd's set (C2, PIP 0.115). Codd 2021 (UK Biobank,
   472,174, outside Codd 2013's ENGAGE samples) prints its allele at rs2293607 (r² 1.00), same side, P < 1e-314.
   That is an independent genome-wide replication, so 23 is A. This holds once the curator caches and quotes that
   line and states D21's test (heterogeneity and power against Codd 2013). Taub stays cited on the tier. Rejected:
   B on the absence of rs10936599 from Codd 2021's printed set, an absence that may be a site never analysed.
6. **A marker row's outcome cells read two-sided at 0.05, the side named.** D26.2 reads a cell one-sided in the
   discovery's direction, and a marker row has no discovery direction for longevity (its direction is `unknown`,
   D37.12). 23's lifespan becomes `0` (Timmers two-sided 0.057). 30's `−` stands on FinnGen. A study's
   `stat_significance` follows its own printed P (D26.13).
7. **One genotype wording for every marker row** (D32): the conclusion names the marker tendency and says it is
   not scored because the marker's reading depends on calendar age, which the module does not have. It never gives
   lifespan evidence as the reason.
8. **D16's co-occurring lifespan study is not met by a sex stratum picked after the fact** (D35.5 and D37.3 carried
   over). 159 stays C: Pilling's mothers (one-sided 0.029) are named and not counted. Rejected: (b), B on that stratum.
9. **159's corrections**: A lowers complement C4 (the Catalog's "unit decrease"), so the stated direction is
   reversed; `trait_efo_id` EFO_0009762 (D17.4, as row 98). It is separate from 103 (r² 0.15 to 0.20, D′ about 1,
   each its own peak); Zenin's agreement is 103's echo by LD (expected z 2.6 to 3.0, seen 3.14), said so. The r² is
   cached and quoted.
10. **117 is read from Broer's own Table 3** (PMC4296168: C, 0.75, OR 1.24), which confirms the Catalog's allele.
    An allele from a Catalog record alone would have left the flag unknown (D12). Broer's own flat look-ups (NECS,
    LLFS, EU_longevity) are added. The half-effect test keeps the discovery's SE (heterogeneity P 0.0015 and
    0.0023): the flag holds, and the row restates those numbers.
11. **127 stays D**: §4.1's preprint clause caps a finding and never lifts one. Its mechanism is `general_ageing`
    (D25.7, as 120, 124, 126), since the cGAS finding is a cell assay. Exceptional survival is `untested` because the
    comparison was selected by the authors' filter (the methods' sentence quoted, not q6). Both centenarian counts
    (602 and 643) are named.
12. **30 TERT keeps B**, with these fixes:
    - the r² read as 0.46 to 0.49 to 132, 133 and 153;
    - "separate signals" said as not shown, since no source tests them conditionally;
    - "rows of their own" said as to come;
    - Liu 2014 named as a Han Chinese replication on the same side;
    - `eur_only_evidence` dropped.

    When 132 is opened, it is first checked as a fold into 30: McCartney's IEAA lead at TERT is rs2736100 itself.
13. **105 NHLRC1 keeps B**, with these fixes:
    - effector E3, since TPMT's L2G of 0.555 is a rival (D24);
    - McCartney's European sample, 34,461 (GCST90014290);
    - Lu is not independent: it shares five of its eight cohorts with McCartney (D19.1);
    - Lu's SE does not reproduce its P, said so;
    - the effect is relative to people without T, not to calendar age.

## D39 — batch sixteen's questions (2026-11-16)

Settled under the person's standing word, each with the alternative it rejected.

1. **160 STN1 is A: §4.1's "replication with a much smaller effect" compares the replication with the discovery, and
   at 160 the replication is the larger.** The row is tiered from the seed's study (D37.11), Li 2020 (no UK Biobank):
   T +0.064 SD, P 5e-19. Codd 2021's UK Biobank sentinel is that study's independent genome-wide replication, same
   allele and side, marginal +0.081, P 2.6e-167. The heterogeneity (Li 0.79 times Codd, P 0.026) runs the other way
   from the clause: a discovery smaller than its replication is no shrinkage, and gives no winner's-curse reason to
   doubt the locus. 37 (0.49 times, D21.13) and 106 (0.58 and 0.39 times, D38.1) each had the replication the
   smaller, and 35 called two thirds "not much smaller" at heterogeneity P 0.094; none is moved. Rejected: (a) B by
   the heterogeneity test alone, which reads the clause without its direction; (b) A against Codd's joint estimate,
   since like for like is marginal; (c) a ratio bound between 0.58 and 0.79, a rule fitted to one case. The row
   prints both estimates and the heterogeneity P, and says which study it tiers from.
2. **129 KANSL1 and 142 MAPT fold into one row, 129, carrying rs4327091, with `also_loci: [142]`** (D14). Both
   seed ids lead Jawinski 2025's locus 49 (the 17q21.31 inversion), and Open Targets' credible set for the combined
   brain-age analysis is led by rs4327091 and holds rs2260227. D14 files a fold under its lowest seed id, and the
   check enforces it; that rule stands, so the row is 129's even though its variant is 142's seed id. rs2260227 is
   named as 129's seed id inside that set, with its own look-ups (Deelen, Park, FinnGen) beside rs4327091's.
   Rejected: filing it as 142 (this decision's first wording, 3aabeb3), which broke D14 for one case; rs2260227
   with rs4327091's look-ups as an unmeasured proxy, since the deposits hold the combined lead and Ensembl gives no
   r² for rs2260227. The effector stays open across the inversion (MAPT, KANSL1 and their neighbours), as the
   curator's evidence decides.
3. **117 GRIK2 loses `replication_failed` and goes D to C until Broer's Table 3 is quoted.** D38.10 read the allele
   from Table 3, but the table still cannot be cached (Europe PMC 500, the publisher 403, the plugin's text the
   abstract only), and a reading no note quotes cannot carry a claim. That leaves the allele on the Catalog's record
   alone, and D38.10's own fallback then holds: the flag's direction is unknown (D12), so no flag, and the tier is
   the sub-genome-wide discovery's C. The row says the flag is unknown, not absent, names Table 3 as the one source that
   settles it, and keeps the look-ups' numbers. Once a session quotes Table 3's line (a browser copy is enough), the
   flag and D come back with no further decision. Rejected: keeping D on the unquoted reading, which is a claim the
   corpus cannot check.
4. **A marker row is tiered on the marker's whole genome-wide record (D37.12), not on the seed's study alone; the
   smaller-effect clause compares a replication with the earliest genome-wide report it replicates.** D39.1 cited
   D37.11 for "tiered from the seed's study", which says only how the seed's X rows are worded; its ground is this
   one, and 160 stays A (Li 2020 precedes Codd 2021). 145 TSC22D2 is A from Thompson 2019 (205,011 UK Biobank men,
   P 6.6e-112), replicated independently in 23andMe and Biobank Japan; the seed's Wright 2017 (under 100k, its men
   inside Thompson's, a continuous mLRR-Y measure not comparable with Thompson's odds ratio) is printed as the
   seed's study. Rejected: B from Wright alone, which would grade the marker on its weakest report.
5. **A trait only one sex can have carries no `sex_specific` token** (145, loss of Y). The token says an effect
   differs between the sexes, which rests on a test of the difference (D29.16); a trait defined in one sex admits
   no such test. The row says in prose that the sample and the trait are men only. Rejected: `sex_specific:m`,
   which would read as a tested contrast.
6. **D39.3 is withdrawn: 117 GRIK2 goes back to D with `replication_failed`.** Its premise was wrong. The allele
   does not rest on the GWAS Catalog alone: two articles already cached print Broer's line, Deelen 2019's
   Supplementary Data 1 (rs1416280, effect allele C, OR 1.24, P 5.09e-8; the sheet 43 already quotes, its
   allele tied to C by Deelen's own OR 1.0319, pmid-31413261#q323) and Zenin 2019's Supplementary Data 15 (C, 1.24,
   5.1e-8). Each is an article's own table, so D12 is met. Broer's Table 3 also answered from PMC's per-table page
   on 2026-11-16 (C, 0.75, OR 1.24); the curator caches and quotes it if `loci fetch-supp` takes it, and the row
   does not wait on it. The flag's numbers reproduce (heterogeneity P 2.5e-8 and 1e-8, power 1.00; 0.0015 and
   0.0023 at half the effect). Rejected: keeping C, which rested on a search that missed the cache.

Batch sixteen's three adversarial reads (128, 132, 133, 141, 143, 144, 145, 149, 153, 160, 161, with 117), settled
under the person's standing word.

7. **D39.1 and D39.4's second half are withdrawn. §4.1's "replication with a much smaller effect" compares the pair
   that earns A: the genome-wide study of 100k or more, and its independent replication.** A's criteria name that
   pair, and 37, 106 and 35 were read on it. The replication is the smaller when its effect is below the anchor's
   at heterogeneity P < 0.05 with power (D21.13, D38.1), whichever was published first. Rejected: D39.1's
   discovery-first direction, and D39.4's "earliest genome-wide report", which needed a patch at each row it met:
   at 160 its reference was a Catalog line whose sample no note reads (D12); at 143 it gave 0.73 times at P 0.031,
   which only a ratio bound could settle, the bound D39.1 rejected as fitted to one case. D39.4's first half (a
   marker row is tiered on the marker's whole genome-wide record) and D39.5 stand.
   - **160 STN1 is B**: Codd 2021 (472,174) is the anchor and Li 2020 (78,592) its replication, 0.79 times,
     heterogeneity P 0.026, power 1.00. This reverses the lead's reply of 2026-11-16 and is the curator's default (a).
   - 133, 143, 144 and 153 keep A on the heterogeneity P they print (0.16, 0.53, 0.64, 0.53).
   - **145 and 23 are unknown until computed**: 145 Thompson against 23andMe and Biobank Japan in one unit, 23
     Codd 2021 against Codd 2013 (D38.5 already asks it). Each keeps A only if the test does not fire.
   - Rows citing D39.1 or D39.4 for the clause (145, 160) cite this item instead.
8. **The C and E levels keep D38.5: the set the row's causal level cites, the article's own or Open Targets'.**
   Rejected: Open Targets' sets only, which would take 143 to C3. §4.2 names no single source, and no tier rests on it.
9. **A finding read live (Ensembl REST, Open Targets, a fresh download) moves a cell or a code only once cached and
   quoted** (D12). That covers 132's LD to 133 and 153, 145's proxies, and the colocalisations behind 128 E1 and
   149 E2. LD is read in the pinned Ensembl release where it holds the variant.
10. **145 drops `mech:cancer`.** Its MPN set is an MTAG run that borrows loss-of-Y samples, so it echoes the row's own
   signal. Its CHIP set prints no P at the variant, and CHIP is not cancer. The prose names both sets. Rejected:
   keeping the token on a route no independent quote shows.
11. **Corrections, by row:**
   - **128 and 149** (each set to `untested`):
     - lifespan is `untested`, because the allele is under Park's own 0.1 % filter (0.022 % and 0.024 %; D31.13,
       D26.7), so the line is named but not read. All three of 149's cells are then `untested`.
     - Their genotype wording reads relative to non-carriers of the same age (D38.13).
     - `ancestry_specific:afr` stays, as in established use. The prose says it reflects the allele's near-absence
       in Europeans, not a tested difference.
   - **161:**
     - "one large study";
     - name McCartney's Table S12 colocalisation at the DNTT CpGs (cg19935065, H4 0.9975) as a measurement route,
       as 128 names its smoking CpG.
   - **132:**
     - the European stage is N 8,393;
     - "non-Europeans agreeing" is quoted or dropped;
     - its two filled cells are said to be consistent with 133's signal through LD, once that LD is quoted (item 9);
     - name rs2853677 (PIP 0.31) in McCartney's IEAA set.
   - **133:** D21's power is Codd's at Li's effect.
   - **160:**
     - name Li's statement that STN1 had no nominal support in Dorajoo's Chinese sample, the test unknown;
     - Codd's STN1 colocalisation belongs to rs10748858, not this sentinel.
   - **145:**
     - print the derived heterogeneity P against Wright (0.002 to 0.026, the replication the larger), drop "where
       the units match";
     - cite D29.16 and D39.5 for the sex reasoning, not D16, and name Park's men's stratum (P 0.053);
     - "about a fifth" (risk ratio about 1.18);
     - read healthspan at a quoted proxy (item 9).
   - **141:** quote Gupta's "inverse rank normalized" sentence for the SD unit.
   - **143:** "about a seventeenth".
   - **144:** name the blood-cell sets.
   - **117:** the APOE factor limit is about 19, not 17.

Rows 115 KLF3 and 129 KANSL1 (with 142), read on their own after the marker queue closed.

12. **D39.8 is corrected: the C level reads Open Targets' credible set, the source §4.2's axis table names.** D39.8
   said §4.2 names no single source; its table names "Open Targets credible set". The row's C level is read there for
   the row's own phenotype, and the article's own fine-mapping is named in prose. Where Open Targets holds no set for
   that phenotype, the article's own sets are read, at the level most of its methods support, ties going to the lower.
   D38.5's tag clause reads the set the C level cites, so it follows. The curator sweeps every row's C level; no tier
   is expected to move, since a lead inside an article's set is rarely outside Open Targets', and any that moves is
   reported and read. Moves known now: 143 to C3 (0.054, 0.050), 115 to C2 (0.36; SBayesRC's 1.00 is one method of
   three, SusieR and FINEMAP about 0.33), 160 re-read. Rejected: the article's set when it reads more favourably,
   which let one method of several set a C1.
13. **115 and 129, by row:**
   - **115:**
     - exceptional survival `+` from Pilling's top-10 % both-parents line (pmid-29227965#q257, A +0.0042, P 0.043; as
       68 and 90 file it, D31.8);
     - lifespan stays `+`, resting on FinnGen alone (P 0.046);
     - E3 says colocalisations were not read.
   - **129:**
     - the PIP it gives rs4327091 (0.0002) is rs2260227's; read rs4327091's own in Open Targets (item 12);
       Jawinski's SusieR and FINEMAP give 0.0067 and 0.0068;
     - Jawinski's Table B16 prints 0.979 between the two seed ids: quote it with its column's legend (r or r²) or
       say it is unread, and drop "no r² is printed";
     - Pilling's top-10 % line moves to exceptional survival;
     - `gene: MAPT` is called the host gene, not an effector call;
     - the clause putting A on the inverted haplotype (H2) is quoted from a source or dropped;
     - healthspan may go `+` on Foote's factor 2 at r² 1.00 proxies (rs62057143, rs4341787; A less frail, P 2.8e-5),
       once the proxies' LD (Ensembl 116) and the line are cached and quoted (D39.9).
   - **Both:** the heterogeneity P values quoted (0.27, 0.089, 0.11) are said to be whatever the table's legend says
     they compare. They appear to compare the two replication cohorts, and discovery against replication recomputes
     to 0.47, 0.55 and 0.35 (derived). No tier moves.
   - **D39.2 holds**: each id is in the other's credible set, the frequencies match (0.2171, 0.2178), the lifespan
     lines agree, and A raising brain age while going with longer life is no coding flip (every deposit checked
     against its own sign).
   - **D39.7 cannot fire**: no brain-age study reaches 100k, so both rows stay B.
   - **D38.7's marker wording stays for brain age.** Read relative to non-carriers of the same age (D38.13), it is
     accurate for a gap that already subtracts calendar age. Rejected: a separate brain-age wording.

The candidate rows (D25.6), once the seed list was done.

14. **A second, independent signal at a seed locus is its own row, under the next free id above the seed's (162
   on), naming the seed locus in `second_signal_of`.** D25.6 calls each a candidate row, so each gets its own tier,
   cells and codes; FORMATS already gave a locus with no seed entry the next free id above the seed's. The check
   refuses a seed row that names one, a named locus outside the seed, and a second signal under an id in the seed's
   range. Independence is shown by a conditional or joint analysis, or by the signals' own credible sets, quoted; a
   candidate that is a tag of the seed's lead folds into that row's prose instead. The seven candidates in the
   scout's queue (28, 25 twice, 37, 52, 53, 82, 99) go in that order, batched and read as before. Rejected: (b) a
   second variant inside the seed's row, one tier over two signals of different strength; (c) prose only, which
   never scores them.
15. **162 (rs13141210, second signal at 28): independence counts as shown, and the tier reads the conditional
   estimate in the coupling the phase gives.** No article prints a conditional analysis. Rosoff's sets and Open
   Targets' mvAge set are disjoint from 28's lead and its 54 proxies, and a derived conditional (z 5.67 and 5.62, r²
   0.095) leaves rs13141210 at z 4.1 or 7.8, depending on r's sign. It survives in either coupling, so it is no tag
   of 28's lead (the curator's (a), the derivation labelled). It is genome-wide on its own only if r's sign gives
   7.8. The curator quotes the phase from a phased reference (1000 Genomes EUR haplotypes; LDlink's LDpair names the
   coupled alleles). If 7.8, B stands. If 4.1 (P 3.5e-5), the independent part is sub-genome-wide and not suggestive:
   162 is C at most, with the marginal P stated (R-TIER-4). Until the phase is quoted, the lower reading holds.
   Rejected: (b) folding a signal that survives conditioning in both couplings into prose; B on the marginal alone,
   which grades the part 28 already holds.
16. **Timmers 2022's aging-GIP1 is a shared input with mvAge, not a second scan** (the curator's (a)). Both pool
   UK Biobank-based healthspan, lifespan and longevity GWASs, so it is named, not counted (D19.1).
17. **165 (rs3131621, second signal at 37): a published meta-analysis that holds the replication may anchor the
   conditional, and then the replication is spent.** Pilling's UK Biobank fathers alone give a derived conditional
   of z 5.39 (P 7e-8), short of genome-wide. Wright 2019's AncestryDNA–UK Biobank meta is published and genome-wide at
   the marginal (8.9e-9), and D20 and D28.7 already let such a meta anchor a row ("if a published meta-analysis
   reaches 5e-8 at the locus, it is B on that"); D39.15 already reads a derived conditional. So 165 is B if the
   conditional of that meta, derived as at 162 from the phased r and 37's lead's own effect in the same meta's two
   arms, both quoted, stays at P < 5e-8; else C. AncestryDNA then sits inside the anchor and is not also a
   replication, so B is "a single unreplicated study", never A, and the row says so. The curator's (b) in outcome,
   not in its reading: (b) counted AncestryDNA twice. Rejected: (a) the discovery alone, which ignores a published
   genome-wide meta that D28.7 counts; a meta of our own over the arms, which no source prints (D28.7).
18. **Second signals and seed leads that share LD are conditioned stepwise, by strength in each sample (D30.18), never
   both ways.** In each study, the stronger line is read at its marginal and the weaker one conditioned on it.
   - **168 rs11780471 (at 53) stays C, as filed.** 53's lead is the stronger line in every sample the row reads.
     Conditioned on it, rs11780471 keeps nominal, one-way and uncontradicted support (z 3.39 in Wright's fathers'
     meta, 2.87 in Timmers, 1.78 in Pilling). Its own Open Targets sets are disjoint from the lead's, so it is no
     tag. That is D30.4's C, not D, since nothing contradicts it. The curator's (a). Rejected: (b), D, which would show
     consistent nominal support as negative evidence; (c) folding, which D39.14 keeps for a tag.
   - **53 stays B.** Its lead is the stronger line, so it is read at its marginal, and the reverse conditional (6.20 to
     4.40) is named in prose, as done. The curator's (a). Rejected: (b), reading D39.15 in reverse. That would
     condition a stronger signal on a weaker one, which COJO's logic does not do, and would grade 53 down for a signal
     it already outranks.
   - **82 and 169 (rs4784227).** In Zenin's healthspan, rs4784227 is the stronger line (z 5.69 against the lead's 4.79).
     So there it is read at its marginal, and 82's lead is the conditioned one (1.86, already in 82's prose). 82's
     tier stands, since its anchor is read at the paper's own P (D17.3, D30.2). 169 is tiered on whatever study gives
     it the stronger line, read at its marginal: B, if that study is quoted genome-wide at P < 5e-8 for a §4.1
     phenotype, as a single unreplicated study unless a sample outside UK Biobank passes. In a study where 82's lead
     is the stronger line (Timmers, Pilling), rs4784227 is conditioned on the lead, as there. Its cells read each
     study the same way.
19. **82's healthspan cell stays + only if a healthspan line of its own survives conditioning on rs4784227.** In
   Zenin, 82's lead is the weaker line (D39.18) and is flat once conditioned (P 0.06), so Zenin gives it nothing.
   Timmers 2020's MANOVA is 82's anchor and is read at its own P for the tier (D17.3, D30.2). A cell, though, is a
   co-occurring reading, and one healthspan signal is never scored for two rows (D30.2's rejection). So the cell is +
   if Timmers' healthspan line at the lead, conditioned on rs4784227 with the phase quoted and both errors (D39.15),
   stays at one-sided P < 0.05. The reviewer's approximation gave about 0.002. Otherwise the cell is 0. Prose names
   both either way. The curator's (a) in outcome while that holds. Rejected: (a) on D17.3 alone, which reads an
   anchor's rule into a cell; (b) on Zenin alone, which ignores Timmers.

## D40 — batch seventeen's read: the second signals 162 to 169, with 28, 53 and 82 (2026-11-16)

From the lead's three adversarial reads of rows 162 to 169 and the seed rows they touch, and the curator's pending
questions. Settled under the person's standing word (pacing off; the person is present and was told).

1. **169 CASC16-TOX3 is C, not B. D39.18's B branch for 169 is withdrawn.** A genome-wide healthspan line scores
   only with a co-occurring lifespan study at one-sided P < 0.05, same allele (§4.5, D16), and that study must be the
   locus's own signal, surviving conditioning on the stronger lifespan lines (D17.1, D30.2). Conditioned on 82's
   lead, every lifespan line 169 reads is flat (one-sided 0.12 to 0.45), and Zenin's own parents'-death column misses
   even before conditioning (0.0515). This is 103's case. D39.18 skipped §4.5's gate; the lead's error. Zenin's
   3.02e-8 is the paper's own P after its genomic control (q111), and it is named. The genotype states follow §6.2:
   C/C, the commonest, is `neutral`, with C/T and T/T `risk`, and the row carries `PROTECT:ABSENCE_OF_RISK` for breast
   cancer, as 66 does.
2. **D39.19 is corrected: Zenin and Timmers 2020's healthspan column are one test, and 82's healthspan `+` holds.**
   Timmers' column prints Zenin's data (q32). Conditioned on rs4784227, the lead keeps z 1.74 to 1.88 across every
   reading of the prints (one-sided 0.030 to 0.041). The file's digits govern. The 1.62 reading mixed a rounded lead
   with an unrounded rs4784227 and matches no print. "Zenin gives it nothing (P 0.06)" read a two-sided P, against
   D26.2; withdrawn. No signal is scored twice, since the residual after 169's marginal is 82's own. Row 82 owes:
   - the stale sentence "its Z (4.79) is above ... (3.28), so the + is the lead's own" deleted, as against D39.18;
   - the conditional's inputs cited in the cell (q114 or q193; the phase, q622, q1208, q1209);
   - the 1.62 alternative dropped.
3. **D39.18's ranking needs a stronger line the data can tell apart.** Where two lines' z differ by less than one
   standard error of their difference, the study ranks neither. Then the seed row keeps the locus's marginal, and
   the second signal is read conditioned on it (D39.15), so one signal is graded once.
   - **162 stays C and 28 stays B.** In Rosoff's mvAge the two are 5.67 against 5.62, a gap of 0.05 against a
     standard error near 1.2. Each conditioned on the other is about 4.2. The curator's proposal (162 B) is rejected.
     So is its corollary of 28 to C: a tier swap on noise, and 162's Timmers line was never read against D30.2.
   - **53 and 168 keep their tiers.** In FinnGen 168's line is 2.56 against the lead's 2.27, a tie under this item, so
     the order does not reverse there. The rows name both numbers. 168's FinnGen line conditioned (1.82) is a one-sided
     pass in any case, and a database line lifts nothing (D29.1).
4. **165 MICA/MICB is B; A waits on the mothers' test.** D39.18 amends D39.17 for 165: in Pilling's fathers,
   rs3131621 is the stronger line (z 5.51 against 1.14). So it is read at its marginal, P 3.6e-8 (Table 2, the
   paper's own call), and AncestryDNA's fathers are outside that anchor. Their line is Wright's Table 8, filtered on
   their own arm (D29.18), and it replicates on the same allele, at P 0.002 after genomic control (q179, D26.1). The
   smaller-effect clause does not fire (0.86 times, heterogeneity P 0.65). No father–mother difference is shown
   (every test P ≥ 0.06 after correction), so no sex token, and AncestryDNA's mothers then test the same effect.
   - **Why not A:** Wright prints their heterogeneity P as 0.031 (q181), a D21 flag at power 0.86.
   - **Why the flag stands:** our readings that clear it (0.049 from the raw arms, 0.058 after genomic control, 0.22
     with UK Biobank's mothers conditioned on 37's lead) do not reproduce the printed figure. Conditioning AncestryDNA's
     mothers needs 37's lead's AncestryDNA arm, which no source prints. The lower reading holds until it is quoted
     (D39.9, D39.15).
   - **What it would take:** A, once a quoted figure clears the mothers' test.
   - **Corrections, whichever tier:** healthspan `+` goes to `0` (in Zenin 37's lead is stronger, and rs3131621
     conditioned is one-sided 0.075). The AncestryDNA `effect_unit` names G on the lifespan scale (or A +0.01061). The
     prose names the HLA caveats: A's frequency differs across UK Biobank, gnomAD, FinnGen and 1000 Genomes, and the
     imputation quality is unknown.
5. **166 stays B; 167 stays B.**
   - **166 corrections:** the meta's z is 6.14, not 5.75, and the conditional holds on 6.14. "25 members" is a
     truncated page (Wright's set has 84, Aragam's 68). The AncestryDNA P is 1.04e-4 after genomic control. +0.0119
     is T on the lifespan scale. Open Targets' QC flags on the lifespan set are named. C3 and E2 stand.
   - **167:** mvAge anchors B with Timmers co-occurring (D18.3, D16), and A is barred by D18.3.
     - The window has not been read for stronger lifespan lines (D30.18). B holds until it is, then the row is
       re-read.
     - The diabetes, HbA1c, blood-pressure and coronary βs the row quotes belong to the credible sets' leads, not to
       rs6062322: say so, on the variant's own βs and phase.
     - If cached reads confirm rs6062322 sits at PIP 0.023 or less and leads no set, the mechanism goes to
       `general_ageing` (D30.7, D30.9); until then it stays as filed (D39.9).
     - Foote's factor 5 (one-sided 0.028 against T) is named, and Foote gives 0. Rosoff's PIPs (0.46, 0.29) are
       named. Deelen's flag is unknown, not flat. The phase note names its alleles.
6. **162, 163 and 164: corrections, no tier moves, no folds.**
   - **The phase cites:** q1175 and q1176 name one person's genotype, not the coupled alleles. They are replaced by
     the counts the derivation used, which the review reproduced exactly.
   - **162:** AncestryDNA's line fails D30.1 (fathers 0.019, mothers 0.039), so it is no replication, and "in a
     separate American group too" leaves the genotype text. Foote's general factor at rs13141210 is a shoulder of
     rs1383722 (r² 0.30), named and counted for nothing. The COPD and BMI βs are the set lead's (rs13143549).
   - **163, 164:** 164's study line is z 3.69, P 2.3e-4 stepwise, not 4.8e-5. 163's "given both" figure (4.38)
     conditioned on a weaker line, and goes. "Rosoff's fine-mapping picks rs16843836" overstates q87, which puts it in
     no set. 163 and 164 are independent of each other (r² 0.018; each survives the other at 5.53 and 4.85): say so.
   - **The outcome cells** are re-read stepwise (D39.18), study by study. Where a cell rests on a line at a seed lead
     read live (Pilling's top 10 %, Foote's deposits), the curator caches and quotes it first. Until then the cells
     stand as filed (D39.9). Deelen gives 162 nothing, and Zenin gives 163 nothing (one-sided 0.057).
7. **168 and 53: prose only.** 168's healthspan 0 rests on D31.13: Foote's general factor favours (one-sided 0.034)
   and F2 opposes (0.006). It replaces "P 0.068". Exceptional survival 0 holds (Deelen's 99th, 0.052). 53's "the
   question with the lead" cites D39.18, and "both under 5e-8" reads "short of genome-wide".

## D41 — the 2015–2026 backfill: gene-level hits, and the screen's recall (2026-11-17)

The scout's backfill sweep, 2015-01-01 → 2026-10-20 (the person: "Lookup should cover the range past last date of HAGR
base"), logged in `scout/SEARCHES.md` and `scout/backfill_2015_2026.tsv` (c0a8726, 0a3707b).

1. **Gene-level hits get no row.** Exome burden genes (BRCA1/2, ATM, TET2, PPM1D and the like) and CNV scans stay out,
   as the requirements already settle (§3 Scope, R-SCOPE, R-RARE-5): rare loss-of-function variants are cross-references
   to the cancer and ACMG modules, somatic clonal haematopoiesis is not callable from a germline VCF, and structural
   variants are hooks only. A germline gene-level result with a lifespan claim is named in the nearest row's prose
   when a row exists, and nowhere else. Rejected: a gene-level row type, which the module's format cannot score and
   no seed locus uses.
2. **The screen's drop rule is fixed before the sweep counts as done.** On the 58 row-cited papers inside the window,
   the rule flagged 50 (86 %). Four misses had no longevity term (APOE or Klotho papers on Alzheimer's or cognition,
   one somatic scan); they bear on a row's negatives, not on a new locus, and the sweep's question does not ask for
   them. The other four are faults: Zenin 2019, a healthspan GWAS that rule 3 (a genome-wide design with a longevity
   term) should have flagged, fell to title reading, as did a telomere-length paper; an mtDNA copy-number cohort was
   read as non-human. Three of the four title readers set defaults by script. So: the scout finds why each of the four
   missed, fixes the rule, re-classes all 22,759 records and reads what newly flags; the title-class batches whose
   reader defaulted by script are read again with judgement. Rejected: accepting a random re-read of 100 rejections
   (0 misses) as the measure, since relevant papers are rare among rejections and a sample of 100 cannot see a
   14 % miss rate on them.

## D42 — the backfill's first rows: 170, 73 and 171 (2026-11-18)

The curator's questions from the 2015–2026 backfill (D41). The person is away; settled by the lead under the standing
rules, each a reading of rules already decided.

1. **170 CYP26A1-MYOF (rs1927465) is C, `replication_failed`, as filed.** LLFS's 1.09e-8 is the best of six case
   thresholds, about 1e-7 under the paper's other covariate sets, so the discovery is read as sub-genome-wide: a
   threshold chosen among six is not a single test at 5e-8 (D29.5, a printed P read as printed, does not reach a P
   picked after the fact). Timmers' opposite line is a D21 red flag (power 1.00, heterogeneity P 1e-9), which would
   make it D by D26.8, but HRS's independent one-sided 0.019 in the discovery's direction is the scoring-class pass
   D25.1 asks for, so it stays C. Rejected: B (takes the best threshold as the test); D (ignores HRS).
2. **73 KL keeps C and takes `replication_failed`.** Amin 2022's direct heterozygote test (OR 1.03, P 0.79; power
   1.00, heterogeneity P 0.005 against Arking 2005) is the red flag, and Invidia's Italian pass keeps it off D under
   D25.1. D25.1 asks for a pass in the discovery's direction and sets no reading depth, so an abstract-level pass
   counts. Rejected: no token (the test is direct, not D28.1's converted case); D.
3. **171 MYL2-VHRT (rs4426183) is a second signal at 71** (`second_signal_of: 71`, D39.14: 559 kb from 71's block,
   r² 0.16), with healthspan + on Foote F2's conditioned one-sided 0.041 on the EUR panel, as rows 162 to 169 read
   it. Rejected: a standalone row (the signal sits at a seed locus); folding into 71's prose (it is independent).
4. **Pilling 2017's supplementary workbooks are tried once more before they are left unread.** The journal's direct
   links answer 404 by script. The curator tries Europe PMC's supplementary-files service for the article's PMCID
   through `loci fetch-supp`, and the plugin's `list_supplementary`. If neither returns them, they are named in 171 as
   unread, with the joint analysis unknown, never treated as null.
5. **Row 71 reads Foote's seven factors after the catalog block**, as the curator proposed.
6. **172 SRRM3-POR is led by rs28689051, Wright 2019's own lead, with the Catalog's rs17685 named beside it (r² 0.57).**
   A row is tiered on its discovery's lead (D29.17), and the paper's lead is the variant its genome-wide P and its
   replication test belong to; the Catalog's line is a proxy at 5.7e-7 after genomic control. D with
   `replication_failed` follows from UK Biobank fathers' opposite line (heterogeneity P 1.6e-6, power 1.00) with no
   independent pass in the discovery's direction (D25.1). Rejected: leading on the Catalog's proxy.
7. **173 B3GLCT (rs1043332229) is B, as rows 68 and 74.** Pilling's mothers, fathers and combined scans are the
   paper's declared primary analyses, each reported against 5e-8, and rows 68 and 74 count one of them as the
   discovery. That differs from 170, where one cohort's P was the best of six case thresholds chosen in the analysis
   (D42.1). A variant at 0.7 % that no sample outside UK Biobank holds is untested, not failed. Pilling's rare-variant
   caveat and the poly-T site stay on the row, and the fathers' flat line is named. It does not set `sex_specific`
   with no test of the difference (D29.16). Rejected: C, reading the declared scans as several looks.
8. **174 SMIM7P1 (rs10198124) is B.** Two reasons, either one enough. First, tier A's first criterion needs the
   genome-wide P in a GWAS of at least 100,000 lives (§4.1), and Joshi 2017's African fathers are a sample far below
   that. Second, the European passes (Timmers, Park one-sided 0.002; Pilling's top 10 %, Deelen's 99th 0.03) run at
   about a twentieth of the African effect, which is §4.1's own B clause, "replication with a much smaller effect".
   They support the direction and are named as such. `ancestry_specific:afr` and `sex_specific:m` stand, the sex
   contrast tested (z 4.4, D29.16). Rejected: A, counting the European look-ups as the replication.
9. **rs4709783 C6orf118 gets no row.** Pilling 2016's own supplement prints P 5.30e-8, above 5e-8; the Catalog's
   "5e-8" is the rounded mantissa (D26.3: read at the paper's own P). The same cohort eight times larger is flat
   (Pilling 2017 mothers 0.31), and so is Timmers (0.80). A sub-threshold line at no seed locus is closed in the
   scout's queue with its reason, as Kashtanova 2026's genes were. Rejected: a D row, which the seed's scope does not
   ask for and which would put a never-significant line in the module as if it had once been a hit.
10. **Yashin 2015 (PMID 25918517): rows for ECHS1 (rs7894051) and NRDE2 (rs4904670) only (the curator's option c,
    2026-11-19).** Its nine SNPs below 5e-8 come from 679 Framingham women, far below tier A's N; seven of them the
    authors' own extra QC sets aside (rs2229188 CYP51A1 marked FAIL by the array maker and named a possible genotyping
    error; TLK2 and C1QTNF5 failing HWE in men; the rest as Table S1 says). A line its own authors flag as a genotyping
    artefact is closed as no-row in PROGRESS with the QC quotes and its deposit lines in the note, as rs4709783 was
    (D42.9): a row grades a claim the field carries, and this one its authors did not stand behind. The two that pass
    are curated at their own evidence (D29.17). Rejected: (a) nine rows, most at D, which puts flagged artefacts in the
    module as former hits; (b) the Catalog's five, which follows a database's choice over the paper's. Under the pace
    restored on 2026-11-19, RM6 (the study notes for just-dna-lite #37) comes before these rows.

## D43 — batch eighteen's read: rows 170 to 177, the Yashin closures, and the sweep's edits to older rows (2026-11-20)

Three adversarial reads at 35a4142 (rows 170 to 173; 174 to 177 with D42.10's closures; the hunks the sweep and the
reader rewording made to rows 4 to 160 since 12c673f). No tier moves. The person is away; settled by the lead under the
standing rules, each a reading of rules already decided.

1. **171 MYL2-VHRT loses `replication_failed`.** The fathers' line it rested on mostly carries row 71's signal; read
   conditioned on 71's rs10774625, as D39.18 and D40.3 ask when 71 is the stronger line, it is underpowered (power
   0.66, heterogeneity P 0.049; 0.60 and 0.060 after genomic control), so no D21 red flag. Both arms of 71's line are
   printed (pmid-31484785 q17), so the conditional is computed from quotes, unlike row 165 (D40.4). The row's 0.83 used
   the marginal SE and an unsourced 0.6 share; it goes. The prose stops saying 71 carries the flag for its fathers (71's
   cites its mothers, q18). Tier C stands. Rejected: keeping the marginal test, which grades 71's signal twice.
2. **171's healthspan stays `+`, on the EUR panel the second signals were read on (D42.3, rows 162 to 169).** The
   reference panel is fixed before the result (D31.13's rule); never a second panel because the first did not suit. The
   row states the threshold (r below 0.422), EUR's r 0.400 (SE 0.027), and that GBR (0.446) and CEU (0.529) would read
   `0` and `−`, and prints F6 one-sided (0.070, and 0.005 against). Rejected: `0` because another panel disagrees.
3. **171's and 174's mechanism is `general_ageing`** (D30.9: a locus acts through a system only when its lifespan
   signal is shown to share that system's signal). 171's C leads no blood-pressure set (PIP 0.16 at most) and the row
   says no route is shown; 174's T leads no adiposity set (PIP 0.013), as row 88. `mech:cvd`, `mech:blood_count` (171)
   and `mech:adiposity` (174) stay as descriptive tokens. Rejected: following seed 71's `heart_vessels` for 171; a
   second signal is labelled on its own evidence.
4. **173 B3GLCT takes `sex_specific:f`.** The difference is testable from q324 and q327, which the row already cites:
   z 4.54, P 5.5e-6 (P 0.009 at half the mothers' effect), as row 74 under D29.16 and D29.20. D42.7's "no test of the
   difference" was wrong on that point; its tier holds. The imputation claim gets a quote or goes.
5. **174 SMIM7P1 is B on D42.8's first reason alone** (Joshi's 9,359 African fathers are far below tier A's 100,000).
   The second, the "much smaller effect" clause, is withdrawn: D39.7 keeps it to the pair that earns A. The Europeans
   are not counted as a replication, so no `replication_failed`: their lean and Joshi's own powered European null
   (power 1.00, heterogeneity z 5.23) are what `ancestry_specific:afr` states, and the token cites that z as its test.
   `sex_specific:m` stands (z 4.42); the row names Park's women passing (P 0.0099) and says why that does not remove
   it (D31.5 asks a test of the difference, which z 4.42 is). Rejected: the flag by D26.11, which applies when a
   European look-up is counted for the tier (row 18), not here.
6. **176 ECHS1 loses `replication_failed`, by D31.11.** A discovery that misfits the reference is an overfit source;
   a flag scaled from its effect tests the artefact, not the locus. Row 41 kept one under D26.10 before D31.11 was
   written; D31.11 is the later rule and governs. D stands on the overfit source. 176 and 177 say what "overfit" rests
   on: the reference frequency (z 25.7 at ECHS1; more than a hundredfold at NRDE2) and the women's and men's
   frequencies differing within the cohort (P 0.005; 2e-5); the authors' own Mendelian and HWE checks passed both.
   Both name the offspring cohort (q13, HR 1.71, P 0.00079) with why it rescues nothing: the same table gives effects as
   strong at the SNPs the authors dropped, CYP51A1 included. Corrections: 176's "no difference between 70 and 80" goes
   (the paper says the effect appears after 80); 177's "no admixture can reach" 19.8 % goes (1000 Genomes ESN carries C
   at 22.7 %); counts at multi-allelic sites are said as the named allele's, not as total minus G.
7. **D42.10's closures stand, with their account corrected.** rs217237 and GLIS1 were not set aside by QC; they fell
   when the men's analysis did not confirm them. TLK2 and C1QTNF5 fail HWE only under a PLINK option the authors say is
   not their QC. **WRN rs11574358**, the eighth SNP the authors QC'd (women P 5.87e-8, β +5.58; men β −5.92), is closed
   in PROGRESS the same way and named in row 54's prose (166 kb from its lead).
8. **73 KL loses `replication_failed`; C stands.** Arking 2005's 1.57 is an odds ratio for 5-year survival
   (pmid-15677572 q2); Amin 2022 compares 85-year-olds with adults of 40 to 69. Different contrasts, and the step
   between them is a conversion no source prints, so under D28.1 the red flag is unknown. D42.2's "direct, no
   conversion" is withdrawn unless Arking's full text shows the same contrast. Amin gets its `not_significant` study
   row (R-DEF-3), its homozygote line (GG 3.0 % against 2.5 %, q3) named. Rejected: D by §4.1's "no adequately powered
   replication" (the rows read D25.1, as 170).
9. **71 ATXN2's healthspan is `+`, by D37.4** (Foote fills the cell at nominal P in its direction when no factor runs
   the other way; D31.13's both-ways test is not met). The proxy's C is the shorter-life allele (EAF 0.464, Timmers'
   C 0.474), r² 0.81. Tier B unchanged.
10. **46 LPA: Langsted's test of rs10455872 is a possible D21 red flag, unknown and owed.** Power crosses 0.8 if the
    allele raises Lp(a) by about 57 mg/dL or less; heterogeneity P is under 0.05 throughout. The curator fetches the
    full text and settles it; until then the row names it as unknown and stays A. A flag would cap it at B.
11. **Smaller corrections, no cell moves.** 170: the mean-factor calibration (D25.3) stated (the flag holds: power
    1.00, heterogeneity P 2e-10); Foote untested, not unread (GRCh37 deposits, every cached extract header-only). 171:
    the phase cites replaced with the haplotype counts (D40.6); the AncestryDNA mothers after genomic control (0.035,
    0.024) and D30.1's filter P (8.3e-4, a pass) stated; "your blood pressure matters more" out of the genotype texts (a
    descriptive row). 172: UK Biobank fathers' N is 415,311 (row 95), not the both-parents 389,166; Foote's G frequency
    0.34493 equals A's count in 1000 Genomes EUR, so the allele behind the β is unsettled and healthspan stays `0` until
    it is. Pilling's note loses its stale "404" sentence (D42.4 is met). 48: pmid-26754162 q1 is re-quoted from "We found
    no evidence that". 33: Shadyab's "T" and p 0.04 quoted or dropped. 6, 53: the pointers the rewording lost come back.
    96: Régy's comparison group, Tan's endpoint and Kashtanova's reading depth said as the sources say. Live Ensembl
    reads (LD, 1000 Genomes counts) move a cell only once cached and quoted (D39.9).

## D44 — the module seat rehearses under its own account on the registry's test instance (2026-11-11)

Recorded 2026-12-14 by the module seat's decisions backfill (the kit's D267). The person answered the old desk's
question 251, "How should the module seat get a token for the registry test instance?", with option 2 ("A: 2"): the
module seat may register a new account on the test instance only, never on the real catalog; it registers once, and
the token stays in the module-creator plugin's own local settings on this machine, never in a file of this
repository and never repeated. Why: a rehearsal on the test instance is the last check before the person decides on a
real publish, the seat's rules forbid it to create a registry account or read a token without the person's word, and
the test instance is meant for mistakes. The account is `longevity-loci`, with the namespace `test-longevity-loci`
claimed there. Rejected: option 1 (the person pastes an existing test-instance token to the seat in a direct
message) and option 3 (no rehearsals; the seat builds and checks locally and the person rehearses before a real
publish), which was the default on silence. Production stays the person's alone, on their word for a version.

## D45 — the module waits for format 0.8 (2026-11-05)

Recorded 2026-12-14 by the liaison seat's decisions backfill (the kit's D267). The person's words, typed into the
liaison's first session on 2026-11-05 00:30 UTC, while it was reading the compiler's packages at 0.7, are all of the
decision: "We're waiting on 0.8 release, it is tailored towards longevitymap v2 specs from -lite's draft". They
stated no reason beyond that sentence and no alternative.

*The liaison's reading, not the person's words:* the module's tables are written for just-dna-format 0.8, and
nothing was to be built against 0.7 meanwhile. Acting on it, the liaison read 0.8 before its cut and held the
dependency caps until the module-creator plugin took it (docs/UPSTREAM_COMPILER.md, "Waiting on 0.8"); `loci
export` has projected onto 0.8's tables since. Source: the liaison's transcript `06c3f2c0`, the one prompt a person
typed into any of this seat's sessions.

## D46 — the repository's pin of the module-creator plugin is to bind: the user-level marketplace entry goes (2026-11-09)

Recorded 2026-12-14 by the liaison seat's decisions backfill (the kit's D267). The liaison asked on 2026-11-06, in
its session's question dialog: the person's user-level settings declare the marketplace `just-dna` with no ref, which
outranks the tag this repository pins in `.claude/settings.json`, so the plugin installs its main's head whatever we
pin: "How should the pin bind?" The person answered on 2026-11-09 20:54 UTC with the first option, "Drop user entry
(Recommended)": they remove `just-dna` from `extraKnownMarketplaces` in their own user settings, the repository's pin
then binds, and the liaison moves it at each release. Its stated cost: any other repository on the machine that
relied on the user-level entry declares the marketplace itself. Rejected: keeping the entry and dropping our ref, so
the ledger reads main's version at each update (an unreleased plugin commit could reach the module seat between
releases); and a ref in the user-level entry moved per release (one pin for every repository on the machine, edited by
the person, never by a seat). Not yet carried out: the removal is the person's, since it is their settings file, and
the entry was still present on 2026-12-14; until then the liaison updates the installed copy by hand to the pinned
release (docs/UPSTREAM_PLUGIN.md, "Read mark"). Source: the liaison's transcript `06c3f2c0`, the dialog's answer.

## D47 — the curation starts as a measured five-row pilot, then pauses (2026-11-10)

Recorded 2026-12-14 by the lead, from the curator's decisions backfill (the kit's D267); the words were typed into
the lead's session and are checked there. The person: "So I'd want you to spin up the work, like do first 5 rows
this way and see what breaks. You also measure quota climb for this job (intergral, ballpark) to understand how to
pace this properly, how many rows per hour to do and how to throttle. Module seat sleps this time. Once done pause".
Decided: five rows at normal depth, the quota's climb measured over them, the module seat idle so the measurement is
clean, a stop after the fifth. Why: nobody knew what a row costs or what the formats break on. Rejected: none
stated; before it the curator was to work through the queue unmeasured. The pause is amended by D52.

## D48 — the curator compacts itself after each row (2026-11-11)

Recorded 2026-12-14, as D47. The person: "Then curator should compress itself after each row. Test if it can do
it". Why: the pilot showed a call's context growing from 159k to 379k tokens over five rows, so a late row cost
about twice an early one. It is the curator's priming, step 5 (9135a65, b1bd0a3). Rejected: none stated; the
alternative was one long session per sitting.

## D49 — the curator reads as deep as a clear picture needs; open cells are settled with the advisor, not asked (2026-11-11)

Recorded 2026-12-14, as D47. The person, answering the lead's numbered questions: "3. Yes, absolutely, all htat
needed, supplementary, figures, code blobs, zenodo downloadas, as deep as neeed for clear picture", "4. Advisor
pattern, enable fable advisor acc-wide", and on the lead reading re-tiers: "2 - shoulndn't've been a question if
this is autonomous. Ofc read it, use subagent adversary patterns." Decided: supplements, figures, code and data
deposits are read wherever they decide a tier; a judgement the requirements leave open and their §11 does not list
is settled with the advisor and written into the row; the lead reads re-tiers adversarially. Later entries cite
this as the person's standing word (D15, D16, D21, D24, D27, D36). Rejected: asking the person each such cell.

## D50 — only the rules of pacing are committed, never its measurements (2026-11-11)

Recorded 2026-12-14, as D47. The person: "5. Keep pacing/quota measures uncommited, only rules commited. drop
swithc part". Decided: tokens per row and quota figures stay out of the repository; the stop rules go into the
priming. Rejected: a committed pacing ledger. *The lead's reading, not the person's words:* "drop swithc part"
dropped the part of the lead's proposal that switched the curator between models by quota.

## D51 — the weekly quota cap for the curation: 80 % (2026-11-11)

Recorded 2026-12-14, as D47. The person: "1. Up to 80% weekly quota letssay." The curator stops at 80 % of the
7-day window and at 95 % of the 5-hour one (9135a65). Rejected: none stated. Amended by D53, D54 and D55.

## D52 — batches of ten, re-measured, with no pause between (2026-11-11)

Recorded 2026-12-14, as D47. The person: "After 10 adjust pacing and go next 10 and so on unless blocked or I
steer". Decided: the curator runs on by `rows/PROGRESS.md`; every ten rows the lead re-measures and sends any
change of pacing. Amends D47's "Once done pause". Rejected: a stop for the person's go after each batch.

## D53 — the weekly cap raised to 90 % (2026-11-12)

Recorded 2026-12-14, as D47. The person: "Increase spending expectation to 90% of weekly" (e9afd28). Amends D51.

## D54 — the weekly cap raised to 95 % (2026-11-12)

Recorded 2026-12-14, as D47. The person: "just spend all you can, 95% cap for next week" (126bdf6). Amends D53.
The lead also woke the module seat on these words.

## D55 — pacing off (2026-11-12)

Recorded 2026-12-14, as D47. The person, three times the same sentence: "For now disable pacing entierly, full
steam ahead, I plan to do a reset". Decided: neither window stops the curator; a window that really runs out stops
the session by itself. Amends D54; the replaced rules are kept word for word in the curator's priming (1718be0) so
they can be put back. In force on 2026-12-14: nothing has turned pacing back on.

## D56 — production goes through a pull request into just-dna-lite; the v1 port stays frozen (2026-11-19)

Recorded 2026-12-14 by the lead's decisions backfill. The person, in the lead's session, answering the desk's
question 56 ("Publish the re-curated longevity module to production now, or after the new-papers sweep is in?"):
"make a PR into -lite repo: the new module shall supreseed v1 port. Prod publication shall be solved this way. Keep
v1 port version frozen and pr the ready module, supplementaries and publishing surface go into PR." Decided: this
repository publishes nothing to production itself; the module, its supplements and the publishing steps go to
just-dna-lite as a pull request (its number 37), whose maintainers publish; 1.2.0 is not rebuilt. Rejected: the
question's two options, a publish from here now or after the sweep. What followed: merged 2026-12-11, published to
the HuggingFace collection as 2.1.0 on 2026-12-13.

## D57 — pacing back on: the repository's pace returns to small-forward (2026-11-19)

Recorded 2026-12-14 by the lead, from the curator's decisions backfill of 2026-11-17 to 2026-11-23; the words are
checked in the lead's transcript. The person, in the lead's session: "turn off the full steam back to pacing. So that
the scout throttles. PR is still a pripority". Decided: the full steam of D55 ends; the repository runs at
small-forward again (d4060a2), the kit's quota hold from its hold point, and the pull request into just-dna-lite
keeps its priority. Rejected: full forward kept while the scout sweeps. Amends D55, whose last sentence ("In force
on 2026-12-14: nothing has turned pacing back on") was written without this and is wrong. *The lead's reading, not
the person's words:* "back to pacing" puts back the stop rules D55 replaced (95 % of the 5-hour window, 95 % of the
7-day one, D54), since those were what pacing was before the full steam; the curator's priming, which still said
pacing was off, follows.

## D58 — the scout seat exists to keep the module current with the recent literature (2026-11-04)

Recorded 2026-12-14 by the scout's decisions backfill (the kit's D267). **Not read at source:** the words are known
only as the scout's priming quotes them, from its first commit on (24e6ebe, 2026-11-05, the seat's files as they came
from the desk). The session they were said in is on no transcript of this machine (the scout's first session is
2026-11-10, the lead's 2026-11-05), so the wording, the date and what was said around them rest on the priming alone.
The person, as quoted there: "other works from literature searches on latest years publications". Decided, as the
priming reads it: a seat of its own, the scout, sweeps the literature published since the module's sources stop
(2017) and brings what bears on a row, or supports a variant the module lacks, to the curator and the module seat;
it queues and never tiers. Rejected: none known. How far back the sweeps reach was settled later (D41).

## D59 — the scout stops at 95 % of the binding quota window and waits for its reset (2026-11-04)

Recorded 2026-12-14, as D58, and with the same limit: the words are known only from the scout's priming (24e6ebe),
not read at source. The person, as quoted there: "pause at 95% mark until reset to leave room for operations".
Decided: every seat on the person's machines runs on one account; at 95 % of the binding window the scout finishes
the search or the locus in hand, commits it and takes no new one until the window has reset, and an unknown reading
is not under 95 %. Rejected: none known. The curation's own caps were set and moved apart from this (D51 to D55);
*The scout's reading, not the person's words (labelled so by the lead, 2026-12-14):* the throttle of 2026-11-19
(D57) put the repository at small-forward, which holds the scout earlier, at the kit's hold point.

## D60 — no manuscript-skills run is started without asking the person (2026-11-19)

Recorded 2026-12-14 by the lead's decisions backfill. The person, as the lead's notes have held the words since that
day, with the lead's own elision: "manuscript skills is super token consuming ... do not initialize run withou asking
me". The words reached every lead through the desk's secretary; the whole sentence was not read again at source.
Decided: no seat of this repository starts a run of the manuscript skills (the draft section of the re-curation for
the paper's reviser included) without the person's word for that run. Why: the cost in tokens. Rejected: none
stated; before it a seat could start one as part of its work.

## D61 — the lead pushes directly to main, without approvals, unless the branch is an experiment (2026-12-03)

Recorded 2026-12-14 by the lead's decisions backfill. The person, relayed by the desk's secretary to every lead and
read in the lead's session: "for my repos the lead must push directly to main without approvals unless it is
experimental branch to compare with alternative implementations". Decided: the lead lands finished work on main
itself; a branch is kept only for an experiment run against an alternative, and says so. It was already the lead's
grant here. Rejected: a pull request with an approval for each change. The person's word of 2026-12-11, also to
every repository, says the same of all seats' work: "Only short experiments must be separate forks or branches,
things must eventually get reviewed and pushed to main."

## D62 — no trust register for this repository (2026-12-14)

No `docs/TRUST.md` is started, and the question is not asked again. Anton, 2026-12-14, in `#longevity-loci > human
decisions` (message 649947744), answering the lead's re-ask (desk 194; he had said on 2026-11-10 "trust register reask
in a month"): "why do we need trust registry? I think trust registries are infection that blocks many agents that have
nothing to do with security". Why: this repository's code reaches no login, mail or cloud client, only public
literature services and the registry's test token, and a register is a file six seats would have to keep current.
Rejected: a register with a line per outside code source, read before any is run. *The lead's reading: his words are a
question and a view, taken as the answer "none"; he did not write "no".*

## D63 — inferred results stay visible and are marked (2026-12-23)

Anton, in the shared channel (message 654306961), about reports that left inferred results out: "Why do we exclude
inferred results? We should just have to mark them so users know not to rely on it much". Decided for this module: a
reference genotype the file never listed keeps its reading, and the report marks it as inferred (desk 204, withdrawn
with this answer). No row is set `requires_callable` for this reason. Why: his words; the report program marks such
rows, draws their effect bar paler and says why they deserve less weight. Rejected: hiding those rows (41 variants of
3.0.1). *The lead's reading: he spoke of all reports and did not name the risk or protective sign; showing the row
without a sign, which the lead had recommended, is taken as not chosen.*

## D64 — three curation questions closed on their defaults (2026-12-17)

Asked of the person on the desk in November and closed unanswered at the end of their term, so each default is the
decision: the loosened null rule stays and APOE keeps tier A (desk 45; rejected: a powered null always marks a locus
down); the module carries no flag for a second signal near a locus (desk 46; rejected: a token in `flags`); the
field's consensus loci are not marked (desk 47; rejected: a flag beside the tier, or a new top tier). *No words of the
person's exist for any of the three.*

## D65 — the seats cool down until Friday evening, 2027-01-01, and new papers wait (2026-12-28)

Anton, in `#longevity-loci > general chat`, under the module seat's report of version 3.1.0 (messages 655669785 and
655669871): "Can you cool down until Friday evening to burn less quota?" and "Just release whatever you have and pause
on going through new papers". Decided: the module seat starts no build, trial or rehearsal before the evening of
Friday 2027-01-01, and answers only a person's message until then. Why: the account's weekly quota was at 98 %.
Rejected: rebuilding now for the study lines that 7abff65 added after 3.1.0 (rows 4, 20, 27, 167); they wait for the
first build after the pause. *The module seat's reading: "release whatever you have" is not taken as his word to
publish 3.1.0 on the production registry, which is permanent and which he gives for a named version; 3.1.0 goes the
usual way, the lead's pull request into just-dna-lite, and he was asked which he meant (message 655708488 is the
ask). The curator and the lead record their own part of the pause.*

## D66 — after the pause: prevalence, odds ratios and the risk timeline before any new locus (2026-12-28)

Anton, in a direct message (655667588, quoted in `rows/PROGRESS.md`): "I think we spend too much traffic on extending
already existing modules, can we, incl you, scout and curator, focus on preparing the info for disease prevalence,
odds risks of variants and risk timeline"; then the cats and dogs reports. Decided: no row is added and no new paper is
read until he says so; the four candidate rows from Li 2026 stay parked. His later messages (D65) put a pause first, so
the lead splits the new work once it ends, on the evening of Friday 2027-01-01, one module at a time for the quota.
The lead keeps the same pause and answers only a person's message until then. Rejected: starting the new work now.

## D67 — Longevity Map 3.1.0 goes to the production registry (2026-12-28)

Anton, in `#longevity-loci > general chat` (message 655752322): "Yes", after the module seat's question there whether
"release whatever you have" means that 3.1.0 goes to the production registry now (655708488), and the lead's note that
it was not yet taken so (655710607). Decided: 3.1.0 is published as `just-dna-seq/longevitymap`, by just-dna-lite's
lead, who published 3.0.1. Why: the report can then explain the evidence tiers, and no result changes. Rejected:
waiting for the next build with four newer study lines. This settles what D65 left open. *The lead's reading: he wrote
one word and not the phrase the posts suggested; no other question stood in that topic.*
