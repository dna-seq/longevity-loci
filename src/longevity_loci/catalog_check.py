"""Our study lines beside the GWAS Catalog's entry for the same paper and variant: P, allele and the sign of the
effect. It reports for a person to read and writes nothing: the Catalog often records another analysis of the same
table (a combined sample, another percentile), so a difference is a question and never a verdict on either side."""

from __future__ import annotations

import csv
import math
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

from longevity_loci.fetch import Outcome
from longevity_loci.sweep_run import Answer, ask

ASSOCIATIONS = "https://www.ebi.ac.uk/gwas/rest/api/v2/associations?pubmed_id={pmid}&size=50&page={page}"  # 200 a page stalls
PARALLEL = 4
COMPLEMENT = str.maketrans("ACGT", "TGCA")


class Seen(StrEnum):
    AGREES = "agrees"  # one entry has our P, and its effect has our sign once both are put on one allele
    SIGN = "sign_differs"  # one entry has our P and the opposite sign: read both
    P_ONLY = "p_only"  # one entry has our P; an allele or an effect is missing or cannot be matched
    OTHER_P = "other_p"  # the paper's variant is there with other P values: usually another analysis
    NOT_LISTED = "not_listed"  # the paper is there without this variant, or not there at all
    NO_KEY = "no_key"  # the line has no PubMed id or no numeric P to ask by
    UNKNOWN = "unknown"  # the Catalog did not answer for the paper


@dataclass(frozen=True)
class Compared:
    seen: Seen
    rsid: str
    pmid: str
    detail: str = ""


@dataclass(frozen=True)
class Paper:
    entries: tuple[dict, ...] = ()
    failure: Outcome | None = None
    detail: str = ""


def paper_entries(pmid: str, asked: Callable[[str], Answer] = ask) -> Paper:
    entries: list[dict] = []
    page = 0
    while True:
        answer = asked(ASSOCIATIONS.format(pmid=pmid, page=page))
        if answer.data is None:
            return Paper(failure=answer.failure, detail=answer.detail)
        paging = answer.data.get("page")
        if not isinstance(paging, dict) or "totalPages" not in paging:
            return Paper(failure=Outcome.MALFORMED, detail="no page.totalPages in the Catalog's answer")
        entries += (answer.data.get("_embedded") or {}).get("associations", [])
        page += 1
        if page >= int(paging["totalPages"]):
            return Paper(tuple(entries))


def _entry_sign(entry: dict, ratio_wanted: bool) -> int | None:
    """The sign of an entry's effect on its own allele: an odds ratio against 1, or a beta's 'increase'/'decrease'.
    None where it is on the other kind of scale than ours: a hazard ratio above 1 and years lost say one thing."""
    ratio = str(entry.get("or_value") or "").strip()
    if ratio not in ("", "-"):
        return _sign(math.log(float(ratio))) if ratio_wanted else None
    if ratio_wanted:
        return None
    beta = str(entry.get("beta") or "")
    return 1 if beta.endswith("increase") else -1 if beta.endswith("decrease") else None


def _sign(x: float) -> int | None:
    return None if x == 0 else 1 if x > 0 else -1


def _our_sign(line: dict[str, str]) -> int | None:
    if not line["effect_size"]:
        return None
    size = float(line["effect_size"])
    return _sign(size) if line["effect_measure"] == "beta" else _sign(math.log(size)) if size > 0 else None


def compare(line: dict[str, str], paper: Paper, alleles: frozenset[str]) -> Compared:
    """One study line against its paper's entries. `alleles` are the variant's own, known only where the study
    reports the variant itself: with them a Catalog allele on the other strand is told from the other allele."""
    rsid, pmid = line["proxy_rsid"] or line["rsid"], line["pmid"]
    if not pmid.isdigit() or not line["p_value_num"]:
        return Compared(Seen.NO_KEY, rsid, pmid)
    if paper.failure is not None:
        return Compared(Seen.UNKNOWN, rsid, pmid, f"{paper.failure.value} {paper.detail}".strip())
    named = [(e, a.get("effect_allele")) for e in paper.entries for a in e.get("snp_allele") or [] if a.get("rs_id") == rsid]
    if not named:
        return Compared(Seen.NOT_LISTED, rsid, pmid)
    p = float(line["p_value_num"])
    same = [(e, a) for e, a in named if e.get("p_value") and abs(e["p_value"] - p) <= 0.51 * 10 ** e["pvalue_exponent"]]
    if not same:
        return Compared(Seen.OTHER_P, rsid, pmid, f"ours {p:g}, the Catalog's {', '.join(f'{x:g}' for x in sorted({e['p_value'] for e, _ in named if e.get('p_value')}))}")
    ours, sign = line["effect_allele"], _our_sign(line)
    differs = ""
    for entry, theirs in same:
        its = _entry_sign(entry, line["effect_measure"] != "beta")
        if theirs and alleles and theirs not in alleles and theirs.translate(COMPLEMENT) in alleles:
            theirs = theirs.translate(COMPLEMENT)
        known = theirs in alleles if alleles else theirs == ours or (theirs or "").translate(COMPLEMENT) != ours
        if not ours or sign is None or its is None or theirs in (None, "", "?") or not known:
            continue
        if sign == (its if theirs == ours else -its):
            return Compared(Seen.AGREES, rsid, pmid)
        differs = f"P {p:g}: ours {ours} {line['effect_measure']} {line['effect_size']}, the Catalog's {theirs} {entry.get('or_value') if str(entry.get('or_value') or '-') != '-' else entry.get('beta')}"
    return Compared(Seen.SIGN, rsid, pmid, differs) if differs else Compared(Seen.P_ONLY, rsid, pmid)


def compare_module(module: Path, asked: Callable[[str], Answer] = ask) -> list[Compared]:
    """Every line of `studies.csv`, in its order."""
    with (module / "studies.csv").open(newline="", encoding="utf-8") as f:
        lines = list(csv.DictReader(f))
    alleles: dict[str, set[str]] = {}
    with (module / "variants.csv").open(newline="", encoding="utf-8") as f:
        for v in csv.DictReader(f):
            alleles.setdefault(v["rsid"], set()).update(v["genotype"].split("/"))
    pmids = sorted({s["pmid"] for s in lines if s["pmid"].isdigit()})
    with ThreadPoolExecutor(PARALLEL) as pool:
        papers = dict(zip(pmids, pool.map(lambda p: paper_entries(p, asked), pmids), strict=True))
    return [compare(s, papers.get(s["pmid"], Paper()), frozenset() if s["proxy_rsid"] else frozenset(alleles.get(s["rsid"], ()))) for s in lines]
