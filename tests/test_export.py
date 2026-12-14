"""RM1's export, on the committed fixture (assets/) and on the curated rows (rows/, corpus/). Every expected value is
computed from the rows at run time; the exported cells are read back through 0.8's own models."""

from __future__ import annotations

import csv
import io
import shutil
import re
from collections import Counter
from pathlib import Path

import pytest
import yaml
from pydantic import ValidationError
from just_dna_format.spec import StudyRow, VariantRow
from typer.testing import CliRunner

from longevity_loci.check import load_corpus
from longevity_loci.cli import app
from longevity_loci.export import (
    CITE_ID,
    READER_CELLS,
    ROW_REF,
    COMPUTED_EXACT,
    COMPUTED_PREFIXES,
    NOMINAL_TEST,
    PRIORITY,
    STUDY_COLUMNS,
    VARIANT_COLUMNS,
    VARIANT_TRAIT,
    Export,
    Gap,
    cell,
    export,
    load_rows,
    reader_text,
    marker_trait,
    render,
    write,
)
from longevity_loci.models import Direction, Row, StatSignificance, Tier

REPO = Path(__file__).resolve().parent.parent
ASSETS = REPO / "assets"
REFERENCE = REPO / "docs" / "format08_reference" / "longevity_studies"
TREES = {"fixture": (ASSETS / "rows", ASSETS / "corpus"), "rows": (REPO / "rows", REPO / "corpus")}


@pytest.fixture(scope="module", params=sorted(TREES))
def tree(request: pytest.FixtureRequest) -> tuple[list[Row], Export, dict]:
    rows, corpus = TREES[request.param]
    notes, _ = load_corpus(corpus)
    return load_rows(rows), export(rows, corpus), notes


@pytest.fixture(scope="module")
def real() -> tuple[list[Row], Export]:
    rows, corpus = TREES["rows"]
    return load_rows(rows), export(rows, corpus)


def header(path: Path) -> list[str]:
    with path.open(encoding="utf-8") as f:
        return next(csv.reader(f))


def citation(note) -> str:
    return str(note.head.pmid) if note.head.pmid is not None else "NONE"


def gap_total(result: Export, reason: Gap) -> int:
    return sum(n for (r, _), n in result.gaps.items() if r is reason)


def test_headers_are_08s() -> None:
    """studies.csv is the reference example's header exactly; variants.csv opens with the reference's and adds only
    columns 0.8's VariantRow declares, never alts nor an authored weight; chrom/start/ref only as an authored locus."""
    for columns, name in ((STUDY_COLUMNS, "studies.csv"), (VARIANT_COLUMNS, "variants.csv")):
        ref = header(REFERENCE / name)
        assert list(columns[: len(ref)]) == ref, name
    assert set(VARIANT_COLUMNS) <= set(VariantRow.model_fields)
    assert set(STUDY_COLUMNS) <= set(StudyRow.model_fields)
    assert not {"alts", "weight", "curator", "method"} & set(VARIANT_COLUMNS)


def test_variants_partition_the_rows(tree) -> None:
    """Each (rsid, genotype) of a row is one variants.csv row (alleles sorted); a variant with no genotype states is
    reported, not written."""
    rows, result, _ = tree
    expected = {(v.rsid, "/".join(sorted(g.genotype.split("/")))) for r in rows for v in r.variants for g in v.genotypes}
    assert {(x["rsid"], x["genotype"]) for x in result.variants} == expected
    assert len(result.variants) == len(expected)
    bare = [v for r in rows for v in r.variants if not v.genotypes]
    assert gap_total(result, Gap.NO_GENOTYPES) == len(bare)
    assert {x["rsid"] for x in result.variants} | {v.rsid for v in bare} == {v.rsid for r in rows for v in r.variants}


def test_variant_cells(tree) -> None:
    rows, result, _ = tree
    by_rsid = {v.rsid: (r, v) for r in rows for v in r.variants}
    for x in result.variants:
        row, v = by_rsid[x["rsid"]]
        g = next(g for g in v.genotypes if "/".join(sorted(g.genotype.split("/"))) == x["genotype"])
        assert x["state"] == g.state.value and x["conclusion"] == " ".join(g.conclusion.split())
        # 0.8 reads direction per genotype row: it agrees with the state, unless the variant is contested or unknown
        held = v.direction.value if v.direction in (Direction.CONTESTED, Direction.UNKNOWN) else g.state.value
        assert x["direction"] == held
        assert x["trait_efo_id"] == marker_trait(row, v)
        assert x["priority"] == PRIORITY[row.axes.tier.value]
        assert x["category"] == row.axes.mechanism.value.value
        flags = x["flags"].split(";")
        assert flags[0] == f"tier:{row.axes.tier.value.value}"
        assert not [t for t in flags if t in COMPUTED_EXACT or t.startswith(COMPUTED_PREFIXES)]
        assert (x["requires_callable"], x["acmg_sf"]) == ("false", "false")
        if row.axes.tier.value is Tier.D:
            assert x["state"] == "neutral"


def test_every_study_maps_back(tree) -> None:
    """The exported studies and the rows' studies are one multiset under (rsid, citation, class, P, allele, proxy,
    quote): nothing added, nothing lost."""
    rows, result, notes = tree
    from_rows = Counter(
        (s.rsid, citation(notes[s.note]), s.phenotype_class.value, s.p_value or "", cell(s.p_value_num),
         s.effect_allele or "", s.proxy_rsid or "", notes[s.note].quotes[s.quote].text if s.quote else "")
        for r in rows for s in r.studies
    )
    exported = Counter(
        (x["rsid"], x["pmid"], x["phenotype_class"], x["p_value"], x["p_value_num"], x["effect_allele"],
         x["proxy_rsid"], x["provenance_quote"])
        for x in result.studies
    )
    assert exported == from_rows
    assert sum(len(r.studies) for r in rows) == len(result.studies) == len(result.quotes)


def test_proxy_allele_is_the_studys(real) -> None:
    """A proxy study writes its own effect_allele (the proxy's), never the lead variant's. The rows state no proxy's
    alleles, so the membership half of the check is not runnable here: 0.8's compiler checks it after the enricher
    resolves the proxy."""
    rows, result = real
    proxies = Counter((s.rsid, s.proxy_rsid, s.effect_allele or "") for r in rows for s in r.studies if s.proxy_rsid)
    assert proxies, "the curated rows hold proxy studies"
    assert Counter((x["rsid"], x["proxy_rsid"], x["effect_allele"]) for x in result.studies if x["proxy_rsid"]) == proxies


def test_nominal_is_significant_and_said(real) -> None:
    """The lead's rule: a nominal study is written significant (a replication that passed its own test, the format maintainers' RM434), its P kept exactly, and statistical_test says
    it was a nominal look-up. Never `unknown` for a known P."""
    rows, result = real
    nominal = Counter((s.rsid, s.p_value or "", cell(s.p_value_num)) for r in rows for s in r.studies
                      if s.stat_significance is StatSignificance.NOMINAL)
    assert nominal
    written = [x for x in result.studies if NOMINAL_TEST in x["statistical_test"]]
    assert Counter((x["rsid"], x["p_value"], x["p_value_num"]) for x in written) == nominal
    assert {x["stat_significance"] for x in written} == {"significant"}
    assert gap_total(result, Gap.STUDY_NOMINAL) == sum(nominal.values())
    held = Counter(s.stat_significance.value for r in rows for s in r.studies if s.stat_significance is not StatSignificance.NOMINAL)
    others = Counter(x["stat_significance"] for x in result.studies if NOMINAL_TEST not in x["statistical_test"])
    assert others == held and "unknown" not in others


def test_direction_without_effect_goes_to_effect_direction(real) -> None:
    """A study with allele, direction and P but no effect size states its direction in 0.10's `effect_direction`, as
    the effect allele's direction on the study's own trait: increase for the longer-lived side of lifespan, parents'
    lifespan or healthspan, decrease for the shorter-lived. Where the trait is none of those (a marker's, or none),
    the cell stays empty. `conclusion` says the side on both kinds, since the app reads no `effect_direction` yet. A
    study with an effect size states neither."""
    rows, result = real
    longer_is_more = {"OBA_VT0005372", "EFO_0007796", "EFO_0009762"}  # lifespan, parental lifespan, healthspan
    trend = {Direction.PROTECTIVE: "increase", Direction.RISK: "decrease"}
    side = {Direction.PROTECTIVE: "longer-lived", Direction.RISK: "shorter-lived"}
    sizeless = [s for r in rows for s in r.studies if s.effect_size is None and s.effect_allele and s.direction in side]
    assert sizeless
    written = {(x["rsid"], x["p_value"], x["effect_allele"]): x for x in result.studies if x["effect_size"] == "" and x["effect_allele"]}
    stated = said = 0
    for s in sizeless:
        x = written[(s.rsid, s.p_value or "", s.effect_allele)]
        if x["trait_efo_id"] in longer_is_more:
            assert (x["effect_direction"], x["conclusion"]) == (trend[s.direction], f"{s.effect_allele} on the {side[s.direction]} side"), s.rsid
            stated += 1
        else:
            assert (x["effect_direction"], x["conclusion"]) == ("", f"{s.effect_allele} on the {side[s.direction]} side"), s.rsid
            said += 1
    assert stated and said  # the real tree holds both kinds
    assert sum(1 for x in result.studies if x["effect_direction"]) == stated
    assert sum(1 for x in result.studies if x["conclusion"]) == stated + said
    assert gap_total(result, Gap.DIRECTION_IN_CONCLUSION) == said
    assert all(x["effect_size"] == "" and x["effect_allele"] for x in result.studies if x["effect_direction"] or x["conclusion"])
    assert {x["effect_direction"] for x in result.studies} <= {"", "increase", "decrease"}


def test_every_cell_parses_in_08(tree) -> None:
    """Read back from the written CSV, every row is one 0.8's models accept."""
    _, result, _ = tree
    for text, model in ((render(result.variants, VARIANT_COLUMNS), VariantRow), (render(result.studies, STUDY_COLUMNS), StudyRow)):
        for r in csv.DictReader(io.StringIO(text)):
            model.model_validate({k: v for k, v in r.items() if v != ""})


def test_sorted_and_byte_identical(tmp_path: Path) -> None:
    """rsid (by number), then genotype or citation; two runs write the same bytes."""
    rows, corpus = TREES["rows"]
    for name in ("a", "b"):
        write(export(rows, corpus), tmp_path / name)
    for f in ("variants.csv", "studies.csv", "quote_sources.csv"):
        assert (tmp_path / "a" / f).read_bytes() == (tmp_path / "b" / f).read_bytes()
    for f, second in (("variants.csv", "genotype"), ("studies.csv", "pmid"), ("quote_sources.csv", "pmid")):
        with (tmp_path / "a" / f).open(encoding="utf-8") as table:
            got = [(int(r["rsid"][2:]), r[second]) for r in csv.DictReader(table)]
        assert got == sorted(got), f


def test_fixture_study_is_an_orphan_and_said(tmp_path: Path) -> None:
    """The fixture's variants hold no genotypes, so its one study cites an rsid variants.csv lacks: written, and
    reported; its quote is the note's verbatim text."""
    rows, corpus = TREES["fixture"]
    result = export(rows, corpus)
    notes, _ = load_corpus(corpus)
    (row,) = load_rows(rows)
    (s,) = row.studies
    assert result.variants == []
    assert [x["provenance_quote"] for x in result.studies] == [notes[s.note].quotes[s.quote].text]
    assert result.gaps[(Gap.ORPHAN, s.rsid)] == 1
    q = result.quotes[0]
    assert (q["note"], q["quote_id"], q["depth"]) == (s.note, s.quote, notes[s.note].quotes[s.quote].depth.value)


def test_cli_writes_and_refuses(tmp_path: Path) -> None:
    rows, corpus = TREES["fixture"]
    runner = CliRunner()
    ok = runner.invoke(app, ["export", str(tmp_path / "out"), "--rows", str(rows), "--corpus", str(corpus)])
    assert ok.exit_code == 0, ok.output
    assert Gap.NO_GENOTYPES.value in ok.output
    assert header(tmp_path / "out" / "studies.csv") == list(STUDY_COLUMNS)
    broken = tmp_path / "rows"
    shutil.copytree(rows, broken)
    path = next(broken.glob("*.yaml"))
    path.write_text(path.read_text().replace("quote: q2", "quote: q99"))
    bad = runner.invoke(app, ["export", str(tmp_path / "bad"), "--rows", str(broken), "--corpus", str(corpus)])
    assert bad.exit_code == 1 and not (tmp_path / "bad").exists()
    missing = runner.invoke(app, ["export", str(tmp_path / "x"), "--rows", str(tmp_path / "none"), "--corpus", str(corpus)])
    assert missing.exit_code == 2


def test_variant_significance_is_never_left_empty(real) -> None:
    """A variant row has no statistical_test to say "not genome-wide", so a nominal variant is not written
    significant: it is written `unknown`, the format's own reading of an empty cell, and counted as a gap. So is a
    variant with none stated. No cell is left for the registry's upgrade to fill (`VariantRow.needs_upgrade`)."""
    rows, result = real
    nominal = {v.rsid for r in rows for v in r.variants if v.genotypes and v.stat_significance is StatSignificance.NOMINAL}
    unstated = {v.rsid for r in rows for v in r.variants if v.genotypes and v.stat_significance is None}
    stated = {v.rsid: v.stat_significance.value for r in rows for v in r.variants
              if v.genotypes and v.stat_significance not in (None, StatSignificance.NOMINAL)}
    if not nominal:
        pytest.skip("no row holds a nominal variant today")
    assert {x["rsid"] for x in result.variants if x["stat_significance"] == "unknown"} == nominal | unstated
    assert {x["rsid"]: x["stat_significance"] for x in result.variants if x["rsid"] in stated} == stated
    assert gap_total(result, Gap.VARIANT_NOMINAL) == len(nominal)
    parsed = [VariantRow.model_validate({k: v for k, v in x.items() if v != ""}) for x in result.variants]
    assert not [p.rsid for p in parsed if p.needs_upgrade]


def test_a_tier_d_variant_carries_no_effect_number(real) -> None:
    """Tier D is "not supported": the variant row, which the report's closed finding reads, shows no effect size
    or measure, each one withheld counted as a gap; the estimate stays on the study lines, and every other tier's
    variant keeps what its row states (the 2026-12-14 review: 61 of 72 tier D appearances showed a number)."""
    rows, result = real
    tier_d = {v.rsid: v for r in rows if r.axes.tier.value is Tier.D for v in r.variants if v.genotypes}
    sized = {rs for rs, v in tier_d.items() if v.effect_size is not None}
    if not sized:
        pytest.skip("no tier D variant states an effect size today")
    assert {x["rsid"] for x in result.variants if x["rsid"] in tier_d and (x["effect_size"] or x["effect_measure"])} == set()
    assert gap_total(result, Gap.TIER_D_EFFECT) == len(sized)
    others = {v.rsid: cell(v.effect_size) for r in rows if r.axes.tier.value is not Tier.D for v in r.variants if v.genotypes and v.rsid not in tier_d}
    assert {x["rsid"]: x["effect_size"] for x in result.variants if x["rsid"] in others} == others
    assert {x["rsid"] for x in result.studies if x["effect_size"]} & sized, "the estimates are still on the study lines"


def test_authored_locus_is_written_only_where_a_row_states_one(real) -> None:
    """D29.8: chrom/start/ref are written for an rsID whose row authors its locus, on its variant rows and its
    studies, and are empty everywhere else (the enricher resolves those)."""
    rows, result = real
    authored = {v.rsid: (v.locus.chrom, str(v.locus.start), v.locus.ref) for r in rows for v in r.variants if v.locus}
    for table in (result.variants, result.studies):
        written = {(x["rsid"], (x["chrom"], x["start"], x["ref"])) for x in table if x["chrom"] or x["start"] or x["ref"]}
        assert written == {(rs, loc) for rs, loc in authored.items() if any(x["rsid"] == rs for x in table)}


def test_authored_locus_reaches_the_study(tmp_path: Path) -> None:
    """D29.8 on a row that states one: the fixture's APOE variant given rs429358's GRCh38 locus (19:44908684, ref T)
    writes it on its study row; without it the cells are empty."""
    rows, corpus = TREES["fixture"]
    shutil.copytree(rows, tmp_path / "rows")
    (path,) = (tmp_path / "rows").glob("*.yaml")
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    (study,) = data["studies"]
    variant = next(v for v in data["variants"] if v["rsid"] == study["rsid"])
    variant["locus"] = {"chrom": "19", "start": 44908684, "ref": "T", "cites": data["axes"]["tier"]["cites"][:1]}
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")
    (x,) = export(tmp_path / "rows", corpus).studies
    assert (x["rsid"], x["chrom"], x["start"], x["ref"]) == (study["rsid"], "19", "44908684", "T")
    (plain,) = export(rows, corpus).studies
    assert (plain["chrom"], plain["start"], plain["ref"]) == ("", "", "")


def test_a_marker_row_carries_its_marker_trait(tmp_path: Path) -> None:
    """D32: a curated row (the first with genotypes and a study) made an ageing_markers row, telomere length
    (EFO_0004505) on its first studied variant, writes that trait on the variant's rows and on its studies set to
    BIOMARKER; its other variants and studies keep lifespan's traits, and the row unchanged keeps OBA_VT0005372."""
    telomere = "EFO_0004505"
    rows, corpus = TREES["rows"]
    source = next(p for p in sorted(rows.glob("*.yaml"))
                  if (d := yaml.safe_load(p.read_text(encoding="utf-8")))["studies"]
                  and any(v.get("genotypes") and v["rsid"] == d["studies"][0]["rsid"] for v in d["variants"]))
    (tmp_path / "rows").mkdir()
    data = yaml.safe_load(source.read_text(encoding="utf-8"))
    rsid = data["studies"][0]["rsid"]
    data["axes"]["mechanism"]["value"] = "ageing_markers"
    next(v for v in data["variants"] if v["rsid"] == rsid)["trait_efo_id"] = telomere
    for s in data["studies"]:
        if s["rsid"] == rsid:
            s["phenotype_class"] = "BIOMARKER"
    (tmp_path / "rows" / source.name).write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")
    result = export(tmp_path / "rows", corpus)
    marked = [x for x in result.variants if x["rsid"] == rsid]
    assert marked and {x["trait_efo_id"] for x in marked} == {telomere}
    assert {x["trait_efo_id"] for x in result.variants if x["rsid"] != rsid} <= {VARIANT_TRAIT}
    assert {x["trait_efo_id"] for x in result.studies if x["rsid"] == rsid} == {telomere}
    assert telomere not in {x["trait_efo_id"] for x in result.studies if x["rsid"] != rsid}
    assert gap_total(result, Gap.VARIANT_TRAIT) == 0
    (tmp_path / "plain").mkdir()
    shutil.copy(source, tmp_path / "plain" / source.name)
    assert {x["trait_efo_id"] for x in export(tmp_path / "plain", corpus).variants} == {VARIANT_TRAIT}


# D33: APOE's ε versions as the reference example defines them (docs/format08_reference, LONGEVITYMAP_V2_SHAPE_AUDIT).
EPSILON = {"ε2": {"rs429358": "T", "rs7412": "T"}, "ε3": {"rs429358": "T", "rs7412": "C"},
           "ε4": {"rs429358": "C", "rs7412": "C"}}


def _apoe_with_pairs(tmp_path: Path, pairs: list[dict]) -> Path:
    rows, _ = TREES["fixture"]
    shutil.copytree(rows, tmp_path / "rows")
    (path,) = (tmp_path / "rows").glob("*.yaml")
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    data["haplotypes"] = [{"name": n, "gene": "APOE", "alleles": [{"rsid": r, "allele": a} for r, a in d.items()]}
                          for n, d in EPSILON.items()]
    data["diplotypes"] = pairs
    path.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")
    return tmp_path / "rows"


def _pair(a: str, b: str, state: str, trait: str | None = None) -> dict:
    out = {"gene": "APOE", "pair": [a, b], "state": state, "conclusion": f"You carry {a} and {b}."}
    return out | ({"trait_efo_id": trait} if trait else {})


def test_pairs_export_to_08s_tables(tmp_path: Path) -> None:
    """D33: the fixture's APOE row with its three ε versions and four pair results writes one haplotypes.csv row per
    (version, position) and one diplotypes.csv row per result, each parsed by 0.8's own models, in a stable order;
    a pair's empty trait is lifespan's, and a second result for Alzheimer's keeps its own."""
    pairs = [_pair("ε3", "ε4", "risk"), _pair("ε2", "ε2", "protective"), _pair("ε3", "ε3", "neutral"),
             _pair("ε3", "ε4", "risk", "MONDO_0004975")]
    rows = _apoe_with_pairs(tmp_path, pairs)
    result = export(rows, TREES["fixture"][1])
    assert {(x["haplotype_name"], x["rsid"], x["allele"]) for x in result.haplotypes} == {
        (n, r, a) for n, d in EPSILON.items() for r, a in d.items()}
    assert {(x["haplotype_a"], x["haplotype_b"], x["trait_efo_id"], x["direction"]) for x in result.diplotypes} == {
        (p["pair"][0], p["pair"][1], p.get("trait_efo_id", VARIANT_TRAIT), p["state"]) for p in pairs}
    assert {x["category"] for x in result.diplotypes} == {"brain_memory"}
    assert not [r for r, d, _ in result.by_reason() if r is Gap.REFUSED]
    assert result.diplotypes == sorted(result.diplotypes, key=lambda x: (x["haplotype_a"], x["haplotype_b"], x["trait_efo_id"]))
    counts = write(result, tmp_path / "out")
    assert (counts["haplotypes.csv"], counts["diplotypes.csv"]) == (len(result.haplotypes), len(pairs))
    assert header(tmp_path / "out" / "diplotypes.csv")[:3] == ["gene", "haplotype_a", "haplotype_b"]


def test_no_pairs_writes_no_pair_tables(tmp_path: Path) -> None:
    result = export(*TREES["fixture"])
    assert (result.haplotypes, result.diplotypes) == ([], [])
    counts = write(result, tmp_path)
    assert "haplotypes.csv" not in counts and not (tmp_path / "haplotypes.csv").exists()


@pytest.mark.parametrize(("pair", "said"), [
    (_pair("ε4", "ε3", "risk"), "in order"),
    (_pair("ε3", "ε9", "risk"), "does not define"),
    ({**_pair("ε3", "ε4", "risk")}, "written twice"),
])
def test_a_bad_pair_is_refused(tmp_path: Path, pair: dict, said: str) -> None:
    """D33's checks: a pair out of order, a pair naming an undefined version, one result written twice."""
    pairs = [pair, _pair("ε3", "ε4", "risk")] if said == "written twice" else [pair]
    (path,) = _apoe_with_pairs(tmp_path, pairs).glob("*.yaml")
    with pytest.raises(ValidationError, match=said):
        Row.model_validate(yaml.safe_load(path.read_text(encoding="utf-8")))


def test_nominal_claims_no_direction_the_study_lacks(real) -> None:
    """D37.13: a nominal study whose direction is unknown (Hsieh's crossed validation lines, D36.1), or a derived
    read against a reference, is not a look-up in the discovery's direction; the export's wording claims none."""
    rows, result = real
    undirected = Counter((s.rsid, s.p_value or "", cell(s.p_value_num)) for r in rows for s in r.studies
                         if s.stat_significance is StatSignificance.NOMINAL and s.p_one_sided is None
                         and s.direction in (None, Direction.UNKNOWN))
    assert undirected
    written = Counter((x["rsid"], x["p_value"], x["p_value_num"]) for x in result.studies
                      if NOMINAL_TEST in x["statistical_test"] and "discovery's direction" not in x["statistical_test"])
    assert undirected <= written


def test_row_links_0_8_cannot_hold_are_counted(tree) -> None:
    """D39.14, D14: a second signal's seed locus and a row's folded seed ids have no 0.8 column; each is counted as a
    gap, never dropped silently, one per link the rows hold."""
    rows, result, _ = tree
    seconds = Counter(str(r.second_signal_of) for r in rows if r.second_signal_of is not None)
    folded = Counter(str(i) for r in rows for i in r.also_loci)
    assert Counter({d: n for (g, d), n in result.gaps.items() if g is Gap.SECOND_SIGNAL}) == seconds
    assert Counter({d: n for (g, d), n in result.gaps.items() if g is Gap.ALSO_LOCI}) == folded


NUMBER = re.compile(r"\d+(?:[.,]\d+)*")


def test_reader_cells_carry_no_citation_id(real) -> None:
    """RM6: what an app's report shows of a study holds no quote id, decision number or section mark."""
    _, result = real
    left = [(x["rsid"], k, x[k]) for x in result.studies for k in READER_CELLS if x[k] and CITE_ID.search(x[k])]
    assert left == []
    rows_named = [(x["rsid"], k, x[k]) for x in result.studies for k in READER_CELLS if x[k] and ROW_REF.search(x[k])]
    assert rows_named == []
    debris = re.compile(r"\(\s*[;,]|[;,]\s*\)|[;,]\s*[;,]|\(\s*\)")
    assert [(x["rsid"], k, x[k]) for x in result.studies for k in READER_CELLS if x[k] and debris.search(x[k])] == []


def test_reader_text_keeps_every_number_but_the_ids(real) -> None:
    """Only the ids go: every other number in a row's study text survives, as often as it was written."""
    rows, _ = real
    for r in rows:
        for s in r.studies:
            for k in READER_CELLS:
                text = getattr(s, k)
                if not text:
                    continue
                assert Counter(NUMBER.findall(reader_text(text) or "")) == Counter(NUMBER.findall(CITE_ID.sub(" ", ROW_REF.sub(" ", text)))), (r.locus_id, k, text)


def test_reader_text_on_the_curators_examples() -> None:
    assert reader_text("(q345; derived)") == "(derived)"
    assert reader_text("1,595 cases and 880 controls (q8); fit (db-ensembl-116#q929, 71 against 56.8, D37.1, derived)") == (
        "1,595 cases and 880 controls; fit (71 against 56.8, derived)"
    )
    assert reader_text("a red flag; the tier is D on D22.3 (D28.8). Liu's own account") == "a red flag; the tier is D. Liu's own account"
    assert reader_text(None) is None


def test_row_numbers_become_locus_names() -> None:
    names = {38: "FOXO3", 59: "ABO", 25: "CDKN2B-AS1"}
    assert reader_text("r² 0.32 to row 38's lead", names) == "r² 0.32 to the FOXO3 locus's lead"
    assert reader_text("coded as row 59 codes ABO", names) == "coded as the ABO locus codes ABO"
    assert reader_text("the same effect (row 25)", names) == "the same effect"
    assert reader_text("read as at rows 25 and 38, then", names) == "read, then"
    assert reader_text("row 7 says", names) == "another locus says"
    assert reader_text("(D31.12, D31.13, derived)") == "(derived)"
