"""RM1: the curated rows projected onto just-dna-format 0.8's module tables, `variants.csv` and `studies.csv`, with a
sidecar `quote_sources.csv` saying where each provenance quote was read. docs/FORMATS.md ("Export") is its prose.

A pure function of `rows/` and `corpus/`: nothing is read from the article cache. Every exported row is parsed by
0.8's own `VariantRow` / `StudyRow` before it is written, so a cell the format refuses is caught here, reported and
withheld, never written for the compiler to find. What the format has no place for is reported by reason, with a
count (`Gap`); nothing is dropped silently."""

from __future__ import annotations

import csv
import io
import re
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path

import yaml
# Two of the compiler's own checks, called rather than restated beside it (private names: the pin is <0.9).
from just_dna_compiler.compiler.allele_checks import _check_p_value_num
from just_dna_compiler.compiler.table_checks import _distinct_study_rows
from just_dna_format.pgx import DiplotypeRow, HaplotypeRow
from just_dna_format.spec import StudyRow, VariantRow
from pydantic import ValidationError

from longevity_loci.check import Note, load_corpus
from longevity_loci.models import (
    Category,
    Direction,
    Locus,
    PhenotypeClass,
    Row,
    StatSignificance,
    Study,
    StudyDesign,
    Tier,
    Variant,
)

# The reference example's own headers (docs/format08_reference/longevity_studies), then the
# module seat's ask (docs/ROADMAP.md RM1) where 0.8 has a column for it, in the template's order. Never
# chrom/start/ref/alts (the enricher resolves them) unless the row authors its locus (D29.8: an rsID naming several loci), weight (the module authors none), curator/method (spec defaults).
VARIANT_COLUMNS: tuple[str, ...] = (
    "rsid", "genotype", "state", "direction", "conclusion", "gene", "trait_efo_id",
    "negatives", "priority", "phenotype", "category", "stat_significance", "effect_size", "effect_measure",
    "effect_allele", "flags", "requires_callable", "acmg_sf", "actionability", "chrom", "start", "ref",
)
STUDY_COLUMNS: tuple[str, ...] = (
    "rsid", "pmid", "doi", "proxy_rsid", "phenotype_class", "trait_efo_id", "effect_allele", "effect_size",
    "effect_measure", "effect_unit", "p_value", "p_value_num", "sample_size", "sample_unit", "n_cases", "age_min",
    "age_max", "age_of", "stratum", "stratum_level", "ancestry", "population", "study_design", "statistical_test",
    "conclusion", "provenance_quote", "curator", "stat_significance", "chrom", "start", "ref",
    "effect_direction",  # format 0.10 (the compiler's RM435); after the reference example's header, which lacks it
)
QUOTE_COLUMNS: tuple[str, ...] = ("rsid", "pmid", "doi", "note", "quote_id", "reading", "depth", "quote_absent")
# D33: a locus scored as pairs of named versions (APOE's ε pairs), in 0.8's tables and its column names.
HAPLOTYPE_COLUMNS: tuple[str, ...] = ("haplotype_name", "gene", "rsid", "allele")
DIPLOTYPE_COLUMNS: tuple[str, ...] = (
    "gene", "haplotype_a", "haplotype_b", "trait_efo_id", "direction", "phenotype", "conclusion", "negatives", "category",
)

# The reference example's rule: the variant carries lifespan, each study its own outcome's trait.
VARIANT_TRAIT = "OBA_VT0005372"
STUDY_TRAIT: dict[PhenotypeClass, str] = {  # as the reference example's studies.csv writes each class
    PhenotypeClass.HEALTHSPAN: "EFO_0009762",
    PhenotypeClass.PARENTAL_LIFESPAN: "EFO_0007796",
    PhenotypeClass.EXTREME_SURVIVAL_CC: "OBA_VT0005372",
    PhenotypeClass.OWN_SURVIVAL: "OBA_VT0005372",
}
# `effect_direction` is the effect allele's direction on the study's measured trait, never on lifespan as such. Each
# trait above is one where more is the longer-lived side (lifespan, parents' lifespan, healthspan), so there a study's
# protective is `increase` and its risk `decrease`. A marker's trait, or no trait, has no polarity the export knows.
TREND: dict[Direction, str] = {Direction.PROTECTIVE: "increase", Direction.RISK: "decrease"}
LONGER_IS_MORE: frozenset[str] = frozenset({"OBA_VT0005372", "EFO_0007796", "EFO_0009762"})  # named, so a trait added above gets no polarity undecided
PRIORITY: dict[Tier, str] = {Tier.A: "high", Tier.B: "medium", Tier.C: "low", Tier.D: "low"}
# Tokens 0.8 computes downstream (tradeoff, the European-only flag, causal and effector confidences, the LD pair):
# never authored into the module.
COMPUTED_EXACT = frozenset({"tradeoff", "eur_only_evidence"})
COMPUTED_PREFIXES = ("causal:", "effector:", "ld_proxy_of:")
COX = frozenset({StudyDesign.PARENTAL_LIFESPAN_COX, StudyDesign.OWN_SURVIVAL_COX, StudyDesign.HEALTHSPAN_COX})
PERCENTILE = {StudyDesign.PERCENTILE_CC_P90: "90th", StudyDesign.PERCENTILE_CC_P99: "99th"}
UNSTATED_SIGNIFICANCE = "unknown"  # the format's word for a variant row whose significance it cannot state
NOMINAL_TEST = "nominal (p < 0.05), not genome-wide"  # no direction claimed: some are direction unknown or derived reads (D37.13)
DERIVED_UNIT = "crude odds ratio derived from the printed allele frequencies, not printed by the source"
DERIVED = re.compile(r"\bderived here\b")  # the curator's own words for an effect computed, not printed (D25.10)
SIDE = {Direction.PROTECTIVE: "longer-lived", Direction.RISK: "shorter-lived"}


class Gap(StrEnum):
    """What the export could not project as the row holds it, or changed on the way, by reason."""

    NO_GENOTYPES = "variant has no genotype states: no variants.csv row"
    VARIANT_TRAIT = "variant's trait_efo_id not written: the variant carries OBA_VT0005372 (the reference's rule)"
    VARIANT_NOMINAL = "variant stat_significance nominal written unknown (the format has no nominal, RM434, and a variant row has no statistical_test to say it is not genome-wide)"
    TIER_D_EFFECT = "variant effect size withheld on a tier D locus (not supported: the estimate stays on its study line, and the report's closed finding shows no number the text disclaims)"
    GENOTYPE_SORTED = "genotype's alleles written sorted, as 0.8 requires (the row holds them unsorted)"
    VARIANT_DIRECTION = "variant direction (the effect allele's) written per genotype as the row's state, as 0.8 reads it"
    UNHARMONISED = "variant direction risk: effect_allele not harmonised to the lifespan-increasing allele (written)"
    AXIS_AGE = "axes.age_of_action: no 0.8 column"
    AXIS_OUTCOME = "axes.outcome: no 0.8 column (0.8 derives the outcome strip from phenotype_class)"
    SECOND_SIGNAL = "second_signal_of: no 0.8 column; the row reads as a locus of its own (D39.14)"
    ALSO_LOCI = "also_loci: no 0.8 column; the folded seed ids are named only in the row (D14)"
    COMPUTED_TOKEN = "computed token withheld from flags"
    STUDY_NOMINAL = "study nominal written significant, said not genome-wide in statistical_test (0.8 has no nominal; RM434)"
    ONE_SIDED = "study p_one_sided: no column, written into statistical_test"
    DIRECTION_IN_CONCLUSION = ("study direction (no effect size) written into conclusion only, not effect_direction: "
                               "its trait is none whose increase the export knows to be the longer-lived side")
    DIRECTION_BY_EFFECT = ("study direction not written: it stands in effect_size's sign, read with "
                           "effect_allele and effect_unit (a hazard's sign convention is said only in effect_unit)")
    DIRECTION_UNWRITTEN = "study direction not written: no effect size or allele to carry it"
    TRAIT_UNMAPPED = "study trait_efo_id empty: the reference example names no trait for its phenotype_class"
    DERIVED_EFFECT = "study effect derived, not printed: effect_unit says so in the lead's sentence"
    COX_BAND_CASES = "study n_cases withheld: a Cox model's age-band row counts events, not cases"
    PERCENTILE_TEST = "study percentile (p90, p99 design) written at the head of statistical_test: no percentile column"
    QUOTE_ABSENT = "study has no quote (quote_absent): provenance_quote empty"
    ORPHAN = "study's rsid has no variants.csv row"
    P_DISAGREE = "study p_value and p_value_num disagree beyond 1 % (0.8's check; strict validate refuses): written as held"
    DUPLICATE = "study not told apart from another analysis of its article (0.8's narrowing cells)"
    REFUSED = "row refused by 0.8's model: withheld"


class ExportError(Exception):
    """A real error: a row or note that does not parse, a study whose note or quote the corpus lacks."""


@dataclass
class Export:
    variants: list[dict[str, str]] = field(default_factory=list)
    studies: list[dict[str, str]] = field(default_factory=list)
    quotes: list[dict[str, str]] = field(default_factory=list)
    haplotypes: list[dict[str, str]] = field(default_factory=list)
    diplotypes: list[dict[str, str]] = field(default_factory=list)
    gaps: Counter[tuple[Gap, str]] = field(default_factory=Counter)  # (reason, detail) -> count

    def gap(self, reason: Gap, detail: str = "") -> None:
        self.gaps[(reason, detail)] += 1

    def by_reason(self) -> list[tuple[Gap, str, int]]:
        return [(r, d, n) for (r, d), n in sorted(self.gaps.items(), key=lambda kv: (list(Gap).index(kv[0][0]), kv[0][1]))]


def cell(v: object) -> str:
    """One CSV cell: empty for None, `true`/`false`, a float without a trailing `.0`, a list `;`-joined."""
    if v is None:
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, float):
        return str(int(v)) if v.is_integer() and abs(v) < 1e15 else repr(v)
    if isinstance(v, (list, tuple)):
        return ";".join(cell(x) for x in v)
    return str(getattr(v, "value", v))


def _flags(row: Row, out: Export) -> str:
    tokens = [f"tier:{row.axes.tier.value.value}", *row.axes.pleiotropy.values, *row.axes.context.values,
              *row.axes.actionability.what]
    if row.axes.actionability.who is not None:
        tokens.append(row.axes.actionability.who.value)
    tokens += [f.token for f in row.flags]
    kept: list[str] = []
    for t in tokens:
        if t in COMPUTED_EXACT or t.startswith(COMPUTED_PREFIXES):
            out.gap(Gap.COMPUTED_TOKEN, t.split(":")[0])
        elif t not in kept:
            kept.append(t)
    return ";".join(kept)


def marker_trait(row: Row, v: Variant) -> str:
    """The variant's trait: lifespan (OBA_VT0005372, the reference's rule), except on a row of the unscored
    biological-ageing section (D32), whose variant carries its marker's own trait (telomere length, a clock) when the
    row names one, so a marker locus is not tagged as a lifespan variant."""
    if row.axes.mechanism.value is Category.AGEING_MARKERS and v.trait_efo_id:
        return v.trait_efo_id
    return VARIANT_TRAIT


def _variant_rows(row: Row, v: Variant, flags: str, out: Export) -> list[dict[str, str]]:
    if not v.genotypes:
        out.gap(Gap.NO_GENOTYPES)
        return []
    trait = marker_trait(row, v)
    if trait == VARIANT_TRAIT and v.trait_efo_id is not None and v.trait_efo_id != VARIANT_TRAIT:
        out.gap(Gap.VARIANT_TRAIT, v.trait_efo_id)
    if v.direction is Direction.RISK:
        out.gap(Gap.UNHARMONISED)
    # The format reads an empty cell as `unknown`, and the registry's upgrade writes that in, minting a version we
    # did not sign: so the export states it, for a nominal variant (counted as a gap) and for one with none stated.
    sig: str = UNSTATED_SIGNIFICANCE if v.stat_significance is None else v.stat_significance.value
    if v.stat_significance is StatSignificance.NOMINAL:
        out.gap(Gap.VARIANT_NOMINAL)
        sig = UNSTATED_SIGNIFICANCE
    # A tier D locus is "not supported": its historical estimate is a study's, never the variant's headline number.
    size, measure = v.effect_size, v.effect_measure
    if row.axes.tier.value is Tier.D and size is not None:
        out.gap(Gap.TIER_D_EFFECT)
        size, measure = None, None
    shared = {
        "rsid": v.rsid, "gene": v.gene or None, "trait_efo_id": trait,
        "negatives": v.negatives, "priority": PRIORITY[row.axes.tier.value], "phenotype": v.phenotype,
        "category": row.axes.mechanism.value, "stat_significance": sig, "effect_size": size,
        "effect_measure": measure, "effect_allele": v.effect_allele, "flags": flags,
        "requires_callable": False, "acmg_sf": False, "actionability": row.axes.actionability.label,
        **_locus(v.locus),
    }
    out_rows = []
    for g in v.genotypes:
        genotype = "/".join(sorted(g.genotype.split("/")))  # 0.8 reads an unphased genotype's alleles sorted
        if genotype != g.genotype:
            out.gap(Gap.GENOTYPE_SORTED, f"{v.rsid} {g.genotype}")
        # 0.8 reads `direction` per genotype row (VariantRow.effective_direction; trimmed_state projects it back to
        # `state`), and the reference example writes it equal to the state. The variant's own direction (the effect
        # allele's, harmonised, D17.4) would contradict a risk or neutral genotype's row, so the row's state goes
        # there; a contested or unknown variant keeps its own.
        direction = v.direction if v.direction in (Direction.CONTESTED, Direction.UNKNOWN) else g.state
        if direction.value != v.direction.value:
            out.gap(Gap.VARIANT_DIRECTION, f"{v.direction.value} to {g.state.value}")
        values = {**shared, "genotype": genotype, "state": g.state, "direction": direction,
                  "conclusion": " ".join(g.conclusion.split())}
        out_rows.append({k: cell(x) for k, x in values.items()})
    return out_rows


def _locus(locus: Locus | None) -> dict[str, object]:
    """The authored coordinate (D29.8), which the compiler verifies against the rsID's loci; empty otherwise."""
    if locus is None:
        return {"chrom": None, "start": None, "ref": None}
    return {"chrom": locus.chrom, "start": locus.start, "ref": locus.ref}


# The reader's projection (RM6; the person, 2026-11-19, the curator's prototype): the rows cite quote ids, decision
# numbers and section marks in line, which `check rows` and every review read, but an app's report shows the study
# cells raw, where "(q1, q2)" or "D11/D13" mean nothing. The export drops the ids from the cells a reader sees;
# wording and numbers stay. The rows keep them; quote_sources.csv keeps the quotes.
_CITE_ID = r"(?:pmid-\d+#q\d+|db-[a-z0-9.-]+?#q\d+|db-[a-z0-9-]+?-[\d.r]+|pmid-\d+|\bq\d+\b|\bD\d+(?:\.\d+)?\b|R-[A-Z]+-\d+|§[\d.]+)"
_CITE_LIST = rf"{_CITE_ID}(?:(?:\s*(?:,|and|to|/|-|–)\s*){_CITE_ID})*"
CITE_ID = re.compile(_CITE_ID)
READER_CELLS = ("statistical_test", "population", "effect_unit")


_ROW_NUM = r"rows?\s+\d+(?:\s*(?:,|and)\s*\d+)*"
ROW_REF = re.compile(rf"\b{_ROW_NUM}")


def _row_names(text: str, names: dict[int, str] | None) -> str:
    """A row number means nothing to a reader: "(row 25)" and "as (at) row 40" go like an id; "row 38's lead"
    becomes "the <name> locus's lead", from the rows' own names; a number no row holds becomes "another locus"."""
    t = re.sub(rf"\s*\(\s*{_ROW_NUM}\s*\)", "", text)
    t = re.sub(rf"\s*[;,]?\s*\bas\s+at\s+{_ROW_NUM}(?:'s)?", "", t)
    t = re.sub(rf"\s*[;,]?\s*\bas\s+{_ROW_NUM}(?:'s)?(?=\s*(?:[;,.)]|$))", "", t)  # "as row 40)" ends a clause

    def named(m: re.Match[str]) -> str:
        known = [names[n] for n in map(int, re.findall(r"\d+", m.group(1))) if names and n in names]
        poss = m.group(2) or ""
        if not known:
            return f"another locus{poss}"
        if len(known) == 1:
            return f"the {known[0]} locus{poss}"
        return f"the {', '.join(known[:-1])} and {known[-1]} loci{poss}"

    return re.sub(rf"\b({_ROW_NUM})('s)?", named, t)


def reader_text(text: str | None, names: dict[int, str] | None = None) -> str | None:
    """`text` with its in-line citation ids and row numbers taken out, for a cell a report shows; None stays None.
    `names`: locus id to locus name, for "row N" references."""
    if text is None:
        return None
    t = _row_names(text, names)
    t = re.sub(rf"\s*\(\s*{_CITE_LIST}\s*\)", "", t)  # "(q1, q2)"
    t = re.sub(rf"\(\s*{_CITE_LIST}\s*[;,]\s*", "(", t)  # "(q345; derived)" -> "(derived)"
    t = re.sub(rf"\s*[;,]\s*{_CITE_LIST}\s*\)", ")", t)  # "(derived; q3)" -> "(derived)"
    t = re.sub(rf"(^|;\s*){_CITE_LIST}\s*[:;]\s*", r"\1", t)  # "D11/D13; ..." as a lead-in
    t = re.sub(rf"\s*[;,]?\s*\b(?:as|by|under|per|see|on)\s+{_CITE_LIST}", "", t)
    t = re.sub(rf"\s*{_CITE_LIST}", "", t)
    t = re.sub(r"\(\s*\)", "", t)
    t = re.sub(r"\s+([;,.)])", r"\1", t)
    t = re.sub(r"[;,]\s*([;,])", r"\1", t)
    t = re.sub(r"\(\s*[;,]\s*", "(", t)  # "(, derived)" where the first item was an id
    t = re.sub(r"\s*[;,]\s*\)", ")", t)  # "(Table 1,)"
    t = re.sub(r"[;,]\s*[;,]\s*", "; ", t)  # ";, derived"
    t = re.sub(r"\(\s*\)", "", t)
    return re.sub(r"\s{2,}", " ", t).strip(" ;,") or None


def _study_row(s: Study, note: Note, out: Export, locus: Locus | None = None, marker: str | None = None, names: dict[int, str] | None = None) -> dict[str, str]:
    """`marker`: the trait of a D32 marker variant, which a BIOMARKER study of that variant carries."""
    head = note.head
    tests: list[str] = []
    if s.study_design in PERCENTILE:  # 0.8 has no percentile cell: it leads statistical_test (the compiler's RM140)
        tests.append(f"cases at or beyond the {PERCENTILE[s.study_design]} survival percentile")
        out.gap(Gap.PERCENTILE_TEST)
    sig = s.stat_significance
    if sig is StatSignificance.NOMINAL:
        sig = StatSignificance.SIGNIFICANT
        tests.append(NOMINAL_TEST)
        out.gap(Gap.STUDY_NOMINAL)
    if s.p_one_sided is not None:
        tests.append(f"one-sided p {cell(s.p_one_sided)} in the discovery's direction")
        out.gap(Gap.ONE_SIDED)
    if s.statistical_test:
        tests.append(s.statistical_test)
    trait = marker if marker and s.phenotype_class is PhenotypeClass.BIOMARKER else STUDY_TRAIT.get(s.phenotype_class)
    if trait is None:
        out.gap(Gap.TRAIT_UNMAPPED, s.phenotype_class.value)
    conclusion = trend = None
    if s.direction is not None:
        if s.effect_size is None and s.effect_allele and s.direction in SIDE:
            # just-dna-lite reads no effect_direction yet (2026-12-07), so the sentence stays beside the column
            conclusion = f"{s.effect_allele} on the {SIDE[s.direction]} side"
            if trait in LONGER_IS_MORE:
                trend = TREND[s.direction]
            else:
                out.gap(Gap.DIRECTION_IN_CONCLUSION, s.phenotype_class.value)
        elif s.effect_size is not None and s.effect_allele:
            out.gap(Gap.DIRECTION_BY_EFFECT)
        else:
            out.gap(Gap.DIRECTION_UNWRITTEN, s.direction.value)
    unit = s.effect_unit
    if unit and DERIVED.search(unit):
        unit = DERIVED_UNIT
        out.gap(Gap.DERIVED_EFFECT)
    n_cases = s.n_cases
    if n_cases is not None and s.study_design in COX and (s.age_min is not None or s.age_max is not None):
        n_cases = None
        out.gap(Gap.COX_BAND_CASES)
    quote = None
    if s.quote is None:
        out.gap(Gap.QUOTE_ABSENT, s.quote_absent.value if s.quote_absent else "")
    else:
        quote = note.quotes[s.quote].text
    values = {
        "rsid": s.rsid, "pmid": head.pmid if head.pmid is not None else "NONE",
        "doi": head.doi if head.pmid is None else None, "proxy_rsid": s.proxy_rsid,
        "phenotype_class": s.phenotype_class, "trait_efo_id": trait, "effect_allele": s.effect_allele,
        "effect_size": s.effect_size, "effect_measure": s.effect_measure, "effect_unit": unit,
        "p_value": s.p_value, "p_value_num": s.p_value_num, "sample_size": s.sample_size,
        "sample_unit": s.sample_unit, "n_cases": n_cases, "age_min": s.age_min, "age_max": s.age_max,
        "age_of": s.age_of, "stratum": s.stratum, "stratum_level": s.stratum_level, "ancestry": list(s.ancestry),
        "population": s.population, "study_design": s.study_design, "statistical_test": "; ".join(tests) or None,
        "conclusion": conclusion, "provenance_quote": quote, "curator": s.curator, "stat_significance": sig,
        **_locus(locus), "effect_direction": trend,
    }
    for k in READER_CELLS:
        values[k] = reader_text(values[k], names)
    return {k: cell(x) for k, x in values.items()}


def _quote_row(s: Study, note: Note) -> dict[str, str]:
    q = note.quotes[s.quote] if s.quote is not None else None
    values = {
        "rsid": s.rsid, "pmid": note.head.pmid if note.head.pmid is not None else "NONE",
        "doi": note.head.doi if note.head.pmid is None else None, "note": note.head.key, "quote_id": s.quote,
        "reading": q.reading.isoformat() if q else None, "depth": q.depth if q else None,
        "quote_absent": s.quote_absent,
    }
    return {k: cell(x) for k, x in values.items()}


def _pair_rows(row: Row, out: Export) -> None:
    """D33: the row's named versions and its pairs, as 0.8's haplotypes.csv and diplotypes.csv rows."""
    for h in row.haplotypes:
        for a in h.alleles:
            values = {"haplotype_name": h.name, "gene": h.gene, "rsid": a.rsid, "allele": a.allele}
            if _parsed(HaplotypeRow, values, f"{h.gene} {h.name} {a.rsid}", out) is not None:
                out.haplotypes.append(values)
    for d in row.diplotypes:
        values = {"gene": d.gene, "haplotype_a": d.pair[0], "haplotype_b": d.pair[1],
                  "trait_efo_id": d.trait_efo_id or VARIANT_TRAIT, "direction": d.state.value, "phenotype": d.phenotype,
                  "conclusion": " ".join(d.conclusion.split()), "negatives": d.negatives,
                  "category": row.axes.mechanism.value.value}
        if _parsed(DiplotypeRow, values, f"{d.gene} {'/'.join(d.pair)}", out) is not None:
            out.diplotypes.append(values)


def _parsed(model: type[VariantRow] | type[StudyRow] | type[HaplotypeRow] | type[DiplotypeRow], values: dict[str, str], where: str, out: Export) -> object | None:
    """0.8's own model over the cells as the compiler would read them from the CSV; a refusal is a gap."""
    try:
        return model.model_validate({k: x for k, x in values.items() if x != ""})
    except ValidationError as e:
        first = e.errors()[0]
        out.gap(Gap.REFUSED, f"{model.__name__} {where}: {'.'.join(map(str, first['loc'])) or 'row'}: {first['msg']}")
        return None


def _rsid_key(rsid: str) -> tuple[int, str]:
    return (int(rsid[2:]) if rsid[2:].isdigit() else -1, rsid)


def _sort_key(columns: tuple[str, ...], second: str) -> Callable[[dict[str, str]], tuple]:
    def key(r: dict[str, str]) -> tuple:
        return (_rsid_key(r["rsid"]), r[second], tuple(r[c] for c in columns))
    return key


def load_rows(rows: Path) -> list[Row]:
    if not rows.is_dir():
        raise FileNotFoundError(f"no rows directory: {rows}")
    out: list[Row] = []
    for path in sorted(rows.glob("*.yaml")):
        try:
            out.append(Row.model_validate(yaml.safe_load(path.read_text(encoding="utf-8"))))
        except (ValidationError, yaml.YAMLError) as e:
            raise ExportError(f"{path}: does not parse (run `loci check rows`): {str(e).splitlines()[0]}") from e
    return out


def export(rows: Path, corpus: Path) -> Export:
    """The projection, in memory. Raises ExportError on a real error; everything else is a counted Gap."""
    notes, findings = load_corpus(corpus)
    if findings:
        raise ExportError("; ".join(f"{f.path.name}: {f.detail}" for f in findings))
    out = Export()
    loaded = load_rows(rows)
    exported_rsids: set[str] = set()
    for row in loaded:
        out.gap(Gap.AXIS_AGE)
        out.gap(Gap.AXIS_OUTCOME)
        if row.second_signal_of is not None:
            out.gap(Gap.SECOND_SIGNAL, str(row.second_signal_of))
        for folded in row.also_loci:
            out.gap(Gap.ALSO_LOCI, str(folded))
        flags = _flags(row, out)
        _pair_rows(row, out)
        for v in row.variants:
            for values in _variant_rows(row, v, flags, out):
                if _parsed(VariantRow, values, f"{v.rsid} {values['genotype']}", out) is not None:
                    out.variants.append(values)
                    exported_rsids.add(v.rsid)
    names = {r.locus_id: r.locus_name for r in loaded}
    for row in loaded:
        loci = {v.rsid: v.locus for v in row.variants}
        markers = {v.rsid: t for v in row.variants if (t := marker_trait(row, v)) != VARIANT_TRAIT}
        for s in row.studies:
            note = notes.get(s.note)
            if note is None or (s.quote is not None and s.quote not in note.quotes):
                raise ExportError(f"locus {row.locus_id} study {s.rsid}: {s.cite or s.note} is not in the corpus (run `loci check rows`)")
            values = _study_row(s, note, out, loci.get(s.rsid), markers.get(s.rsid), names)
            if _parsed(StudyRow, values, f"{s.rsid} {s.note}", out) is None:
                continue
            if s.rsid not in exported_rsids:
                out.gap(Gap.ORPHAN, s.rsid)
            out.studies.append(values)
            out.quotes.append(_quote_row(s, note))
    out.variants.sort(key=_sort_key(VARIANT_COLUMNS, "genotype"))
    out.studies.sort(key=_sort_key(STUDY_COLUMNS, "pmid"))
    out.quotes.sort(key=_sort_key(QUOTE_COLUMNS, "pmid"))
    out.haplotypes.sort(key=lambda x: (x["gene"], x["haplotype_name"], _rsid_key(x["rsid"]), x["allele"]))
    out.diplotypes.sort(key=lambda x: (x["gene"], x["haplotype_a"], x["haplotype_b"], x["trait_efo_id"]))
    _compiler_checks(out)
    return out


def _compiler_checks(out: Export) -> None:
    """Two of the compiler's checks on studies.csv, reported here as gaps so the export names them before validate
    does: the duplicate rule (`_distinct_study_rows`: two rows under one (rsid, citation) are two claims only when
    some narrowing cell is stated in both and differs), and p_value against p_value_num (within 1 %). Neither value
    is changed: the row holds both, and which is right is the curator's to settle."""
    seen: dict[tuple[str, str], list[StudyRow]] = {}
    every: list[StudyRow] = []
    for values in out.studies:
        parsed = StudyRow.model_validate({k: x for k, x in values.items() if x != ""})
        siblings = seen.setdefault((values["rsid"], values["pmid"] + values["doi"]), [])
        if any(not _distinct_study_rows(parsed, sib) for sib in siblings):
            out.gap(Gap.DUPLICATE, f"{values['rsid']} {values['pmid'] if values['pmid'] != 'NONE' else values['doi']}")
        siblings.append(parsed)
        every.append(parsed)
    _, disagree = _check_p_value_num(every, strict=False)
    for message in disagree:
        out.gap(Gap.P_DISAGREE, str(message).split(":")[0])


def render(rows: list[dict[str, str]], columns: tuple[str, ...]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(columns), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def write(result: Export, outdir: Path) -> dict[str, int]:
    """Write the files into `outdir`; returns rows written per file. haplotypes.csv and diplotypes.csv (D33) are
    written only when a row defines pairs: an empty table is not written, and one left from an earlier export is
    not removed."""
    outdir.mkdir(parents=True, exist_ok=True)
    files = {
        "variants.csv": (result.variants, VARIANT_COLUMNS),
        "studies.csv": (result.studies, STUDY_COLUMNS),
        "quote_sources.csv": (result.quotes, QUOTE_COLUMNS),
    }
    if result.haplotypes or result.diplotypes:
        files["haplotypes.csv"] = (result.haplotypes, HAPLOTYPE_COLUMNS)
        files["diplotypes.csv"] = (result.diplotypes, DIPLOTYPE_COLUMNS)
    for name, (rows, columns) in files.items():
        (outdir / name).write_text(render(rows, columns), encoding="utf-8")
    return {name: len(rows) for name, (rows, _) in files.items()}
