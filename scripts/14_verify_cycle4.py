#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Cycle 5+ verifier — v3.0 social media paper (D3 + KaTeX).

Checks the v3.0 structure: social chapters, D3 containers, KaTeX, inlined data.
The academic `chapters/` (21,906 words) is also checked because the anexos.zip
contains both versions.
"""
from __future__ import annotations

import json
import re
import sys
import zipfile
from pathlib import Path

WS = Path(r"C:\\Workspace\Fama-French")
WORKING = WS / "working"
DELIV = WS / "deliverables"
CHAP_AC = WORKING / "chapters"
CHAP_SO = WORKING / "chapters_social"
SOURCES = WORKING / "sources_log.md"


def chk(cond: bool, label: str, detail: str = "") -> bool:
    sym = "[OK]" if cond else "[FAIL]"
    print(f"  {sym} {label}" + (f" - {detail}" if detail else ""))
    return cond


def main() -> int:
    fails = 0
    print("=" * 70)
    print("CYCLE 5+ - V3.0 VERIFIER (social media paper with D3 + KaTeX)")
    print("=" * 70)

    # 1. Academic chapters (preserved for anexos)
    print("\n[1] Academic chapters (chapters/ — preserved in anexos)")
    academic_caps = [
        "01_introduccion.md", "02_marco_teorico.md", "03_revision_literatura.md",
        "04_datos.md", "05_metodologia_econometrica.md", "06_resultados.md",
        "07_discusion.md", "08_limitaciones.md", "09_conclusiones.md",
        "10_bibliografia.md",
    ]
    total_words_ac = 0
    for c in academic_caps:
        p = CHAP_AC / c
        if not chk(p.exists(), f"{c} exists"):
            fails += 1; continue
        text = p.read_text(encoding="utf-8")
        n = len(re.findall(r"\S+", text))
        total_words_ac += n
        print(f"    {n} words")
    chk(total_words_ac >= 15000, "Academic total >= 15,000 words", f"actual={total_words_ac}")
    if total_words_ac < 15000: fails += 1

    # 2. Social chapters (new in v3.0)
    print("\n[2] Social chapters (chapters_social/ — source for HTML)")
    social_caps = [f"{i:02d}_{name}.md" for i, name in enumerate([
        "introduccion", "marco_teorico", "revision_literatura", "datos",
        "metodologia_econometrica", "resultados", "discusion", "limitaciones",
        "conclusiones", "bibliografia",
    ], 1)]
    total_words_so = 0
    for c in social_caps:
        p = CHAP_SO / c
        if not chk(p.exists(), f"{c} exists"):
            fails += 1; continue
        text = p.read_text(encoding="utf-8")
        n = len(re.findall(r"\S+", text))
        total_words_so += n
        print(f"    {n} words")
    chk(0 < total_words_so <= 5000, "Social total <= 5,000 words", f"actual={total_words_so}")
    if total_words_so > 5000 or total_words_so == 0: fails += 1

    # 3. SR-01 citations (same as before)
    print("\n[3] SR-01 citations")
    sources_text = SOURCES.read_text(encoding="utf-8")
    log_ids = set(re.findall(r"FF-\d{3}", sources_text))
    print(f"  Log has {len(log_ids)} unique IDs")
    cited_ids: set[str] = set()
    for c in academic_caps + social_caps:
        text = (CHAP_AC / c).read_text(encoding="utf-8") if (CHAP_AC / c).exists() else (CHAP_SO / c).read_text(encoding="utf-8")
        cited_ids.update(re.findall(r"FF-\d{3}", text))
    orphans = cited_ids - log_ids
    chk(len(orphans) == 0, "All cited FF-NNN are in log", f"orphans: {orphans}")
    if orphans: fails += 1

    # 4. Deliverables
    print("\n[4] Deliverables in deliverables/")
    expected = [
        "working_paper.html",
        "working_paper_academic.docx",
        "notebook_reproducible.ipynb",
        "anexos.zip",
        "robots.txt",
        "sitemap.xml",
        "assets/favicon.svg",
        "assets/og-image.svg",
        "assets/manifest.json",
    ]
    for f in expected:
        p = DELIV / f
        if not chk(p.exists(), f"{f} exists"):
            fails += 1
        else:
            size_kb = p.stat().st_size / 1024
            print(f"    {size_kb:.1f} KB")

    # 5. v3.0 working_paper.html structure
    print("\n[5] working_paper.html v3.0 structure (D3 + KaTeX)")
    wp = (DELIV / "working_paper.html").read_text(encoding="utf-8")
    chk("window.D3_DATA" in wp, "D3 data inlined (window.D3_DATA)")
    chk("katex.min.css" in wp, "KaTeX CSS linked")
    chk("katex.min.js" in wp, "KaTeX JS linked")
    chk("d3@7" in wp, "D3.js v7 linked")
    n_d3_charts = len(re.findall(r"id='fig-[^']+'", wp))
    chk(n_d3_charts == 8, f"8 D3 chart containers (hero + hero-mini + 6 chapter charts)", f"actual={n_d3_charts}")
    if n_d3_charts != 8: fails += 1
    n_panels = wp.count("<section id='sec")
    chk(n_panels == 11, f"11 section panels (sec0 + sec1-10)", f"actual={n_panels}")
    if n_panels != 11: fails += 1
    chk("hero" in wp, "hero (editorial header)")
    chk("author-callout" in wp, "author-callout (footer)")
    chk("btn-social" in wp, "btn-social (footer buttons)")
    chk("Inter" in wp or "fonts.googleapis.com" in wp, "Google Fonts (Inter + JetBrains Mono + Lora)")
    chk("autor-block" in wp or "author-block" in wp, "author-block")
    chk("Lora" in wp, "Lora serif (author name)")
    chk("scroll-progress" in wp, "scroll progress bar (a11y/product)")
    chk("requestAnimationFrame" in wp, "D3 charts wrapped in rAF (fixes clientWidth=0)")
    chk("IntersectionObserver" in wp, "Reveal-on-scroll for charts")
    chk("filter-btn" in wp, "Interactive filter buttons (universe scatter)")
    chk("animateCounter" in wp, "Hero counter animation")
    chk("hero-counter-bcs" in wp, "Hero counter element BCS")
    chk("hero-counter-nyse" in wp, "Hero counter element NYSE/LSE")
    chk("hero-counter-ratio" in wp, "Hero counter element ratio")

    # 5b. SEO/Accessibility checks
    print("\n[5b] SEO + Accessibility")
    chk("name='description'" in wp or 'name="description"' in wp, "Meta description present")
    chk("name='keywords'" in wp or 'name="keywords"' in wp, "Meta keywords present")
    chk("name='robots'" in wp or 'name="robots"' in wp, "Meta robots present")
    chk("rel='canonical'" in wp or 'rel="canonical"' in wp, "Canonical link present")
    chk("property='og:title'" in wp or 'property="og:title"' in wp, "Open Graph title")
    chk("property='og:description'" in wp or 'property="og:description"' in wp, "Open Graph description")
    chk("property='og:image'" in wp or 'property="og:image"' in wp, "Open Graph image")
    chk(("property='og:type'" in wp and "article" in wp) or ('property="og:type"' in wp and "article" in wp), "Open Graph type=article")
    chk("name='twitter:card'" in wp or 'name="twitter:card"' in wp, "Twitter card")
    chk("name='twitter:image'" in wp or 'name="twitter:image"' in wp, "Twitter image")
    chk("application/ld+json" in wp, "JSON-LD present")
    chk('"@type": "ScholarlyArticle"' in wp or '"@type":"ScholarlyArticle"' in wp, "Schema.org ScholarlyArticle")
    chk("title=" in wp, "Title tag (accesible)")
    chk("rel='icon'" in wp or 'rel="icon"' in wp, "Favicon")
    chk("rel='manifest'" in wp or 'rel="manifest"' in wp, "Web manifest")
    chk('class="skip-link"' in wp or "class='skip-link'" in wp, "Skip-to-content link (a11y)")
    chk('role="main"' in wp or "role='main'" in wp, "Main role (a11y)")
    chk("prefers-reduced-motion" in wp, "Reduced motion support (a11y)")
    chk("@media print" in wp, "Print stylesheet (a11y)")
    chk("text-rendering" in wp, "Text rendering optimization")

    # 6. Notebook
    print("\n[6] notebook_reproducible.ipynb valid")
    nb = (DELIV / "notebook_reproducible.ipynb").read_text(encoding="utf-8")
    chk('"nbformat": 4' in nb, "nbformat 4 present")
    chk('"cells"' in nb, "cells array present")
    n_cells = nb.count('"cell_type"')
    chk(n_cells >= 10, f">= 10 cells", f"actual={n_cells}")
    if n_cells < 10: fails += 1

    # 7. anexos.zip integrity
    print("\n[7] anexos.zip integrity")
    zip_path = DELIV / "anexos.zip"
    with zipfile.ZipFile(zip_path) as zf:
        bad = zf.testzip()
        chk(bad is None, "zip integrity OK", f"bad file: {bad}")
        n_entries = len(zf.namelist())
        chk(n_entries >= 80, f">= 80 entries in zip", f"actual={n_entries}")
        names = set(zf.namelist())
        for f in [
            "README.md", "etf_universe.md", "sources_log.md",
            "chapters/01_introduccion.md", "chapters/08_limitaciones.md",
            "chapters_social/01_introduccion.md", "chapters_social/08_limitaciones.md",
            "results/regressions/etf_regressions.csv",
            "results/metrics/etf_metrics.csv",
            "data/d3/hero.json", "data/d3/h1_betas.json",
        ]:
            chk(f in names, f"zip contains {f}")
            if f not in names: fails += 1

    # Summary
    print("\n" + "=" * 70)
    if fails == 0:
        print("VEREDICTO: APROBADO - v3.0 social media paper completa")
        return 0
    else:
        print(f"VEREDICTO: {fails} checks fallaron")
        return 1


if __name__ == "__main__":
    sys.exit(main())
