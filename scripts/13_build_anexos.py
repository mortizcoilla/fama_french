#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Build the anexos.zip and copy final outputs to deliverables/."""
from __future__ import annotations

import shutil
import sys
import zipfile
from pathlib import Path

WS = Path(r"C:\\Workspace\\Fama-French")
WORKING = WS / "working"
DELIV = WS / "deliverables"
DATA = WORKING / "data"


def main() -> int:
    # 1) Copy key outputs to deliverables/
    DELIV.mkdir(parents=True, exist_ok=True)
    # (v1.1: no longer create the empty anexos/ subfolder; the zip is the
    # canonical delivery format)

    # Copy working_paper.html
    src = WORKING / "working_paper.html"
    if src.exists():
        shutil.copy(src, DELIV / "working_paper.html")
        print(f"Copied working_paper.html ({src.stat().st_size/1024:.1f} KB)")

    # Copy academic Word document
    src = WORKING / "working_paper_academic.docx"
    if src.exists():
        shutil.copy(src, DELIV / "working_paper_academic.docx")
        print(f"Copied working_paper_academic.docx ({src.stat().st_size/1024:.1f} KB)")

    # Copy notebook
    src = WORKING / "notebook_reproducible.ipynb"
    if src.exists():
        shutil.copy(src, DELIV / "notebook_reproducible.ipynb")
        print(f"Copied notebook_reproducible.ipynb ({src.stat().st_size/1024:.1f} KB)")

    # Copy assets directory (favicon, manifest, og-image, robots.txt, sitemap)
    assets = WORKING / "assets"
    if assets.exists():
        dest_assets = DELIV / "assets"
        if dest_assets.exists():
            shutil.rmtree(dest_assets)
        shutil.copytree(assets, dest_assets)
        print(f"Copied assets/ ({sum(f.stat().st_size for f in assets.rglob('*') if f.is_file())/1024:.1f} KB)")

    # Copy robots.txt and sitemap.xml to root of deliverables
    for f in ["robots.txt", "sitemap.xml"]:
        src = assets / f
        if src.exists():
            shutil.copy(src, DELIV / f)
            print(f"Copied {f}")

    # 2) Build anexos.zip
    zip_path = DELIV / "anexos.zip"
    if zip_path.exists():
        zip_path.unlink()

    anexos = DELIV / "anexos_tmp"
    if anexos.exists():
        shutil.rmtree(anexos)
    anexos.mkdir(parents=True)

    # Structure inside zip:
    # anexos/
    # ├── README.md
    # ├── factors/
    # │   ├── Emerging_5_Factors.csv
    # │   ├── Emerging_MOM_Factor.csv
    # │   └── em_factors.csv
    # ├── etf_prices/  (raw + processed)
    # ├── results/
    # │   ├── regressions/etf_regressions.csv
    # │   ├── metrics/etf_metrics.csv
    # │   ├── grs_test.csv
    # │   ├── h1_h2_h3_tests.csv
    # │   ├── gmm/gmm_robustness.csv
    # │   └── data_dictionary.md
    # ├── figures/*.png
    # ├── chapters/*.md
    # ├── scripts/*.py
    # ├── etf_universe.md
    # └── sources_log.md

    files_to_copy: list[tuple[Path, str]] = []
    # README
    files_to_copy.append((WS / "README.md", "README.md"))
    files_to_copy.append((WS / "GOVERNANCE.md", "GOVERNANCE.md"))
    files_to_copy.append((WS / "OUTLINE.md", "OUTLINE.md"))
    files_to_copy.append((WORKING / "etf_universe.md", "etf_universe.md"))
    files_to_copy.append((WORKING / "sources_log.md", "sources_log.md"))
    # Factors (raw + processed)
    for f in (DATA / "raw" / "kenneth_french").glob("*.csv"):
        files_to_copy.append((f, f"factors/{f.name}"))
    for f in (DATA / "processed").glob("em_factors*.csv"):
        files_to_copy.append((f, f"factors/{f.name}"))
    # ETF prices (NYSE/LSE + BCS)
    for f in (DATA / "raw" / "nyse_lse").glob("*.csv"):
        files_to_copy.append((f, f"etf_prices/nyse_lse/{f.name}"))
    for f in (DATA / "raw" / "bcs").glob("*.csv"):
        files_to_copy.append((f, f"etf_prices/bcs/{f.name}"))
    for f in (DATA / "processed").glob("etf_*.csv"):
        files_to_copy.append((f, f"etf_prices/processed/{f.name}"))
    for f in (DATA / "processed").glob("usdclp*.csv"):
        files_to_copy.append((f, f"etf_prices/processed/{f.name}"))
    for f in (DATA / "processed").glob("ech_currency*.csv"):
        files_to_copy.append((f, f"etf_prices/processed/{f.name}"))
    # Results
    files_to_copy.append((DATA / "processed" / "data_dictionary.md", "results/data_dictionary.md"))
    for f in (DATA / "processed" / "regressions").glob("*.csv"):
        files_to_copy.append((f, f"results/regressions/{f.name}"))
    for f in (DATA / "processed" / "metrics").glob("*.csv"):
        files_to_copy.append((f, f"results/metrics/{f.name}"))
    for f in (DATA / "processed" / "gmm").glob("*.csv"):
        files_to_copy.append((f, f"results/gmm/{f.name}"))
    for f in (DATA / "processed").glob("grs_test*.csv"):
        files_to_copy.append((f, f"results/{f.name}"))
    for f in (DATA / "processed").glob("h1_h2_h3_*.csv"):
        files_to_copy.append((f, f"results/{f.name}"))
    for f in (DATA / "processed").glob("h1_h2_h3_*.md"):
        files_to_copy.append((f, f"results/{f.name}"))
    # Figures
    for f in (WORKING / "figures").glob("*.png"):
        files_to_copy.append((f, f"figures/{f.name}"))
    # Chapters (academic full version)
    for f in (WORKING / "chapters").glob("*.md"):
        files_to_copy.append((f, f"chapters/{f.name}"))
    # Chapters (social media version, v3.0)
    for f in (WORKING / "chapters_social").glob("*.md"):
        files_to_copy.append((f, f"chapters_social/{f.name}"))
    # D3 data (JSON)
    for f in (WORKING / "data" / "d3").glob("*.json"):
        files_to_copy.append((f, f"data/d3/{f.name}"))
    # Assets (favicon, og-image, manifest, robots.txt, sitemap.xml)
    for f in (WORKING / "assets").rglob("*"):
        if f.is_file():
            rel = f.relative_to(WORKING / "assets")
            files_to_copy.append((f, f"assets/{rel.as_posix()}"))
    # Math PNG (rendered formulas for the docx)
    for f in (WORKING / "data" / "math_png").glob("*.png"):
        files_to_copy.append((f, f"data/math_png/{f.name}"))
    # Scripts
    for f in (DATA / "scripts").glob("*.py"):
        files_to_copy.append((f, f"scripts/{f.name}"))
    # Cycle summaries
    for f in (WORKING / "cycles").rglob("*.md"):
        rel = f.relative_to(WORKING / "cycles")
        files_to_copy.append((f, f"cycles/{rel}"))

    # Write to staging
    for src, rel in files_to_copy:
        if not src.exists():
            print(f"  MISS  {src}")
            continue
        dst = anexos / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(src, dst)
    print(f"Staged {len(files_to_copy)} files in {anexos}")

    # Zip
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in anexos.rglob("*"):
            if path.is_file():
                zf.write(path, path.relative_to(anexos))
    size_mb = zip_path.stat().st_size / (1024 * 1024)
    print(f"Wrote {zip_path}  ({size_mb:.2f} MB)")

    # Cleanup staging
    shutil.rmtree(anexos)
    return 0


if __name__ == "__main__":
    sys.exit(main())
