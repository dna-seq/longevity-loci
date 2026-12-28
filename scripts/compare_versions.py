"""Two published versions of the Longevity Map, cell by cell: what changed for a reader between 2.1.0 and what is
served now. Each input is fetched from where it is public, so the counts can be made again; the just-dna-lite paper
cites them. Writes docs/VERSION_COMPARISON.csv (a line per genotype row with a changed cell) and prints the counts.

    uv run scripts/compare_versions.py
"""

from __future__ import annotations

import csv
import hashlib
import io
import urllib.request
from collections import Counter
from pathlib import Path

import typer

# 2.1.0 as just-dna-lite held it on the parent commit of the merge that brought 3.0.1 (its pull request 43).
OLD = "https://raw.githubusercontent.com/dna-seq/just-dna-lite/571c4f4b5772680b2910d6ce893c6a9270d48027/data/modules/longevitymap_v2/{file}"
REGISTRY = "https://module-registry.just-dna.life/api/v1/modules/just-dna-seq/longevitymap/versions/{version}/files/{file}"
FILES = ("variants.csv", "studies.csv", "haplotypes.csv", "diplotypes.csv")
OUT = Path(__file__).resolve().parents[1] / "docs" / "VERSION_COMPARISON.csv"
Row = dict[str, str]


def table(url: str) -> tuple[list[Row], str]:
    with urllib.request.urlopen(url, timeout=60) as answer:
        body: bytes = answer.read()
    return list(csv.DictReader(io.StringIO(body.decode("utf-8")))), hashlib.sha256(body).hexdigest()


def changed(a: Row, b: Row) -> list[str]:
    """The columns whose cell differs; a column one side lacks reads as empty there."""
    return [c for c in dict.fromkeys((*a, *b)) if (a.get(c) or "") != (b.get(c) or "")]


def main(new: str = typer.Option("3.0.1", help="the registry version compared with 2.1.0"),
         served: str = typer.Option("3.0.5", help="a later registry version, compared with the new one")) -> None:
    for file in FILES:
        old_rows, old_sha = table(OLD.format(file=file))
        new_rows, new_sha = table(REGISTRY.format(version=new, file=file))
        served_rows, served_sha = table(REGISTRY.format(version=served, file=file))
        typer.echo(f"{file}: 2.1.0 {len(old_rows)} rows sha256 {old_sha[:12]}, {new} {len(new_rows)} rows {new_sha[:12]}, {served} {len(served_rows)} rows {served_sha[:12]}")
        typer.echo(f"  {new} to {served}: {sum(bool(changed(a, b)) for a, b in zip(new_rows, served_rows, strict=True))} rows with a changed cell")
        if file != "variants.csv":
            typer.echo(f"  2.1.0 to {new}, in file order: {sum(bool(changed(a, b)) for a, b in zip(old_rows, new_rows, strict=True))} rows with a changed cell")
            continue
        before = {(r["rsid"], r["genotype"]): r for r in old_rows}
        after = {(r["rsid"], r["genotype"]): r for r in new_rows}
        if len(before) != len(old_rows) or before.keys() != after.keys():
            raise typer.BadParameter("the two versions do not hold the same genotype rows once each")
        counts: Counter[str] = Counter()
        with OUT.open("w", newline="", encoding="utf-8") as f:
            out = csv.writer(f, lineterminator="\n")
            out.writerow(("rsid", "genotype", "columns_changed", "state_2_1_0", f"state_{new.replace('.', '_')}"))
            for key, b in after.items():
                columns = changed(before[key], b)
                counts.update(columns)
                if columns:
                    out.writerow((*key, ";".join(columns), before[key]["state"], b["state"]))
        for column, n in sorted(counts.items()):
            typer.echo(f"  2.1.0 to {new}: {column} changed on {n} rows")
        moved = sorted({k[0] for k in after if before[k]["state"] != after[k]["state"]})
        typer.echo(f"  state changed at {len(moved)} variants: {', '.join(moved)}")


if __name__ == "__main__":
    typer.run(main)
