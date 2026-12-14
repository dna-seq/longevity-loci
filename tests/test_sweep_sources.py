"""The sweep's other sources. The services are stubbed with the answers they give (pages, a count that does not
match, a service down, Crossref's 404); the code under test runs for real, the patterns from the ledger itself and
the known records from this repository's own files."""

from __future__ import annotations

import csv
import io
import json
import urllib.error
import urllib.parse
from datetime import date
from pathlib import Path

import pytest

from longevity_loci import fetch as fetch_mod
from longevity_loci import sweep_run, sweep_sources
from longevity_loci.fetch import Outcome
from longevity_loci.sweep import read_ledger
from longevity_loci.sweep_run import known_set
from longevity_loci.sweep_sources import by_authors, catalog, catalog_known, listing, title_terms, track_preprints, watch_one

ROOT = Path(__file__).resolve().parents[1]
QUERIES = read_ledger(ROOT / "assets" / "sweep" / "SEARCHES.md")  # the ledger as it stood on 2026-12-01
LO, HI = date(2026, 11, 17), date(2026, 11, 30)


@pytest.fixture(autouse=True)
def no_waiting(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sweep_run.time, "sleep", lambda s: None)
    monkeypatch.setattr(sweep_sources.time, "sleep", lambda s: None)


def http(code: int) -> urllib.error.HTTPError:
    return urllib.error.HTTPError("u", code, "x", {}, io.BytesIO())  # type: ignore[arg-type]


def serve(monkeypatch: pytest.MonkeyPatch, answer) -> list[str]:
    urls: list[str] = []

    def get(url: str, timeout: float) -> bytes:
        urls.append(url)
        got = answer(url)
        if isinstance(got, BaseException):
            raise got
        return got if isinstance(got, bytes) else json.dumps(got).encode()

    monkeypatch.setattr(fetch_mod, "_get", get)
    return urls


def study(acc: str, pmid: str) -> dict:
    return {"accession_id": acc, "pubmed_id": pmid, "disease_trait": "t"}


def test_the_catalog_lists_each_study_once_and_names_the_papers_no_file_knows(monkeypatch: pytest.MonkeyPatch) -> None:
    known = catalog_known(ROOT)
    in_queue = next(p for p in sorted(known - known_set(ROOT).ids) if p.isdigit())  # named only in the scout's prose
    new = str(max(int(i) for i in known if i.isdigit()) + 1)
    first, second = QUERIES.catalog[0], QUERIES.catalog[1]

    def answer(url: str) -> dict:
        q = dict(urllib.parse.parse_qsl(url.split("?")[1]))
        if q["efo_id"] == first:  # two pages
            page = [[study("G1", in_queue), study("G2", new)], [study("G3", new)]][int(q["page"])]
            return {"_embedded": {"studies": page}, "page": {"totalElements": 3, "totalPages": 2}}
        if q["efo_id"] == second:  # one study shared with the first trait, and a count the list does not reach
            return {"_embedded": {"studies": [study("G2", new)]}, "page": {"totalElements": 2, "totalPages": 1}}
        return {"page": {"totalElements": 0, "totalPages": 0}}

    serve(monkeypatch, answer)
    got = catalog(QUERIES, ROOT)
    assert list(got.studies) == ["G1", "G2", "G3"] and got.by_pmid == dict(sorted({in_queue: ["G1"], new: ["G2", "G3"]}.items()))
    assert got.unknown_pmids == (new,)
    assert [t.complete for t in got.traits] == [True, False] + [True] * (len(QUERIES.catalog) - 2)


@pytest.mark.parametrize(("fault", "outcome"), [(http(503), Outcome.UNREACHABLE), (http(400), Outcome.REFUSED), (b"<html>", Outcome.MALFORMED), ({"_embedded": {}}, Outcome.MALFORMED)])
def test_a_trait_the_catalog_did_not_answer_is_unknown(monkeypatch: pytest.MonkeyPatch, fault: object, outcome: Outcome) -> None:
    down = QUERIES.catalog[-1]
    serve(monkeypatch, lambda url: fault if down in url else {"_embedded": {"studies": [study("G1", "1")]}, "page": {"totalElements": 1, "totalPages": 1}})
    got = catalog(QUERIES, ROOT)
    lost = got.traits[-1]
    assert (lost.failure, lost.total, lost.complete) == (outcome, None, None) and lost.detail
    assert all(t.complete is True for t in got.traits[:-1]) and list(got.studies) == ["G1"]


def record(doi: str, version: str, title: str, abstract: str = "") -> dict:
    return {"doi": doi, "version": version, "title": title, "abstract": abstract, "date": "2026-11-20", "published": "NA"}


def test_a_listing_is_read_to_its_end_and_matched_by_the_ledgers_patterns(monkeypatch: pytest.MonkeyPatch) -> None:
    held = sorted(known_set(ROOT).dois)[0]
    pages = [
        [record("10.1/a", "1", "A GWAS of longevity in 500 adults"), record("10.1/b", "1", "Lifespan of batteries"), record(held.upper(), "1", "Centenarian exome", "a variant")],
        [record("10.1/a", "2", "A GWAS of longevity in 500 adults, revised"), record("10.1/c", "1", "Yeast", "the locus extends life span")],
    ]
    total = sum(len(p) for p in pages)

    def answer(url: str) -> dict:
        cursor = int(url.rsplit("/", 1)[1])
        assert f"/medrxiv/{LO.isoformat()}/{HI.isoformat()}/" in url
        page = pages[0] if cursor == 0 else pages[1] if cursor == len(pages[0]) else []
        return {"messages": [{"total": str(total)}], "collection": page}

    serve(monkeypatch, answer)
    got = listing(QUERIES, ROOT, "medrxiv", LO, HI)
    assert (got.records, got.total, got.dois, got.complete) == (total, total, total - 1, True)
    assert [(d["doi"], d["version"], d["human"], d["known"]) for d in got.matched] == [("10.1/a", "2", True, False), (held.upper(), "1", False, True), ("10.1/c", "1", False, False)]


def test_a_listing_cut_short_or_unanswered_says_so(monkeypatch: pytest.MonkeyPatch) -> None:
    one = [record("10.1/a", "1", "A GWAS of longevity")]
    serve(monkeypatch, lambda url: {"messages": [{"total": "5"}], "collection": one if url.endswith("/0") else []})
    short = listing(QUERIES, ROOT, "biorxiv", LO, HI)
    assert (short.records, short.total, short.complete, short.failure) == (1, 5, False, None)
    serve(monkeypatch, lambda url: {"messages": [{"total": "5"}], "collection": one} if url.endswith("/0") else http(503))
    lost = listing(QUERIES, ROOT, "biorxiv", LO, HI)
    assert (lost.records, lost.total, lost.complete, lost.failure) == (1, 5, None, Outcome.UNREACHABLE) and not lost.matched
    serve(monkeypatch, lambda url: {"messages": []})
    assert listing(QUERIES, ROOT, "biorxiv", LO, HI).failure is Outcome.MALFORMED


def test_track_es_preprints_are_its_rows_with_no_pmid() -> None:
    with (ROOT / sweep_run.EVIDENCE / "E_preprints_2025_2026_evidence.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    got = track_preprints(ROOT)
    assert got and {d for _, d, _ in got} == {r["doi"].strip() for r in rows if not r["pmid"].strip()}
    assert len(got) + sum(1 for r in rows if r["pmid"].strip()) == len(rows)
    with pytest.raises(FileNotFoundError):
        track_preprints(ROOT / "docs")


def services(crossref: object, medrxiv: object, biorxiv: object, epmc: object):
    def answer(url: str) -> object:
        if "crossref" in url:
            return crossref
        if "/medrxiv/" in url:
            return medrxiv
        if "/biorxiv/" in url:
            return biorxiv
        return epmc

    return answer


def test_a_preprint_is_asked_each_way_and_a_check_that_did_not_run_is_unknown(monkeypatch: pytest.MonkeyPatch) -> None:
    doi = track_preprints(ROOT)[0][1].replace(track_preprints(ROOT)[0][1].split("/")[0], "10.64898")
    versions = {"collection": [{"version": "1", "date": "2026-01-01", "published": "NA"}, {"version": "2", "date": "2026-02-01", "published": "10.1/pub"}]}
    hits = {"resultList": {"result": [{"id": "1", "source": "MED", "title": "T", "journalTitle": "J"}]}}
    urls = serve(monkeypatch, services({"message": {"relation": {"is-preprint-of": [{"id": "10.1/pub"}]}, "title": ["A title, with: marks"]}}, {"collection": []}, versions, hits))
    got = watch_one("who", doi, "")
    assert got.crossref == {"is-preprint-of": ["10.1/pub"]} and got.rxiv == {"server": "biorxiv", "versions": 2, "last_version": "2", "date": "2026-02-01", "published": "10.1/pub"}
    assert got.epmc_title == [["1", "MED", "T", "J"]]
    assert [u.split(":")[0] for u in got.unknown] == [f"{doi} Europe PMC by author"], "the DOI's answer holds no preprint record to read authors from"
    assert any("A+title+with+marks" in u.replace("++", "+") for u in urls), "the title Crossref gave is the one searched"

    serve(monkeypatch, services(http(404), {"collection": []}, {"collection": []}, {"resultList": {"result": []}}))
    absent = watch_one("who", doi, "A title")
    assert (absent.crossref, absent.rxiv, absent.epmc_title, absent.epmc_doi) == ("not held by Crossref", "no record", "none", []) and len(absent.unknown) == 1

    serve(monkeypatch, services(http(503), http(503), {"collection": []}, http(500)))
    lost = watch_one("who", doi, "A title")
    assert len(lost.unknown) == 5 and all(str(v).startswith("unknown:") for v in (lost.crossref, lost.rxiv, lost.epmc_title, lost.epmc_doi, lost.epmc_authors))

    serve(monkeypatch, services({"message": {}}, {"collection": []}, {"collection": []}, {"resultList": {"result": []}}))
    untitled = watch_one("who", "10.21203/rs.3.rs-1/v1", "")
    assert untitled.crossref == "no relation" and untitled.rxiv == "not covered (not bioRxiv or medRxiv)"
    assert [u.split(":")[0] for u in untitled.unknown] == [f"{untitled.doi} Europe PMC by title", f"{untitled.doi} Europe PMC by author"], "no preprint record, no authors: unknown, not none"


# The preprint the four checks called unpublished, and the two papers Europe PMC gave on 2026-12-14 for its last
# author with HLA in title or abstract: the first is its published version, under another title and with the first
# author named another way; no relation is registered on either DOI.
PREPRINT = {"id": "PPR997375", "source": "PPR", "firstPublicationDate": "2025-03-31",
            "title": "Cognitively healthy centenarians are characterized by lower frequencies of six disease-associated  <i>HLA</i>  alleles",
            "authorList": {"author": [{"fullName": "Sirvent DÁ"}, {"fullName": "Tesi N"}, {"fullName": "Holstege H"}]}}
LATER = [{"id": "43119958", "source": "MED", "firstPublicationDate": "2026-08-20", "authorString": "Álvarez Sirvent D, Tesi N, Hulsman M, Holstege H.",
          "title": "Carrying specific HLA alleles decreases the chance of reaching healthy old age."},
         {"id": "42761049", "source": "MED", "firstPublicationDate": "2026-09-17", "authorString": "Reus LM, Jiang C, Vilor-Tejedor N, Holstege H.",
          "title": "CSF proteomic quantitative trait loci mapping reveals genetic insights into Alzheimer's disease."}]


def europe_pmc(hits: list[dict], count: int | None = None):
    """Europe PMC as it answered: nothing for the preprint's own spelling of its first author, the DOI's record,
    else the later papers."""

    def answer(url: str) -> object:
        query = urllib.parse.parse_qs(urllib.parse.urlparse(url).query).get("query", [""])[0]
        if "crossref" in url or "biorxiv.org" in url:
            return {"collection": [], "message": {}}
        if query.startswith("DOI:"):
            return {"hitCount": 1, "resultList": {"result": [PREPRINT]}}
        if "Sirvent" in query or not query.startswith("AUTH:"):
            return {"hitCount": 0, "resultList": {"result": []}}
        return {"hitCount": len(hits) if count is None else count, "resultList": {"result": hits}}

    return answer


def test_a_paper_under_a_new_title_is_a_candidate_by_its_last_author_and_a_term(monkeypatch: pytest.MonkeyPatch) -> None:
    assert title_terms(PREPRINT["title"]) == ["HLA"]
    assert title_terms("Rare genetic associations with human lifespan, by GWAS") == ["associations", "lifespan"], "no symbol: the long words"
    urls = serve(monkeypatch, europe_pmc(LATER))
    got = watch_one("Alvarez Sirvent", "10.1101/2025.03.30.25324899", PREPRINT["title"])
    assert got.epmc_title == "none", "the title search finds nothing: the paper has another title"
    asked = urllib.parse.parse_qs(urllib.parse.urlparse(urls[-1]).query)["query"][0]
    assert asked == got.epmc_authors["query"] and 'AUTH:"Holstege H"' in asked and "NOT SRC:PPR" in asked and "FIRST_PDATE:[2025-03-31 TO" in asked
    assert got.epmc_authors["count"] == len(LATER) and not got.cut and not [u for u in got.unknown if "author" in u]
    shared = {c[0]: c[3] for c in got.epmc_authors["candidates"]}
    assert shared == {"43119958": True, "42761049": False}, "the first author is compared by surname, across the two spellings"

    serve(monkeypatch, europe_pmc(LATER, count=40))
    assert watch_one("", "10.1101/2025.03.30.25324899", "").cut == ["10.1101/2025.03.30.25324899 Europe PMC by author: 2 of 40"]
    serve(monkeypatch, europe_pmc([]))
    assert watch_one("", "10.1101/2025.03.30.25324899", "").epmc_authors == "none"


def test_the_author_check_says_unknown_when_it_has_nothing_to_search_by(monkeypatch: pytest.MonkeyPatch) -> None:
    urls = serve(monkeypatch, europe_pmc(LATER))
    assert str(by_authors(None, "A title on HLA")).startswith("unknown:") and str(by_authors(PREPRINT | {"authorList": {}}, "")).startswith("unknown:")
    assert str(by_authors(PREPRINT, "A to Z of it")).startswith("unknown:") and not urls, "nothing is asked without authors or a term"
    serve(monkeypatch, lambda url: http(503))
    assert str(by_authors(PREPRINT, "")).startswith("unknown: unreachable")
    serve(monkeypatch, lambda url: {"resultList": {"result": LATER}})
    assert str(by_authors(PREPRINT, "")).startswith("unknown: malformed")
