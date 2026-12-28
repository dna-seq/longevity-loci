"""`loci`: the research seats' command line."""

from __future__ import annotations

import json
import logging
import os
from dataclasses import asdict
from datetime import date
from collections import Counter
import subprocess
from pathlib import Path

import typer
from dotenv import load_dotenv

from longevity_loci.supp import fetch_supplement
from longevity_loci.fetch import Outcome, fetch
from longevity_loci.export import ExportError, export, write
from longevity_loci.sweep import LedgerError, Queries, read_ledger
from longevity_loci.sweep_run import as_json, run as run_sweep
from longevity_loci.sweep_sources import SERVERS, catalog, listing, track_preprints, watch_one
from longevity_loci.catalog_check import Seen, compare_module
from longevity_loci.check import FAILING, UNKNOWN, Finding, Kind, check_quotes, check_rows, load_seed, summary

app = typer.Typer(no_args_is_help=True, help="Checks over the curated rows, the corpus and the article cache.")
check_app = typer.Typer(
    no_args_is_help=True,
    help="The format checks. Exit 0 all passed, 1 a failure, 2 an input missing, 4 nothing failed but something "
    "(or everything) could not be checked.",
)
app.add_typer(check_app, name="check")
sweep_app = typer.Typer(
    no_args_is_help=True,
    help="The scout's sweep: the queries the ledger names, read the same way at every run. Exit 0 done, 1 the ledger "
    "refused (a line of its section, a missing query, one written twice with two texts), 2 an input missing, "
    "3 a request went unanswered (that part is unknown, named), 4 all answered and a count not fetched whole.",
)
app.add_typer(sweep_app, name="sweep")

ROOT = Path.cwd()
SEED = ROOT / "docs" / "longevitymap_v2" / "data" / "seed_variants.csv"


@app.callback()
def _main() -> None:
    load_dotenv(override=False)
    logging.basicConfig(level=logging.INFO, format="%(message)s")


def _report(findings: list[Finding], verbose: bool) -> None:
    """A line per failure; the unknowns by note, with a count; warnings with -v; the passes only counted."""
    for f in findings:
        if f.kind in FAILING or f.kind in (Kind.SHARED_QUOTE, Kind.UNGRAINED, Kind.P_UNREAD) or (verbose and f.kind in (Kind.UNSUPPORTED, Kind.INCOMPLETE)):
            typer.echo(f"{f.kind.value:12} {f.path}  {f.where}  {f.detail}".rstrip())
    unknown = Counter((f.kind, f.path) for f in findings if f.kind in UNKNOWN)
    for (kind, path), n in sorted(unknown.items()):
        typer.echo(f"{kind.value:12} {path}  {n} quote(s) not checked")
    counts = summary(findings)
    if not counts:
        typer.echo("nothing to check: no file was read, which is not a pass")
        raise typer.Exit(4)
    typer.echo("  ".join(f"{k.value}: {n}" for k, n in sorted(counts.items())))
    if any(k in FAILING for k in counts):
        raise typer.Exit(1)
    if any(k in UNKNOWN for k in counts):
        typer.echo("not all checked: the unknowns above are neither a pass nor a failure")
        raise typer.Exit(4)


def _run(fn, *args) -> list[Finding]:
    try:
        return fn(*args)
    except FileNotFoundError as e:
        typer.echo(str(e), err=True)
        raise typer.Exit(2) from e


@check_app.command("rows")
def rows_cmd(
    rows: Path = typer.Option(ROOT / "rows", help="the rows directory"),
    corpus: Path = typer.Option(ROOT / "corpus", help="the corpus directory"),
    seed: Path = typer.Option(SEED, help="the seed list, whose locus ids name the rows"),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="list unsupported axes too"),
) -> None:
    """Each row parses, is named <locus_id>-<locus_name>.yaml as the seed list names it, holds its own locus, and
    cites only quotes the corpus holds."""
    if not seed.is_file():
        typer.echo(f"no seed list: {seed}", err=True)
        raise typer.Exit(2)
    _report(_run(check_rows, rows, corpus, load_seed(seed)), verbose)


@check_app.command("quotes")
def quotes_cmd(
    corpus: Path = typer.Option(ROOT / "corpus", help="the corpus directory"),
    key: list[str] = typer.Option([], "--key", help="check only this note (repeatable)"),
    since: str | None = typer.Option(None, "--since", help="check only the notes changed since this commit"),
    quiet: bool = typer.Option(False, "--quiet", "-q", help="no progress line per note on stderr"),
) -> None:
    """Each note's quote is found verbatim in $LOCI_CACHE/<key>.txt."""
    keys = set(key) | (_changed_notes(corpus, since) if since else set()) if key or since else None
    if keys == set():
        typer.echo(f"no note changed since {since}: nothing to check, which is not a pass")
        raise typer.Exit(4)
    progress = None if quiet else (lambda done, total, k: typer.echo(f"[{done}/{total}] {k}", err=True))
    _report(_run(check_quotes, corpus, _cache(), keys, progress), False)


def _changed_notes(corpus: Path, since: str) -> set[str]:
    """The keys of the notes added or modified since a commit, read from git; a git failure is refused, never empty."""
    done = subprocess.run(
        ["git", "diff", "--name-only", "--diff-filter=AMR", since, "--", "."],
        cwd=corpus, capture_output=True, text=True,
    )
    if done.returncode != 0:
        typer.echo(f"git could not list the notes changed since {since}: {done.stderr.strip()}", err=True)
        raise typer.Exit(2)
    return {Path(line).stem for line in done.stdout.splitlines() if line.endswith(".md")}


def _cache() -> Path:
    cache = os.environ.get("LOCI_CACHE", "")
    if not cache or not Path(cache).is_dir():
        typer.echo(f"LOCI_CACHE names no directory: {cache!r}", err=True)
        raise typer.Exit(2)
    return Path(cache)


@check_app.command("catalog")
def check_catalog(
    module: Path = typer.Argument(ROOT / "module", help="the module directory whose studies.csv is compared"),
) -> None:
    """Each study line beside the GWAS Catalog's entry for the same paper and variant: the P, the allele and the
    sign of the effect. It names what a person should read and changes nothing. Exit 0 compared, 2 an input missing,
    4 a paper went unanswered (unknown). A sign that differs is a question, so it is printed and does not fail."""
    try:
        found = compare_module(module)
    except FileNotFoundError as e:
        typer.echo(str(e), err=True)
        raise typer.Exit(2) from e
    for c in found:
        if c.seen in (Seen.SIGN, Seen.UNKNOWN):
            typer.echo(f"{c.seen.value:12} {c.rsid}  PMID {c.pmid}  {c.detail}")
    counts = Counter(c.seen for c in found)
    typer.echo("  ".join(f"{s.value}: {counts[s]}" for s in Seen if counts[s]))
    if counts[Seen.UNKNOWN]:
        raise typer.Exit(4)


@app.command("fetch")
def fetch_cmd(pmids: list[str] = typer.Argument(..., help="PMIDs, or preprints' Europe PMC ids (PPR…), to fetch")) -> None:
    """Fetch articles into $LOCI_CACHE: Europe PMC's open full text where there is one, else the abstract. A
    preprint (PPR…) is cached under its note key, doi-<DOI>. Exit 0 all fetched, 1 one has no record or no text
    or an id is neither, 3 the service did not answer (retry)."""
    cache = _cache()
    results = [fetch(int(p) if p.isdigit() else p, cache) for p in pmids]
    for r in results:
        typer.echo(f"{r.outcome.value:12} {r.key}  {r.source.value if r.source else ''}  {r.title or r.detail}".rstrip())
    if any(r.outcome is Outcome.UNREACHABLE for r in results):
        raise typer.Exit(3)
    if not all(results):
        raise typer.Exit(1)


@app.command("fetch-supp")
def fetch_supp_cmd(
    key: str = typer.Argument(..., help="the note's key: pmid-… or doi-…"),
    locator: str = typer.Argument(..., help="a file's URL, zenodo:ID or figshare:ID"),
    only: str | None = typer.Option(None, help="a regular expression a deposit's file name must match"),
    rows: str | None = typer.Option(None, help="keep only the lines this regular expression finds, and each table's header"),
    name: str | None = typer.Option(None, help="the file name to cache one URL's answer under (an API's answer: name.json)"),
) -> None:
    """Fetch an article's supplement, data deposit or code file into $LOCI_CACHE as text, beside the article's,
    where `check quotes` looks for a quote read at depth `supplement`. Exit 0 all fetched, 1 a file refused (no
    text for its kind), none found or a refused request, 3 a service did not answer (retry)."""
    cache = _cache()
    result = fetch_supplement(key, locator, cache, only, rows=rows, name=name)
    if result.outcome is not None:
        typer.echo(f"{result.outcome.value:12} {locator}  {result.detail}")
    for f in result.files:
        typer.echo(f"{f.outcome.value:12} {f.name}  {f.path.name if f.path else f.detail}")
    outcomes = [result.outcome] if result.outcome is not None else [f.outcome for f in result.files]
    if Outcome.UNREACHABLE in outcomes:
        raise typer.Exit(3)
    if not result:
        raise typer.Exit(1)



@app.command("export")
def export_cmd(
    outdir: Path = typer.Argument(ROOT / "module", help="where variants.csv, studies.csv and quote_sources.csv go"),
    rows: Path = typer.Option(ROOT / "rows", help="the rows directory"),
    corpus: Path = typer.Option(ROOT / "corpus", help="the corpus directory"),
) -> None:
    """Project the curated rows onto just-dna-format 0.8's variants.csv and studies.csv, with quote_sources.csv
    (where each provenance quote was read). What 0.8 has no place for is listed by reason, with a count. Exit 0
    written, 1 a row or note that does not parse or a cite the corpus lacks (nothing written), 2 an input missing."""
    try:
        result = export(rows, corpus)
    except FileNotFoundError as e:
        typer.echo(str(e), err=True)
        raise typer.Exit(2) from e
    except ExportError as e:
        typer.echo(f"nothing written: {e}", err=True)
        raise typer.Exit(1) from e
    written = write(result, outdir)
    typer.echo("  ".join(f"{name}: {n}" for name, n in written.items()) + f"  into {outdir}")
    grouped: dict[str, list[tuple[str, int]]] = {}
    for reason, detail, n in result.by_reason():
        grouped.setdefault(reason.value, []).append((detail, n))
    for reason, details in grouped.items():
        named = [f"{d} ×{n}" if n > 1 else d for d, n in details if d]
        typer.echo(f"{sum(n for _, n in details):5}  {reason}" + (f": {', '.join(named)}" if named else ""))


def _queries(ledger: Path) -> Queries:
    """The ledger's queries, or the exit its refusal asks: the refusal's own words, nothing run on a guess."""
    try:
        return read_ledger(ledger)
    except FileNotFoundError as e:
        typer.echo(f"no ledger: {ledger}", err=True)
        raise typer.Exit(2) from e
    except LedgerError as e:
        typer.echo(f"the ledger is refused, nothing run: {e}", err=True)
        raise typer.Exit(1) from e


@sweep_app.command("queries")
def sweep_queries_cmd(
    ledger: Path = typer.Option(ROOT / "scout" / "SEARCHES.md", help="the scout's ledger"),
    show: list[str] = typer.Option([], "--show", help="print this query's text whole (repeatable)"),
) -> None:
    """The queries a sweep sends, built from the ledger, nothing sent: a line per query with its length and the
    tracks its recall is taken on, then the gene list's size. What to run after any edit of the ledger."""
    q = _queries(ledger)
    texts = q.pubmed | q.europepmc
    unknown = sorted(set(show) - set(texts))
    if unknown:
        typer.echo(f"not a query the section runs: {' '.join(unknown)}", err=True)
        raise typer.Exit(1)
    if show:
        for name in show:
            typer.echo(texts[name])
        return
    for name, text in q.pubmed.items():
        typer.echo(f"pubmed     {name:20} {len(text):5} chars  recall on {' '.join(q.recall[name])}")
    for name, text in q.europepmc.items():
        typer.echo(f"europepmc  {name:20} {len(text):5} chars")
    typer.echo(f"{len(q.pubmed)} PubMed queries, {len(q.europepmc)} Europe PMC, {len(q.genes)} gene symbols")


def _day(text: str, what: str) -> date:
    try:
        return date.fromisoformat(text)
    except ValueError as e:
        typer.echo(f"{what}: not a date YYYY-MM-DD: {text!r}", err=True)
        raise typer.Exit(2) from e


@sweep_app.command("run")
def sweep_run_cmd(
    since: str = typer.Argument(..., help="the window's first day, YYYY-MM-DD"),
    until: str = typer.Argument(..., help="the window's last day, YYYY-MM-DD"),
    ledger: Path = typer.Option(ROOT / "scout" / "SEARCHES.md", help="the scout's ledger, whose queries run"),
    root: Path = typer.Option(ROOT, help="the tree whose records are the known ones and whose tracks give recall"),
    out: Path | None = typer.Option(None, help="the run's JSON; by default $LOCI_CACHE/sweeps/<since>_<until>.json"),
    no_recall: bool = typer.Option(False, "--no-recall", help="skip each query's recall on its tracks"),
) -> None:
    """Every PubMed query of the ledger by entry date over the window, paged to its count; each one's recall on its
    tracks; Europe PMC's preprint query by first index date; and which records are new: in neither `scout/screened.md`,
    the backfill, a track's CSV, the seed list nor the corpus. It screens nothing. The run is written as JSON outside
    the tree. Exit 0 whole, 1 the ledger refused, 2 an input missing, 3 a request went unanswered after its retries
    (that part is unknown, and named), 4 all answered but a count not fetched whole (named)."""
    lo, hi = _day(since, "since"), _day(until, "until")
    if hi < lo:
        typer.echo(f"the window ends before it begins: {since} to {until}", err=True)
        raise typer.Exit(2)
    queries = _queries(ledger)
    target = out if out is not None else _cache() / "sweeps" / f"{lo.isoformat()}_{hi.isoformat()}.json"
    try:
        sweep = run_sweep(queries, root, lo, hi, with_recall=not no_recall)
    except FileNotFoundError as e:
        typer.echo(str(e), err=True)
        raise typer.Exit(2) from e
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(as_json(sweep), encoding="utf-8")
    for q in sweep.queries:
        hits = "unknown" if q.found.count is None else str(q.found.count)
        took = "  ".join(f"{r.track} {'unknown' if r.found is None else r.found}/{r.of}" for r in q.recall)
        typer.echo(f"{q.name:20} hits {hits:>7}  fetched {len(q.found.ids):5}  new {q.new:5}  recall {took}".rstrip())
    for p in sweep.preprints:
        typer.echo(f"{p.name:20} hits {'unknown' if p.hit_count is None else p.hit_count:>7}  fetched {len(p.records):5}")
    typer.echo(f"PubMed: {sweep.hits} hits, {sweep.distinct} distinct, {sweep.distinct - len(sweep.new_pubmed.records) - len(sweep.new_pubmed.unknown)} known, "
               f"{len(sweep.new_pubmed.records) + len(sweep.new_pubmed.unknown)} new; preprints: {len(sweep.new_preprints)} new; "
               f"known set: {sweep.known_ids} ids, {sweep.known_dois} DOIs; written to {target}")
    for line in sweep.unanswered:
        typer.echo(f"unknown      {line}")
    for line in sweep.short:
        typer.echo(f"not whole    {line}")
    if sweep.unanswered:
        typer.echo("not all answered: what is named above is unknown, neither found nor absent")
        raise typer.Exit(3)
    if sweep.short:
        raise typer.Exit(4)


def _out(out: Path | None, name: str) -> Path:
    target = out if out is not None else _cache() / "sweeps" / name
    target.parent.mkdir(parents=True, exist_ok=True)
    return target


def _closing(unknown: list[str], short: list[str]) -> None:
    """The exits every sweep command shares: 3 a part unknown, 4 a count not fetched whole."""
    for line in unknown:
        typer.echo(f"unknown      {line}")
    for line in short:
        typer.echo(f"not whole    {line}")
    if unknown:
        typer.echo("not all answered: what is named above is unknown, neither found nor absent")
        raise typer.Exit(3)
    if short:
        raise typer.Exit(4)


@sweep_app.command("catalog")
def sweep_catalog_cmd(
    ledger: Path = typer.Option(ROOT / "scout" / "SEARCHES.md", help="the scout's ledger, whose `catalog:` line names the trait ids"),
    root: Path = typer.Option(ROOT, help="the tree whose records are the known ones"),
    out: Path | None = typer.Option(None, help="the run's JSON; by default $LOCI_CACHE/sweeps/catalog_<today>.json"),
) -> None:
    """Every GWAS Catalog study under the ledger's trait ids (the Catalog gives no date filter, so the whole list),
    and the PubMed ids among them that no file of the tree names. Exits as `sweep run`."""
    queries = _queries(ledger)
    if not queries.catalog:
        typer.echo("the ledger's section has no `catalog:` line: no trait ids to list", err=True)
        raise typer.Exit(1)
    target = _out(out, f"catalog_{date.today().isoformat()}.json")
    try:
        got = catalog(queries, root)
    except FileNotFoundError as e:
        typer.echo(str(e), err=True)
        raise typer.Exit(2) from e
    target.write_text(json.dumps({"studies": got.studies, "by_pmid": got.by_pmid, "unknown_pmids": got.unknown_pmids,
                                  "traits": [{"efo": t.efo, "total": t.total, "fetched": len(t.studies), "failure": t.failure, "detail": t.detail} for t in got.traits]},
                                 indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for t in got.traits:
        typer.echo(f"{t.efo:16} studies {'unknown' if t.total is None else t.total:>5}  fetched {len(t.studies):5}")
    typer.echo(f"{len(got.studies)} distinct studies under {len(got.by_pmid)} PubMed ids, {len(got.unknown_pmids)} not known; written to {target}")
    for p in got.unknown_pmids:
        s = got.studies[got.by_pmid[p][0]]
        typer.echo(f"not known    pmid {p}  {' '.join(got.by_pmid[p])}  {s.get('pub_date') or ''}  {s.get('first_author') or ''}  {s.get('disease_trait') or ''}".rstrip())
    _closing([f"{t.efo}: {t.failure.value}, {t.detail}" for t in got.traits if t.failure is not None],
             [f"{t.efo}: {len(t.studies)} of {t.total}" for t in got.traits if t.complete is False])


@sweep_app.command("listing")
def sweep_listing_cmd(
    since: str = typer.Argument(..., help="the window's first day, YYYY-MM-DD"),
    until: str = typer.Argument(..., help="the window's last day, YYYY-MM-DD"),
    server: list[str] = typer.Option(list(SERVERS), "--server", help="medrxiv, biorxiv (repeatable; both by default)"),
    ledger: Path = typer.Option(ROOT / "scout" / "SEARCHES.md", help="the scout's ledger, whose `listing-…` lines are the patterns"),
    root: Path = typer.Option(ROOT, help="the tree whose DOIs are the known ones"),
    out: Path | None = typer.Option(None, help="the run's JSON; by default $LOCI_CACHE/sweeps/listing_<since>_<until>.json"),
) -> None:
    """bioRxiv's and medRxiv's own listings over the window, through their API: every record, and those whose title
    and abstract hold a longevity and a genetic term by the ledger's patterns, each marked for a human word and a
    DOI the tree already names. Exits as `sweep run`."""
    lo, hi = _day(since, "since"), _day(until, "until")
    bad = sorted(set(server) - set(SERVERS))
    if bad or hi < lo:
        typer.echo(f"not a server: {' '.join(bad)}" if bad else f"the window ends before it begins: {since} to {until}", err=True)
        raise typer.Exit(2)
    queries = _queries(ledger)
    if not queries.listing:
        typer.echo("the ledger's section has no `listing-…` lines: no patterns to match by", err=True)
        raise typer.Exit(1)
    target = _out(out, f"listing_{lo.isoformat()}_{hi.isoformat()}.json")
    try:
        got = [listing(queries, root, s, lo, hi) for s in server]
    except FileNotFoundError as e:
        typer.echo(str(e), err=True)
        raise typer.Exit(2) from e
    target.write_text(json.dumps({g.server: asdict(g) for g in got}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for g in got:
        typer.echo(f"{g.server:8} records {g.records} of {'unknown' if g.total is None else g.total}, {g.dois} DOIs, {len(g.matched)} matched")
        for d in g.matched:
            marks = ("human" if d["human"] else "no human word") + (", known" if d["known"] else "")
            typer.echo(f"  {d['doi']} v{d.get('version')} {d.get('date')}  {marks}  published: {d.get('published')}  {d.get('title', '')[:140]}")
    typer.echo(f"written to {target}")
    _closing([f"{g.server}: {g.failure.value}, {g.detail}" for g in got if g.failure is not None],
             [f"{g.server}: {g.records} of {g.total}" for g in got if g.complete is False])


@sweep_app.command("watch")
def sweep_watch_cmd(
    doi: list[str] = typer.Option([], "--doi", help="a preprint's DOI to check beside track E's (repeatable)"),
    root: Path = typer.Option(ROOT, help="the tree whose track E evidence CSV names the preprints"),
) -> None:
    """Track E's preprints (its evidence rows with no PMID) and any DOI named, each asked four ways for a published
    or newer version: Crossref's relations, the bioRxiv and medRxiv API, a Europe PMC title search outside
    preprints, Europe PMC's record of the DOI. A fifth check lists candidates, never a version: later papers by the
    preprint's last author sharing a term of its title, for a person to match (a paper published under a new title
    with no relation registered). A JSON line per preprint. Exit 0 all asked, 2 no track E file, 3 a check did not
    run (it reads `unknown: …`, neither a version nor none), 4 a candidate list not shown whole."""
    try:
        watched = track_preprints(root) + [("", d, "") for d in doi]
    except FileNotFoundError as e:
        typer.echo(str(e), err=True)
        raise typer.Exit(2) from e
    unknown: list[str] = []
    cut: list[str] = []
    for who, d, title in watched:
        got = watch_one(who, d, title)
        typer.echo(json.dumps(asdict(got), ensure_ascii=False))
        unknown += got.unknown
        cut += got.cut
    _closing(unknown, cut)
