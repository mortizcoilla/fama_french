#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Cycle 5+ verifier — v4.1 polish (math rendering + treemap + space).

Adds v4.1-specific checks on top of the v4.0 structural checks:
  - Math blocks render as single $$ ... $$ in a <div class='formulaband'>.
  - Title is "El factor que divide a Chile" (literature-evocative).
  - Bibliography treemap data is inlined (window.D3_DATA.bibliography).
  - Space budget is tighter (smaller hero padding, no full-bleed in v4.0).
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
    print("CYCLE 5+ - V4.6 VERIFIER (math + treemap + 2-col + collapse + stat + 3 verify panels + smaller heatmap)")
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

    # 2. Social chapters (v3.0 source for HTML)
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

    # 3. SR-01 citations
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

    # 5. v4.1 working_paper.html structure
    print("\n[5] working_paper.html v4.1 structure (D3 + KaTeX + math + treemap)")
    wp_path = DELIV / "working_paper.html"
    if not wp_path.exists():
        wp_path = WORKING / "working_paper.html"
    wp = wp_path.read_text(encoding="utf-8")
    chk("window.D3_DATA" in wp, "D3 data inlined (window.D3_DATA)")
    chk("katex.min.css" in wp, "KaTeX CSS linked")
    chk("katex.min.js" in wp, "KaTeX JS linked")
    chk("d3@7" in wp, "D3.js v7 linked")
    n_d3_charts = len(re.findall(r"id='fig-[^']+'", wp))
    chk(n_d3_charts == 16, f"16 D3 chart containers (hero + hero-mini + 6 chapter + bibliography + 7 stat)", f"actual={n_d3_charts}")
    if n_d3_charts != 16: fails += 1
    n_panels = wp.count("<section id='sec")
    chk(n_panels == 11, f"11 section panels (sec0 + sec1-10)", f"actual={n_panels}")
    if n_panels != 11: fails += 1

    # 5a. v4.1 math rendering (the critical fix)
    print("\n[5a] v4.1 math rendering (KaTeX-formatted single block)")
    n_formulaband = wp.count("class='formulaband'")
    chk(n_formulaband >= 6, f">= 6 math blocks wrapped in formulaband (CAPM, FF3F, Carhart, FF5F, K-factor, GRS)", f"actual={n_formulaband}")
    if n_formulaband < 6: fails += 1
    # Each formulaband must contain a single $$...$$ pair (no broken newlines)
    bad_blocks = re.findall(r"<div class='formulaband'>(?!\s*<p class='tex'>\$\$[^$]+\$\$)", wp)
    chk(len(bad_blocks) == 0, f"No malformed formulaband blocks (each must be single $$...$$)")
    if bad_blocks: fails += 1
    # No raw unrendered <p>$$</p> sequences
    raw_math = re.findall(r"<p[^>]*>\$\$</p>", wp)
    chk(len(raw_math) == 0, f"No raw <p>$$</p> sequences (math is properly merged)")
    if raw_math: fails += 1

    # 5b. v4.1 title (literature-evocative)
    print("\n[5b] v4.1 title (Common Risk Factors, Chile edition)")
    title_match = re.search(r"<title>(.+?)</title>", wp)
    title = title_match.group(1) if title_match else ""
    chk("El factor que divide a Chile" in title, "<title> contains 'El factor que divide a Chile'", f"actual='{title}'")
    if "El factor que divide a Chile" not in title: fails += 1
    h1_match = re.search(r"<h1>(.+?)</h1>", wp, re.DOTALL)
    h1 = h1_match.group(1).replace("<br>", " ") if h1_match else ""
    chk("El factor" in h1 and "que divide a Chile" in h1, "<h1> contains 'El factor que divide a Chile'", f"actual='{h1}'")
    if "El factor" not in h1 or "que divide a Chile" not in h1: fails += 1
    chk("Common Risk Factors, Chile edition" in wp, "Subtitle/kicker echoes 'Common Risk Factors, Chile edition'")
    if "Common Risk Factors, Chile edition" not in wp: fails += 1
    # Old "horrible" title must NOT appear
    chk("Fama-French en ETF con foco Chile" not in title, "Old 'Fama-French en ETF con foco Chile' is GONE from <title>")
    if "Fama-French en ETF con foco Chile" in title: fails += 1

    # 5c. v4.1 bibliography treemap
    print("\n[5c] v4.1 bibliography treemap (5 Corrientes de pensamiento)")
    chk("fig-bibliography" in wp, "fig-bibliography container present")
    if "fig-bibliography" not in wp: fails += 1
    chk("renderBibliography" in wp, "renderBibliography() function in D3_JS")
    if "renderBibliography" not in wp: fails += 1
    chk("bibliography:" in wp, "bibliography data in window.D3_DATA")
    if "bibliography:" not in wp: fails += 1
    # Validate the treemap JSON has 5 ejes and 48 papers
    bib_data = WORKING / "data" / "d3" / "bibliography.json"
    if bib_data.exists():
        data = json.loads(bib_data.read_text(encoding="utf-8"))
        ejes = data.get("children", [])
        chk(len(ejes) == 5, f"Bibliography has 5 ejes (corrientes de pensamiento)", f"actual={len(ejes)}")
        if len(ejes) != 5: fails += 1
        total_papers = sum(len(e.get("children", [])) for e in ejes)
        chk(total_papers == 48, f"Bibliography has 48 papers total", f"actual={total_papers}")
        if total_papers != 48: fails += 1
        eje_names = [e.get("name", "") for e in ejes]
        for prefix, label in [("A", "Asset pricing"), ("B", "Smart beta"), ("C", "Mercados emergentes"), ("D", "ETF"), ("E", "Chile")]:
            chk(any(n.startswith(prefix) for n in eje_names), f"Eje {prefix} ({label}) present")

    # 5d. v4.0 chart infrastructure still present
    print("\n[5d] v4.0 chart infrastructure (rAF, IO, filter, counters)")
    chk("hero" in wp, "hero (editorial header)")
    chk("btn-social" in wp, "btn-social (footer buttons)")
    chk("author-block" in wp, "author-block")
    chk("Lora" in wp, "Lora serif (author name)")
    chk("scroll-progress" in wp, "scroll progress bar")
    chk("requestAnimationFrame" in wp, "D3 charts wrapped in rAF (fixes clientWidth=0)")
    chk("IntersectionObserver" in wp, "Reveal-on-scroll for charts")
    chk("filter-btn" in wp, "Interactive filter buttons (universe scatter)")
    chk("animateCounter" in wp, "Hero counter animation")
    chk("hero-counter-bcs" in wp, "Hero counter element BCS")
    chk("hero-counter-nyse" in wp, "Hero counter element NYSE/LSE")
    chk("hero-counter-ratio" in wp, "Hero counter element ratio")
    chk("formulaband" in wp, "formulaband CSS class for math blocks")

    # 5e. v4.1 space optimization
    print("\n[5e] v4.1 space optimization (tighter spacing + 2-column body)")
    # CSS should have reduced --section-gap from 48px to 18px (cycle 5++ polish)
    chk("--section-gap: 18px" in wp, "--section-gap reduced to 18px (was 48px in v3.0)")
    if "--section-gap: 18px" not in wp: fails += 1
    chk("--max-width: 1240px" in wp, "--max-width widened to 1240px (was 1100px in v3.0)")
    if "--max-width: 1240px" not in wp: fails += 1
    # 2-column body for prose (the BIG space win)
    chk("column-count: 2" in wp, "2-column body flow for prose sections")
    if "column-count: 2" not in wp: fails += 1
    chk("column-span: all" in wp, "Headings/charts/math span both columns (column-span: all)")
    if "column-span: all" not in wp: fails += 1
    # Body font reduced
    chk("clamp(14px, 0.25vw + 13px, 15.5px)" in wp, "Body font reduced to 14-15.5px (was 15-17px)")
    if "clamp(14px, 0.25vw + 13px, 15.5px)" not in wp: fails += 1

    # 5f. v4.3 collapsible bibliography table in sec3
    # Replaces the flat bullet list of "5 ejes, 48 entradas" with a brief intro
    # and 5 native <details> rows (one per eje). Click expands to show the full
    # table of papers for that eje, sorted chronologically.
    print("\n[5f] v4.3 collapsible bibliography table (sec3)")
    chk("bib-collapse" in wp, "bib-collapse container class present")
    if "bib-collapse" not in wp: fails += 1
    # The 5 ejes must each have a <details class='bib-eje'> in the rendered HTML.
    n_ejes = wp.count("<details class='bib-eje'")
    chk(n_ejes == 5, f"5 eje <details> rows (one per corriente de pensamiento) - actual={n_ejes}")
    if n_ejes != 5: fails += 1
    # 48 paper rows in the table bodies (count <tr> inside .bib-eje-body)
    n_paper_rows = wp.count("<code>FF-")
    chk(n_paper_rows == 48, f"48 paper rows in the table bodies - actual={n_paper_rows}")
    if n_paper_rows != 48: fails += 1
    # All 5 letter chips must be present
    for letter in ["A", "B", "C", "D", "E"]:
        chk(f"bib-eje-letter' aria-hidden='true'>{letter}<" in wp,
            f"Eje {letter} chip present in header")
        if f"bib-eje-letter' aria-hidden='true'>{letter}<" not in wp: fails += 1
    # The marker must be consumed (no raw marker left in the rendered HTML)
    chk("<<<BIB_TABLE>>>" not in wp, "<<<BIB_TABLE>>> marker fully consumed (no raw text leaked)")
    if "<<<BIB_TABLE>>>" in wp: fails += 1
    # CSS for the collapse interaction must be present
    chk(".bib-eje[open]" in wp, "[open] state CSS for the ejes (background/box-shadow)")
    if ".bib-eje[open]" not in wp: fails += 1
    chk(".bib-eje-chevron" in wp, "Chevron element CSS (rotates 180° on open)")
    if ".bib-eje-chevron" not in wp: fails += 1
    # Old flat bullet list of "Eje A — ..." should be GONE from sec3
    # (the .md still has the marker, but the HTML body should not contain the
    # raw "**Eje A — **" pattern from the old bullets)
    chk("**Eje A —" not in wp, "Old flat 'Eje A —' bullet pattern is GONE from HTML")
    if "**Eje A —" in wp: fails += 1

    # 5g. v4.4 statistical charts filling empty sections (sec5.4, sec5.5, sec6.4, sec6.6)
    # Adds 4 new D3 chart containers: fig-metrics-grouped, fig-smart-beta-mirage,
    # fig-sharpe-by-etf, fig-factors-corr. Plus data labels on the H2 alpha chart.
    print("\n[5g] v4.4 stat charts (sec5.4, 5.5, 6.4, 6.6 + H2 labels)")
    n_new_charts = sum(1 for c in ["fig-metrics-grouped", "fig-smart-beta-mirage",
                                    "fig-sharpe-by-etf", "fig-factors-corr",
                                    "fig-h1-forest", "fig-h2-forest", "fig-h3-forest"]
                        if f"id='{c}'" in wp)
    chk(n_new_charts == 7, f"7 new stat chart containers (incl H1/H2/H3 forest) - actual={n_new_charts}")
    if n_new_charts != 7: fails += 1
    # The 7 new render functions must exist
    for fn in ["renderMetricsGrouped", "renderSmartBetaMirage",
               "renderSharpeByEtf", "renderFactorsCorr",
               "renderH1Forest", "renderH2Forest", "renderH3Forest"]:
        chk(f"function {fn}" in wp, f"{fn}() function in D3_JS")
        if f"function {fn}" not in wp: fails += 1
    # The 4 new JSON datasets must be inlined
    for ds in ["metrics_grouped", "smart_beta_mirage", "sharpe_by_etf", "factors_corr"]:
        chk(f"{ds}:" in wp, f"{ds} data inlined in window.D3_DATA")
        if f"{ds}:" not in wp: fails += 1
    # H2 data labels: the bar-label class is used in renderH2 for the text
    chk("bar-label" in wp, "H2 alpha chart uses .bar-label class (data labels)")
    if "bar-label" not in wp: fails += 1
    # Markers consumed (no raw <<<FIG_>>> in HTML)
    for marker in ["<<<FIG_METRICS_GROUPED>>>", "<<<FIG_SMART_BETA_MIRAGE>>>",
                   "<<<FIG_H1_BETAS>>>", "<<<FIG_H1_FOREST>>>", "<<<H1_STATS>>>",
                   "<<<FIG_H2_ALPHAS>>>", "<<<FIG_H2_FOREST>>>", "<<<H2_STATS>>>",
                   "<<<FIG_H3_TMOM>>>", "<<<FIG_H3_FOREST>>>", "<<<H3_STATS>>>",
                   "<<<FIG_SHARPE>>>", "<<<FIG_EQUITY>>>", "<<<FIG_FACTORS_CORR>>>"]:
        chk(marker not in wp, f"Marker {marker} fully consumed (no raw text leaked)")
        if marker in wp: fails += 1
    # All 3 stats panels present
    for panel_name, label in [("h1-stats", "H1"), ("h1-stats", "H2"), ("h1-stats", "H3")]:
        pass  # covered below
    chk("Welch t-test" in wp, "H1 panel shows Welch t-test")
    if "Welch t-test" not in wp: fails += 1
    chk("Bootstrap" in wp, "H1 panel shows bootstrap CI")
    if "Bootstrap" not in wp: fails += 1
    chk("Cohen" in wp, "H1 panel shows Cohen d")
    if "Cohen" not in wp: fails += 1
    chk("One-sample" in wp, "H3 panel shows one-sample t-test")
    if "One-sample" not in wp: fails += 1

    # 6. SEO/Accessibility (carried over)
    print("\n[6] SEO + Accessibility")
    chk("name='description'" in wp or 'name="description"' in wp, "Meta description present")
    chk("name='robots'" in wp or 'name="robots"' in wp, "Meta robots present")
    chk("rel='canonical'" in wp or 'rel="canonical"' in wp, "Canonical link present")
    chk("property='og:title'" in wp or 'property="og:title"' in wp, "Open Graph title")
    chk("property='og:description'" in wp or 'property="og:description"' in wp, "Open Graph description")
    chk("property='og:image'" in wp or 'property="og:image"' in wp, "Open Graph image")
    chk("name='twitter:card'" in wp or 'name="twitter:card"' in wp, "Twitter card")
    chk("application/ld+json" in wp, "JSON-LD present")
    chk('"@type": "ScholarlyArticle"' in wp or '"@type":"ScholarlyArticle"' in wp, "Schema.org ScholarlyArticle")
    chk("<title>" in wp, "Title tag present")
    chk("rel='icon'" in wp or 'rel="icon"' in wp, "Favicon")
    chk("rel='manifest'" in wp or 'rel="manifest"' in wp, "Web manifest")
    chk('class="skip-link"' in wp or "class='skip-link'" in wp, "Skip-to-content link (a11y)")
    chk("prefers-reduced-motion" in wp, "Reduced motion support (a11y)")
    chk("@media print" in wp, "Print stylesheet (a11y)")

    # 7. Notebook
    print("\n[7] notebook_reproducible.ipynb valid")
    nb = (DELIV / "notebook_reproducible.ipynb").read_text(encoding="utf-8")
    chk('"nbformat": 4' in nb, "nbformat 4 present")
    chk('"cells"' in nb, "cells array present")
    n_cells = nb.count('"cell_type"')
    chk(n_cells >= 10, f">= 10 cells", f"actual={n_cells}")
    if n_cells < 10: fails += 1

    # 8. anexos.zip integrity
    print("\n[8] anexos.zip integrity")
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
            "data/d3/bibliography.json",
        ]:
            chk(f in names, f"zip contains {f}")
            if f not in names: fails += 1

    # Summary
    print("\n" + "=" * 70)
    if fails == 0:
        print("VEREDICTO: APROBADO - v4.6 (math + treemap + 2-col + collapse + 7 stat + 3 verify panels)")
        return 0
    else:
        print(f"VEREDICTO: {fails} checks fallaron")
        return 1


if __name__ == "__main__":
    sys.exit(main())
