"""A sweep's three other sources: the GWAS Catalog's studies under the ledger's trait ids, bioRxiv's and medRxiv's
own listings over a window, and the watched preprints checked for a published version. As the run, they find and
count and judge nothing; a service that did not answer leaves its part unknown, said."""

from __future__ import annotations

import csv
import re
import time
import urllib.parse
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from longevity_loci.fetch import Outcome
from longevity_loci.sweep import Queries
from longevity_loci.sweep_run import EPMC, EVIDENCE, Answer, ask, known_set

CATALOG = "https://www.ebi.ac.uk/gwas/rest/api/v2/studies?"
RXIV = "https://api.biorxiv.org/details/"  # both servers' API: the sites themselves ask crawlers to keep away
CROSSREF = "https://api.crossref.org/works/"
SERVERS = ("medrxiv", "biorxiv")
RXIV_DOI = ("10.1101/", "10.64898/")
CATALOG_PAGE = 200
NUMBER = r"(?<!\d)(\d{7,8})(?!\d)"
SYMBOL = r"\b[A-Z][A-Z0-9]{2,}\b"  # a gene or allele name as a title writes it
NO_SYMBOL = frozenset({"DNA", "RNA", "GWAS", "SNP", "SNPS", "WES", "WGS"})
LONG_WORD = 8  # with no symbol, the title's words of this length or more are the terms
TERMS = 6
CANDIDATES = 25


@dataclass(frozen=True)
class Trait:
    """One trait id's studies. `total` is the Catalog's own count, None when it gave none."""

    efo: str
    total: int | None
    studies: tuple[dict, ...] = ()
    failure: Outcome | None = None
    detail: str = ""

    @property
    def complete(self) -> bool | None:
        return None if self.total is None or self.failure is not None else len(self.studies) == self.total


def trait_studies(efo: str) -> Trait:
    studies: list[dict] = []
    total: int | None = None
    page = 0
    while True:
        answer = ask(CATALOG + urllib.parse.urlencode({"efo_id": efo, "size": str(CATALOG_PAGE), "page": str(page)}))
        if answer.data is None:
            return Trait(efo, total, tuple(studies), answer.failure, answer.detail)
        paging = answer.data.get("page")
        got = (answer.data.get("_embedded") or {}).get("studies", [])
        if not isinstance(paging, dict) or "totalElements" not in paging or not isinstance(got, list):
            return Trait(efo, total, tuple(studies), Outcome.MALFORMED, "the Catalog's answer has no page.totalElements or no list of studies")
        total = int(paging["totalElements"])
        studies += got
        page += 1
        if not got or page >= int(paging.get("totalPages", 0)):
            break
    return Trait(efo, total, tuple(studies))


@dataclass(frozen=True)
class Catalog:
    traits: tuple[Trait, ...]
    studies: dict[str, dict]  # by accession, the first trait's copy
    by_pmid: dict[str, list[str]]  # PubMed id -> its accessions, both sorted
    unknown_pmids: tuple[str, ...]  # PubMed ids no file of the tree names


def catalog_known(root: Path) -> frozenset[str]:
    """The known set, and any 7- or 8-digit number in the scout's three files: a Catalog paper named in the
    ledger's prose or the queue is known, as the 2026-11-30 run took it."""
    text = "".join((root / "scout" / name).read_text(encoding="utf-8") for name in ("screened.md", "SEARCHES.md", "queue.md"))
    return known_set(root).ids | frozenset(re.findall(NUMBER, text))


def catalog(queries: Queries, root: Path) -> Catalog:
    known = catalog_known(root)
    traits = tuple(trait_studies(efo) for efo in queries.catalog)
    studies: dict[str, dict] = {}
    by_pmid: dict[str, list[str]] = {}
    for t in traits:
        for s in t.studies:
            if s["accession_id"] not in studies:
                studies[s["accession_id"]] = s
                by_pmid.setdefault(str(s.get("pubmed_id")), []).append(s["accession_id"])
    by_pmid = {p: sorted(accs) for p, accs in sorted(by_pmid.items())}
    return Catalog(traits, dict(sorted(studies.items())), by_pmid, tuple(p for p in by_pmid if p not in known))


@dataclass(frozen=True)
class Listing:
    """One server's records over a window. `total` is the API's count of version records."""

    server: str
    total: int | None
    records: int = 0
    dois: int = 0
    matched: tuple[dict, ...] = ()  # each with `human` and `known` added
    failure: Outcome | None = None
    detail: str = ""

    @property
    def complete(self) -> bool | None:
        return None if self.total is None or self.failure is not None else self.records == self.total


def listing(queries: Queries, root: Path, server: str, lo: date, hi: date) -> Listing:
    """A server's listing, every page; a record is matched when its title and abstract hold a longevity and a
    genetic term, by the ledger's patterns. A DOI's last version in the window is the one kept."""
    patterns = {name: re.compile(p, re.I) for name, p in queries.listing}
    known = known_set(root).dois
    by_doi: dict[str, dict] = {}
    cursor, total = 0, None
    while total is None or cursor < total:
        answer = ask(f"{RXIV}{server}/{lo.isoformat()}/{hi.isoformat()}/{cursor}", timeout=120)
        if answer.data is None:
            return Listing(server, total, cursor, len(by_doi), failure=answer.failure, detail=answer.detail)
        try:
            total = int(answer.data["messages"][0].get("total", 0))
            got = answer.data.get("collection") or []
            for d in got:
                by_doi[d["doi"]] = d
        except (KeyError, IndexError, TypeError, ValueError, AttributeError) as e:
            return Listing(server, total, cursor, len(by_doi), failure=Outcome.MALFORMED, detail=f"the listing's answer: {type(e).__name__}")
        cursor += len(got)
        if not got:
            break
        time.sleep(0.3)
    matched = []
    for d in by_doi.values():
        text = f"{d.get('title', '')} {d.get('abstract', '')}"
        if patterns["longevity"].search(text) and patterns["genetic"].search(text):
            matched.append(d | {"human": bool(patterns["human"].search(text)), "known": d["doi"].lower() in known})
    return Listing(server, total, cursor, len(by_doi), tuple(matched))


@dataclass(frozen=True)
class Watched:
    """One preprint, asked four ways for a published version, and a fifth for candidates: later papers by its last
    author that share a term of its title, for a person to match, never a version found. A value opening `unknown:`
    is a check that did not run: neither a version found nor none."""

    who: str
    doi: str
    crossref: object
    rxiv: object
    epmc_title: object
    epmc_doi: object
    epmc_authors: object = "unknown: not asked"

    @property
    def unknown(self) -> list[str]:
        return [f"{self.doi} {name}: {v}" for name, v in (("Crossref", self.crossref), ("the bioRxiv API", self.rxiv), ("Europe PMC by title", self.epmc_title), ("Europe PMC by DOI", self.epmc_doi), ("Europe PMC by author", self.epmc_authors)) if isinstance(v, str) and v.startswith("unknown:")]

    @property
    def cut(self) -> list[str]:
        """The author check's candidates not all shown: Europe PMC counts more than one page holds."""
        a = self.epmc_authors
        return [f"{self.doi} Europe PMC by author: {len(a['candidates'])} of {a['count']}"] if isinstance(a, dict) and a["count"] > len(a["candidates"]) else []


def _unknown(answer: Answer) -> str:
    return f"unknown: {answer.failure.value if answer.failure else ''} {answer.detail}"[:160].rstrip()


def track_preprints(root: Path) -> list[tuple[str, str, str]]:
    """Track E's evidence rows with no PMID: who, DOI, title."""
    path = root / EVIDENCE / "E_preprints_2025_2026_evidence.csv"
    with path.open(newline="", encoding="utf-8") as f:
        return [(r["first_author"], r["doi"].strip(), r["title"]) for r in csv.DictReader(f) if not (r.get("pmid") or "").strip()]


def title_terms(title: str) -> list[str]:
    """What a title is searched by: its gene or allele names, else its long words; sorted, at most TERMS."""
    plain = re.sub(r"<[^>]+>", " ", title)
    terms = set(re.findall(SYMBOL, plain)) - NO_SYMBOL or {w.lower() for w in re.findall(r"[^\W\d_]+", plain) if len(w) >= LONG_WORD}
    return sorted(terms)[:TERMS]


def _surnames(name: str) -> set[str]:
    return {w.casefold() for w in re.findall(r"[^\W\d_]+", name) if len(w) > 2 and not w.isupper()}


def by_authors(preprint: dict | None, title: str) -> object:
    """Papers outside preprints by the preprint's last author, first published on or after it, with a term of its
    title in their title or abstract. Each is a candidate: its id, source, date, whether its first author shares a
    surname with the preprint's, its authors and title. The first author is compared and never searched by: the
    one preprint this was built for names its first author one way and its published paper another."""
    authors = ((preprint or {}).get("authorList") or {}).get("author") or []
    names = [a.get("fullName") or "" for a in authors]
    if not names or not names[-1]:
        return "unknown: Europe PMC holds no preprint record with authors to search by"
    terms = title_terms(title or (preprint or {}).get("title") or "")
    if not terms:
        return "unknown: the title gives no term to search by"
    query = f'AUTH:"{names[-1]}" AND (' + " OR ".join(f'TITLE:"{w}" OR ABSTRACT:"{w}"' for w in terms) + ") NOT SRC:PPR"
    since = (preprint or {}).get("firstPublicationDate")
    if since:
        query += f" AND FIRST_PDATE:[{since} TO 3000-12-31]"
    e = ask(EPMC + urllib.parse.urlencode({"query": query, "format": "json", "resultType": "lite", "pageSize": str(CANDIDATES)}))
    hits = ((e.data or {}).get("resultList") or {}).get("result")
    if e.data is None or hits is None or "hitCount" not in e.data:
        return _unknown(e) if e.data is None else "unknown: malformed Europe PMC's answer has no count or no list"
    first = _surnames(names[0])
    candidates = [[x.get("id"), x.get("source"), x.get("firstPublicationDate"), bool(first & _surnames((x.get("authorString") or "").split(",")[0])), (x.get("authorString") or "")[:60], (x.get("title") or "")[:80]] for x in hits]
    return {"query": query, "count": int(e.data["hitCount"]), "candidates": candidates} if candidates else "none"


def watch_one(who: str, doi: str, title: str) -> Watched:
    cr = ask(CROSSREF + urllib.parse.quote(doi))
    # Crossref answers 404 for a DOI it does not hold (another registry's): no relation to read, and not unknown.
    crossref: object
    if cr.data is None:
        crossref = "not held by Crossref" if cr.failure is Outcome.REFUSED and "HTTP 404" in cr.detail else _unknown(cr)
    else:
        message = cr.data.get("message") or {}
        crossref = {k: [x.get("id") for x in v] for k, v in (message.get("relation") or {}).items()} or "no relation"
        title = title or (message.get("title") or [""])[0]
    time.sleep(0.5)
    rxiv: object = "not covered (not bioRxiv or medRxiv)"
    if doi.startswith(RXIV_DOI):
        rxiv, failed = "no record", None
        for server in SERVERS:
            b = ask(f"{RXIV}{server}/{doi}/na/json")
            versions = (b.data or {}).get("collection") or []
            if b.data is None:
                failed = _unknown(b)
            elif versions:
                last = versions[-1]
                rxiv = {"server": server, "versions": len(versions), "last_version": last.get("version"), "date": last.get("date"), "published": last.get("published")}
                break
            time.sleep(0.3)
        if rxiv == "no record" and failed:
            rxiv = failed
    epmc_title: object = "unknown: no title to search by"
    if title:
        words = re.sub(r"[^\w\s-]", " ", title).split()[:12]
        e = ask(EPMC + urllib.parse.urlencode({"query": 'TITLE:("' + " ".join(words) + '") NOT SRC:PPR', "format": "json", "resultType": "lite", "pageSize": "5"}))
        hits = ((e.data or {}).get("resultList") or {}).get("result")
        epmc_title = _unknown(e) if e.data is None or hits is None else [[x.get("id"), x.get("source"), x.get("title", "")[:80], x.get("journalTitle")] for x in hits] or "none"
    e2 = ask(EPMC + urllib.parse.urlencode({"query": f'DOI:"{doi}"', "format": "json", "resultType": "core", "pageSize": "3"}))
    hits2 = ((e2.data or {}).get("resultList") or {}).get("result")
    epmc_doi: object = _unknown(e2) if e2.data is None or hits2 is None else [[x.get("id"), x.get("source"), x.get("isOpenAccess"), x.get("inEPMC"), (x.get("commentCorrectionList") or {}).get("commentCorrection")] for x in hits2]
    time.sleep(0.5)
    epmc_authors: object = _unknown(e2) if e2.data is None or hits2 is None else by_authors(next((x for x in hits2 if x.get("source") == "PPR"), None), title)
    return Watched(who, doi, crossref, rxiv, epmc_title, epmc_doi, epmc_authors)
