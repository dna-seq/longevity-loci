"""The sweep's reading of the scout's ledger, on the ledger as it stood on 2026-12-01 (`assets/sweep/SEARCHES.md`,
a copy, so a tidy of the live file breaks no test here) and copies of it broken one way each; one test reads the
live `scout/SEARCHES.md`. Expected texts are taken from the file's raw text here, not from the reader under test."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from typer.testing import CliRunner

from longevity_loci.cli import app
from longevity_loci.sweep import BEGIN, END, LedgerError, Refusal, parse_section, read_ledger, split_ledger

ROOT = Path(__file__).resolve().parents[1]
LIVE = ROOT / "scout" / "SEARCHES.md"
LEDGER = ROOT / "assets" / "sweep" / "SEARCHES.md"
EVIDENCE = ROOT / "docs" / "longevitymap_v2" / "evidence"
RAW = LEDGER.read_text(encoding="utf-8")
SECTION = parse_section(split_ledger(RAW)[0])
PLAIN = [n for n in SECTION.pubmed if n not in SECTION.wrap and n not in SECTION.gene_list]


def ledger(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "SEARCHES.md"
    path.write_text(text, encoding="utf-8")
    return path


def refused(tmp_path: Path, text: str) -> Refusal:
    with pytest.raises(LedgerError) as e:
        read_ledger(ledger(tmp_path, text))
    return e.value.kind


def section_with(line_old: str, line_new: str) -> str:
    """The ledger with one line of its section replaced (or, with an empty old line, one added at its end)."""
    head, rest = RAW.split(BEGIN)
    body, tail = rest.split(END)
    if line_old:
        assert body.count(line_old) == 1, line_old
        body = body.replace(line_old, line_new)
    else:
        body = body.rstrip("`\n") + "\n" + line_new + "\n```\n"
    return head + BEGIN + body + END + tail


def section_line(key: str) -> str:
    return next(ln for ln in RAW.split(BEGIN)[1].split(END)[0].splitlines() if ln.startswith(key + ":"))


def test_every_query_is_the_ledgers_own_text() -> None:
    q = read_ledger(LEDGER)
    assert list(q.pubmed) == list(SECTION.pubmed) and list(q.europepmc) == list(SECTION.europepmc)
    for name in PLAIN + list(SECTION.europepmc):
        text = (q.pubmed | q.europepmc)[name]
        assert f"**{name}**" in RAW and f"`{text}`" in RAW, name
        assert not text.startswith("AND ")
    for name, base in SECTION.wrap.items():
        inner = re.search(r"^- \*\*" + re.escape(base) + r"\*\*[^`]*`([^`]+)`", RAW, re.M)
        clause = re.search(r"^- \*\*" + re.escape(name) + r"\*\*[^`]*`(AND [^`]+)`", RAW, re.M)
        assert inner and clause, name
        assert q.pubmed[name] == f"({inner.group(1)}) {clause.group(1)}"

def test_the_gene_list_is_sent_as_written_once_each() -> None:
    q = read_ledger(LEDGER)
    written = " ".join(ln.partition(":")[2] for ln in RAW.split(BEGIN)[1].split(END)[0].splitlines() if ln.startswith("genes:")).split()
    assert list(q.genes) == written and len(set(written)) == len(written)
    assert SECTION.gene_list, "the ledger names no gene-list query: this test would check nothing"
    for name in SECTION.gene_list:
        clause, _, own = q.pubmed[name].partition(") AND ")
        assert re.findall(r"([A-Za-z0-9-]+)\[tiab\]", clause) == written, name
        assert f"`AND {own}`" in RAW, name
    assert len({q.pubmed[n] for n in SECTION.gene_list}) == len(SECTION.gene_list)


def test_recall_tracks_each_have_an_evidence_file() -> None:
    q = read_ledger(LEDGER)
    assert set(q.recall) == set(q.pubmed)
    for name, tracks in q.recall.items():
        assert tracks == SECTION.recall.get(name, (name[0],))
        for t in tracks:
            assert list(EVIDENCE.glob(f"{t}_*_evidence.csv")), f"{name}: no evidence CSV for track {t}"


def test_where_the_section_stands_changes_nothing(tmp_path: Path) -> None:
    head, rest = RAW.split(BEGIN)
    body, tail = rest.split(END)
    assert read_ledger(ledger(tmp_path, head + tail + BEGIN + body + END)) == read_ledger(LEDGER)


def test_a_query_written_twice_alike_is_read_and_unlike_is_refused(tmp_path: Path) -> None:
    twice = [n for n in PLAIN if len(re.findall(r"^- \*\*" + re.escape(n) + r"\*\*", RAW, re.M)) > 1]
    assert twice, "the ledger writes no query twice: this test would check nothing"
    name = twice[0]
    text = read_ledger(LEDGER).pubmed[name]
    last = RAW.rindex(f"`{text}`")
    changed = RAW[:last] + f"`{text} AND humans[mh]`" + RAW[last + len(text) + 2:]
    assert refused(tmp_path, changed) is Refusal.DISAGREE


def test_a_replaced_query_and_its_successor_are_two_names(tmp_path: Path) -> None:
    pairs = [(n, n + "-2") for n in re.findall(r"^- \*\*([A-Z]-[a-z0-9-]+)\*\*", RAW, re.M) if n + "-2" in PLAIN]
    assert pairs, "the ledger replaced no query by NAME-2: this test would check nothing"
    old, new = pairs[0]
    line = next(ln for ln in RAW.split(BEGIN)[1].split(END)[0].splitlines() if ln.startswith("pubmed:") and new in ln.split())
    q_old = read_ledger(ledger(tmp_path, section_with(line, line.replace(new, old))))
    q_new = read_ledger(LEDGER)
    assert q_old.pubmed[old] != q_new.pubmed[new]
    assert f"`{q_old.pubmed[old]}`" in RAW and f"`{q_new.pubmed[new]}`" in RAW


def test_refusals(tmp_path: Path) -> None:
    name = PLAIN[0]
    wrapped = next(iter(SECTION.wrap))
    listed = SECTION.gene_list[0]
    pubmed = section_line("pubmed")
    cases = {
        "no section": (RAW.replace(BEGIN, ""), Refusal.NO_SECTION),
        "two sections": (RAW + BEGIN + END, Refusal.NO_SECTION),
        "markers swapped": (RAW.replace(BEGIN, "@").replace(END, BEGIN).replace("@", END), Refusal.NO_SECTION),
        "a line of no form": (section_with("", "the queries: all"), Refusal.BAD_LINE),
        "prose in the section": (section_with("", "E-core as before"), Refusal.BAD_LINE),
        "a name that is none": (section_with(pubmed, pubmed + " core"), Refusal.BAD_LINE),
        "a name twice": (section_with(pubmed, pubmed + " " + name), Refusal.BAD_SECTION),
        "a gene twice": (section_with("", "genes: " + SECTION.genes[0]), Refusal.BAD_SECTION),
        "a rule for a query not run": (section_with("", "recall: X-unrun = E"), Refusal.BAD_SECTION),
        "a query with no track": (section_with(section_line("recall"), ""), Refusal.BAD_SECTION),
        "a name the prose lacks": (section_with(pubmed, pubmed + " Z-nowhere"), Refusal.MISSING),
        "its item gone": (RAW.replace(f"- **{name}**", f"- *{name}*"), Refusal.MISSING),
        "a composed query run plain": (section_with(section_line("wrap"), ""), Refusal.MISSING),
        "a wrapped query's clause gone": (re.sub(r"(^- \*\*" + re.escape(wrapped) + r"\*\*[^`]*)`AND ", r"\1`", RAW, flags=re.M), Refusal.NO_CLAUSE),
        "a wrapped query with two clauses": (re.sub(r"(^- \*\*" + re.escape(wrapped) + r"\*\*[^`]*`AND [^`]+`)", r"\1 or `AND humans[mh]`", RAW, flags=re.M), Refusal.NO_CLAUSE),
        "a trait id that is none": (section_with(section_line("catalog"), section_line("catalog") + " longevity"), Refusal.BAD_LINE),
        "a trait id twice": (section_with("", "catalog: " + SECTION.catalog[0]), Refusal.BAD_SECTION),
        "a pattern that is no regular expression": (section_with(section_line("listing-human"), "listing-human: (human"), Refusal.BAD_LINE),
        "a pattern twice": (section_with("", section_line("listing-genetic")), Refusal.BAD_LINE),
        "two of the listing's three patterns": (section_with(section_line("listing-human"), ""), Refusal.BAD_SECTION),
        "a gene-list query's clause gone": (re.sub(r"(^- \*\*" + re.escape(listed) + r"\*\*.*?)`AND ", r"\1`", RAW, count=1, flags=re.M | re.S), Refusal.NO_CLAUSE),
    }
    got = {what: refused(tmp_path, text) for what, (text, _) in cases.items()}
    assert got == {what: kind for what, (_, kind) in cases.items()}


def test_the_command_says_the_refusal_and_exits_by_kind(tmp_path: Path) -> None:
    run = CliRunner()
    ok = run.invoke(app, ["sweep", "queries", "--ledger", str(LEDGER)])
    assert ok.exit_code == 0 and all(n in ok.output for n in SECTION.pubmed) and f"{len(SECTION.genes)} gene symbols" in ok.output
    shown = run.invoke(app, ["sweep", "queries", "--ledger", str(LEDGER), "--show", PLAIN[0]])
    assert shown.exit_code == 0 and f"`{shown.output.strip()}`" in RAW
    bad = run.invoke(app, ["sweep", "queries", "--ledger", str(ledger(tmp_path, RAW.replace(BEGIN, "")))])
    assert bad.exit_code == 1 and "no_section" in bad.output
    assert run.invoke(app, ["sweep", "queries", "--ledger", str(tmp_path / "none.md")]).exit_code == 2
    assert run.invoke(app, ["sweep", "queries", "--ledger", str(LEDGER), "--show", "Z-nowhere"]).exit_code == 1


def test_the_catalogs_ids_and_the_listings_patterns_are_the_sections_own() -> None:
    q = read_ledger(LEDGER)
    assert " ".join(q.catalog) == section_line("catalog").partition(":")[2].strip() and q.catalog
    assert dict(q.listing) == {n: section_line("listing-" + n).partition(":")[2].strip() for n in ("longevity", "genetic", "human")}


def test_the_live_ledger_reads_and_each_text_is_its_own() -> None:
    raw = LIVE.read_text(encoding="utf-8")
    section = parse_section(split_ledger(raw)[0])
    q = read_ledger(LIVE)
    assert list(q.pubmed) == list(section.pubmed) and q.genes == section.genes
    for name, text in (q.pubmed | q.europepmc).items():
        if name in section.gene_list:
            assert re.findall(r"([A-Za-z0-9-]+)\[tiab\]", text.partition(") AND ")[0]) == list(section.genes), name
        elif name not in section.wrap:
            assert f"**{name}**" in raw and f"`{text}`" in raw, name
