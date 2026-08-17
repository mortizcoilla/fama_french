#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Build anexos.zip con la estructura cycle 7 y sincroniza deliverables/."""
from __future__ import annotations

import shutil
import sys
import zipfile
from pathlib import Path

WS = Path(r"C:\Workspace\Fama-French")
DELIV = WS / "deliverables"
DATA = WS / "data"
MANU = WS / "manuscript"


def main() -> int:
    DELIV.mkdir(parents=True, exist_ok=True)

    # 1) Sincronizar productos a deliverables/
    src = WS / "notebooks" / "notebook_reproducible.ipynb"
    if src.exists():
        shutil.copy(src, DELIV / "notebook_reproducible.ipynb")
        print(f"Copied notebook_reproducible.ipynb ({src.stat().st_size/1024:.1f} KB)")

    # 2) Build anexos.zip
    zip_path = DELIV / "anexos.zip"
    if zip_path.exists():
        zip_path.unlink()

    anexos = DELIV / "anexos_tmp"
    if anexos.exists():
        shutil.rmtree(anexos)
    anexos.mkdir(parents=True)

    files_to_copy: list[tuple[Path, str]] = []
    # Documentos raíz
    for name in ["README.md", "GOVERNANCE.md", "OUTLINE.md"]:
        files_to_copy.append((WS / name, name))
    # Docs
    for f in (WS / "docs").glob("*.md"):
        files_to_copy.append((f, f"docs/{f.name}"))
    # Reviews (correcciones cycle 6/7 — trazabilidad)
    for f in (WS / "reviews").glob("*.md"):
        files_to_copy.append((f, f"reviews/{f.name}"))
    # Factors (raw + processed)
    for f in (DATA / "raw" / "kenneth_french").glob("*.csv"):
        files_to_copy.append((f, f"factors/{f.name}"))
    for f in (DATA / "processed").glob("em_factors*.csv"):
        files_to_copy.append((f, f"factors/{f.name}"))
    # Macro (TPM)
    for f in (DATA / "raw" / "macro").glob("*.csv"):
        files_to_copy.append((f, f"macro/{f.name}"))
    # ETF prices (raw + processed)
    for f in (DATA / "raw" / "nyse_lse").glob("*.csv"):
        files_to_copy.append((f, f"etf_prices/nyse_lse/{f.name}"))
    for f in (DATA / "raw" / "bcs").glob("*.csv"):
        files_to_copy.append((f, f"etf_prices/bcs/{f.name}"))
    for pattern in ["etf_*.csv", "usdclp*.csv", "ech_currency*.csv"]:
        for f in (DATA / "processed").glob(pattern):
            files_to_copy.append((f, f"etf_prices/processed/{f.name}"))
    # Results
    dd = DATA / "processed" / "data_dictionary.md"
    if dd.exists():
        files_to_copy.append((dd, "results/data_dictionary.md"))
    for sub in ["regressions", "metrics", "gmm", "currency"]:
        d = DATA / "processed" / sub
        if d.exists():
            for f in d.glob("*.csv"):
                files_to_copy.append((f, f"results/{sub}/{f.name}"))
    for pattern in ["grs_*.csv", "h1_h2_h3_*.csv", "bootstrap_*.csv",
                    "dimson_*.csv", "data_quality.csv"]:
        for f in (DATA / "processed").glob(pattern):
            files_to_copy.append((f, f"results/{f.name}"))
    # Figures
    for f in (WS / "figures").glob("*.png"):
        files_to_copy.append((f, f"figures/{f.name}"))
    # Chapters
    for f in (MANU / "chapters").glob("*.md"):
        files_to_copy.append((f, f"chapters/{f.name}"))
    for f in (MANU / "chapters_social").glob("*.md"):
        files_to_copy.append((f, f"chapters_social/{f.name}"))
    # D3 data (JSON)
    for f in (DATA / "d3").glob("*.json"):
        files_to_copy.append((f, f"data/d3/{f.name}"))
    # Assets (web + math_png)
    for f in (WS / "assets").rglob("*"):
        if f.is_file():
            rel = f.relative_to(WS / "assets")
            files_to_copy.append((f, f"assets/{rel.as_posix()}"))
    # Scripts (pipeline completo, incluye legacy)
    for f in (WS / "scripts").glob("*.py"):
        files_to_copy.append((f, f"scripts/{f.name}"))
    # Cycle summaries (archivo histórico)
    for f in (WS / "archive" / "cycles").rglob("*.md"):
        rel = f.relative_to(WS / "archive" / "cycles")
        files_to_copy.append((f, f"cycles/{rel.as_posix()}"))

    staged = 0
    for src, rel in files_to_copy:
        if not src.exists():
            print(f"  MISS  {src}")
            continue
        dst = anexos / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(src, dst)
        staged += 1
    print(f"Staged {staged} files in {anexos}")

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in anexos.rglob("*"):
            if path.is_file():
                zf.write(path, path.relative_to(anexos))
    size_mb = zip_path.stat().st_size / (1024 * 1024)
    print(f"Wrote {zip_path}  ({size_mb:.2f} MB)")

    shutil.rmtree(anexos)
    return 0


if __name__ == "__main__":
    sys.exit(main())
