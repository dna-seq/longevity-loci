"""The sweep's run. The services are stubbed where a test needs an answer no one can order from them (a count above
the ceiling, a service down mid-way); the code under test, the paging, the sorting of failures and the known set,
runs for real, the known set and the tracks on this repository's own files. One test asks PubMed itself and skips
offline."""

from __future__ import annotations

import csv
import io
import json
import re
import threading
import urllib.error
import urllib.parse
from datetime import date
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest
from typer.testing import CliRunner

from longevity_loci import fetch as fetch_mod
from longevity_loci import sweep_run
from longevity_loci.cli import app
from longevity_loci.fetch import Outcome, _request
from longevity_loci.sweep import read_ledger
from longevity_loci.sweep_run import CEILING, FORM, PAGE, esearch, known_set, recall, run, track_pmids

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "assets" / "sweep" / "SEARCHES.md"  # the ledger as it stood on 2026-12-01
WINDOW = ("2026/11/03", "2026/11/30")


@pytest.fixture(autouse=True)
def no_waiting(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sweep_run.time, "sleep", lambda s: None)


def http(code: int) -> urllib.error.HTTPError:
    return urllib.error.HTTPError("u", code, "x", {}, io.BytesIO())  # type: ignore[arg-type]


class PubMed:
    """ESearch as it answers: `count` records named by their rank, a page per request, and its own refusal past the
    ceiling. `fail_from` makes every request from that one on fail with `fault`."""

    def __init__(self, count: int, fail_from: int | None = None, fault: BaseException | bytes | None = None) -> None:
        self.count, self.fail_from, self.fault = count, fail_from, fault
        self.forms: list[dict[str, str]] = []

    def __call__(self, url: str, timeout: float, body: bytes | None = None, content_type: str | None = None) -> bytes:
        assert body is not None and content_type == FORM, "E-utilities is sent a form"
        form = dict(urllib.parse.parse_qsl(body.decode()))
        self.forms.append(form)
        if self.fail_from is not None and len(self.forms) >= self.fail_from:
            if isinstance(self.fault, bytes):
                return self.fault
            assert self.fault is not None
            raise self.fault
        start, size = int(form["retstart"]), int(form["retmax"])
        if start > CEILING - 1:
            return json.dumps({"esearchresult": {"ERROR": "'retstart' cannot be larger than 9998."}}).encode()
        ids = [str(10_000_000 + k) for k in range(start, min(start + size, self.count, CEILING))]
        return json.dumps({"esearchresult": {"count": str(self.count), "idlist": ids}}).encode()


def test_a_form_is_sent_as_a_form_and_json_as_json() -> None:
    seen: list[tuple[str, bytes]] = []

    class Echo(BaseHTTPRequestHandler):
        def do_POST(self) -> None:  # noqa: N802
            seen.append((self.headers["Content-Type"], self.rfile.read(int(self.headers["Content-Length"]))))
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"{}")

        def log_message(self, *args: object) -> None:
            pass

    server = HTTPServer(("127.0.0.1", 0), Echo)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_port}/"
    form = urllib.parse.urlencode({"term": '(a[tiab] OR "b c"[tiab]) AND d*[tiab]'}).encode()
    assert _request(url, 10, form, FORM).outcome is None and _request(url, 10, b"{}").outcome is None
    server.shutdown()
    server.server_close()
    assert seen == [(FORM, form), ("application/json", b"{}")]
    assert sweep_run.ask(url.replace(str(server.server_port), "1"), {"a": "b"}).failure is Outcome.UNREACHABLE


@pytest.mark.parametrize("count", [0, 1, PAGE, PAGE + 1, 3 * PAGE - 1])
def test_a_query_is_paged_to_its_count(monkeypatch: pytest.MonkeyPatch, count: int) -> None:
    pubmed = PubMed(count)
    monkeypatch.setattr(fetch_mod, "_get", pubmed)
    got = esearch("x[tiab]", WINDOW)
    assert got.count == count and len(got.ids) == count == len(set(got.ids)) and got.complete is True
    assert all(f["datetype"] == "edat" and (f["mindate"], f["maxdate"]) == WINDOW for f in pubmed.forms)
    assert [int(f["retstart"]) for f in pubmed.forms] == list(range(0, max(count, 1), PAGE))


def test_a_count_above_the_ceiling_is_said_not_cut_in_silence(monkeypatch: pytest.MonkeyPatch) -> None:
    pubmed = PubMed(CEILING + 2001)
    monkeypatch.setattr(fetch_mod, "_get", pubmed)
    got = esearch("x[tiab]", None)
    assert len(got.ids) == CEILING and got.count == CEILING + 2001 and got.failure is None
    assert got.complete is False and str(CEILING) in got.detail
    assert all(int(f["retstart"]) + int(f["retmax"]) <= CEILING and "mindate" not in f for f in pubmed.forms)


@pytest.mark.parametrize(("fault", "outcome"), [
    (http(503), Outcome.UNREACHABLE), (TimeoutError("slow"), Outcome.UNREACHABLE), (http(400), Outcome.REFUSED),
    (b"<html>proxy</html>", Outcome.MALFORMED), (b"[]", Outcome.MALFORMED), (b'{"esearchresult": {}}', Outcome.MALFORMED),
    (b'{"esearchresult": {"ERROR": "Search Backend failed"}}', Outcome.REFUSED),
])
@pytest.mark.parametrize("fail_from", [1, 2])
def test_a_request_that_fails_leaves_the_query_unknown(monkeypatch: pytest.MonkeyPatch, fault: BaseException | bytes, outcome: Outcome, fail_from: int) -> None:
    pubmed = PubMed(3 * PAGE, fail_from, fault)
    monkeypatch.setattr(fetch_mod, "_get", pubmed)
    got = esearch("x[tiab]", WINDOW)
    assert got.failure is outcome and got.complete is None and got.detail
    assert (got.count, len(got.ids)) == ((None, 0) if fail_from == 1 else (3 * PAGE, PAGE))
    retried = len(pubmed.forms) - (fail_from - 1)
    assert retried == (sweep_run.TRIES if outcome is Outcome.UNREACHABLE and isinstance(fault, BaseException) else 1)


def test_recall_is_counted_on_the_tracks_own_pmids_and_unknown_when_unanswered(monkeypatch: pytest.MonkeyPatch) -> None:
    pmids = track_pmids(ROOT, "E")
    found = pmids[::3]

    def answer(url: str, timeout: float, body: bytes, content_type: str) -> bytes:
        term = dict(urllib.parse.parse_qsl(body.decode()))["term"]
        assert term.startswith("(x[tiab]) AND (") and set(re.findall(r"(\d+)\[uid\]", term)) == set(pmids)
        return json.dumps({"esearchresult": {"count": str(len(found) + 1), "idlist": [*found, "1"]}}).encode()

    monkeypatch.setattr(fetch_mod, "_get", answer)
    got = recall("x[tiab]", "E", pmids)
    assert (got.found, got.of) == (len(found), len(pmids)) and set(got.missed) == set(pmids) - set(found)
    monkeypatch.setattr(fetch_mod, "_get", PubMed(1, 1, http(503)))
    lost = recall("x[tiab]", "E", pmids)
    assert lost.found is None and lost.of == len(pmids) and lost.detail and not lost.missed


def test_a_tracks_pmids_are_its_evidence_files_pmid_columns() -> None:
    for track in "ABCDEFGHIJK":
        got = track_pmids(ROOT, track)
        want: set[str] = set()
        for path in (ROOT / sweep_run.EVIDENCE).glob(f"{track}_*_evidence.csv"):
            with path.open(newline="", encoding="utf-8") as f:
                for row in csv.DictReader(f):
                    want |= {v.strip().split(".")[0] for c, v in row.items() if c and c.lower() == "pmid" and v and v.strip().split(".")[0].isdigit()}
        assert want and set(got) == want and len(got) == len(want), track
    with pytest.raises(FileNotFoundError):
        track_pmids(ROOT, "Z")


def test_the_known_set_holds_what_the_tree_holds() -> None:
    known = known_set(ROOT)
    screened = (ROOT / "scout" / "screened.md").read_text(encoding="utf-8")
    table = {m.group(1) for m in re.finditer(r"^\| pmid (\d+) \|", screened, re.M)}
    notes = {p.stem.removeprefix("pmid-") for p in (ROOT / "corpus").glob("pmid-*.md")}
    with (ROOT / "scout" / "backfill_2015_2026.tsv").open(newline="", encoding="utf-8") as f:
        backfill = {row[0] for row in csv.reader(f, delimiter="\t") if row and row[0].isdigit()}
    assert table and notes and backfill
    assert table <= known.ids and notes <= known.ids and backfill <= known.ids
    assert set(re.findall(r"PPR\d+", screened)) <= known.ids
    assert all(d == d.lower() and d.startswith("10.") for d in known.dois) and known.dois
    assert str(max(int(i) for i in known.ids if i.isdigit()) + 1) not in known.ids
    with pytest.raises(FileNotFoundError):
        known_set(ROOT / "docs")


def stubbed_services(known_id: str, new_id: str, down: str | None = None):
    """PubMed answering every window query with one known and one new record, every recall with nothing, ESummary
    with a title; Europe PMC with one preprint. `down`: the query whose text holds it gets no answer."""

    def get(url: str, timeout: float, body: bytes | None = None, content_type: str | None = None) -> bytes:
        if "europepmc" in url:
            return json.dumps({"hitCount": 1, "resultList": {"result": [{"id": "PPR1", "doi": "10.1/NEW", "title": "t"}]}}).encode()
        form = dict(urllib.parse.parse_qsl((body or b"").decode()))
        if "esummary" in url:
            return json.dumps({"result": {i: {"title": "T " + i, "articleids": [{"idtype": "doi", "value": "10.1/x" + i}]} for i in form["id"].split(",")}}).encode()
        if down is not None and down in form["term"]:
            raise http(503)
        ids = [] if "mindate" not in form else [known_id, new_id]
        return json.dumps({"esearchresult": {"count": str(len(ids)), "idlist": ids}}).encode()

    return get


def test_a_run_counts_hits_distinct_known_and_new(monkeypatch: pytest.MonkeyPatch) -> None:
    queries = read_ledger(LEDGER)
    known = known_set(ROOT)
    known_id = sorted(p.stem.removeprefix("pmid-") for p in (ROOT / "corpus").glob("pmid-*.md"))[0]
    new_id = str(max(int(i) for i in known.ids if i.isdigit()) + 1)
    monkeypatch.setattr(fetch_mod, "_get", stubbed_services(known_id, new_id))
    sweep = run(queries, ROOT, date(2026, 11, 3), date(2026, 11, 30))
    assert [q.name for q in sweep.queries] == list(queries.pubmed)
    assert sweep.hits == 2 * len(queries.pubmed) and sweep.distinct == 2
    assert [(r["id"], r["queries"], r["title"]) for r in sweep.new_pubmed.records] == [(new_id, list(queries.pubmed), "T " + new_id)]
    assert all(q.new == 1 and [r.track for r in q.recall] == list(queries.recall[q.name]) and all(r.found == 0 for r in q.recall) for q in sweep.queries)
    assert [p["id"] for p in sweep.new_preprints] == ["PPR1"] and not sweep.unanswered and not sweep.short
    doc = json.loads(sweep_run.as_json(sweep))
    assert doc["window"] == list(WINDOW) and doc["genes"] == list(queries.genes) and doc["unanswered"] == []


def test_the_command_writes_outside_the_tree_and_exits_3_on_an_unanswered_query(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    queries = read_ledger(LEDGER)
    name = next(n for n, text in queries.pubmed.items() if sum(text in t for t in queries.pubmed.values()) == 1)
    marker = queries.pubmed[name]
    out = tmp_path / "run.json"
    args = ["sweep", "run", "2026-11-03", "2026-11-30", "--ledger", str(LEDGER), "--root", str(ROOT), "--out", str(out)]
    monkeypatch.setattr(fetch_mod, "_get", stubbed_services("1", "2"))
    assert CliRunner().invoke(app, args).exit_code == 0
    monkeypatch.setattr(fetch_mod, "_get", stubbed_services("1", "2", down=marker))
    got = CliRunner().invoke(app, args)
    doc = json.loads(out.read_text())
    lost = next(q for q in doc["queries"] if q["name"] == name)
    assert got.exit_code == 3 and f"unknown      {name}" in got.output
    assert lost["found"]["count"] is None and lost["found"]["failure"] == "unreachable" and all(r["found"] is None for r in lost["recall"])
    assert len(doc["unanswered"]) == 1 + len(lost["recall"]) and all(q["found"]["count"] == 2 for q in doc["queries"] if q["name"] != name)
    assert CliRunner().invoke(app, [*args[:2], "2026-13-01", *args[3:]]).exit_code == 2
    assert CliRunner().invoke(app, [*args[:2], "2026-11-30", "2026-11-03", *args[4:]]).exit_code == 2


def test_pubmed_itself_answers_the_longest_query_by_post() -> None:
    queries = read_ledger(LEDGER)
    name = max(queries.pubmed, key=lambda n: len(queries.pubmed[n]))
    got = esearch(queries.pubmed[name], ("2026/10/01", "2026/10/31"))
    if got.failure is Outcome.UNREACHABLE:
        pytest.skip(f"PubMed not reached: {got.detail}")
    assert got.failure is None and got.complete is True and all(i.isdigit() for i in got.ids)
