"""The scout's sweep, kept: the queries of `scout/SEARCHES.md` as the ledger writes them, read the same way at
every run.

The ledger is the only source. Its prose holds each query's text, in a list item `- **NAME** …: `text``; one marked
section holds what the prose cannot say to a program: which names a sweep runs and in what order, how the three
composed queries are built, on which tracks a query's recall is taken, and the seed gene list. Nothing here derives
the gene list: it was derived by a script rewritten at each run, and drifted (176 symbols, then 174)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

BEGIN = "<!-- loci sweep: begin -->"
END = "<!-- loci sweep: end -->"
NAME = re.compile(r"[A-Z]-[a-z0-9-]+")
SYMBOL = re.compile(r"[A-Z][A-Za-z0-9-]*")
TRACK = re.compile(r"[A-K]")
TRAIT = re.compile(r"[A-Z]+_[A-Z]*\d+")  # a GWAS Catalog trait id: EFO_0007796, OBA_VT0005372
LISTING = ("longevity", "genetic", "human")
SPAN = re.compile(r"`([^`\n]+)`")


class Refusal(StrEnum):
    NO_SECTION = "no_section"  # the ledger has no marked section, or more than one, or one never closed
    BAD_LINE = "bad_line"  # a line of the section that is none of its forms
    BAD_SECTION = "bad_section"  # the section's lines do not fit together (a name twice, a rule for a name not run)
    MISSING = "missing"  # a name the section runs has no query in the ledger's prose
    DISAGREE = "disagree"  # a name's query is written more than once in the prose, not the same each time
    NO_CLAUSE = "no_clause"  # a composed query's own item has not exactly one `AND …` clause


class LedgerError(ValueError):
    """The ledger cannot be read as a sweep's queries. Never worked around: a sweep on a guess is the drift."""

    def __init__(self, kind: Refusal, detail: str) -> None:
        super().__init__(f"{kind.value}: {detail}")
        self.kind = kind
        self.detail = detail


@dataclass(frozen=True)
class Section:
    """The marked section, as written."""

    pubmed: tuple[str, ...]  # the PubMed queries a sweep runs, in the order it runs and reports them
    europepmc: tuple[str, ...]  # the Europe PMC preprint queries
    wrap: dict[str, str]  # NAME -> BASE: NAME is "(" BASE's query ")" and NAME's own `AND …` clause
    gene_list: tuple[str, ...]  # each is the gene list as (G[tiab] OR …) and its own `AND …` clause
    recall: dict[str, tuple[str, ...]]  # NAME -> the tracks its recall is taken on, where not its first letter's
    genes: tuple[str, ...]  # the seed gene symbols, as written
    catalog: tuple[str, ...] = ()  # the GWAS Catalog trait ids whose studies are listed
    listing: tuple[tuple[str, str], ...] = ()  # the preprint listing's patterns, by name, as written


@dataclass(frozen=True)
class Queries:
    """What a sweep sends: each query's text, built."""

    pubmed: dict[str, str]  # in the section's order
    europepmc: dict[str, str]
    recall: dict[str, tuple[str, ...]]  # every PubMed name -> its tracks
    genes: tuple[str, ...]
    catalog: tuple[str, ...] = ()
    listing: tuple[tuple[str, str], ...] = ()


def split_ledger(text: str) -> tuple[list[str], str]:
    """The section's lines and the ledger without it: the prose is searched with the section cut out, so a name the
    section lists is never taken for a query written twice."""
    if text.count(BEGIN) != 1 or text.count(END) != 1:
        raise LedgerError(Refusal.NO_SECTION, f"{text.count(BEGIN)} opening and {text.count(END)} closing markers; one of each is read")
    head, rest = text.split(BEGIN)
    if END not in rest:
        raise LedgerError(Refusal.NO_SECTION, "the closing marker stands before the opening one")
    body, tail = rest.split(END)
    lines = [ln.strip() for ln in body.splitlines()]
    return [ln for ln in lines if ln and not ln.startswith("```")], head + tail


def _names(value: str, what: str, pattern: re.Pattern[str]) -> tuple[str, ...]:
    got = tuple(value.split())
    bad = [n for n in got if not pattern.fullmatch(n)]
    if bad or not got:
        raise LedgerError(Refusal.BAD_LINE, f"{what}: {'nothing named' if not got else 'not a name: ' + ' '.join(bad)}")
    return got


def parse_section(lines: list[str]) -> Section:
    """The section's lines, each one of its forms; any other line is refused, never skipped."""
    pubmed: list[str] = []
    europepmc: list[str] = []
    gene_list: list[str] = []
    genes: list[str] = []
    catalog: list[str] = []
    wrap: dict[str, str] = {}
    recall: dict[str, tuple[str, ...]] = {}
    listing: dict[str, str] = {}
    for line in lines:
        key, sep, value = line.partition(":")
        if not sep:
            raise LedgerError(Refusal.BAD_LINE, f"no form of the section: {line!r}")
        if key in ("pubmed", "europepmc", "gene-list"):
            {"pubmed": pubmed, "europepmc": europepmc, "gene-list": gene_list}[key].extend(_names(value, key, NAME))
        elif key == "genes":
            genes.extend(_names(value, key, SYMBOL))
        elif key == "catalog":
            catalog.extend(_names(value, key, TRAIT))
        elif key.removeprefix("listing-") in LISTING and key.startswith("listing-"):
            pattern = value.strip()
            try:
                re.compile(pattern)
            except re.error as e:
                raise LedgerError(Refusal.BAD_LINE, f"{key}: no regular expression ({e}): {line!r}") from e
            if not pattern or key in listing:
                raise LedgerError(Refusal.BAD_LINE, f"{key}: one pattern, once: {line!r}")
            listing[key] = pattern
        elif key in ("wrap", "recall"):
            left, eq, right = value.partition("=")
            name = _names(left, key, NAME)
            if not eq or len(name) != 1 or name[0] in (wrap if key == "wrap" else recall):
                raise LedgerError(Refusal.BAD_LINE, f"{key}: one NAME = …, once per name: {line!r}")
            if key == "wrap":
                base = _names(right, key, NAME)
                if len(base) != 1:
                    raise LedgerError(Refusal.BAD_LINE, f"wrap: one base query: {line!r}")
                wrap[name[0]] = base[0]
            else:
                recall[name[0]] = _names(right, key, TRACK)
        else:
            raise LedgerError(Refusal.BAD_LINE, f"no form of the section: {line!r}")
    for what, seq in (("pubmed and europepmc", pubmed + europepmc), ("gene-list", gene_list), ("genes", genes), ("catalog", catalog)):
        twice = sorted({n for n in seq if seq.count(n) > 1})
        if twice:
            raise LedgerError(Refusal.BAD_SECTION, f"{what}: written twice: {' '.join(twice)}")
    if not pubmed:
        raise LedgerError(Refusal.BAD_SECTION, "no pubmed line: nothing to run")
    stray = sorted((set(wrap) | set(gene_list) | set(recall)) - set(pubmed))
    if stray:
        raise LedgerError(Refusal.BAD_SECTION, f"a rule for a name the pubmed line does not run: {' '.join(stray)}")
    both = sorted(set(wrap) & set(gene_list))
    if both:
        raise LedgerError(Refusal.BAD_SECTION, f"both wrapped and a gene-list query: {' '.join(both)}")
    if gene_list and not genes:
        raise LedgerError(Refusal.BAD_SECTION, "a gene-list query and no genes line")
    if listing and set(listing) != {"listing-" + n for n in LISTING}:
        raise LedgerError(Refusal.BAD_SECTION, f"the listing takes its {len(LISTING)} patterns together ({', '.join(LISTING)}); written: {' '.join(sorted(listing))}")
    return Section(tuple(pubmed), tuple(europepmc), wrap, tuple(gene_list), recall, tuple(genes), tuple(catalog),
                   tuple((n, listing["listing-" + n]) for n in LISTING if listing))


def _items(prose: str, name: str) -> list[str]:
    """Every list item of the prose that opens `- **NAME**`, whole: to the next blank line, item, heading or table."""
    out: list[str] = []
    for m in re.finditer(r"^- \*\*" + re.escape(name) + r"\*\*", prose, re.M):
        end = re.search(r"\n(?=\s*\n|- |#|\|)", prose[m.end():])
        out.append(prose[m.end(): m.end() + end.start()] if end else prose[m.end():])
    return out


def _one(found: list[str], name: str, what: str) -> str:
    """The one text every occurrence agrees on."""
    if not found:
        raise LedgerError(Refusal.MISSING, f"{name}: no {what} in the ledger (an item `- **{name}** …` with it in backticks)")
    if len(set(found)) > 1:
        raise LedgerError(Refusal.DISAGREE, f"{name}: written {len(found)} times, {len(set(found))} different texts; which one runs is not said")
    return found[0]


def _plain(prose: str, name: str) -> str:
    """A query written out: the first backticked text of each of its items. An item whose first is an `AND …`
    clause is a composed query's, and no query on its own."""
    firsts = [m.group(1) for item in _items(prose, name) if (m := SPAN.search(item))]
    text = _one(firsts, name, "query")
    if text.startswith("AND "):
        raise LedgerError(Refusal.MISSING, f"{name}: its item holds a clause (`AND …`), not a query; the section has no rule composing it")
    return text


def _clause(prose: str, name: str) -> str:
    """A composed query's own part: the one backticked `AND …` of its item."""
    clauses: list[str] = []
    for item in _items(prose, name):
        own = [s for s in SPAN.findall(item) if s.startswith("AND ")]
        if len(own) != 1:
            raise LedgerError(Refusal.NO_CLAUSE, f"{name}: {len(own)} backticked `AND …` clauses in its item; one is read")
        clauses.append(own[0])
    return _one(clauses, name, "clause")


def gene_clause(genes: tuple[str, ...]) -> str:
    return "(" + " OR ".join(f"{g}[tiab]" for g in genes) + ")"


def build(section: Section, prose: str) -> Queries:
    """Each query's text from the prose, by the section's rules."""
    pubmed: dict[str, str] = {}
    for name in section.pubmed:
        if name in section.wrap:
            pubmed[name] = f"({_plain(prose, section.wrap[name])}) {_clause(prose, name)}"
        elif name in section.gene_list:
            pubmed[name] = f"{gene_clause(section.genes)} {_clause(prose, name)}"
        else:
            pubmed[name] = _plain(prose, name)
    europepmc = {name: _plain(prose, name) for name in section.europepmc}
    recall = {name: section.recall.get(name, (name[0],)) for name in section.pubmed}
    no_track = sorted(n for n, tracks in recall.items() if any(not TRACK.fullmatch(t) for t in tracks))
    if no_track:
        raise LedgerError(Refusal.BAD_SECTION, f"no track A to K by its first letter, and no recall line: {' '.join(no_track)}")
    return Queries(pubmed, europepmc, recall, section.genes, section.catalog, section.listing)


def read_ledger(path: Path) -> Queries:
    """The sweep's queries from the ledger file. FileNotFoundError when it is not there; LedgerError when it cannot
    be read as one."""
    lines, prose = split_ledger(path.read_text(encoding="utf-8"))
    return build(parse_section(lines), prose)
