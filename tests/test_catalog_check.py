"""The comparison with the GWAS Catalog, on entries it gave on 2026-12-28 (assets/catalog) and the module's own lines."""

from __future__ import annotations

import csv
import json
from pathlib import Path

import pytest

from longevity_loci.catalog_check import Paper, Seen, compare, paper_entries
from longevity_loci.fetch import Outcome
from longevity_loci.sweep_run import Answer

ROOT = Path(__file__).resolve().parents[1]
ENTRIES: dict[str, list[dict]] = json.loads((ROOT / "assets" / "catalog" / "associations.json").read_text(encoding="utf-8"))


def line(rsid: str, pmid: str, p: float) -> dict[str, str]:
    with (ROOT / "module" / "studies.csv").open(newline="", encoding="utf-8") as f:
        for s in csv.DictReader(f):
            if s["rsid"] == rsid and s["pmid"] == pmid and s["p_value_num"] and float(s["p_value_num"]) == p:
                return s
    pytest.skip(f"the module holds no line of {rsid} in {pmid} with P {p:g} today")


def seen(s: dict[str, str], alleles: str, entries: list[dict] | None = None) -> Seen:
    return compare(s, Paper(tuple(ENTRIES[s["pmid"]] if entries is None else entries)), frozenset(alleles)).seen


def test_a_mirrored_effect_on_the_other_allele_agrees_and_a_flipped_one_is_named() -> None:
    """Liu's centenarians: ours is G 0.602, the Catalog's C 1.661, on a C/G variant, so C is the other allele and
    not G on the other strand. With either side's effect inverted the signs no longer meet."""
    s = line("rs2440012", "26912274", 3.73e-08)
    assert float(s["effect_size"]) < 1 and seen(s, "CG") is Seen.AGREES
    assert seen(s | {"effect_size": str(1 / float(s["effect_size"]))}, "CG") is Seen.SIGN
    assert seen(s | {"effect_allele": "C"}, "CG") is Seen.SIGN
    years = [e | {"or_value": None, "beta": "0.4 years decrease"} for e in ENTRIES["26912274"]]
    assert seen(s, "CG", years) is Seen.P_ONLY, "a ratio and a difference in years have no common sign"


def test_an_allele_on_the_other_strand_is_read_on_ours() -> None:
    """rs15285 is C/T here and the Catalog names G, C's complement; it gives no effect, so only the P is compared.
    Given one, G is read as our C and not as the other allele."""
    s = line("rs15285", "31484785", 8.455e-10)
    assert seen(s, "CT") is Seen.P_ONLY
    up = [e | {"beta": "0.0127 unit increase"} for e in ENTRIES["31484785"]]
    assert float(s["effect_size"]) > 0 and seen(s, "CT", up) is Seen.AGREES
    assert seen(s | {"effect_size": "-0.0127"}, "CT", up) is Seen.SIGN


def test_another_analysis_a_missing_variant_and_no_answer_stay_apart() -> None:
    s = line("rs7676745", "31413261", 4.3e-08)
    assert seen(s, "AG") is Seen.OTHER_P, "the Catalog holds the trans-ethnic 2e-7"
    assert seen(s | {"rsid": "rs1"}, "AG") is Seen.NOT_LISTED
    assert compare(s, Paper(failure=Outcome.UNREACHABLE), frozenset("AG")).seen is Seen.UNKNOWN
    assert seen(s | {"p_value_num": ""}, "AG") is Seen.NO_KEY


def test_a_paper_is_read_to_its_last_page_and_a_failure_is_not_an_empty_paper() -> None:
    e = ENTRIES["26912274"]
    pages = {0: {"_embedded": {"associations": e[:1]}, "page": {"totalPages": 2}}, 1: {"_embedded": {"associations": e[1:]}, "page": {"totalPages": 2}}}
    assert list(paper_entries("26912274", lambda u: Answer(pages[int(u.rsplit("=", 1)[1])])).entries) == e
    assert paper_entries("1", lambda u: Answer({"page": {"totalPages": 0}})) == Paper()
    assert paper_entries("1", lambda u: Answer(None, Outcome.UNREACHABLE, "down")).failure is Outcome.UNREACHABLE
    assert paper_entries("1", lambda u: Answer({})).failure is Outcome.MALFORMED
