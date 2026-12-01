"""`fetch`'s handling of what Europe PMC answers. The network is stubbed (each case is an answer the service or a
proxy can give); the code under test, the sorting of answers and the writes to the cache, runs for real."""

from __future__ import annotations

import hashlib
import io
import json
import threading
import urllib.error
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest

from longevity_loci import fetch as fetch_mod
from longevity_loci.fetch import USER_AGENT, Outcome, Source, _request, fetch, jats_to_text

PMID = 31413261
HIT = {"pmcid": "PMC6694136", "isOpenAccess": "Y", "title": "A title.", "abstractText": "An <i>abstract</i> here."}
JATS = "<?xml version=\"1.0\"?><!DOCTYPE article><article><body><p>Full text.</p><table><tr><td>rs1</td><td>0.6</td></tr></table></body><back>refs</back></article>"


def search(hits: list[dict]) -> bytes:
    return json.dumps({"resultList": {"result": hits}}).encode()


def http(code: int) -> urllib.error.HTTPError:
    return urllib.error.HTTPError("u", code, "x", {}, io.BytesIO())  # type: ignore[arg-type]


def stub(monkeypatch: pytest.MonkeyPatch, search_answer: object, full_answer: object = None) -> None:
    def get(url: str, timeout: float) -> bytes:
        answer = full_answer if "fullTextXML" in url else search_answer
        if isinstance(answer, BaseException):
            raise answer
        assert isinstance(answer, bytes)
        return answer

    monkeypatch.setattr(fetch_mod, "_get", get)


def cached(cache: Path) -> tuple[str, dict]:
    return (cache / f"pmid-{PMID}.txt").read_text(), json.loads((cache / f"pmid-{PMID}.source.json").read_text())


def test_full_text_written_with_its_sidecar(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    stub(monkeypatch, search([HIT]), JATS.encode())
    got = fetch(PMID, tmp_path)
    assert (got.outcome, got.source) == (Outcome.FETCHED, Source.FULL_TEXT)
    text, side = cached(tmp_path)
    assert text == jats_to_text(JATS) and "refs" not in text and "DOCTYPE" not in text and "xml" not in text and "rs1\t0.6\t" in text
    assert side["sha256"] == hashlib.sha256(text.encode()).hexdigest() and side["source"] == "full_text"
    assert not list(tmp_path.glob("*.part"))


@pytest.mark.parametrize("full", [http(404), b"<article></article>"])
def test_no_full_text_falls_back_to_the_abstract(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, full: object) -> None:
    stub(monkeypatch, search([HIT]), full)
    got = fetch(PMID, tmp_path)
    assert (got.outcome, got.source) == (Outcome.FETCHED, Source.ABSTRACT)
    assert cached(tmp_path)[0] == "An abstract here."


@pytest.mark.parametrize("fault", [http(503), http(429), ConnectionResetError("reset"), TimeoutError()])
def test_a_transient_fault_keeps_the_cached_full_text(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, fault: BaseException) -> None:
    (tmp_path / f"pmid-{PMID}.txt").write_text("OLD FULL TEXT")
    stub(monkeypatch, search([HIT]), fault)
    assert fetch(PMID, tmp_path).outcome is Outcome.UNREACHABLE
    assert (tmp_path / f"pmid-{PMID}.txt").read_text() == "OLD FULL TEXT"


@pytest.mark.parametrize(
    ("answer", "outcome"),
    [
        (http(400), Outcome.REFUSED),
        (http(502), Outcome.UNREACHABLE),
        (ConnectionResetError("reset"), Outcome.UNREACHABLE),
        (b"<html>proxy login</html>", Outcome.MALFORMED),
        (b'{"version": "6.9"}', Outcome.MALFORMED),
        (search([]), Outcome.NOT_FOUND),
        (search([{"title": "x"}]), Outcome.NO_TEXT),
    ],
)
def test_search_answers(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, answer: object, outcome: Outcome) -> None:
    stub(monkeypatch, answer)
    got = fetch(PMID, tmp_path)
    assert got.outcome is outcome and bool(got) is False
    assert list(tmp_path.iterdir()) == []


def test_a_bare_angle_bracket_in_an_abstract_is_kept(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A "<" that opens no tag stays, and the text after it too (the old pattern cut from "<" to the next ">")."""
    hit = dict(HIT, abstractText="Risk fell (P<0.001) in <i>carriers</i>; HR >1 elsewhere. <sup>a</sup>End.")
    stub(monkeypatch, search([hit]), http(404))
    fetch(PMID, tmp_path)
    assert cached(tmp_path)[0] == "Risk fell (P<0.001) in carriers; HR >1 elsewhere. aEnd."


def test_an_id_neither_pmid_nor_preprint_is_refused(tmp_path: Path) -> None:
    got = fetch("10.21203/rs.3.rs-6869504/v1", tmp_path)
    assert got.outcome is Outcome.REFUSED and not list(tmp_path.iterdir())


def test_a_preprint_full_text_is_cached_under_its_doi_key(tmp_path: Path) -> None:
    """Row 151's only source, a Research Square preprint whose host refuses scripted fetches; Europe PMC holds its
    JATS text (PPR1042277). Real request; skipped offline."""
    got = fetch("PPR1042277", tmp_path)
    if got.outcome is Outcome.UNREACHABLE:
        pytest.skip(f"Europe PMC unreachable: {got.detail}")
    assert got.outcome is Outcome.FETCHED and got.source is Source.FULL_TEXT, got
    assert got.key == "doi-10.21203_rs.3.rs-6869504_v1"
    sidecar = json.loads((tmp_path / f"{got.key}.source.json").read_text(encoding="utf-8"))
    text = (tmp_path / f"{got.key}.txt").read_text(encoding="utf-8")
    assert sidecar["preprint"] == "PPR1042277" and sidecar["pmid"] is None
    assert sidecar["sha256"] == hashlib.sha256(text.encode("utf-8")).hexdigest()
    assert "rs75571981" in text and "<" not in text.split("rs75571981")[0][-200:]


def test_a_request_names_its_own_client_not_urllibs_default():
    """A local server echoes the client name it was sent: ours, on a GET and on a POST, never urllib's default."""
    class Echo(BaseHTTPRequestHandler):
        def _answer(self) -> None:
            body = (self.headers.get("User-Agent") or "").encode()
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        do_GET = _answer

        def do_POST(self) -> None:
            self.rfile.read(int(self.headers.get("Content-Length") or 0))
            self._answer()

        def log_message(self, *args) -> None:
            pass

    server = HTTPServer(("127.0.0.1", 0), Echo)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        url = f"http://127.0.0.1:{server.server_port}/"
        got = [_request(url, 10), _request(url, 10, b"{}")]
    finally:
        server.shutdown()
        server.server_close()
    assert [r.outcome for r in got] == [None, None]
    assert {r.body.decode() for r in got} == {USER_AGENT}
    assert "urllib" not in USER_AGENT.lower()
