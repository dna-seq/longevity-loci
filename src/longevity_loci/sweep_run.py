"""A sweep's run: every PubMed query of the ledger over one entry-date window, each query's recall on its tracks,
Europe PMC's preprint query over the same window, and what of it the repository already knows.

Screening stays the scout's: this finds and counts, and judges no record. What a service did not answer is
unknown, never zero: a query whose request failed has no count, and a recall that could not be taken is no 0 of n."""

from __future__ import annotations

import csv
import json
import logging
import re
import time
import urllib.parse
from dataclasses import asdict, dataclass, field
from datetime import date
from pathlib import Path

from longevity_loci.fetch import Outcome, _request
from longevity_loci.sweep import Queries

log = logging.getLogger(__name__)

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
FORM = "application/x-www-form-urlencoded"
PAGE = 500
CEILING = 9999  # ESearch gives only the first 9,999 PubMed records of a query (its own refusal, read 2026-12-01)
TRIES = 4
PAUSE = 0.4  # between E-utilities calls: three a second are allowed without a key
SUMMARY_BATCH = 150
EVIDENCE = Path("docs") / "longevitymap_v2" / "evidence"
SEED = Path("docs") / "longevitymap_v2" / "data" / "seed_variants.csv"
DOI = r"10\.\d{4,9}/[^\s|,;)]+"


@dataclass(frozen=True)
class Answer:
    """A service's JSON, or why there is none."""

    data: dict | None
    failure: Outcome | None = None
    detail: str = ""


def ask(url: str, form: dict[str, str] | None = None, timeout: float = 60) -> Answer:
    """One request's JSON. A service that does not answer is tried again, up to TRIES; a refusal is not."""
    body = urllib.parse.urlencode(form).encode() if form is not None else None
    reply = _request(url, timeout, body, FORM if body is not None else None)
    for attempt in range(1, TRIES):
        if reply.outcome is not Outcome.UNREACHABLE:
            break
        time.sleep(3 * attempt)
        reply = _request(url, timeout, body, FORM if body is not None else None)
    if reply.outcome is not None:
        return Answer(None, reply.outcome, reply.detail)
    try:
        data = json.loads(reply.body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        return Answer(None, Outcome.MALFORMED, f"not JSON from {url}: {type(e).__name__}")
    if not isinstance(data, dict):
        return Answer(None, Outcome.MALFORMED, f"no JSON object from {url}")
    return Answer(data)


@dataclass(frozen=True)
class Found:
    """One query's records. `count` is the service's own total, None when it gave none; `failure` says why the ids
    are not all of them, when a request failed."""

    count: int | None
    ids: tuple[str, ...] = ()
    failure: Outcome | None = None
    detail: str = ""

    @property
    def complete(self) -> bool | None:
        """Every record the service counts is here: yes, no (a shortfall, said), or unknown (no count)."""
        return None if self.count is None or self.failure is not None else len(self.ids) == self.count


def esearch(term: str, window: tuple[str, str] | None) -> Found:
    """A PubMed query's ids, paged to the service's count or its ceiling; `window` is entry dates, YYYY/MM/DD."""
    ids: list[str] = []
    count: int | None = None
    while count is None or len(ids) < min(count, CEILING):
        form = {"db": "pubmed", "term": term, "retmax": str(min(PAGE, CEILING - len(ids))), "retstart": str(len(ids)), "retmode": "json"}
        if window is not None:
            form |= {"datetype": "edat", "mindate": window[0], "maxdate": window[1]}
        answer = ask(EUTILS + "esearch.fcgi", form)
        time.sleep(PAUSE)
        if answer.data is None:
            return Found(count, tuple(ids), answer.failure, answer.detail)
        result = answer.data.get("esearchresult")
        if not isinstance(result, dict) or "ERROR" in result or "count" not in result or "idlist" not in result:
            said = result.get("ERROR") if isinstance(result, dict) else None
            return Found(count, tuple(ids), Outcome.REFUSED if said else Outcome.MALFORMED, str(said or "no esearchresult with a count and an idlist")[:300])
        count = int(result["count"])
        page = [str(i) for i in result["idlist"]]
        if not page:
            break
        ids.extend(page)
    detail = f"PubMed counts {count}; ESearch gives the first {CEILING}" if count is not None and count > CEILING else ""
    return Found(count, tuple(ids), detail=detail)


@dataclass(frozen=True)
class Recall:
    """A query's recall on one track: how many of the track's PMIDs it finds with no date limit. `found` is None
    when the request failed: unknown, not none found."""

    track: str
    of: int
    found: int | None
    missed: tuple[str, ...] = ()
    detail: str = ""


def track_pmids(root: Path, track: str) -> list[str]:
    """The PMIDs of a track's evidence CSVs (every `<track>_*_evidence.csv`, each column named pmid), in file order."""
    paths = sorted((root / EVIDENCE).glob(f"{track}_*_evidence.csv"))
    if not paths:
        raise FileNotFoundError(f"no evidence CSV for track {track} under {root / EVIDENCE}")
    seen: dict[str, None] = {}
    for path in paths:
        with path.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            cols = [c for c in reader.fieldnames or [] if c.lower() == "pmid"]
            for row in reader:
                for c in cols:
                    v = (row[c] or "").strip().split(".")[0]
                    if v.isdigit():
                        seen.setdefault(v)
    return list(seen)


def recall(term: str, track: str, pmids: list[str]) -> Recall:
    got = esearch(f"({term}) AND ({' OR '.join(i + '[uid]' for i in pmids)})", None)
    if got.failure is not None or got.count is None:
        return Recall(track, len(pmids), None, detail=got.detail or "no answer")
    hit = set(got.ids) & set(pmids)
    return Recall(track, len(pmids), len(hit), tuple(i for i in pmids if i not in hit))


@dataclass(frozen=True)
class Known:
    """What the repository already holds: record ids (PMIDs, PPR ids, a backfill record's first column) and DOIs."""

    ids: frozenset[str]
    dois: frozenset[str]


def known_set(root: Path) -> Known:
    """The records a sweep does not count as new, read as the 2026-11-30 run read them: `scout/screened.md`
    (`pmid N`, PPR ids, DOIs), the backfill's first column, every 7- or 8-digit number and every DOI in the tracks'
    CSVs and the seed list, and the corpus' PMID notes. The number match over the CSVs is loose on purpose (it
    was the run's): a PMID wrongly taken as known is one never screened, so a tightening is a change with a diff."""
    screened = (root / "scout" / "screened.md").read_text(encoding="utf-8")
    ids = set(re.findall(r"pmid (\d+)", screened)) | set(re.findall(r"PPR\d+", screened))
    dois = {d.lower().rstrip(".,;)") for d in re.findall(DOI, screened)}
    with (root / "scout" / "backfill_2015_2026.tsv").open(newline="", encoding="utf-8") as f:
        for row in csv.reader(f, delimiter="\t"):
            if row:
                ids.add(row[0].strip())
                if row[0].startswith("10."):
                    dois.add(row[0].lower())
    csvs = sorted((root / EVIDENCE).glob("*.csv"))
    if not csvs:
        raise FileNotFoundError(f"no track CSV under {root / EVIDENCE}")
    for path in [*csvs, root / SEED]:
        text = path.read_text(encoding="utf-8")
        ids |= set(re.findall(r"(?<![\d.])(\d{7,8})(?![\d.])", text))
        dois |= {d.lower().rstrip('.,;)"') for d in re.findall(r"10\.\d{4,9}/[^\s|,;\"]+", text)}
    ids |= {path.stem.split("-")[1] for path in (root / "corpus").glob("pmid-*.md")}
    return Known(frozenset(ids), frozenset(dois))


@dataclass(frozen=True)
class QueryRun:
    name: str
    term_len: int
    found: Found
    recall: tuple[Recall, ...]
    new: int  # of its ids, those not known


@dataclass(frozen=True)
class Preprints:
    name: str
    hit_count: int | None
    records: tuple[dict, ...] = ()
    failure: Outcome | None = None
    detail: str = ""

    @property
    def complete(self) -> bool | None:
        return None if self.hit_count is None or self.failure is not None else len(self.records) == self.hit_count


def preprints(name: str, term: str, lo: date, hi: date) -> Preprints:
    """Europe PMC's preprint index by first index date, paged by cursor to the end."""
    query = f"({term}) AND (FIRST_IDATE:[{lo.isoformat()} TO {hi.isoformat()}])"
    cursor, records, hit_count = "*", [], None
    while True:
        answer = ask(EPMC + urllib.parse.urlencode({"query": query, "format": "json", "pageSize": str(PAGE), "resultType": "lite", "cursorMark": cursor}))
        if answer.data is None:
            return Preprints(name, hit_count, tuple(records), answer.failure, answer.detail)
        try:
            hit_count = int(answer.data["hitCount"])
            got = list(answer.data["resultList"]["result"])
        except (KeyError, TypeError, ValueError) as e:
            return Preprints(name, hit_count, tuple(records), Outcome.MALFORMED, f"Europe PMC's answer: {type(e).__name__}")
        records += got
        nxt = answer.data.get("nextCursorMark")
        if not got or not nxt or nxt == cursor:
            break
        cursor = nxt
        time.sleep(0.5)
    return Preprints(name, hit_count, tuple(records))


@dataclass(frozen=True)
class Titles:
    records: tuple[dict, ...]
    unknown: tuple[str, ...] = ()  # ids whose summary request failed: new, untitled
    detail: str = ""


def titles(new: dict[str, list[str]], known: Known) -> Titles:
    """Title, source, date and DOI of each new PMID, from ESummary; a record whose DOI is a known one says so."""
    records: list[dict] = []
    unknown: list[str] = []
    detail = ""
    ids = sorted(new)
    for k in range(0, len(ids), SUMMARY_BATCH):
        batch = ids[k : k + SUMMARY_BATCH]
        answer = ask(EUTILS + "esummary.fcgi", {"db": "pubmed", "id": ",".join(batch), "retmode": "json"})
        time.sleep(PAUSE)
        result = (answer.data or {}).get("result")
        if not isinstance(result, dict):
            unknown += batch
            detail = answer.detail or "no result in ESummary's answer"
            continue
        for i in batch:
            d = result.get(i)
            if not isinstance(d, dict):
                unknown.append(i)
                continue
            doi = next((a["value"] for a in d.get("articleids", []) if a.get("idtype") == "doi"), "")
            records.append({"id": i, "queries": new[i], "title": d.get("title", ""), "source": d.get("source", ""), "pubdate": d.get("pubdate", ""),
                            "doi": doi, "doi_known": doi.lower() in known.dois if doi else False, "pubtype": d.get("pubtype", []),
                            "first": (d.get("authors") or [{}])[0].get("name", "")})
    return Titles(tuple(records), tuple(unknown), detail)


@dataclass(frozen=True)
class Sweep:
    window: tuple[str, str]
    genes: tuple[str, ...]
    queries: tuple[QueryRun, ...]
    preprints: tuple[Preprints, ...]
    new_pubmed: Titles
    new_preprints: tuple[dict, ...]
    known_ids: int
    known_dois: int
    hits: int = field(default=0)
    distinct: int = field(default=0)

    @property
    def unanswered(self) -> list[str]:
        """What is unknown because a request failed, by name."""
        out = [f"{q.name}: {q.found.failure.value}, {q.found.detail}" for q in self.queries if q.found.failure is not None]
        out += [f"{q.name} recall on {r.track}: {r.detail}" for q in self.queries for r in q.recall if r.found is None]
        out += [f"{p.name}: {p.failure.value}, {p.detail}" for p in self.preprints if p.failure is not None]
        if self.new_pubmed.unknown:
            out.append(f"titles of {len(self.new_pubmed.unknown)} new PMIDs: {self.new_pubmed.detail}")
        return out

    @property
    def short(self) -> list[str]:
        """Answered, and not all fetched: the service counts more than it gave."""
        out = [f"{q.name}: {len(q.found.ids)} of {q.found.count} ({q.found.detail})" for q in self.queries if q.found.complete is False]
        out += [f"{p.name}: {len(p.records)} of {p.hit_count}" for p in self.preprints if p.complete is False]
        return out


def run(queries: Queries, root: Path, lo: date, hi: date, with_recall: bool = True) -> Sweep:
    """The sweep over [lo, hi]. `root` is the tree whose records are the known ones and whose tracks give recall;
    the queries come from wherever the caller read the ledger."""
    known = known_set(root)
    tracks = {t: track_pmids(root, t) for t in sorted({t for ts in queries.recall.values() for t in ts})} if with_recall else {}
    window = (lo.strftime("%Y/%m/%d"), hi.strftime("%Y/%m/%d"))
    runs: list[QueryRun] = []
    by_id: dict[str, list[str]] = {}
    for name, term in queries.pubmed.items():
        found = esearch(term, window)
        for i in found.ids:
            by_id.setdefault(i, []).append(name)
        recalls = tuple(recall(term, t, tracks[t]) for t in queries.recall[name]) if with_recall else ()
        runs.append(QueryRun(name, len(term), found, recalls, sum(1 for i in found.ids if i not in known.ids)))
        log.info("%-20s %s", name, "no answer" if found.count is None else f"{found.count} hits")
    new = {i: names for i, names in by_id.items() if i not in known.ids}
    pre = tuple(preprints(name, term, lo, hi) for name, term in queries.europepmc.items())
    new_pre = []
    for p in pre:
        for d in p.records:
            doi = (d.get("doi") or "").lower()
            if d.get("id") in known.ids or (doi and doi in known.dois):
                continue
            new_pre.append({"id": d.get("id"), "queries": [p.name], "title": d.get("title", ""), "doi": doi,
                            "source": (d.get("bookOrReportDetails") or {}).get("publisher", "") or d.get("source", ""),
                            "pubdate": d.get("firstPublicationDate", ""), "first": (d.get("authorString") or "")[:40], "pmid": d.get("pmid", "")})
    return Sweep(window, queries.genes, tuple(runs), pre, titles(new, known), tuple(new_pre), len(known.ids), len(known.dois),
                 hits=sum(len(q.found.ids) for q in runs), distinct=len(by_id))


def as_json(sweep: Sweep) -> str:
    """The run as one JSON document: what was sent, what came back, what is new, what is unknown."""
    doc = asdict(sweep) | {"unanswered": sweep.unanswered, "short": sweep.short}
    return json.dumps(doc, indent=1, ensure_ascii=False) + "\n"
