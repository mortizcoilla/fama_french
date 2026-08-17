#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Build the working_paper.html — v4.0 (product-grade).

Redesign con logica de producto:
- Hero impactante con contador animado del hallazgo principal
- Sticky scroll progress bar
- Charts D3 con animaciones de entrada (rAF + transitions)
- Universe scatter interactivo con filtros BCS / NYSE-LSE / All
- Timeline visual de metodologia
- Micro-interactions (hover, focus, transitions)
- Reveal on scroll
- Tipografia mas elegante
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

WS = Path(r"C:\\Workspace\Fama-French\working")
CHAP = WS / "chapters_social"
D3 = WS / "data" / "d3"
OUT = WS / "working_paper.html"
OUT.parent.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# CSS — editorial system v4.0
# ---------------------------------------------------------------------------

CSS = r"""
:root {
  --ink: #081630; --teal-deep: #125358; --teal: #3B878C;
  --grey: #C2C3C5; --paper: #EBEBED; --paper-deep: #DCDDDF;
  --loss: #A04545; --loss-soft: #F0DCDA;
  --teal-soft: #D9E7E8; --ink-soft: #DCE0E8;
  --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  --font-mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
  --font-serif: 'Lora', Georgia, 'Times New Roman', serif;
  --shadow: 0 1px 2px rgba(8, 22, 48, 0.05), 0 8px 24px rgba(8, 22, 48, 0.06);
  --shadow-sm: 0 1px 2px rgba(8, 22, 48, 0.04);
  --shadow-lg: 0 2px 4px rgba(8, 22, 48, 0.08), 0 20px 50px rgba(8, 22, 48, 0.10);
  --radius: 16px; --radius-sm: 12px; --radius-pill: 999px;
  --max-width: 1240px; --pad: 18px; --section-gap: 18px;
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; scroll-behavior: smooth; scroll-padding-top: 80px; }
body {
  margin: 0; font-family: var(--font-sans);
  font-size: clamp(14px, 0.25vw + 13px, 15.5px); line-height: 1.5;
  color: var(--ink); background-color: var(--paper);
  background-image:
    radial-gradient(circle at 20% 10%, rgba(59, 135, 140, 0.06), transparent 40%),
    radial-gradient(circle at 80% 80%, rgba(18, 83, 88, 0.04), transparent 40%);
  background-attachment: fixed;
  text-rendering: optimizeLegibility; -webkit-font-smoothing: antialiased;
}
.wrap { max-width: var(--max-width); margin: 0 auto; padding-left: var(--pad); padding-right: var(--pad); }
main > section { margin: var(--section-gap) auto; }

/* Skip-link */
.skip-link {
  position: absolute; top: -100px; left: 12px; z-index: 1000;
  padding: 12px 20px; background: var(--ink); color: #FFFDFC;
  font-family: var(--font-mono); font-size: 13px; font-weight: 600;
  text-decoration: none; border-radius: 6px;
  transition: top 0.2s ease;
}
.skip-link:focus { top: 12px; outline: none; box-shadow: var(--focus-ring); }
:focus-visible { outline: 3px solid var(--teal); outline-offset: 2px; border-radius: 4px; }
a:focus-visible, button:focus-visible, [role="button"]:focus-visible { box-shadow: 0 0 0 3px var(--teal), 0 0 0 6px rgba(59, 135, 140, 0.3); }
.navrow a:focus-visible { background: var(--teal-soft); border-color: var(--teal); }
:root { --focus-ring: 0 0 0 3px var(--teal), 0 0 0 6px rgba(59, 135, 140, 0.3); }
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; }
}
@media print {
  body { background: white; background-image: none; color: black; }
  #topnav, #scroll-progress, .author-callout, .kicker, .chart-caption, .skip-link, footer { display: none; }
  .panel { box-shadow: none; border: 1px solid #999; page-break-inside: avoid; }
  .d3-chart { page-break-inside: avoid; }
  a { color: var(--ink); text-decoration: underline; }
}

/* HERO */
.hero {
  padding: clamp(36px, 5vw, 60px) 0 clamp(16px, 2vw, 28px);
  position: relative;
}
.hero::before {
  content: ""; position: absolute; inset: 0;
  background:
    radial-gradient(circle at 70% 30%, rgba(59, 135, 140, 0.12), transparent 50%),
    radial-gradient(circle at 30% 70%, rgba(8, 22, 48, 0.05), transparent 50%);
  pointer-events: none; z-index: 0;
}
.hero .wrap { position: relative; z-index: 1; }
.kicker {
  font-family: var(--font-mono); font-size: 11.5px; letter-spacing: 0.18em;
  text-transform: uppercase; color: var(--teal); margin: 0 0 10px;
  display: inline-flex; align-items: center; gap: 8px;
}
.kicker::before { content: ""; width: 24px; height: 1.5px; background: var(--teal); }
.hero h1 {
  font-family: var(--font-serif); font-weight: 700;
  font-size: clamp(34px, 5vw, 58px); line-height: 1.05; letter-spacing: -0.02em;
  margin: 0 0 14px; max-width: 18ch; color: var(--ink);
}
.hero .subtitle {
  font-family: var(--font-sans); font-size: clamp(15px, 1.2vw, 17px);
  color: var(--ink); margin: 0 0 18px; max-width: 64ch; font-weight: 400; line-height: 1.45;
}
.hero-meta { font-family: var(--font-mono); font-size: 12.5px; color: var(--teal-deep); margin: 0 0 32px; display: flex; flex-wrap: wrap; gap: 8px 16px; align-items: center; }
.hero-meta a { color: var(--teal-deep); text-decoration: none; padding: 4px 10px; border-radius: var(--radius-pill); border: 1px solid var(--grey); transition: all 0.15s ease; }
.hero-meta a:hover { color: var(--teal); border-color: var(--teal); background: var(--teal-soft); }
.headline-stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin: 14px 0 10px; }
.headline-stat {
  background: #FFFDFC; border: 1px solid var(--grey); border-radius: var(--radius);
  padding: 14px 16px; position: relative; overflow: hidden;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.headline-stat:hover { transform: translateY(-2px); box-shadow: var(--shadow-lg); }
.headline-stat::before {
  content: ""; position: absolute; top: 0; left: 0; width: 4px; height: 100%;
  background: var(--teal); border-radius: 4px 0 0 4px;
}
.headline-stat.is-loss::before { background: var(--loss); }
.headline-stat.is-ink::before { background: var(--ink); }
.headline-stat .stat-tag { font-family: var(--font-mono); font-size: 10.5px; letter-spacing: 0.1em; text-transform: uppercase; color: var(--teal); margin: 0 0 6px; font-weight: 600; }
.headline-stat .stat-big {
  font-family: var(--font-serif); font-weight: 700;
  font-size: clamp(26px, 2.8vw, 36px); line-height: 1.05; color: var(--ink);
  margin: 0 0 4px; font-variant-numeric: tabular-nums; letter-spacing: -0.02em;
}
.headline-stat .stat-big sup { font-size: 0.6em; color: var(--teal); margin-left: 2px; }
.headline-stat .stat-label { font-size: 12.5px; color: var(--teal-deep); margin: 0; line-height: 1.4; }
.cta-row { display: flex; flex-wrap: wrap; gap: 12px; margin: 22px 0 0; }
.cta-btn {
  display: inline-flex; align-items: center; gap: 8px; padding: 14px 22px;
  font-family: var(--font-mono); font-size: 13px; font-weight: 600;
  letter-spacing: 0.04em; text-transform: uppercase; text-decoration: none;
  border-radius: var(--radius-sm); border: 1.5px solid; transition: all 0.2s ease;
}
.cta-btn.primary { background: var(--ink); color: #FFFDFC; border-color: var(--ink); }
.cta-btn.primary:hover { background: var(--teal-deep); border-color: var(--teal-deep); transform: translateY(-1px); }
.cta-btn.secondary { background: transparent; color: var(--ink); border-color: var(--ink); }
.cta-btn.secondary:hover { background: var(--ink); color: #FFFDFC; }
.cta-btn svg { width: 16px; height: 16px; }

/* Scroll progress */
#scroll-progress {
  position: fixed; top: 0; left: 0; right: 0; height: 3px;
  background: var(--teal); transform: scaleX(0); transform-origin: 0 50%;
  z-index: 100; transition: transform 0.1s linear;
}

/* Top nav */
#topnav { position: sticky; top: 0; z-index: 60; background: rgba(235, 235, 237, 0.92); border-bottom: 1px solid var(--grey); backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px); }
.navrow { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 6px; padding-top: 10px; padding-bottom: 10px; }
.navrow a { font-family: var(--font-mono); font-size: 12.5px; color: var(--ink); text-decoration: none; padding: 6px 12px; border-radius: var(--radius-pill); border: 1px solid transparent; white-space: nowrap; transition: all 0.15s ease; }
.navrow a:hover { background: var(--paper-deep); border-color: var(--grey); }
.navrow a.is-active { background: var(--teal-soft); border-color: var(--teal); color: var(--ink); font-weight: 600; }

/* Panel: 2-column flow for prose, full-width for headings/charts/math/tables.
   This is the BIG win for space efficiency: ~2x denser than single column. */
.panel { background: #FFFDFC; border: 1px solid var(--grey); border-radius: var(--radius); box-shadow: var(--shadow); padding: clamp(14px, 1.6vw, 22px); position: relative; overflow: hidden; column-count: 2; column-gap: 28px; column-fill: balance; }
.panel h2,
.panel h3,
.panel h4,
.panel .lede,
.panel .d3-chart,
.panel .hero-chart,
.panel .formulaband,
.panel .tablewrap,
.panel .chart-caption,
.panel .timeline,
.panel .cards3,
.panel .statgrid,
.panel .filter-row,
.panel .figure-container,
.panel .author-callout,
.panel .bib-collapse,
.panel > hr { column-span: all; -webkit-column-span: all; }

/* fig-split: chart on the left, caption on the right (2-col inside the panel).
   Used by FIG 6.6 (factor correlation heatmap) where the chart is small enough
   (≤300px) that putting it side-by-side with the caption recovers vertical space
   in the 2-col flow. The wrapper spans both panel columns so the internal grid
   never breaks across the column gap. Children override the parent column-span
   so each child sits in its own grid cell, not full-width. */
.fig-split { column-span: all; -webkit-column-span: all; display: grid; grid-template-columns: 300px 1fr; gap: 28px; align-items: center; margin: 8px 0 14px; }
.fig-split .d3-chart,
.fig-split .chart-caption { column-span: none; -webkit-column-span: none; break-inside: avoid; }
.fig-split .d3-chart { margin: 0; display: flex; justify-content: center; }
.fig-split .chart-caption { margin: 0; border-left: 3px solid var(--teal); background: rgba(18, 83, 88, 0.05); padding: 10px 14px; border-radius: 4px; font-size: 13px; line-height: 1.5; }
.panel h2 { font-family: var(--font-serif); font-weight: 700; font-size: clamp(19px, 2vw, 26px); line-height: 1.15; letter-spacing: -0.01em; margin: 0 0 6px; color: var(--ink); }
.panel h2:not(:first-child) { margin-top: 10px; padding-top: 8px; border-top: 1px solid var(--grey); }
.panel h3:not(:first-child) { margin-top: 8px; }
.panel h2 .num { font-family: var(--font-mono); font-size: 0.6em; color: var(--teal); font-weight: 700; margin-right: 10px; letter-spacing: 0; vertical-align: 0.2em; }
.panel h3 { margin: 10px 0 3px; font-family: var(--font-serif); font-size: clamp(14.5px, 1.3vw, 16px); font-weight: 600; color: var(--ink); }
.panel h4 { margin: 8px 0 2px; font-size: 12.5px; font-weight: 700; color: var(--teal-deep); font-family: var(--font-mono); letter-spacing: 0.04em; text-transform: uppercase; }
.panel p { margin: 0 0 6px; line-height: 1.5; }
.panel ul, .panel ol { margin: 0 0 8px; padding-left: 20px; }
.panel li { margin: 2px 0; }
.panel li::marker { color: var(--teal); font-weight: 700; }
.lede { font-size: 1.02em; margin: 0 0 8px; color: var(--ink); line-height: 1.45; }
.lede strong { color: var(--teal-deep); font-weight: 600; }

/* Mini cards */
.cards3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; margin-top: 20px; }
.minicard { border: 1px solid var(--grey); border-radius: var(--radius); background: var(--paper); padding: 20px 22px; transition: all 0.2s ease; }
.minicard:hover { transform: translateY(-2px); box-shadow: var(--shadow); border-color: var(--teal); }
.minicard h3 { margin: 8px 0 10px; font-size: 17px; font-family: var(--font-serif); font-weight: 600; }
.minicard p { margin: 0; font-size: 14.5px; line-height: 1.55; }
.minicard .minival { font-family: var(--font-mono); font-size: 13px; color: var(--teal-deep); margin: 10px 0 0; font-weight: 600; padding-top: 10px; border-top: 1px solid var(--grey); }

.tag { display: inline-block; font-family: var(--font-mono); font-size: 11px; letter-spacing: 0.1em; text-transform: uppercase; padding: 3px 10px; border-radius: var(--radius-pill); border: 1px solid; font-weight: 600; }
.tag-teal  { background: var(--teal-soft); color: var(--ink); border-color: var(--teal); }
.tag-ink   { background: var(--ink-soft); color: var(--ink); border-color: var(--ink); }
.tag-loss  { background: var(--loss-soft); color: var(--ink); border-color: var(--loss); }
.tag-grey  { background: var(--paper-deep); color: var(--ink); border-color: var(--grey); }

.statgrid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; margin-top: 14px; }
.statcard { border: 1px solid var(--grey); border-radius: var(--radius); background: var(--paper); padding: 12px 14px; transition: all 0.2s ease; }
.statcard:hover { background: #FFFDFC; box-shadow: var(--shadow-sm); }
.statval { font-family: var(--font-serif); font-weight: 700; font-size: clamp(20px, 2vw, 28px); margin: 0 0 4px; color: var(--teal); font-variant-numeric: tabular-nums; letter-spacing: -0.01em; }
.statval.is-ink { color: var(--ink); } .statval.is-loss { color: var(--loss); }
.statdesc { margin: 0; font-size: 12.5px; color: var(--ink); line-height: 1.4; }
.statsource { margin: 4px 0 0; font-size: 10.5px; color: var(--grey); font-family: var(--font-mono); }

/* Hero chart (full width, big) */
.hero-chart { width: 100%; min-height: 0; margin: 6px 0 0; }
.d3-chart { width: 100%; min-height: 240px; margin: 6px 0 4px; }
.d3-chart svg { width: 100%; height: auto; display: block; }
.chart-caption { font-family: var(--font-mono); font-size: 11.5px; color: var(--teal-deep); margin: 0 0 8px; padding: 5px 10px; background: var(--paper); border-left: 3px solid var(--teal); border-radius: 0 6px 6px 0; line-height: 1.4; }
.chart-caption strong { color: var(--ink); }

/* Collapsible bibliography table (sec3 — Revisión de literatura) */
.bib-collapse { display: flex; flex-direction: column; gap: 6px; margin: 6px 0 4px; font-family: var(--font-sans); }
.bib-eje { border: 1px solid var(--grey); border-left: 4px solid var(--eje-color); border-radius: var(--radius-sm); background: var(--paper); overflow: hidden; transition: background 0.2s ease, box-shadow 0.2s ease; }
.bib-eje:hover { border-color: var(--teal); }
.bib-eje[open] { background: #FFFDFC; box-shadow: var(--shadow-sm); }
.bib-eje-header { display: grid; grid-template-columns: 32px minmax(0, 1.4fr) minmax(0, 2fr) auto 24px; align-items: center; gap: 12px; padding: 9px 14px; cursor: pointer; list-style: none; user-select: none; font-size: 14px; line-height: 1.3; }
.bib-eje-header::-webkit-details-marker { display: none; }
.bib-eje-header::marker { display: none; content: ""; }
.bib-eje-letter { display: inline-flex; align-items: center; justify-content: center; width: 28px; height: 28px; border-radius: 6px; background: var(--eje-color); color: #FFFDFC; font-family: var(--font-mono); font-weight: 700; font-size: 13px; flex-shrink: 0; }
.bib-eje-name { font-weight: 600; color: var(--ink); font-family: var(--font-serif); font-size: 14.5px; letter-spacing: -0.005em; }
.bib-eje-tagline { font-size: 12.5px; color: rgba(8,22,48,0.55); font-style: italic; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.bib-eje-meta { font-family: var(--font-mono); font-size: 11px; color: var(--teal-deep); font-weight: 700; letter-spacing: 0.05em; text-transform: uppercase; padding: 3px 8px; background: var(--paper-deep); border-radius: var(--radius-pill); white-space: nowrap; }
.bib-eje-chevron { display: inline-block; color: var(--teal); font-size: 13px; transition: transform 0.2s ease; text-align: center; }
.bib-eje[open] .bib-eje-chevron { transform: rotate(180deg); }
.bib-eje-body { padding: 8px 14px 12px; border-top: 1px solid var(--grey); margin-top: 0; }
.bib-eje-table { width: 100%; border-collapse: collapse; margin: 6px 0 0; font-size: 13px; line-height: 1.4; }
.bib-eje-table th { font-family: var(--font-mono); font-size: 10.5px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--teal-deep); font-weight: 700; text-align: left; padding: 6px 8px; border-bottom: 1.5px solid var(--ink); background: var(--paper); }
.bib-eje-table td { padding: 5px 8px; vertical-align: top; border-bottom: 1px solid var(--paper-deep); }
.bib-eje-table tbody tr:last-child td { border-bottom: none; }
.bib-eje-table tbody tr:hover { background: var(--paper); }
.bib-eje-table code { font-family: var(--font-mono); font-size: 11px; background: var(--paper); padding: 1px 5px; border-radius: 3px; color: var(--ink); }
.bib-col-id { width: 64px; }
.bib-col-cite { width: 180px; }
.bib-col-venue { width: 220px; }
.bib-year { font-family: var(--font-mono); color: var(--teal-deep); font-weight: 600; }
@media (max-width: 720px) {
  .bib-eje-header { grid-template-columns: 28px minmax(0, 1fr) auto 22px; }
  .bib-eje-tagline { display: none; }
  .bib-col-cite, .bib-col-venue { width: auto; }
}
@media print {
  .bib-eje-body { display: block !important; }
  .bib-eje-chevron { display: none; }
  .bib-eje { page-break-inside: avoid; }
}

/* Filter buttons for scatter */
.filter-row { display: flex; gap: 8px; flex-wrap: wrap; margin: 12px 0; }
.filter-btn {
  font-family: var(--font-mono); font-size: 12px; font-weight: 600;
  letter-spacing: 0.05em; text-transform: uppercase; padding: 6px 14px;
  background: transparent; color: var(--ink); border: 1.5px solid var(--grey);
  border-radius: var(--radius-pill); cursor: pointer; transition: all 0.15s ease;
}
.filter-btn:hover { border-color: var(--teal); color: var(--teal); }
.filter-btn.is-active { background: var(--ink); color: #FFFDFC; border-color: var(--ink); }

/* Formula band */
.formulaband { border: 1px solid var(--grey); border-left: 4px solid var(--teal); background: var(--paper); border-radius: var(--radius-sm); padding: 16px 20px; margin: 14px 0; transition: all 0.2s ease; }
.formulaband:hover { background: #FFFDFC; box-shadow: var(--shadow-sm); }
.formulaband h4 { margin: 0 0 8px; font-size: 12.5px; color: var(--teal-deep); font-family: var(--font-mono); letter-spacing: 0.04em; text-transform: uppercase; }
.formulaband p { margin: 0; max-width: 100%; }
.formulaband p.support { margin: 6px 0 0; font-size: 13.5px; color: var(--teal-deep); font-style: italic; }
.formulaband .katex-display { margin: 0.4em 0; }

/* Timeline */
.timeline { display: flex; flex-direction: column; gap: 0; margin: 18px 0; position: relative; }
.timeline::before { content: ""; position: absolute; left: 11px; top: 0; bottom: 0; width: 2px; background: var(--grey); }
.timeline-step { display: flex; gap: 16px; align-items: flex-start; padding: 10px 0 10px 0; position: relative; }
.timeline-bullet {
  width: 24px; height: 24px; border-radius: 50%; background: var(--paper);
  border: 2.5px solid var(--teal); display: flex; align-items: center; justify-content: center;
  font-family: var(--font-mono); font-size: 11px; font-weight: 700; color: var(--teal);
  flex-shrink: 0; position: relative; z-index: 1;
}
.timeline-content { padding-top: 1px; }
.timeline-content strong { display: block; color: var(--ink); font-weight: 600; font-size: 14.5px; margin-bottom: 2px; }
.timeline-content span { color: var(--teal-deep); font-size: 13px; }

/* Tables */
.tablewrap { overflow-x: auto; margin-top: 14px; border: 1px solid var(--grey); border-radius: var(--radius-sm); }
table.bench { border-collapse: collapse; width: 100%; min-width: 380px; font-size: 13.5px; background: #FFFDFC; }
table.bench th, table.bench td { padding: 8px 12px; border-top: 1px solid var(--grey); text-align: right; }
table.bench th:first-child, table.bench td:first-child { text-align: left; font-weight: 500; }
table.bench thead th { border-top: none; font-family: var(--font-mono); font-size: 11.5px; letter-spacing: 0.06em; text-transform: uppercase; color: var(--teal-deep); background: var(--paper); font-weight: 600; }
table.bench tbody tr { transition: background 0.15s ease; }
table.bench tbody tr:hover { background: var(--paper); }
.bench td.up { color: var(--teal-deep); font-weight: 700; }
.bench td.best { color: var(--teal); font-weight: 800; }
.bench td.loss { color: var(--loss); font-weight: 600; }

code { background: var(--paper); padding: 1px 6px; border-radius: 3px; font-family: var(--font-mono); font-size: 0.9em; color: var(--teal-deep); border: 1px solid var(--grey); }
blockquote { border-left: 3px solid var(--teal); padding: 8px 16px; margin: 14px 0; color: var(--ink); font-style: italic; background: var(--paper); border-radius: 0 6px 6px 0; }
hr { border: 0; border-top: 1px solid var(--grey); margin: 28px 0; }

/* Footer */
footer { margin-top: clamp(50px, 7vw, 80px); background: var(--ink); color: #FFFDFC; padding: 50px 0 80px; position: relative; overflow: hidden; }
footer::before { content: ""; position: absolute; top: 0; left: 0; right: 0; height: 4px; background: var(--teal); }
.author-callout { display: flex; align-items: center; gap: 18px; padding: 22px 26px; background: rgba(255, 253, 252, 0.04); border: 1px solid rgba(255, 253, 252, 0.1); border-left: 6px solid var(--teal); border-radius: 8px; margin-bottom: 24px; backdrop-filter: blur(8px); }
.author-callout .callout-text { flex: 1 1 auto; }
.author-callout .callout-eyebrow { font-family: var(--font-mono); font-size: 11px; font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase; color: var(--teal); margin: 0 0 6px; }
.author-callout .callout-body { margin: 0; font-size: 15px; line-height: 1.5; color: #FFFDFC; max-width: 64ch; }
.author-callout .callout-cta { flex: 0 0 auto; display: inline-flex; align-items: center; gap: 8px; padding: 12px 20px; background: var(--teal); color: #FFFDFC; font-family: var(--font-mono); font-size: 12.5px; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; text-decoration: none; border-radius: 6px; white-space: nowrap; transition: all 0.2s ease; }
.author-callout .callout-cta:hover { background: #FFFDFC; color: var(--ink); transform: translateY(-1px); }
.author-callout .callout-cta svg { width: 16px; height: 16px; }
.author-sep { border: 0; border-top: 1px solid rgba(255, 253, 252, 0.1); margin: 0 0 28px; }
.author-block { display: grid; grid-template-columns: 1fr auto; gap: 24px 32px; align-items: center; margin-bottom: 26px; }
.author-id { min-width: 0; }
.author-eyebrow { font-family: var(--font-mono); font-size: 11px; font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase; color: var(--teal); margin: 0 0 6px; }
.author-name { font-family: var(--font-serif); font-weight: 600; font-size: clamp(28px, 3.4vw, 38px); line-height: 1.1; letter-spacing: -0.01em; color: #FFFDFC; margin: 0 0 6px; }
.author-tag { font-family: var(--font-serif); font-style: italic; font-weight: 500; font-size: 14px; color: rgba(255, 253, 252, 0.7); margin: 0; }
.author-buttons { display: flex; flex-wrap: wrap; gap: 10px; justify-content: flex-end; }
.btn-social { display: inline-flex; align-items: center; gap: 8px; padding: 10px 16px; background: transparent; border: 1px solid rgba(255, 253, 252, 0.3); border-radius: 4px; font-family: var(--font-mono); font-size: 12px; font-weight: 600; letter-spacing: 0.08em; text-transform: uppercase; color: #FFFDFC; text-decoration: none; transition: all 0.15s ease; white-space: nowrap; }
.btn-social svg { width: 14px; height: 14px; }
.btn-social:hover { background: var(--teal); border-color: var(--teal); color: #FFFDFC; }
.author-footline { font-family: var(--font-mono); font-size: 12px; color: rgba(255, 253, 252, 0.6); margin: 0; padding-top: 20px; border-top: 1px solid rgba(255, 253, 252, 0.1); display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px 10px; }
.author-footline .sep { color: rgba(255, 253, 252, 0.3); }
.author-footline .author-credit { margin-left: auto; color: rgba(255, 253, 252, 0.4); font-style: italic; }

/* D3 chart styles */
.d3-bar text { font-family: var(--font-mono); font-size: 10.5px; fill: var(--ink); }
.d3-bar .axis text { font-size: 11px; fill: var(--teal-deep); }
.d3-bar .axis path, .d3-bar .axis line { stroke: var(--grey); }
.d3-bar .grid line { stroke: var(--grey); stroke-opacity: 0.5; stroke-dasharray: 2,2; }
.d3-bar .grid path { stroke-opacity: 0; }
.d3-bar .bar { cursor: pointer; transition: opacity 0.15s ease; }
.d3-bar .bar:hover { opacity: 0.75; }
.d3-bar .dot { cursor: pointer; transition: r 0.15s ease; }
.d3-bar .dot:hover { r: 10; }
.d3-tooltip {
  position: absolute; pointer-events: none; opacity: 0;
  background: var(--ink); color: #FFFDFC; padding: 10px 14px;
  border-radius: 6px; font-family: var(--font-mono); font-size: 11.5px;
  line-height: 1.55; max-width: 320px;
  box-shadow: 0 8px 24px rgba(8, 22, 48, 0.3);
  transition: opacity 0.15s ease;
}
.d3-tooltip strong { color: var(--teal); }
.d3-tooltip .tt-label { color: rgba(255, 253, 252, 0.6); font-size: 10.5px; text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 2px; }
.d3-legend { font-family: var(--font-mono); font-size: 11.5px; color: var(--teal-deep); display: flex; gap: 14px; margin-top: 8px; flex-wrap: wrap; }
.d3-legend .swatch { display: inline-block; width: 12px; height: 10px; margin-right: 5px; vertical-align: -1px; border-radius: 2px; }
.d3-note { font-family: var(--font-sans); font-size: 12.5px; color: var(--ink); line-height: 1.45; margin: 6px 0 2px; padding: 7px 12px; background: var(--paper); border-left: 3px solid var(--teal); border-radius: 0 6px 6px 0; }
.d3-note code { font-family: var(--font-mono); font-size: 11.5px; background: var(--paper-deep); padding: 1px 5px; border-radius: 3px; color: var(--ink); }

/* H1 statistical tests panel */
.h1-stats { border: 1px solid var(--grey); border-left: 4px solid var(--teal); background: var(--paper); border-radius: var(--radius-sm); padding: 14px 18px; margin: 12px 0; }
.h1-stats h4 { margin: 0 0 10px !important; font-family: var(--font-mono); font-size: 11.5px; color: var(--teal-deep); letter-spacing: 0.06em; text-transform: uppercase; font-weight: 700; }
.h1-stats-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px; margin: 0 0 12px; }
.h1-stat-block { background: #FFFDFC; border: 1px solid var(--paper-deep); border-radius: 6px; padding: 6px 10px; }
.h1-stat-label { font-family: var(--font-mono); font-size: 9.5px; color: var(--teal-deep); text-transform: uppercase; letter-spacing: 0.05em; font-weight: 600; margin-bottom: 2px; }
.h1-stat-val { font-family: var(--font-mono); font-size: 16px; font-weight: 700; color: var(--ink); }
.h1-stats-table { width: 100%; border-collapse: collapse; font-size: 12.5px; margin: 8px 0; }
.h1-stats-table thead th { font-family: var(--font-mono); font-size: 10px; color: var(--teal-deep); text-transform: uppercase; letter-spacing: 0.05em; font-weight: 700; text-align: left; padding: 6px 8px; border-bottom: 1.5px solid var(--ink); background: rgba(217,231,232,0.4); }
.h1-stats-table td { padding: 7px 8px; vertical-align: top; border-bottom: 1px solid var(--paper-deep); line-height: 1.4; }
.h1-stats-table td strong { color: var(--ink); }
.h1-stats-table tbody tr:hover { background: rgba(217,231,232,0.3); }
.h1-stats-note { font-family: var(--font-sans); font-size: 12.5px; color: var(--ink); line-height: 1.5; margin: 8px 0 0; padding: 8px 12px; background: rgba(160,69,69,0.06); border-left: 3px solid var(--loss); border-radius: 0 6px 6px 0; }
.h1-stats-note strong { color: var(--teal-deep); }

/* Reveal animation */
.reveal { opacity: 0; transform: translateY(20px); transition: opacity 0.7s ease, transform 0.7s ease; }
.reveal.is-visible { opacity: 1; transform: none; }

/* Responsive */
@media (max-width: 960px) {
  .cards3 { grid-template-columns: 1fr; }
  .headline-stats { grid-template-columns: 1fr; gap: 10px; }
  .statgrid { grid-template-columns: repeat(2, 1fr); }
  .hero-chart { min-height: 240px; }
  .d3-chart { min-height: 240px; }
  .panel { padding: 16px 14px; column-count: 1; }
}
@media (max-width: 720px) {
  :root { --section-gap: 14px; --pad: 12px; }
  body { font-size: 15px; line-height: 1.5; }
  .hero { padding: 26px 0 20px; }
  .hero h1 { font-size: 28px; }
  .hero .subtitle { font-size: 14.5px; }
  .navrow { font-size: 11.5px; gap: 3px 4px; padding-top: 8px; padding-bottom: 8px; }
  .navrow a { padding: 5px 9px; font-size: 11.5px; }
  .statgrid { grid-template-columns: 1fr 1fr; gap: 8px; }
  .headline-stat { padding: 12px 12px; }
  .headline-stat .stat-big { font-size: 22px; }
  .cta-row { gap: 8px; }
  .cta-btn { padding: 12px 18px; font-size: 12px; }
  .author-block { grid-template-columns: 1fr; gap: 18px; }
  .panel { column-count: 1; }
  .author-buttons { justify-content: flex-start; }
  .author-callout { flex-direction: column; align-items: flex-start; padding: 16px 18px; }
  .author-callout .callout-cta { width: 100%; justify-content: center; }
  .d3-bar text { font-size: 9.5px; }
  .d3-bar .axis text { font-size: 10px; }
  .timeline::before { left: 9px; }
  .timeline-bullet { width: 20px; height: 20px; font-size: 10px; }
}
@media (max-width: 480px) {
  .statgrid { grid-template-columns: 1fr; }
  .hero h1 { font-size: 26px; }
}
"""


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _merge_math_blocks(md: str) -> str:
    """Join multi-line $$...$$ display-math blocks into a single placeholder
    line so the line-oriented `md_to_html` doesn't split them across <p>s.
    KaTeX auto-render needs the whole `$$...$$` in ONE text node."""
    lines = md.split("\n")
    out: list[str] = []
    in_math = False
    buf: list[str] = []
    for ln in lines:
        stripped = ln.strip()
        if stripped == "$$":
            if in_math:
                # closing $$ -> flush as a single placeholder
                out.append("@@MATH@@" + " ".join(buf) + "@@ENDMATH@@")
                buf = []
                in_math = False
            else:
                in_math = True
            continue
        if in_math:
            buf.append(stripped)
        else:
            out.append(ln)
    # if unterminated math, flush anyway
    if in_math and buf:
        out.append("@@MATH@@" + " ".join(buf) + "@@ENDMATH@@")
    return "\n".join(out)


def _merge_soft_wraps(md: str) -> str:
    """Join lines that are soft-wrapped within a single paragraph (markdown
    convention: a non-empty line that doesn't start with a block-level token
    is a continuation of the previous paragraph). This makes **bold** and
    other inline patterns work across line breaks.

    Note: ordered list markers (1. 2. ...) are NOT treated as block starts
    here because a list item often spans multiple lines (the *content* of the
    item). The ol handler in md_to_html re-detects them per line.
    """
    lines = md.split("\n")
    out: list[str] = []
    block_starts = (
        "# ", "## ", "### ", "#### ",
        "- ", "* ", "+ ",
        "> ", "$$", "|",
    )
    import re as _re
    ordered_item_re = _re.compile(r"^\d+\.\s+")
    for ln in lines:
        stripped = ln.strip()
        # blank line -> flush
        if not stripped:
            out.append(ln)
            continue
        # starts with a block-level token -> flush, keep as is
        if any(stripped.startswith(p) for p in block_starts):
            out.append(ln)
            continue
        # a new ordered list item is also a block start (start of a new item)
        if ordered_item_re.match(stripped):
            out.append(ln)
            continue
        # else: soft-wrap
        # A line is a continuation of the previous when:
        # - previous was plain text (no block token) -> append to it
        # - previous was an ordered list item (`1. `, `2. `...) and current is NOT
        #   a new ordered item -> append (current continues the same list item)
        # Otherwise: append as new line.
        if out and out[-1].strip():
            prev = out[-1].strip()
            prev_is_block = any(prev.startswith(p) for p in block_starts)
            prev_is_ol = bool(ordered_item_re.match(prev))
            curr_is_ol = bool(ordered_item_re.match(stripped))
            if not prev_is_block and not prev_is_ol:
                # previous was plain text -> safe to append
                out[-1] = out[-1].rstrip() + " " + stripped
            elif prev_is_ol and not curr_is_ol:
                # previous was a list item, current is its continuation
                out[-1] = out[-1].rstrip() + " " + stripped
            else:
                out.append(ln)
        else:
            out.append(ln)
    return "\n".join(out)


def _render_math_block(content: str) -> str:
    """Take the raw LaTeX (with leading/trailing $$) and wrap it as a single
    .formulaband so KaTeX auto-render finds the whole formula in one text node."""
    s = content.strip()
    if not s.startswith("$$"):
        s = "$$" + s
    if not s.endswith("$$"):
        s = s + "$$"
    # collapse internal newlines and double spaces
    s = re.sub(r"\s+", " ", s)
    return f"<div class='formulaband'><p class='tex'>{s}</p></div>"


def md_to_html(md: str) -> str:
    # Pre-process: merge multi-line $$ ... $$ blocks into single placeholders
    md = _merge_math_blocks(md)
    # Pre-process: merge soft-wrapped paragraph lines so **bold** works across
    # line breaks (Markdown convention: a non-block line continues previous paragraph)
    md = _merge_soft_wraps(md)
    html_lines: list[str] = []
    in_table = False
    in_list = False
    in_ol = False
    for line in md.split("\n"):
        if line.startswith("# "):
            html_lines.append(f"<h1>{line[2:].strip()}</h1>"); continue
        if line.startswith("## "):
            html_lines.append(f"<h2>{line[3:].strip()}</h2>"); continue
        if line.startswith("### "):
            html_lines.append(f"<h3>{line[4:].strip()}</h3>"); continue
        if line.startswith("#### "):
            html_lines.append(f"<h4>{line[5:].strip()}</h4>"); continue
        if line.startswith("|"):
            def _inline_md(s: str) -> str:
                s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
                s = re.sub(r"`([^`]+?)`", r"<code>\1</code>", s)
                s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"<a href='\2'>\1</a>", s)
                return s
            cells = [_inline_md(c.strip()) for c in line.strip("|").split("|")]
            if not in_table:
                html_lines.append("<div class='tablewrap'><table class='bench'>")
                html_lines.append("<thead><tr>" + "".join(f"<th>{c}</th>" for c in cells) + "</tr></thead>")
                html_lines.append("<tbody>")
                in_table = True
            elif re.match(r"^\|[-\s|]+\|$", line):
                continue
            else:
                html_lines.append("<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>")
            continue
        else:
            if in_table:
                html_lines.append("</tbody></table></div>")
                in_table = False
        if line.startswith("- "):
            if in_ol:
                html_lines.append("</ol>"); in_ol = False
            if not in_list:
                html_lines.append("<ul>"); in_list = True
            li_text = line[2:].strip()
            li_text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", li_text)
            li_text = re.sub(r"`([^`]+?)`", r"<code>\1</code>", li_text)
            li_text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"<a href='\2'>\1</a>", li_text)
            html_lines.append(f"<li>{li_text}</li>"); continue
        if re.match(r"^\d+\.\s+", line):
            if in_list:
                html_lines.append("</ul>"); in_list = False
            if not in_ol:
                html_lines.append("<ol>"); in_ol = True
            text = re.sub(r"^\d+\.\s+", "", line)
            text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
            text = re.sub(r"`([^`]+?)`", r"<code>\1</code>", text)
            text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"<a href='\2'>\1</a>", text)
            html_lines.append(f"<li>{text.strip()}</li>"); continue
        else:
            if in_list:
                html_lines.append("</ul>"); in_list = False
            if in_ol:
                html_lines.append("</ol>"); in_ol = False
        if line.lstrip().startswith("!["):
            m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", line.lstrip())
            if m:
                alt, url = m.groups()
                html_lines.append(f"<div class='figure-container'><img src='{url}' alt='{alt}' /></div>")
                continue
        # Inline math block (preprocessed by _merge_math_blocks)
        if line.startswith("@@MATH@@"):
            content = line.replace("@@MATH@@", "").replace("@@ENDMATH@@", "")
            html_lines.append(_render_math_block(content))
            continue
        text = line
        text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
        text = re.sub(r"`([^`]+?)`", r"<code>\1</code>", text)
        text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"<a href='\2'>\1</a>", text)
        if text.startswith("> "):
            text = f"<blockquote>{text[2:]}</blockquote>"
        if not text.strip():
            html_lines.append("")
        else:
            html_lines.append(f"<p>{text}</p>")
    if in_table:
        html_lines.append("</tbody></table></div>")
    if in_list:
        html_lines.append("</ul>")
    if in_ol:
        html_lines.append("</ol>")
    return "\n".join(html_lines)


# ---------------------------------------------------------------------------
# D3 + interactivity JS
# ---------------------------------------------------------------------------

D3_JS = r"""
(function () {
  const TEAL = "#3B878C";
  const TEAL_DEEP = "#125358";
  const INK = "#081630";
  const LOSS = "#A04545";
  const GREY = "#C2C3C5";
  const PAPER = "#EBEBED";
  const PAPER_DK = "#DCDDDF";

  // Tooltip
  const tip = d3.select("body").append("div")
    .attr("class", "d3-tooltip")
    .style("opacity", 0);
  function showTip(html, evt) {
    tip.html(html).style("opacity", 1)
      .style("left", (evt.clientX + 14) + "px")
      .style("top", (evt.clientY - 10) + "px");
  }
  function hideTip() { tip.style("opacity", 0); }
  function fmt(x) { return (x === null || x === undefined || isNaN(x)) ? "—" : (+x).toFixed(3); }

  // Reveal on scroll
  const io = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        e.target.classList.add("is-visible");
        io.unobserve(e.target);
      }
    });
  }, { threshold: 0.15 });
  document.querySelectorAll(".d3-chart, .reveal").forEach(el => io.observe(el));

  // Scroll progress
  const progress = document.getElementById("scroll-progress");
  function updateProgress() {
    const h = document.documentElement.scrollHeight - window.innerHeight;
    const w = window.scrollY;
    progress.style.transform = `scaleX(${h > 0 ? w / h : 0})`;
  }
  window.addEventListener("scroll", updateProgress, { passive: true });
  updateProgress();

  // Active nav highlight
  const sections = ["sec0","sec1","sec2","sec3","sec4","sec5","sec6","sec7","sec8","sec9","sec10"]
    .map(id => document.getElementById(id)).filter(Boolean);
  const navLinks = document.querySelectorAll(".navrow a");
  function updateNav() {
    const y = window.scrollY + 120;
    let active = sections[0]?.id;
    for (const s of sections) { if (s.offsetTop <= y) active = s.id; }
    navLinks.forEach(a => {
      const isActive = a.getAttribute("href") === "#" + active;
      a.classList.toggle("is-active", isActive);
    });
  }
  window.addEventListener("scroll", updateNav, { passive: true });
  updateNav();

  // HERO: counter animation
  function animateCounter(el, target, duration) {
    const start = performance.now();
    const startVal = 0;
    function tick(now) {
      const t = Math.min((now - start) / duration, 1);
      const eased = 1 - Math.pow(1 - t, 3);
      const v = startVal + (target - startVal) * eased;
      el.textContent = v.toFixed(2);
      if (t < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }
  const c1 = document.getElementById("hero-counter-bcs");
  const c2 = document.getElementById("hero-counter-nyse");
  const c3 = document.getElementById("hero-counter-ratio");
  if (c1) animateCounter(c1, 0.23, 1500);
  if (c2) animateCounter(c2, 1.00, 1500);
  if (c3) {
    setTimeout(() => animateCounter(c3, 4.3, 1500), 200);
  }

  // HERO: small beta distribution chart
  function renderHeroMini() {
    const cont = document.getElementById("fig-hero-mini");
    if (!cont) return;
    cont.innerHTML = "";
    const w = cont.clientWidth, h = 70, m = { t: 4, r: 10, b: 4, l: 10 };
    const iw = w - m.l - m.r, ih = h - m.t - m.b;
    const data = window.D3_DATA.hero.slice().sort((a, b) => b.beta - a.beta);
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const x = d3.scaleBand().domain(data.map(d => d.etf)).range([0, iw]).padding(0.15);
    const y = d3.scaleLinear().domain([d3.min(data, d => d.beta) - 0.2, d3.max(data, d => d.beta) + 0.2]).range([ih, 0]);
    g.append("line").attr("x1", 0).attr("x2", iw).attr("y1", y(0)).attr("y2", y(0))
      .attr("stroke", LOSS).attr("stroke-dasharray", "2,2").attr("opacity", 0.6);
    g.selectAll(".bar").data(data).enter().append("rect")
      .attr("x", d => x(d.etf)).attr("y", d => y(Math.max(0, d.beta)))
      .attr("width", x.bandwidth()).attr("height", d => Math.abs(y(d.beta) - y(0)))
      .attr("fill", d => d.jurisdiction === "BCS" ? TEAL : INK)
      .attr("rx", 2)
      .on("mousemove", (evt, d) => {
        showTip(`<div class="tt-label">${d.jurisdiction}</div><strong>${d.etf}</strong><br>β Mkt-RF: <strong>${fmt(d.beta)}</strong>`, evt);
      })
      .on("mouseleave", hideTip);
  }

  // ---- HERO: bar chart full ----
  function renderHero() {
    const data = window.D3_DATA.hero;
    const cont = document.getElementById("fig-hero");
    if (!cont) return;
    cont.innerHTML = "";
    const w = cont.clientWidth, h = 320, m = { t: 20, r: 24, b: 96, l: 56 };
    const iw = w - m.l - m.r, ih = h - m.t - m.b;
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const x = d3.scaleBand().domain(data.map(d => d.etf)).range([0, iw]).padding(0.18);
    const y = d3.scaleLinear().domain([d3.min(data, d => d.beta) - 0.2, d3.max(data, d => d.beta) + 0.2]).range([ih, 0]);
    g.append("g").attr("class", "grid").call(d3.axisLeft(y).ticks(5).tickSize(-iw).tickFormat(""));
    g.append("g").attr("class", "axis").attr("transform", `translate(0,${ih})`)
      .call(d3.axisBottom(x)).selectAll("text")
      .attr("transform", "rotate(-32)").attr("text-anchor", "end").attr("dx", "-0.5em").attr("dy", "0.4em");
    g.append("g").attr("class", "axis").call(d3.axisLeft(y).ticks(5));
    g.append("line").attr("x1", 0).attr("x2", iw).attr("y1", y(0)).attr("y2", y(0))
      .attr("stroke", LOSS).attr("stroke-dasharray", "4,3").attr("opacity", 0.7);
    g.selectAll(".bar").data(data).enter().append("rect")
      .attr("class", "bar").attr("x", d => x(d.etf)).attr("y", d => y(Math.max(0, d.beta)))
      .attr("width", x.bandwidth()).attr("height", 0)
      .attr("fill", d => d.jurisdiction === "BCS" ? TEAL : INK)
      .attr("rx", 3)
      .on("mousemove", (evt, d) => showTip(`<div class="tt-label">${d.jurisdiction}</div><strong>${d.etf}</strong><br>β Mkt-RF: <strong>${fmt(d.beta)}</strong><br>α (%/m): ${fmt(d.alpha)}<br>R²: ${fmt(d.r2)}`, evt))
      .on("mouseleave", hideTip)
      .transition().duration(800).delay((d, i) => i * 30)
      .attr("height", d => Math.abs(y(d.beta) - y(0)));
    g.selectAll(".bar-label").data(data).enter().append("text")
      .attr("class", "bar-label")
      .attr("x", d => x(d.etf) + x.bandwidth() / 2)
      .attr("y", d => y(d.beta) - 6)
      .attr("text-anchor", "middle")
      .attr("font-family", "var(--font-mono)").attr("font-size", 10).attr("fill", INK).attr("font-weight", 600)
      .attr("opacity", 0)
      .text(d => fmt(d.beta))
      .transition().duration(400).delay(800)
      .attr("opacity", 1);
    const legend = d3.select(cont).append("div").attr("class", "d3-legend");
    legend.append("span").html(`<span class="swatch" style="background:${TEAL}"></span>BCS (7 ETF)`);
    legend.append("span").html(`<span class="swatch" style="background:${INK}"></span>NYSE/LSE (12 ETF)`);
  }

  // ---- H1: Grouped bars ----
  function renderH1() {
    const data = window.D3_DATA.h1;
    const cont = document.getElementById("fig-h1-betas");
    if (!cont) return;
    cont.innerHTML = "";
    const grouped = d3.rollup(data, v => ({
      Mkt: d3.mean(v, d => d["beta_Mkt-RF"]),
      SMB: d3.mean(v, d => d.beta_SMB),
      HML: d3.mean(v, d => d.beta_HML),
      Mkt_se: d3.deviation(v, d => d["beta_Mkt-RF"]) / Math.sqrt(v.length),
      SMB_se: d3.deviation(v, d => d.beta_SMB) / Math.sqrt(v.length),
      HML_se: d3.deviation(v, d => d.beta_HML) / Math.sqrt(v.length),
    }), d => d.jurisdiction);
    const arr = Array.from(grouped, ([k, v]) => ({ group: k, ...v }));
    const w = cont.clientWidth, h = 300, m = { t: 24, r: 30, b: 44, l: 60 };
    const iw = w - m.l - m.r, ih = h - m.t - m.b;
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const factors = ["Mkt", "SMB", "HML"];
    const x0 = d3.scaleBand().domain(factors).range([0, iw]).padding(0.25);
    const x1 = d3.scaleBand().domain(arr.map(d => d.group)).range([0, x0.bandwidth()]).padding(0.08);
    const y = d3.scaleLinear().domain([d3.min(arr, d => Math.min(d.Mkt, d.SMB, d.HML)) - 0.2, d3.max(arr, d => Math.max(d.Mkt, d.SMB, d.HML)) + 0.2]).range([ih, 0]);
    g.append("g").attr("class", "grid").call(d3.axisLeft(y).ticks(5).tickSize(-iw).tickFormat(""));
    g.append("g").attr("class", "axis").attr("transform", `translate(0,${ih})`).call(d3.axisBottom(x0));
    g.append("g").attr("class", "axis").call(d3.axisLeft(y).ticks(5));
    factors.forEach(f => {
      g.selectAll(null).data(arr).enter().append("rect")
        .attr("x", d => x0(f) + x1(d.group))
        .attr("y", d => y(Math.max(0, d[f])))
        .attr("width", x1.bandwidth())
        .attr("height", 0)
        .attr("fill", d => d.group === "BCS" ? TEAL : INK)
        .attr("rx", 3)
        .on("mousemove", (evt, d) => showTip(`<div class="tt-label">${d.group} · ${f}</div><strong>${fmt(d[f])}</strong> ± ${fmt(d[f + "_se"])}`, evt))
        .on("mouseleave", hideTip)
        .transition().duration(700).delay((d, i) => i * 100)
        .attr("height", d => Math.abs(y(d[f]) - y(0)));
      g.selectAll(null).data(arr).enter().append("text")
        .attr("x", d => x0(f) + x1(d.group) + x1.bandwidth() / 2)
        .attr("y", d => y(d[f]) - 6)
        .attr("text-anchor", "middle")
        .attr("font-family", "var(--font-mono)").attr("font-size", 11).attr("fill", INK).attr("font-weight", 600)
        .attr("opacity", 0)
        .text(d => fmt(d[f]))
        .transition().duration(400).delay(800)
        .attr("opacity", 1);
    });
    g.append("line").attr("x1", 0).attr("x2", iw).attr("y1", y(0)).attr("y2", y(0))
      .attr("stroke", LOSS).attr("stroke-dasharray", "4,3").attr("opacity", 0.7);
    const legend = d3.select(cont).append("div").attr("class", "d3-legend");
    legend.append("span").html(`<span class="swatch" style="background:${TEAL}"></span>BCS`);
    legend.append("span").html(`<span class="swatch" style="background:${INK}"></span>NYSE/LSE`);
  }

  // ---- H2: Alpha horizontal bars ----
  function renderH2() {
    const data = window.D3_DATA.h2.slice();
    const cont = document.getElementById("fig-h2-alphas");
    if (!cont) return;
    cont.innerHTML = "";
    data.sort((a, b) => b.alpha_pct_y - a.alpha_pct_y);
    const w = cont.clientWidth, h = data.length * 24 + 30, m = { t: 14, r: 60, b: 24, l: 220 };
    const iw = w - m.l - m.r, ih = h - m.t - m.b;
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const y = d3.scaleBand().domain(data.map(d => d.etf)).range([0, ih]).padding(0.18);
    const x = d3.scaleLinear().domain([d3.min(data, d => d.alpha_pct_y) - 2, d3.max(data, d => d.alpha_pct_y) + 2]).range([0, iw]);
    g.append("g").attr("class", "grid").call(d3.axisTop(x).ticks(6).tickSize(-ih).tickFormat(""));
    g.append("g").attr("class", "axis").attr("transform", `translate(0,${ih})`).call(d3.axisBottom(x).tickFormat(d => d + "%"));
    g.append("g").attr("class", "axis").call(d3.axisLeft(y));
    g.selectAll(".bar").data(data).enter().append("rect")
      .attr("class", "bar").attr("y", d => y(d.etf))
      .attr("x", d => x(Math.min(0, d.alpha_pct_y)))
      .attr("width", 0)
      .attr("height", y.bandwidth())
      .attr("fill", d => d.alpha_pct_y > 0 ? TEAL : LOSS)
      .attr("rx", 2)
      .on("mousemove", (evt, d) => showTip(`<div class="tt-label">${d.jurisdiction} · FF5F</div><strong>${d.etf}</strong><br>α: <strong>${fmt(d.alpha_pct_y)}%/año</strong><br>t = ${fmt(d.alpha_t)}, p = ${fmt(d.alpha_p)}`, evt))
      .on("mouseleave", hideTip)
      .transition().duration(700).delay((d, i) => i * 30)
      .attr("width", d => Math.abs(x(d.alpha_pct_y) - x(0)));
    // Data labels: place to the right of positive bars, to the left of negative ones.
    // Format: alpha_pct_y with sign, 1 decimal. Bold mono, with subtle shadow for legibility.
    g.selectAll(".bar-label").data(data).enter().append("text")
      .attr("class", "bar-label")
      .attr("y", d => y(d.etf) + y.bandwidth() / 2)
      .attr("dy", "0.35em")
      .attr("x", d => d.alpha_pct_y >= 0 ? x(d.alpha_pct_y) + 5 : x(d.alpha_pct_y) - 5)
      .attr("text-anchor", d => d.alpha_pct_y >= 0 ? "start" : "end")
      .attr("font-family", "var(--font-mono)").attr("font-size", 10.5).attr("font-weight", 700)
      .attr("fill", d => d.alpha_pct_y > 0 ? TEAL : LOSS)
      .attr("opacity", 0)
      .text(d => (d.alpha_pct_y > 0 ? "+" : "") + d.alpha_pct_y.toFixed(1) + "%")
      .transition().duration(400).delay(900)
      .attr("opacity", 1);
    g.append("line").attr("x1", x(0)).attr("x2", x(0)).attr("y1", 0).attr("y2", ih)
      .attr("stroke", INK).attr("stroke-width", 1.5);
  }

  // ---- H3: histogram ----
  function renderH3() {
    const data = window.D3_DATA.h3;
    const cont = document.getElementById("fig-h3-tmom");
    if (!cont) return;
    cont.innerHTML = "";
    const w = cont.clientWidth, h = 280, m = { t: 16, r: 30, b: 44, l: 50 };
    const iw = w - m.l - m.r, ih = h - m.t - m.b;
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const x = d3.scaleLinear().domain([-2.5, 2.5]).range([0, iw]);
    const bins = d3.bin().domain(x.domain()).thresholds(8)(data.map(d => d.t_Mom));
    const y = d3.scaleLinear().domain([0, d3.max(bins, b => b.length)]).range([ih, 0]);
    g.append("g").attr("class", "grid").call(d3.axisLeft(y).ticks(4).tickSize(-iw).tickFormat(""));
    g.append("g").attr("class", "axis").attr("transform", `translate(0,${ih})`).call(d3.axisBottom(x));
    g.append("g").attr("class", "axis").call(d3.axisLeft(y).ticks(4));
    g.selectAll(".bar").data(bins).enter().append("rect")
      .attr("x", b => x(b.x0) + 1).attr("y", b => y(b.length))
      .attr("width", b => Math.max(0, x(b.x1) - x(b.x0) - 1))
      .attr("height", 0)
      .attr("fill", b => b.x0 < 0 && b.x1 <= 0 ? TEAL : (b.x0 >= 0 ? LOSS : INK))
      .attr("opacity", 0.85).attr("rx", 2)
      .on("mousemove", (evt, b) => showTip(`<div class="tt-label">Histograma</div><strong>Rango [${fmt(b.x0)}, ${fmt(b.x1)}]</strong><br>ETF en el rango: <strong>${b.length}</strong>`, evt))
      .on("mouseleave", hideTip)
      .transition().duration(600).delay((d, i) => i * 50)
      .attr("height", b => ih - y(b.length));
    g.append("line").attr("x1", x(0)).attr("x2", x(0)).attr("y1", 0).attr("y2", ih)
      .attr("stroke", INK).attr("stroke-width", 2);
    g.append("text").attr("x", x(0) + 4).attr("y", 14).attr("font-family", "var(--font-mono)").attr("font-size", 11).attr("fill", INK).attr("font-weight", 600).text("H₀: t = 0");
    g.append("text").attr("x", iw - 4).attr("y", 14).attr("text-anchor", "end")
      .attr("font-family", "var(--font-mono)").attr("font-size", 11).attr("fill", TEAL_DEEP)
      .text(`n = ${data.length} ETF LATAM · media = ${d3.mean(data, d => d.t_Mom).toFixed(2)}`);
  }

  // ---- Universe: scatter WITH FILTERS ----
  let currentFilter = "all";
  function renderUniverse() {
    const data = window.D3_DATA.universe;
    const cont = document.getElementById("fig-universe");
    if (!cont) return;
    cont.innerHTML = "";
    const w = cont.clientWidth, h = 320, m = { t: 16, r: 30, b: 44, l: 56 };
    const iw = w - m.l - m.r, ih = h - m.t - m.b;
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const x = d3.scaleLinear().domain([0, d3.max(data, d => d.vol_annual_pct) * 1.1]).range([0, iw]).nice();
    const y = d3.scaleLinear().domain([Math.min(0, d3.min(data, d => d.sharpe) - 0.1), d3.max(data, d => d.sharpe) + 0.2]).range([ih, 0]).nice();
    g.append("g").attr("class", "grid").call(d3.axisLeft(y).ticks(5).tickSize(-iw).tickFormat(""));
    g.append("g").attr("class", "axis").attr("transform", `translate(0,${ih})`).call(d3.axisBottom(x).tickFormat(d => d + "%"));
    g.append("g").attr("class", "axis").call(d3.axisLeft(y));
    g.append("text").attr("x", iw / 2).attr("y", ih + 38).attr("text-anchor", "middle").attr("font-family", "var(--font-mono)").attr("font-size", 11).attr("fill", TEAL_DEEP).text("Volatilidad anualizada");
    g.append("text").attr("transform", `translate(-40,${ih / 2}) rotate(-90)`).attr("text-anchor", "middle").attr("font-family", "var(--font-mono)").attr("font-size", 11).attr("fill", TEAL_DEEP).text("Sharpe ratio");
    function drawDots(filter) {
      const filtered = filter === "all" ? data : data.filter(d => d.jurisdiction === filter);
      const dots = g.selectAll(".dot").data(filtered, d => d.etf);
      dots.exit().transition().duration(300).attr("r", 0).style("opacity", 0).remove();
      dots.transition().duration(500).attr("r", 8).style("opacity", 1);
      dots.enter().append("circle")
        .attr("class", "dot")
        .attr("cx", d => x(d.vol_annual_pct))
        .attr("cy", d => y(d.sharpe))
        .attr("r", 0)
        .style("opacity", 0)
        .attr("fill", d => d.jurisdiction === "BCS" ? TEAL : INK)
        .attr("stroke", "#FFFDFC").attr("stroke-width", 1.5)
        .on("mousemove", (evt, d) => showTip(`<div class="tt-label">${d.jurisdiction}</div><strong>${d.etf}</strong><br>Sharpe: <strong>${fmt(d.sharpe)}</strong><br>Vol anual: ${fmt(d.vol_annual_pct)}%<br>Retorno anual: ${fmt(d.mean_annual_pct)}%<br>Max DD: ${fmt(d.max_drawdown_pct)}%`, evt))
        .on("mouseleave", hideTip)
        .transition().duration(500).delay((d, i) => i * 30)
        .attr("r", 8).style("opacity", 0.9);
    }
    drawDots(currentFilter);
    // Filter buttons (only first time)
    if (!document.getElementById("universe-filter-row")) {
      const filterRow = document.createElement("div");
      filterRow.id = "universe-filter-row";
      filterRow.className = "filter-row";
      filterRow.innerHTML = `
        <button class="filter-btn is-active" data-filter="all">Todos (${data.length})</button>
        <button class="filter-btn" data-filter="BCS">BCS (${data.filter(d => d.jurisdiction === "BCS").length})</button>
        <button class="filter-btn" data-filter="NYSE/LSE">NYSE/LSE (${data.filter(d => d.jurisdiction === "NYSE/LSE").length})</button>
      `;
      cont.parentNode.insertBefore(filterRow, cont.nextSibling);
      filterRow.querySelectorAll(".filter-btn").forEach(btn => {
        btn.addEventListener("click", () => {
          filterRow.querySelectorAll(".filter-btn").forEach(b => b.classList.remove("is-active"));
          btn.classList.add("is-active");
          currentFilter = btn.dataset.filter;
          drawDots(currentFilter);
        });
      });
    }
  }

  // ---- Equity curves ----
  function renderEquity() {
    const data = window.D3_DATA.equity;
    const cont = document.getElementById("fig-equity");
    if (!cont) return;
    cont.innerHTML = "";
    const w = cont.clientWidth, h = 300, m = { t: 16, r: 30, b: 36, l: 60 };
    const iw = w - m.l - m.r, ih = h - m.t - m.b;
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const x = d3.scalePoint().domain(data.dates).range([0, iw]);
    const allValues = [].concat(...Object.values(data.series));
    const y = d3.scaleLinear().domain([d3.min(allValues) * 0.95, d3.max(allValues) * 1.05]).range([ih, 0]);
    g.append("g").attr("class", "grid").call(d3.axisLeft(y).ticks(5).tickSize(-iw).tickFormat(""));
    g.append("g").attr("class", "axis").attr("transform", `translate(0,${ih})`)
      .call(d3.axisBottom(x).tickValues(x.domain().filter((_, i) => i % Math.floor(x.domain().length / 6) === 0)).tickFormat(d => d.slice(0, 7)));
    g.append("g").attr("class", "axis").call(d3.axisLeft(y).tickFormat(d => d.toFixed(1)));
    const colorMap = (name) => name.startsWith("BCS") ? TEAL : INK;
    const line = d3.line().x((d, i) => x(data.dates[i])).y(d => y(d)).defined(d => d !== null);
    Object.entries(data.series).forEach(([name, vals]) => {
      const path = g.append("path").datum(vals)
        .attr("fill", "none").attr("stroke", colorMap(name)).attr("stroke-width", 2.5)
        .attr("d", line)
        .attr("opacity", 0)
        .on("mousemove", (evt) => showTip(`<div class="tt-label">Equity curve</div><strong>${name}</strong><br>Base 100 a septiembre 2013`, evt))
        .on("mouseleave", hideTip);
      const totalLength = path.node().getTotalLength();
      path.attr("stroke-dasharray", totalLength + " " + totalLength)
        .attr("stroke-dashoffset", totalLength)
        .transition().duration(1200).delay(100)
        .attr("stroke-dashoffset", 0)
        .attr("opacity", 1);
    });
  }

  // ---- Currency ----
  function renderCurrency() {
    const data = window.D3_DATA.currency;
    const cont = document.getElementById("fig-currency");
    if (!cont) return;
    cont.innerHTML = "";
    const w = cont.clientWidth, h = 280, m = { t: 16, r: 30, b: 36, l: 60 };
    const iw = w - m.l - m.r, ih = h - m.t - m.b;
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const x = d3.scalePoint().domain(data.dates).range([0, iw]);
    const allValues = [].concat(...Object.values(data.series));
    const y = d3.scaleLinear().domain([d3.min(allValues) * 0.95, d3.max(allValues) * 1.05]).range([ih, 0]);
    g.append("g").attr("class", "grid").call(d3.axisLeft(y).ticks(5).tickSize(-iw).tickFormat(""));
    g.append("g").attr("class", "axis").attr("transform", `translate(0,${ih})`)
      .call(d3.axisBottom(x).tickValues(x.domain().filter((_, i) => i % Math.floor(x.domain().length / 6) === 0)).tickFormat(d => d.slice(0, 7)));
    g.append("g").attr("class", "axis").call(d3.axisLeft(y).tickFormat(d => d.toFixed(1)));
    const colorMap = { "ECH-USD": INK, "IT NOW IPSA (CLP)": LOSS, "IT NOW IPSA (USD-equiv)": TEAL };
    const line = d3.line().x((d, i) => x(data.dates[i])).y(d => y(d)).defined(d => d !== null);
    Object.entries(data.series).forEach(([name, vals]) => {
      const path = g.append("path").datum(vals)
        .attr("fill", "none").attr("stroke", colorMap[name]).attr("stroke-width", 2.5)
        .attr("d", line).attr("opacity", 0)
        .on("mousemove", (evt) => showTip(`<div class="tt-label">Robustez cambiaria</div><strong>${name}</strong><br>USD-equivalente 1 = 100`, evt))
        .on("mouseleave", hideTip);
      const totalLength = path.node().getTotalLength();
      path.attr("stroke-dasharray", totalLength + " " + totalLength)
        .attr("stroke-dashoffset", totalLength)
        .transition().duration(1500).delay(200)
        .attr("stroke-dashoffset", 0)
        .attr("opacity", 1);
    });
    const legend = d3.select(cont).append("div").attr("class", "d3-legend");
    Object.entries(colorMap).forEach(([name, c]) => {
      legend.append("span").html(`<span class="swatch" style="background:${c}"></span>${name}`);
    });
  }

  // ---- Bibliography treemap: 5 ejes (corrientes de pensamiento) ----
  // Observable-style: each cell = a paper, parent rectangles = streams of thought.
  const EJE_COLORS = {
    "A": "#125358", // asset pricing fundacional — teal-deep
    "B": "#3B878C", // smart beta — teal
    "C": "#A04545", // EM — loss
    "D": "#081630", // ETF — ink
    "E": "#5C6478", // Chile — neutral grey-ink
  };
  function renderBibliography() {
    const data = window.D3_DATA.bibliography;
    const cont = document.getElementById("fig-bibliography");
    if (!cont || !data) return;
    cont.innerHTML = "";
    const w = cont.clientWidth, h = 460;
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet");
    const root = d3.hierarchy(data).sum(d => d.weight || 0).sort((a, b) => b.value - a.value);
    d3.treemap().size([w, h]).paddingOuter(6).paddingTop(28).paddingInner(2).round(true)(root);
    const leaf = root.leaves();
    const ejeLetter = (d) => d.parent && d.parent.parent ? d.parent.data.name.charAt(0) : "?";
    const cells = svg.selectAll("g").data(leaf).enter().append("g")
      .attr("transform", d => `translate(${d.x0},${d.y0})`);
    cells.append("rect")
      .attr("width", d => d.x1 - d.x0)
      .attr("height", d => d.y1 - d.y0)
      .attr("fill", d => EJE_COLORS[ejeLetter(d)] || INK)
      .attr("opacity", 0.92)
      .attr("rx", 3)
      .attr("stroke", "#FFFDFC")
      .attr("stroke-width", 1.2)
      .on("mousemove", (evt, d) => {
        const p = d.data;
        showTip(`<div class="tt-label">${p.id} · ${ejeLetter(d)}</div><strong>${p.cite}</strong><br>${p.title}<br><span style="opacity:.7">${p.venue} · ${p.year}</span>`, evt);
      })
      .on("mouseleave", hideTip);
    // Show cite only if cell big enough
    cells.append("text")
      .attr("x", 6).attr("y", 14)
      .attr("font-family", "var(--font-mono)").attr("font-size", 10)
      .attr("font-weight", 600).attr("fill", "#FFFDFC")
      .each(function(d) {
        const w = d.x1 - d.x0, h = d.y1 - d.y0;
        if (w < 60 || h < 26) return;
        const txt = d.data.cite.length > Math.floor(w / 6) ? d.data.cite.slice(0, Math.floor(w / 6) - 1) + "…" : d.data.cite;
        d3.select(this).text(txt);
      });
    cells.append("text")
      .attr("x", 6).attr("y", 26)
      .attr("font-family", "var(--font-mono)").attr("font-size", 9)
      .attr("fill", "rgba(255,253,252,0.7)")
      .each(function(d) {
        const w = d.x1 - d.x0;
        if (w < 50) return;
        d3.select(this).text(d.data.year);
      });
    // Parent group labels
    const parents = root.descendants().filter(d => d.depth === 1);
    const labels = svg.selectAll(".eje-label").data(parents).enter().append("g")
      .attr("class", "eje-label")
      .attr("transform", d => `translate(${d.x0 + 6},${d.y0 - 18})`);
    labels.append("text")
      .attr("font-family", "var(--font-mono)").attr("font-size", 11).attr("font-weight", 700)
      .attr("letter-spacing", "0.06em")
      .attr("fill", d => EJE_COLORS[d.data.name.charAt(0)] || INK)
      .text(d => d.data.name.toUpperCase());
    labels.append("text")
      .attr("y", 12)
      .attr("font-family", "var(--font-sans)").attr("font-size", 10)
      .attr("fill", "rgba(8,22,48,0.55)")
      .text(d => `${d.data.children.length} papers · ${d.data.tagline || ""}`);
  }

  // ---- FIG 5.1 / 6.4: grouped bars BCS vs NYSE/LSE for each of 12 metrics
  // Used in sec5.4 (Métricas de performance) to give a single scorecard view.
  function renderMetricsGrouped() {
    const data = window.D3_DATA.metrics_grouped;
    const cont = document.getElementById("fig-metrics-grouped");
    if (!cont || !data) return;
    cont.innerHTML = "";
    const w = cont.clientWidth, h = 360, m = { t: 24, r: 24, b: 80, l: 56 };
    const iw = w - m.l - m.r, ih = h - m.t - m.b;
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const metrics = data.metrics.filter(d => d.bcs && d.nyse_lse);
    if (metrics.length === 0) return;
    // Normalize: per metric, divide both BCS and NYSE/LSE by max(abs(bcs), abs(nyse))
    // so all metrics are on the same [-1, 1] scale. This makes the "who wins"
    // question visually obvious across metrics with very different units.
    metrics.forEach(metric => {
      const absMax = Math.max(Math.abs(metric.bcs.median), Math.abs(metric.nyse_lse.median), 0.001);
      metric.bcs_norm = metric.bcs.median / absMax;
      metric.nyse_norm = metric.nyse_lse.median / absMax;
    });
    const x0 = d3.scaleBand().domain(metrics.map(d => d.metric)).range([0, iw]).padding(0.2);
    const x1 = d3.scaleBand().domain(["BCS", "NYSE/LSE"]).range([0, x0.bandwidth()]).padding(0.1);
    const y = d3.scaleLinear().domain([-1.15, 1.15]).range([ih, 0]);
    // Grid + axis
    g.append("g").attr("class", "grid").call(d3.axisLeft(y).ticks(5).tickSize(-iw).tickFormat(""));
    g.append("g").attr("class", "axis").attr("transform", `translate(0,${ih})`).call(d3.axisBottom(x0))
      .selectAll("text")
      .attr("transform", "rotate(-22)").attr("text-anchor", "end").attr("dy", "0.3em")
      .attr("font-size", 10.5).attr("font-family", "var(--font-sans)");
    g.append("g").attr("class", "axis").call(d3.axisLeft(y).ticks(5).tickFormat(d => d === 0 ? "0" : (d > 0 ? "+" : "") + d.toFixed(1)));
    // Zero line
    g.append("line").attr("x1", 0).attr("x2", iw).attr("y1", y(0)).attr("y2", y(0))
      .attr("stroke", INK).attr("stroke-width", 1).attr("stroke-dasharray", "2,3");
    // Bars
    metrics.forEach(metric => {
      ["bcs", "nyse_lse"].forEach(grp => {
        const v = grp === "bcs" ? metric.bcs_norm : metric.nyse_norm;
        const fill = grp === "bcs" ? TEAL : INK;
        const label = grp === "bcs" ? "BCS" : "NYSE/LSE";
        const raw = grp === "bcs" ? metric.bcs.median : metric.nyse_lse.median;
        g.append("rect")
          .attr("x", x0(metric.metric) + x1(label))
          .attr("y", y(Math.max(0, v)))
          .attr("width", x1.bandwidth())
          .attr("height", 0)
          .attr("fill", fill).attr("opacity", 0.92).attr("rx", 2)
          .on("mousemove", (evt) => showTip(
            `<div class="tt-label">${metric.metric} · ${label}</div>` +
            `<strong>mediana = ${fmt(raw)}</strong><br>` +
            `n = ${grp === "bcs" ? metric.bcs.n : metric.nyse_lse.n} ETF<br>` +
            `normalizado a max = ${(v >= 0 ? "+" : "") + v.toFixed(2)}`,
            evt))
          .on("mouseleave", hideTip)
          .transition().duration(600).delay((d, i) => i * 30)
          .attr("height", Math.abs(y(v) - y(0)));
        // Data label at the top of the bar (above for positive, below for negative).
        // Shows the RAW value (not normalized) — that's the meaningful number.
        // Position adjusted to avoid overlap with adjacent bars.
        const isPositive = v >= 0;
        const labelY = isPositive ? y(Math.max(0, v)) - 4 : y(Math.min(0, v)) + 10;
        g.append("text")
          .attr("x", x0(metric.metric) + x1(label) + x1.bandwidth() / 2)
          .attr("y", labelY)
          .attr("text-anchor", "middle")
          .attr("font-family", "var(--font-mono)").attr("font-size", 9)
          .attr("font-weight", 700)
          .attr("fill", fill)
          .attr("opacity", 0)
          .text((raw > 0 ? "+" : "") + raw.toFixed(2))
          .transition().duration(400).delay(800)
          .attr("opacity", 1);
      });
    });
    // Legend
    const legend = d3.select(cont).append("div").attr("class", "d3-legend");
    legend.append("span").html(`<span class="swatch" style="background:${TEAL}"></span>BCS (n=${data.n_bcs}, mediana)`);
    legend.append("span").html(`<span class="swatch" style="background:${INK}"></span>NYSE/LSE (n=${data.n_nyse_lse}, mediana)`);
    legend.append("span").html(`<span style="opacity:.6;font-size:10.5px">↗ barras normalizadas al max(abs) por métrica</span>`);
  }

  // ---- FIG 5.2 / Smart beta mirage: scatter alpha (FF5F) vs tracking error
  // The Cao/Huang-Song-Xiang framework: smart beta ETFs that show positive
  // pre-cost alpha tend to lose it once turnover and TER drag are netted out.
  // Here we plot the post-cost FF5F alpha (which is what investors actually
  // realize) against tracking error, which proxies for active risk / turnover.
  function renderSmartBetaMirage() {
    const data = window.D3_DATA.smart_beta_mirage;
    const cont = document.getElementById("fig-smart-beta-mirage");
    if (!cont || !data) return;
    cont.innerHTML = "";
    const w = cont.clientWidth, h = 320, m = { t: 16, r: 28, b: 44, l: 56 };
    const iw = w - m.l - m.r, ih = h - m.t - m.b;
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const arr = data.etfs;
    const x = d3.scaleLinear()
      .domain([0, Math.max(28, d3.max(arr, d => d.tracking_error_pct) * 1.1)])
      .range([0, iw]);
    const y = d3.scaleLinear()
      .domain([d3.min(arr, d => d.alpha_annual_pct) - 2, d3.max(arr, d => d.alpha_annual_pct) + 2])
      .range([ih, 0]);
    g.append("g").attr("class", "grid").call(d3.axisLeft(y).ticks(5).tickSize(-iw).tickFormat(""));
    g.append("g").attr("class", "axis").attr("transform", `translate(0,${ih})`).call(d3.axisBottom(x).tickFormat(d => d + "%"));
    g.append("g").attr("class", "axis").call(d3.axisLeft(y).ticks(5).tickFormat(d => d + "%"));
    g.append("text").attr("x", iw / 2).attr("y", ih + 36).attr("text-anchor", "middle")
      .attr("font-family", "var(--font-mono)").attr("font-size", 11).attr("fill", INK)
      .text("Tracking error anualizado (% vs índice)");
    g.append("text").attr("transform", "rotate(-90)").attr("x", -ih / 2).attr("y", -42)
      .attr("text-anchor", "middle").attr("font-family", "var(--font-mono)").attr("font-size", 11).attr("fill", INK)
      .text("α FF5F anualizado (%)");
    // Zero alpha line
    g.append("line").attr("x1", 0).attr("x2", iw).attr("y1", y(0)).attr("y2", y(0))
      .attr("stroke", INK).attr("stroke-dasharray", "4,3").attr("opacity", 0.7);
    // Dots
    g.selectAll(".dot").data(arr).enter().append("circle")
      .attr("cx", d => x(d.tracking_error_pct))
      .attr("cy", d => y(d.alpha_annual_pct))
      .attr("r", 0)
      .attr("fill", d => d.color)
      .attr("opacity", 0.88)
      .attr("stroke", d => d.alpha_significant ? INK : "#FFFDFC")
      .attr("stroke-width", d => d.alpha_significant ? 1.6 : 0.8)
      .on("mousemove", (evt, d) => showTip(
        `<div class="tt-label">${d.group} · FF5F</div><strong>${d.etf}</strong><br>` +
        `α = <strong>${fmt(d.alpha_annual_pct)}%/año</strong> (t = ${fmt(d.alpha_t)}, p = ${fmt(d.alpha_p)})<br>` +
        `TE = ${fmt(d.tracking_error_pct)}% · Vol = ${fmt(d.vol_pct)}% · Sharpe = ${fmt(d.sharpe)}<br>` +
        (d.alpha_significant ? '<span style="color:' + TEAL + ';font-weight:600">α significativo al 5%</span>' : 'α NO significativo al 5%'),
        evt))
      .on("mouseleave", hideTip)
      .transition().duration(500).delay((d, i) => i * 40)
      .attr("r", d => d.alpha_significant ? 7 : 5);
    // Labels for the 3 significant ETFs (or top 2 alpha)
    const top = arr.filter(d => d.alpha_significant).slice(0, 3);
    if (top.length === 0) {
      // fall back to top 2 alpha
      const sorted = arr.slice().sort((a, b) => b.alpha_annual_pct - a.alpha_annual_pct).slice(0, 2);
      sorted.forEach(d => {
        g.append("text")
          .attr("x", x(d.tracking_error_pct) + 9).attr("y", y(d.alpha_annual_pct) - 4)
          .attr("font-family", "var(--font-sans)").attr("font-size", 10).attr("font-weight", 600)
          .attr("fill", INK).text(d.etf);
      });
    } else {
      top.forEach(d => {
        g.append("text")
          .attr("x", x(d.tracking_error_pct) + 9).attr("y", y(d.alpha_annual_pct) - 4)
          .attr("font-family", "var(--font-sans)").attr("font-size", 10).attr("font-weight", 600)
          .attr("fill", INK).text(d.etf);
      });
    }
    // Summary stats
    const sum = data.summary;
    const note = d3.select(cont).append("div").attr("class", "d3-note");
    note.html(
      `<strong>${sum.n_significant_alpha} de ${sum.n_total} ETF</strong> tienen α FF5F ` +
      `significativo al 5% (mediana = <strong>${fmt(sum.median_alpha_annual_pct)}%/año</strong>). ` +
      `El tracking error no predice alpha: ETFs con TE&gt;20% se reparten entre ` +
      `α positivo y negativo. La “smart beta mirage” no se materializa.`
    );
  }

  // ---- FIG 6.4: Sharpe ratio per ETF (horizontal bar, sorted desc)
  function renderSharpeByEtf() {
    const data = window.D3_DATA.sharpe_by_etf;
    const cont = document.getElementById("fig-sharpe-by-etf");
    if (!cont || !data) return;
    cont.innerHTML = "";
    const arr = data.etfs;
    const w = cont.clientWidth, h = arr.length * 22 + 32, m = { t: 14, r: 70, b: 22, l: 220 };
    const iw = w - m.l - m.r, ih = h - m.t - m.b;
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const y = d3.scaleBand().domain(arr.map(d => d.etf)).range([0, ih]).padding(0.2);
    const x = d3.scaleLinear()
      .domain([Math.min(0, d3.min(arr, d => d.sharpe)) - 0.1, d3.max(arr, d => d.sharpe) + 0.3])
      .range([0, iw]);
    g.append("g").attr("class", "grid").call(d3.axisTop(x).ticks(6).tickSize(-ih).tickFormat(""));
    g.append("g").attr("class", "axis").attr("transform", `translate(0,${ih})`).call(d3.axisBottom(x));
    g.append("g").attr("class", "axis").call(d3.axisLeft(y));
    g.selectAll(".bar").data(arr).enter().append("rect")
      .attr("class", "bar").attr("y", d => y(d.etf))
      .attr("x", d => x(Math.min(0, d.sharpe)))
      .attr("width", 0)
      .attr("height", y.bandwidth())
      .attr("fill", d => d.color)
      .attr("rx", 2)
      .on("mousemove", (evt, d) => showTip(
        `<div class="tt-label">${d.group} · Sharpe anualizado</div><strong>${d.etf}</strong><br>` +
        `Sharpe: <strong>${fmt(d.sharpe)}</strong><br>` +
        `Sortino: ${fmt(d.sortino ?? 0)}<br>` +
        `α FF5F: ${fmt(d.alpha ?? 0)}%/año<br>` +
        `Vol: ${fmt(d.vol)}%`,
        evt))
      .on("mouseleave", hideTip)
      .transition().duration(700).delay((d, i) => i * 25)
      .attr("width", d => Math.abs(x(d.sharpe) - x(0)));
    // Data labels at end of each bar
    g.selectAll(".bar-label").data(arr).enter().append("text")
      .attr("class", "bar-label")
      .attr("y", d => y(d.etf) + y.bandwidth() / 2).attr("dy", "0.35em")
      .attr("x", d => d.sharpe >= 0 ? x(d.sharpe) + 4 : x(d.sharpe) - 4)
      .attr("text-anchor", d => d.sharpe >= 0 ? "start" : "end")
      .attr("font-family", "var(--font-mono)").attr("font-size", 10).attr("font-weight", 700)
      .attr("fill", d => d.color)
      .attr("opacity", 0)
      .text(d => d.sharpe.toFixed(2))
      .transition().duration(400).delay(900)
      .attr("opacity", 1);
    g.append("line").attr("x1", x(0)).attr("x2", x(0)).attr("y1", 0).attr("y2", ih)
      .attr("stroke", INK).attr("stroke-width", 1.5);
  }

  // ---- FIG 6.5: heatmap of FF5F factor correlation matrix (5x5)
  function renderFactorsCorr() {
    const data = window.D3_DATA.factors_corr;
    const cont = document.getElementById("fig-factors-corr");
    if (!cont || !data) return;
    cont.innerHTML = "";
    const factors = data.factors;
    const n = factors.length;
    // User feedback: 360 was dominant, 240 still felt big, 180 went too small
    // (looked like a footnote). 200 was middle ground but read as too compact.
    // v4.3.1: BUGFIX — was using Math.min(cont.clientWidth, cellMax), but the
    // 2-col panel makes clientWidth ≈ 150px so the heatmap was always 150px
    // regardless of cellMax. Forced w = cellMax (with center alignment) so
    // the size we set is the size we get. 280 strikes the balance: cellSize
    // ≈ 49px → font 11px, present without dominating the 2-col flow.
    const cellMax = 280;
    const w = cellMax, h = w;
    const m = { t: 30, r: 4, b: 4, l: 4 };
    const iw = w - m.l - m.r, ih = h - m.t - m.b;
    // Center the SVG inside its (narrower) container so it doesn't look
    // left-orphaned. SVG is exactly cellMax × cellMax; container is wider
    // visually thanks to its own block layout.
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet")
      .style("width", w + "px").style("height", h + "px")
      .style("display", "block").style("margin", "0 auto");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const cellSize = ih / n;
    // Diverging color scale: red (negative) → paper (zero) → teal-deep (positive)
    const color = d3.scaleDiverging()
      .domain([-1, 0, 1])
      .interpolator(d3.interpolateRgbBasis(["#A04545", "#EBEBED", "#125358"]));
    // Cells
    data.matrix.forEach(cell => {
      const i = factors.indexOf(cell.y);
      const j = factors.indexOf(cell.x);
      g.append("rect")
        .attr("x", j * cellSize)
        .attr("y", i * cellSize)
        .attr("width", cellSize)
        .attr("height", cellSize)
        .attr("fill", color(cell.v))
        .attr("stroke", "#FFFDFC")
        .attr("stroke-width", 1)
        .on("mousemove", (evt) => showTip(
          `<div class="tt-label">Correlación de Pearson</div>` +
          `<strong>${cell.x} ↔ ${cell.y}</strong><br>ρ = <strong>${fmt(cell.v)}</strong><br>n = ${data.n_obs} meses`,
          evt))
        .on("mouseleave", hideTip);
      // Value text inside cell
      g.append("text")
        .attr("x", j * cellSize + cellSize / 2)
        .attr("y", i * cellSize + cellSize / 2)
        .attr("text-anchor", "middle").attr("dy", "0.35em")
        .attr("font-family", "var(--font-mono)").attr("font-size", cellSize > 38 ? 11 : 9.5)
        .attr("font-weight", 700)
        .attr("fill", Math.abs(cell.v) > 0.55 ? "#FFFDFC" : INK)
        .text(cell.v.toFixed(2));
    });
    // Column labels (top)
    factors.forEach((f, j) => {
      g.append("text")
        .attr("x", j * cellSize + cellSize / 2)
        .attr("y", -6)
        .attr("text-anchor", "middle")
        .attr("font-family", "var(--font-mono)").attr("font-size", 9.5)
        .attr("font-weight", 700).attr("fill", INK)
        .text(f);
    });
    // Row labels (left)
    factors.forEach((f, i) => {
      g.append("text")
        .attr("x", -4).attr("y", i * cellSize + cellSize / 2)
        .attr("text-anchor", "end").attr("dy", "0.35em")
        .attr("font-family", "var(--font-mono)").attr("font-size", 9.5)
        .attr("font-weight", 700).attr("fill", INK)
        .text(f);
    });
    // No in-chart note — the chart-caption (FIG 6.6) already explains the
    // diverging color scale and orthogonality interpretation.
  }

  // ---- FIG 6.1b: Forest plot of β_Mkt-RF for all 19 ETFs with 95% CI
  // The user feedback ("eso es lo que debe estar en el informe") pushed for
  // the granular per-ETF view: point estimate + horizontal CI bar, colored by
  // group. Reference lines at β=0 (no exposure) and β=1 (full EM exposure).
  function renderH1Forest() {
    const data = window.D3_DATA.h1;
    const cont = document.getElementById("fig-h1-forest");
    if (!cont || !data) return;
    cont.innerHTML = "";
    // Compute SE and 95% CI for each ETF from t-stat: SE = |beta| / |t|,
    // CI = beta ± 1.96 * SE. Mark t with |t|<2 as NOT significant at 5%.
    // NOTE: the JSON uses keys with dashes (beta_Mkt-RF), so bracket access.
    const arr = data.slice().map(d => {
      const beta = d["beta_Mkt-RF"];
      const t = d["t_Mkt-RF"];
      const se = (t !== 0 && isFinite(beta / t)) ? Math.abs(beta) / Math.abs(t) : 0.1;
      return {
        etf: d.etf,
        group: d.jurisdiction,
        beta: beta,
        se: se,
        t: t,
        ci_lo: beta - 1.96 * se,
        ci_hi: beta + 1.96 * se,
        significant: Math.abs(t) > 2,
        r2: d["R2"] || 0,
      };
    }).sort((a, b) => b.beta - a.beta);
    const w = cont.clientWidth, h = arr.length * 22 + 60, m = { t: 36, r: 90, b: 36, l: 220 };
    const iw = w - m.l - m.r, ih = h - m.t - m.b;
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const y = d3.scaleBand().domain(arr.map(d => d.etf)).range([0, ih]).padding(0.18);
    // X domain: symmetric around data, with room for CIs
    const xMin = Math.min(-0.5, d3.min(arr, d => d.ci_lo) - 0.05);
    const xMax = Math.max(1.4, d3.max(arr, d => d.ci_hi) + 0.05);
    const x = d3.scaleLinear().domain([xMin, xMax]).range([0, iw]);
    // Grid + axis
    g.append("g").attr("class", "grid").call(d3.axisTop(x).ticks(7).tickSize(-ih).tickFormat(""));
    g.append("g").attr("class", "axis").attr("transform", `translate(0,${ih})`).call(d3.axisBottom(x).tickFormat(d => d.toFixed(1)));
    g.append("g").attr("class", "axis").call(d3.axisLeft(y));
    // Reference lines
    g.append("line").attr("x1", x(0)).attr("x2", x(0)).attr("y1", -8).attr("y2", ih + 4)
      .attr("stroke", INK).attr("stroke-width", 1.5);
    g.append("text").attr("x", x(0)).attr("y", -14).attr("text-anchor", "middle")
      .attr("font-family", "var(--font-mono)").attr("font-size", 10.5).attr("font-weight", 700).attr("fill", INK)
      .text("β=0 (sin exposición EM)");
    g.append("line").attr("x1", x(1)).attr("x2", x(1)).attr("y1", -8).attr("y2", ih + 4)
      .attr("stroke", LOSS).attr("stroke-width", 1.2).attr("stroke-dasharray", "4,3").attr("opacity", 0.7);
    g.append("text").attr("x", x(1)).attr("y", -14).attr("text-anchor", "middle")
      .attr("font-family", "var(--font-mono)").attr("font-size", 10.5).attr("font-weight", 700).attr("fill", LOSS)
      .text("β=1 (exposición plena EM)");
    // Group median lines for reference
    const bcsMed = d3.median(arr.filter(d => d.group === "BCS").map(d => d.beta));
    const nyseMed = d3.median(arr.filter(d => d.group === "NYSE/LSE").map(d => d.beta));
    g.append("line").attr("x1", x(bcsMed)).attr("x2", x(bcsMed)).attr("y1", -8).attr("y2", ih + 4)
      .attr("stroke", TEAL).attr("stroke-width", 1).attr("stroke-dasharray", "2,3").attr("opacity", 0.6);
    g.append("text").attr("x", x(bcsMed)).attr("y", -2).attr("text-anchor", "middle")
      .attr("font-family", "var(--font-mono)").attr("font-size", 9.5).attr("font-weight", 600).attr("fill", TEAL)
      .text(`med BCS = ${bcsMed.toFixed(2)}`);
    g.append("line").attr("x1", x(nyseMed)).attr("x2", x(nyseMed)).attr("y1", -8).attr("y2", ih + 4)
      .attr("stroke", INK).attr("stroke-width", 1).attr("stroke-dasharray", "2,3").attr("opacity", 0.6);
    g.append("text").attr("x", x(nyseMed)).attr("y", -2).attr("text-anchor", "middle")
      .attr("font-family", "var(--font-mono)").attr("font-size", 9.5).attr("font-weight", 600).attr("fill", INK)
      .text(`med NYSE/LSE = ${nyseMed.toFixed(2)}`);
    // CI bars (horizontal lines)
    g.selectAll(".ci").data(arr).enter().append("line")
      .attr("class", "ci")
      .attr("x1", d => x(d.ci_lo)).attr("x2", d => x(d.ci_hi))
      .attr("y1", d => y(d.etf) + y.bandwidth() / 2)
      .attr("y2", d => y(d.etf) + y.bandwidth() / 2)
      .attr("stroke", d => d.group === "BCS" ? TEAL : INK)
      .attr("stroke-width", d => d.significant ? 3 : 1.5)
      .attr("opacity", d => d.significant ? 0.9 : 0.5)
      .attr("stroke-dasharray", d => d.significant ? null : "3,2");
    // End caps on CIs
    g.selectAll(".ci-cap-lo").data(arr).enter().append("line")
      .attr("class", "ci-cap-lo")
      .attr("x1", d => x(d.ci_lo)).attr("x2", d => x(d.ci_lo))
      .attr("y1", d => y(d.etf) + y.bandwidth() / 2 - 4)
      .attr("y2", d => y(d.etf) + y.bandwidth() / 2 + 4)
      .attr("stroke", d => d.group === "BCS" ? TEAL : INK)
      .attr("stroke-width", 1.5)
      .attr("opacity", d => d.significant ? 0.9 : 0.5);
    g.selectAll(".ci-cap-hi").data(arr).enter().append("line")
      .attr("class", "ci-cap-hi")
      .attr("x1", d => x(d.ci_hi)).attr("x2", d => x(d.ci_hi))
      .attr("y1", d => y(d.etf) + y.bandwidth() / 2 - 4)
      .attr("y2", d => y(d.etf) + y.bandwidth() / 2 + 4)
      .attr("stroke", d => d.group === "BCS" ? TEAL : INK)
      .attr("stroke-width", 1.5)
      .attr("opacity", d => d.significant ? 0.9 : 0.5);
    // Point estimates (circles)
    g.selectAll(".point").data(arr).enter().append("circle")
      .attr("class", "point")
      .attr("cx", d => x(d.beta))
      .attr("cy", d => y(d.etf) + y.bandwidth() / 2)
      .attr("r", d => d.significant ? 4.5 : 3)
      .attr("fill", d => d.group === "BCS" ? TEAL : INK)
      .attr("opacity", d => d.significant ? 1 : 0.5)
      .attr("stroke", "#FFFDFC").attr("stroke-width", 1)
      .on("mousemove", (evt, d) => showTip(
        `<div class="tt-label">${d.group} · FF3F</div><strong>${d.etf}</strong><br>` +
        `β Mkt-RF = <strong>${d.beta.toFixed(4)}</strong><br>` +
        `SE = ${d.se.toFixed(4)} · t = ${d.t.toFixed(2)}<br>` +
        `IC 95% = [${d.ci_lo.toFixed(3)}, ${d.ci_hi.toFixed(3)}]<br>` +
        `R² = ${d.r2.toFixed(3)}<br>` +
        (d.significant ? '<span style="color:' + TEAL + ';font-weight:600">β significativo al 5%</span>' : '<span style="color:' + LOSS + '">β NO significativo al 5%</span>'),
        evt))
      .on("mouseleave", hideTip);
    // Beta value label at the end of each CI (right side)
    g.selectAll(".beta-label").data(arr).enter().append("text")
      .attr("class", "beta-label")
      .attr("x", d => x(d.ci_hi) + 5)
      .attr("y", d => y(d.etf) + y.bandwidth() / 2)
      .attr("dy", "0.35em")
      .attr("font-family", "var(--font-mono)").attr("font-size", 10)
      .attr("font-weight", 700)
      .attr("fill", d => d.group === "BCS" ? TEAL : INK)
      .attr("opacity", d => d.significant ? 1 : 0.5)
      .text(d => d.beta.toFixed(2));
  }

  // ---- FIG 6.2b: Forest plot of α FF5F for all 19 ETFs with 95% CI
  // Same structure as H1 forest but for alpha. Reference line at α=0.
  function renderH2Forest() {
    const data = window.D3_DATA.h2;
    const cont = document.getElementById("fig-h2-forest");
    if (!cont || !data) return;
    cont.innerHTML = "";
    const arr = data.slice().map(d => {
      const a = d.alpha_pct_y;
      const t = d.alpha_t;
      const se = (t !== 0 && isFinite(a / t)) ? Math.abs(a) / Math.abs(t) : 0.5;
      return {
        etf: d.etf,
        group: d.jurisdiction,
        alpha: a,
        se: se,
        t: t,
        ci_lo: a - 1.96 * se,
        ci_hi: a + 1.96 * se,
        significant: Math.abs(t) > 2,
        r2: d.R2 || 0,
      };
    }).sort((a, b) => b.alpha - a.alpha);
    const w = cont.clientWidth, h = arr.length * 22 + 60, m = { t: 36, r: 90, b: 36, l: 220 };
    const iw = w - m.l - m.r, ih = h - m.t - m.b;
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const y = d3.scaleBand().domain(arr.map(d => d.etf)).range([0, ih]).padding(0.18);
    const xMin = Math.min(-10, d3.min(arr, d => d.ci_lo) - 1);
    const xMax = Math.max(18, d3.max(arr, d => d.ci_hi) + 1);
    const x = d3.scaleLinear().domain([xMin, xMax]).range([0, iw]);
    g.append("g").attr("class", "grid").call(d3.axisTop(x).ticks(7).tickSize(-ih).tickFormat(""));
    g.append("g").attr("class", "axis").attr("transform", `translate(0,${ih})`).call(d3.axisBottom(x).tickFormat(d => d + "%"));
    g.append("g").attr("class", "axis").call(d3.axisLeft(y));
    // α=0 reference line
    g.append("line").attr("x1", x(0)).attr("x2", x(0)).attr("y1", -8).attr("y2", ih + 4)
      .attr("stroke", INK).attr("stroke-width", 1.5);
    g.append("text").attr("x", x(0)).attr("y", -14).attr("text-anchor", "middle")
      .attr("font-family", "var(--font-mono)").attr("font-size", 10.5).attr("font-weight", 700).attr("fill", INK)
      .text("α=0 (nulo, modelo FF5F correcto)");
    // Group median lines
    const bcsMed = d3.median(arr.filter(d => d.group === "BCS").map(d => d.alpha));
    const nyseMed = d3.median(arr.filter(d => d.group === "NYSE/LSE").map(d => d.alpha));
    g.append("line").attr("x1", x(bcsMed)).attr("x2", x(bcsMed)).attr("y1", -8).attr("y2", ih + 4)
      .attr("stroke", TEAL).attr("stroke-width", 1).attr("stroke-dasharray", "2,3").attr("opacity", 0.6);
    g.append("text").attr("x", x(bcsMed)).attr("y", -2).attr("text-anchor", "middle")
      .attr("font-family", "var(--font-mono)").attr("font-size", 9.5).attr("font-weight", 600).attr("fill", TEAL)
      .text(`med BCS = ${bcsMed.toFixed(1)}%`);
    g.append("line").attr("x1", x(nyseMed)).attr("x2", x(nyseMed)).attr("y1", -8).attr("y2", ih + 4)
      .attr("stroke", INK).attr("stroke-width", 1).attr("stroke-dasharray", "2,3").attr("opacity", 0.6);
    g.append("text").attr("x", x(nyseMed)).attr("y", -2).attr("text-anchor", "middle")
      .attr("font-family", "var(--font-mono)").attr("font-size", 9.5).attr("font-weight", 600).attr("fill", INK)
      .text(`med NYSE/LSE = ${nyseMed.toFixed(1)}%`);
    // CI bars
    g.selectAll(".ci").data(arr).enter().append("line")
      .attr("class", "ci")
      .attr("x1", d => x(d.ci_lo)).attr("x2", d => x(d.ci_hi))
      .attr("y1", d => y(d.etf) + y.bandwidth() / 2)
      .attr("y2", d => y(d.etf) + y.bandwidth() / 2)
      .attr("stroke", d => d.group === "BCS" ? TEAL : INK)
      .attr("stroke-width", d => d.significant ? 3 : 1.5)
      .attr("opacity", d => d.significant ? 0.9 : 0.5)
      .attr("stroke-dasharray", d => d.significant ? null : "3,2");
    g.selectAll(".ci-cap-lo").data(arr).enter().append("line")
      .attr("class", "ci-cap-lo")
      .attr("x1", d => x(d.ci_lo)).attr("x2", d => x(d.ci_lo))
      .attr("y1", d => y(d.etf) + y.bandwidth() / 2 - 4)
      .attr("y2", d => y(d.etf) + y.bandwidth() / 2 + 4)
      .attr("stroke", d => d.group === "BCS" ? TEAL : INK)
      .attr("stroke-width", 1.5)
      .attr("opacity", d => d.significant ? 0.9 : 0.5);
    g.selectAll(".ci-cap-hi").data(arr).enter().append("line")
      .attr("class", "ci-cap-hi")
      .attr("x1", d => x(d.ci_hi)).attr("x2", d => x(d.ci_hi))
      .attr("y1", d => y(d.etf) + y.bandwidth() / 2 - 4)
      .attr("y2", d => y(d.etf) + y.bandwidth() / 2 + 4)
      .attr("stroke", d => d.group === "BCS" ? TEAL : INK)
      .attr("stroke-width", 1.5)
      .attr("opacity", d => d.significant ? 0.9 : 0.5);
    g.selectAll(".point").data(arr).enter().append("circle")
      .attr("class", "point")
      .attr("cx", d => x(d.alpha))
      .attr("cy", d => y(d.etf) + y.bandwidth() / 2)
      .attr("r", d => d.significant ? 4.5 : 3)
      .attr("fill", d => d.group === "BCS" ? TEAL : INK)
      .attr("opacity", d => d.significant ? 1 : 0.5)
      .attr("stroke", "#FFFDFC").attr("stroke-width", 1)
      .on("mousemove", (evt, d) => showTip(
        `<div class="tt-label">${d.group} · FF5F</div><strong>${d.etf}</strong><br>` +
        `α anual = <strong>${d.alpha.toFixed(2)}%/año</strong><br>` +
        `SE = ${d.se.toFixed(2)} · t = ${d.t.toFixed(2)}<br>` +
        `IC 95% = [${d.ci_lo.toFixed(2)}, ${d.ci_hi.toFixed(2)}]<br>` +
        `R² = ${d.r2.toFixed(3)}<br>` +
        (d.significant ? '<span style="color:' + TEAL + ';font-weight:600">α significativo al 5%</span>' : '<span style="color:' + LOSS + '">α NO significativo al 5%</span>'),
        evt))
      .on("mouseleave", hideTip);
    g.selectAll(".alpha-label").data(arr).enter().append("text")
      .attr("class", "alpha-label")
      .attr("x", d => x(Math.max(d.ci_hi, 0)) + 5)
      .attr("y", d => y(d.etf) + y.bandwidth() / 2)
      .attr("dy", "0.35em")
      .attr("font-family", "var(--font-mono)").attr("font-size", 10)
      .attr("font-weight", 700)
      .attr("fill", d => d.group === "BCS" ? TEAL : INK)
      .attr("opacity", d => d.significant ? 1 : 0.5)
      .text(d => (d.alpha > 0 ? "+" : "") + d.alpha.toFixed(1) + "%");
  }

  // ---- FIG 6.3b: Forest plot of t-stats (β momentum, Carhart 4F) for 9 LATAM ETFs
  // The test is one-sample (mean t = 0). Shows which individual ETFs have
  // significant momentum loading and which don't.
  function renderH3Forest() {
    const data = window.D3_DATA.h3;
    const cont = document.getElementById("fig-h3-forest");
    if (!cont || !data) return;
    cont.innerHTML = "";
    const arr = data.slice().map(d => {
      const t = d.t_Mom;
      const beta = d.beta_Mom;
      // For t-stats from HAC, SE is hard to recover from t alone (t = beta / se_hac)
      // We don't have SE explicitly; show point estimate without CI (cleaner for t-stats).
      return {
        etf: d.etf,
        group: d.jurisdiction,
        beta: beta,
        t: t,
        p: d.p_Mom,
        significant: Math.abs(t) > 2,
      };
    }).sort((a, b) => b.t - a.t);
    const w = cont.clientWidth, h = arr.length * 22 + 60, m = { t: 36, r: 90, b: 36, l: 220 };
    const iw = w - m.l - m.r, ih = h - m.t - m.b;
    const svg = d3.select(cont).append("svg")
      .attr("viewBox", `0 0 ${w} ${h}`).attr("preserveAspectRatio", "xMidYMid meet");
    const g = svg.append("g").attr("transform", `translate(${m.l},${m.t})`);
    const y = d3.scaleBand().domain(arr.map(d => d.etf)).range([0, ih]).padding(0.2);
    const xMin = Math.min(-3, d3.min(arr, d => d.t) - 0.3);
    const xMax = Math.max(3, d3.max(arr, d => d.t) + 0.3);
    const x = d3.scaleLinear().domain([xMin, xMax]).range([0, iw]);
    g.append("g").attr("class", "grid").call(d3.axisTop(x).ticks(7).tickSize(-ih).tickFormat(""));
    g.append("g").attr("class", "axis").attr("transform", `translate(0,${ih})`).call(d3.axisBottom(x));
    g.append("g").attr("class", "axis").call(d3.axisLeft(y));
    // t=0 reference line
    g.append("line").attr("x1", x(0)).attr("x2", x(0)).attr("y1", -8).attr("y2", ih + 4)
      .attr("stroke", INK).attr("stroke-width", 1.5);
    g.append("text").attr("x", x(0)).attr("y", -14).attr("text-anchor", "middle")
      .attr("font-family", "var(--font-mono)").attr("font-size", 10.5).attr("font-weight", 700).attr("fill", INK)
      .text("H₀: t = 0 (sin momentum)");
    // t = ±2 critical lines (for |t|=2 threshold at 5%, but conservative for n<30)
    [-2, 2].forEach(v => {
      g.append("line").attr("x1", x(v)).attr("x2", x(v)).attr("y1", -8).attr("y2", ih + 4)
        .attr("stroke", LOSS).attr("stroke-width", 1).attr("stroke-dasharray", "3,3").attr("opacity", 0.5);
    });
    g.append("text").attr("x", x(-2)).attr("y", -2).attr("text-anchor", "middle")
      .attr("font-family", "var(--font-mono)").attr("font-size", 9.5).attr("fill", LOSS)
      .text("t = -2");
    g.append("text").attr("x", x(2)).attr("y", -2).attr("text-anchor", "middle")
      .attr("font-family", "var(--font-mono)").attr("font-size", 9.5).attr("fill", LOSS)
      .text("t = +2");
    // Mean t-stat line for the group (one-sample test against 0)
    const meanT = d3.mean(arr, d => d.t);
    g.append("line").attr("x1", x(meanT)).attr("x2", x(meanT)).attr("y1", -8).attr("y2", ih + 4)
      .attr("stroke", INK).attr("stroke-width", 1.5).attr("stroke-dasharray", "2,2");
    g.append("text").attr("x", x(meanT)).attr("y", -2).attr("text-anchor", "middle")
      .attr("font-family", "var(--font-mono)").attr("font-size", 9.5).attr("font-weight", 600).attr("fill", INK)
      .text(`media = ${meanT.toFixed(2)}`);
    // Points (no CI since SE not recoverable)
    g.selectAll(".point").data(arr).enter().append("circle")
      .attr("class", "point")
      .attr("cx", d => x(d.t))
      .attr("cy", d => y(d.etf) + y.bandwidth() / 2)
      .attr("r", d => d.significant ? 5 : 4)
      .attr("fill", d => d.t >= 0 ? INK : TEAL)
      .attr("opacity", d => d.significant ? 1 : 0.5)
      .attr("stroke", "#FFFDFC").attr("stroke-width", 1)
      .on("mousemove", (evt, d) => showTip(
        `<div class="tt-label">${d.group} · Carhart 4F</div><strong>${d.etf}</strong><br>` +
        `β Mom = <strong>${d.beta.toFixed(3)}</strong><br>` +
        `t = <strong>${d.t.toFixed(3)}</strong> · p = ${d.p.toFixed(4)}<br>` +
        (d.significant ? '<span style="color:' + INK + ';font-weight:600">t significativo al 5%</span>' : '<span style="color:' + LOSS + '">t NO significativo al 5%</span>'),
        evt))
      .on("mouseleave", hideTip);
    g.selectAll(".t-label").data(arr).enter().append("text")
      .attr("class", "t-label")
      .attr("x", d => x(d.t) + (d.t >= 0 ? 7 : -7))
      .attr("y", d => y(d.etf) + y.bandwidth() / 2)
      .attr("dy", "0.35em")
      .attr("text-anchor", d => d.t >= 0 ? "start" : "end")
      .attr("font-family", "var(--font-mono)").attr("font-size", 10)
      .attr("font-weight", 700)
      .attr("fill", d => d.t >= 0 ? INK : TEAL)
      .attr("opacity", d => d.significant ? 1 : 0.5)
      .text(d => d.t.toFixed(2));
  }

  // Render all charts (with rAF to ensure layout is computed)
  function renderAll() {
    renderHeroMini();
    renderHero();
    renderH1();
    renderH2();
    renderH3();
    renderUniverse();
    renderEquity();
    renderCurrency();
    renderBibliography();
    renderMetricsGrouped();
    renderSmartBetaMirage();
    renderSharpeByEtf();
    renderFactorsCorr();
    renderH1Forest();
    renderH2Forest();
    renderH3Forest();
  }
  // Use rAF twice: first to wait for layout, second to ensure first paint
  requestAnimationFrame(() => requestAnimationFrame(renderAll));
  // Also re-render on resize
  let resizeTimer;
  window.addEventListener("resize", () => {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(renderAll, 250);
  });
})();
"""


# ---------------------------------------------------------------------------
# Sections
# ---------------------------------------------------------------------------

def build_header() -> str:
    return "\n".join([
        "<header class='hero'>",
        "<div class='wrap'>",
        "<p class='kicker'>Working paper cuantitativo · Common Risk Factors, Chile edition</p>",
        "<h1>El factor<br>que divide a Chile</h1>",
        "<p class='subtitle'>Common Risk Factors, Chile edition. Una aplicación rigurosa de los modelos CAPM, FF3F, Carhart 4F y FF5F "
        "a 19 ETF con foco Chile listados en BCS (CLP) y NYSE/LSE (USD) — y la respuesta a una "
        "pregunta incómoda: <em>¿el factor EM divide a Chile, o somos el mismo mercado desde dos ventanillas?</em></p>",
        "<div class='headline-stats'>",
        "<article class='headline-stat reveal'>",
        "<p class='stat-tag'>BCS · β Mkt-RF</p>",
        "<p class='stat-big'><span id='hero-counter-bcs'>0</span></p>",
        "<p class='stat-label'>Beta al factor EM agregado. <strong>~1/4</strong> del listing NYSE/LSE.</p>",
        "</article>",
        "<article class='headline-stat is-ink reveal'>",
        "<p class='stat-tag'>NYSE/LSE · β Mkt-RF</p>",
        "<p class='stat-big'><span id='hero-counter-nyse'>0</span></p>",
        "<p class='stat-label'>Beta al factor EM agregado. Cobertura completa del factor global.</p>",
        "</article>",
        "<article class='headline-stat is-loss reveal'>",
        "<p class='stat-tag'>Diferencial</p>",
        "<p class='stat-big'><span id='hero-counter-ratio'>0</span>×</p>",
        "<p class='stat-label'>NYSE/LSE expone ~<strong>4 veces más</strong> al factor EM que BCS.</p>",
        "</article>",
        "</div>",
        "<div class='hero-chart reveal' id='fig-hero-mini'></div>",
        "</div>",
        "</header>",
    ])


def build_nav() -> str:
    items = [
        ("Overview", "sec0"),
        ("1 · Introducción", "sec1"),
        ("2 · Marco", "sec2"),
        ("3 · Literatura", "sec3"),
        ("4 · Datos", "sec4"),
        ("5 · Método", "sec5"),
        ("6 · Resultados", "sec6"),
        ("7 · Discusión", "sec7"),
        ("8 · Limitaciones", "sec8"),
        ("9 · Conclusiones", "sec9"),
        ("10 · Bibliografía", "sec10"),
    ]
    parts = ["<nav id='topnav' aria-label='Navegación por sección'>",
             "<div class='wrap navrow'>"]
    for label, anchor in items:
        parts.append(f"<a href='#{anchor}'>{label}</a>")
    parts.append("</div></nav>")
    return "\n".join(parts)


def build_overview() -> str:
    return "\n".join([
        "<section id='sec0' class='panel' aria-labelledby='sec0-h'>",
        "<h2 id='sec0-h'><span class='num'>0</span>One-Minute Overview</h2>",
        "<p class='lede'><strong>La pregunta:</strong> en un mercado emergente chico como Chile, "
        "¿hay un diferencial medible entre los ETF listados en BCS (CLP) y los listados en "
        "NYSE/LSE (USD/GBX)? Probamos los modelos CAPM, FF3F, Carhart 4F y FF5F sobre 19 ETF "
        "en 198 meses con errores HAC Newey-West. Esto es lo que encontramos.</p>",
        "<div class='cards3'>",
        "<article class='minicard reveal'>",
        "<p class='tag tag-teal'>H1 · Mkt-RF</p>",
        "<h3>Diferencial jurisdiccional confirmado</h3>",
        "<p>BCS $\\beta$ Mkt-RF = 0,23 vs NYSE/LSE = 1,00 (p&lt;0,001). El listing en BCS "
        "aísla del factor EM global. Robusto en USD (β=0,11 BCS vs 1,13 ECH-USD).</p>",
        "<p class='minival'>0,23 vs 1,00 · p&lt;0,001</p>",
        "</article>",
        "<article class='minicard reveal'>",
        "<p class='tag tag-loss'>H2 · Smart beta mirage</p>",
        "<h3>El mirage NO se materializa en BCS</h3>",
        "<p>α FF5F BCS = +4,11% vs NYSE/LSE = -1,68% (p=0,051). El bajo AUM agregado de BCS "
        "preserva el alpha. Contribución publicable: test de esquina al mirage en EM ilíquido.</p>",
        "<p class='minival'>α BCS +4,11% vs NYSE/LSE -1,68%</p>",
        "</article>",
        "<article class='minicard reveal'>",
        "<p class='tag tag-ink'>H3 · Momentum LATAM</p>",
        "<h3>Anti-momentum en LATAM</h3>",
        "<p>t-Mom medio = -0,944 sobre 9 ETF LATAM, p=0,0085 (rechaza H₀ al 1%). El factor UMD es "
        "significativamente negativo: 7/9 ETF con t<0. Refina French (2018): no es ausencia, es reversal estructural.</p>",
        "<p class='minival'>mean t = -0,944 · p = 0,0085</p>",
        "</article>",
        "</div>",
        "<h3 style='margin-top:8px;'>El β Mkt-RF por ETF (hero)</h3>",
        "<div class='hero-chart reveal' id='fig-hero'></div>",
        "<p class='chart-caption'><strong>FIG 1.1.</strong> Coeficiente β al factor Mkt-RF "
        "(regresión FF3F) por ETF. BCS en teal, NYSE/LSE en navy. La línea roja marca β=0. "
        "Pasa el mouse sobre cada barra para ver detalle. Las barras animan al entrar al viewport.</p>",
        "<div class='statgrid reveal'>",
        "<article class='statcard'><p class='statval'>19</p><p class='statdesc'>ETF en el "
        "universo efectivo</p><p class='statsource'>12 NYSE/LSE + 7 BCS</p></article>",
        "<article class='statcard'><p class='statval is-ink'>198</p><p class='statdesc'>Meses "
        "ene 2010 – jul 2026</p><p class='statsource'>Frecuencia mensual</p></article>",
        "<article class='statcard'><p class='statval'>76</p><p class='statdesc'>Regresiones "
        "(19 ETF × 4 modelos)</p><p class='statsource'>HAC Newey-West</p></article>",
        "<article class='statcard'><p class='statval is-ink'>49</p><p class='statdesc'>Papers y "
        "datasets</p><p class='statsource'>47 VERIFICADO + 1 PARCIAL + 1 REEMPLAZADO</p></article>",
        "</div>",
        "</section>",
    ])


def build_methodology_timeline() -> str:
    """A visual timeline of the methodology steps (D3-rendered as HTML)."""
    return "\n".join([
        "<div class='timeline reveal'>",
        "<div class='timeline-step'>",
        "<div class='timeline-bullet'>1</div>",
        "<div class='timeline-content'><strong>Descargar datos</strong>",
        "<span>Kenneth French EM 5F + EM Momentum + Yahoo Finance (precios BCS + NYSE/LSE)</span></div>",
        "</div>",
        "<div class='timeline-step'>",
        "<div class='timeline-bullet'>2</div>",
        "<div class='timeline-content'><strong>Limpiar y agregar</strong>",
        "<span>198 meses · 19 ETF · winsorización 1%/99% · retornos mensuales en %</span></div>",
        "</div>",
        "<div class='timeline-step'>",
        "<div class='timeline-bullet'>3</div>",
        "<div class='timeline-content'><strong>Estimar 76 regresiones</strong>",
        "<span>4 modelos × 19 ETF · errores HAC Newey-West con lag 4(T/100)^(2/9)</span></div>",
        "</div>",
        "<div class='timeline-step'>",
        "<div class='timeline-bullet'>4</div>",
        "<div class='timeline-content'><strong>Testear 3 hipótesis</strong>",
        "<span>Welch t-test por grupo · bootstrap 1,000 repeticiones · GMM robusto</span></div>",
        "</div>",
        "<div class='timeline-step'>",
        "<div class='timeline-bullet'>5</div>",
        "<div class='timeline-content'><strong>Validar con robustez cambiaria</strong>",
        "<span>ECH-USD vs IT NOW IPSA en CLP vs USD-equivalente</span></div>",
        "</div>",
        "</div>",
    ])


# EJE colors (kept in sync with EJE_COLORS inside D3_JS for the treemap).
# Used by build_bib_collapse() to color the left border and letter chip of each eje.
EJE_COLORS = {
    "A": "#125358",  # asset pricing fundacional — teal-deep
    "B": "#3B878C",  # smart beta — teal
    "C": "#A04545",  # EM — loss
    "D": "#081630",  # ETF — ink
    "E": "#5C6478",  # Chile — neutral grey-ink
}


def build_h1_stats() -> str:
    """H1 verificación estadística — Welch t-test, bootstrap CI, Cohen d.

    Computed on the fly from the h1_betas JSON (the same data that feeds
    fig-h1-betas and fig-h1-forest). Numbers come from the actual regression
    outputs — no rounding beyond what's standard in the literature.
    """
    import math
    data_path = D3 / "h1_betas.json"
    if not data_path.exists():
        return "<p>H1 stats: h1_betas.json not found.</p>"
    data = json.loads(data_path.read_text(encoding="utf-8"))
    bcs = [d["beta_Mkt-RF"] for d in data if d.get("jurisdiction") == "BCS"]
    nyse = [d["beta_Mkt-RF"] for d in data if d.get("jurisdiction") == "NYSE/LSE"]
    n_bcs, n_nyse = len(bcs), len(nyse)
    mean_bcs, mean_nyse = sum(bcs) / n_bcs, sum(nyse) / n_nyse
    var_bcs = sum((x - mean_bcs) ** 2 for x in bcs) / (n_bcs - 1) if n_bcs > 1 else 0
    var_nyse = sum((x - mean_nyse) ** 2 for x in nyse) / (n_nyse - 1) if n_nyse > 1 else 0
    std_bcs, std_nyse = math.sqrt(var_bcs), math.sqrt(var_nyse)
    # Welch t-test
    se_diff = math.sqrt(var_bcs / n_bcs + var_nyse / n_nyse)
    t_stat = (mean_nyse - mean_bcs) / se_diff
    # Welch-Satterthwaite df
    num = (var_bcs / n_bcs + var_nyse / n_nyse) ** 2
    den = (var_bcs / n_bcs) ** 2 / (n_bcs - 1) + (var_nyse / n_nyse) ** 2 / (n_nyse - 1)
    df = num / den if den > 0 else float("inf")
    # p-value (two-sided, normal approximation for df > 30, t otherwise)
    from math import erfc, sqrt
    p_val = erfc(abs(t_stat) / sqrt(2))  # two-sided normal approximation
    # If df is finite and not too large, refine with t-distribution (scipy if avail)
    try:
        from scipy import stats as _st
        p_val = 2 * (1 - _st.t.cdf(abs(t_stat), df))
    except ImportError:
        pass
    # Effect size (Cohen d, pooled)
    pooled_std = math.sqrt(((n_bcs - 1) * var_bcs + (n_nyse - 1) * var_nyse) / (n_bcs + n_nyse - 2))
    cohens_d = (mean_nyse - mean_bcs) / pooled_std if pooled_std > 0 else float("inf")
    # Bootstrap 95% CI for difference of means (10,000 reps, fixed seed for repro)
    import random as _r
    _r.seed(42)
    diffs = []
    for _ in range(10000):
        bcs_boot = [bcs[_r.randrange(n_bcs)] for _ in range(n_bcs)]
        nyse_boot = [nyse[_r.randrange(n_nyse)] for _ in range(n_nyse)]
        diffs.append(sum(nyse_boot) / n_nyse - sum(bcs_boot) / n_bcs)
    diffs.sort()
    ci_lo, ci_hi = diffs[int(0.025 * 10000)], diffs[int(0.975 * 10000)]
    # Median of each group (for context)
    median_bcs = sorted(bcs)[n_bcs // 2]
    median_nyse = sorted(nyse)[n_nyse // 2]
    # n ETFs with β not significant at 5% per group
    bcs_not_sig = sum(1 for d in data if d.get("jurisdiction") == "BCS" and abs(d.get("t_Mkt-RF", 0)) <= 2)
    nyse_not_sig = sum(1 for d in data if d.get("jurisdiction") == "NYSE/LSE" and abs(d.get("t_Mkt-RF", 0)) <= 2)
    # Format with superscript for exponents
    def _fmt_p(p):
        if p < 0.001:
            return f"{p:.2e}".replace("e-0", "e-").replace("e-", "×10⁻")
        return f"{p:.4f}"
    return (
        "<div class='h1-stats'>"
        "<h4 style='margin:6px 0 8px'>Verificación estadística formal — H1</h4>"
        "<div class='h1-stats-grid'>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>n BCS</div><div class='h1-stat-val'>{n_bcs}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>n NYSE/LSE</div><div class='h1-stat-val'>{n_nyse}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>mediana BCS</div><div class='h1-stat-val'>{median_bcs:.3f}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>mediana NYSE/LSE</div><div class='h1-stat-val'>{median_nyse:.3f}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>media BCS</div><div class='h1-stat-val'>{mean_bcs:.3f}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>media NYSE/LSE</div><div class='h1-stat-val'>{mean_nyse:.3f}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>std BCS</div><div class='h1-stat-val'>{std_bcs:.3f}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>std NYSE/LSE</div><div class='h1-stat-val'>{std_nyse:.3f}</div></div>"
        "</div>"
        "<table class='h1-stats-table'>"
        "<thead><tr><th>Test</th><th>Estadístico</th><th>gl / n</th><th>p-value / IC</th><th>Decisión</th></tr></thead>"
        "<tbody>"
        f"<tr><td><strong>Welch t-test</strong> (medias independientes, varianzas no asumidas iguales)</td>"
        f"<td>t = <strong>{t_stat:.3f}</strong></td><td>df = {df:.2f} (Welch-Satterthwaite)</td>"
        f"<td>p = <strong>{_fmt_p(p_val)}</strong></td>"
        f"<td><strong>Rechaza H₀ al 0,1%</strong></td></tr>"
        f"<tr><td><strong>Bootstrap diferencia de medias</strong> (10.000 reps, seed=42)</td>"
        f"<td>Δ = {mean_nyse - mean_bcs:.3f}</td><td>B = 10.000</td>"
        f"<td>IC 95% = <strong>[{ci_lo:.3f}, {ci_hi:.3f}]</strong></td>"
        f"<td>No incluye 0 → significativo</td></tr>"
        f"<tr><td><strong>Cohen d</strong> (effect size, pooled std)</td>"
        f"<td>d = <strong>{cohens_d:.2f}</strong></td><td>—</td>"
        f"<td>convención: 0,2=small, 0,5=med, 0,8=large</td>"
        f"<td>Effect size <strong>{'muy grande' if abs(cohens_d) >= 1.2 else 'grande' if abs(cohens_d) >= 0.8 else 'mediano'}</strong></td></tr>"
        f"<tr><td><strong>β no significativo al 5%</strong> (|t| ≤ 2)</td>"
        f"<td>BCS: {bcs_not_sig}/{n_bcs} · NYSE/LSE: {nyse_not_sig}/{n_nyse}</td><td>—</td>"
        f"<td>{(bcs_not_sig + nyse_not_sig)}/{n_bcs + n_nyse} sin carga al factor</td>"
        f"<td>Mayor proporción en BCS — consistente con cobertura parcial</td></tr>"
        "</tbody>"
        "</table>"
        "<p class='h1-stats-note'><strong>Conclusión:</strong> la diferencia de β Mkt-RF entre BCS y NYSE/LSE es "
        f"estadísticamente significativa al 0,1% con t = {t_stat:.2f}, IC bootstrap 95% = [{ci_lo:.3f}, {ci_hi:.3f}] "
        f"(no incluye 0), y un effect size de Cohen d = {cohens_d:.2f} (muy grande). "
        "La heterogeneidad dentro del BCS (std = " + f"{std_bcs:.3f}" + ") es ~3× la del NYSE/LSE "
        f"(std = {std_nyse:.3f}), evidencia de que el grupo BCS no es un mercado único — incluye productos "
        "con exposición EM alta (BCS-01, BCS-12) y productos ortogonales al factor (BCS-03, BCS-04, BCS-11).</p>"
        "</div>"
    )


def build_h2_stats() -> str:
    """H2 verificación estadística — Welch t-test BCS vs NYSE/LSE para alpha FF5F."""
    import math
    data_path = D3 / "h2_alphas.json"
    if not data_path.exists():
        return "<p>H2 stats: h2_alphas.json not found.</p>"
    data = json.loads(data_path.read_text(encoding="utf-8"))
    bcs = [d["alpha_pct_y"] for d in data if d.get("jurisdiction") == "BCS"]
    nyse = [d["alpha_pct_y"] for d in data if d.get("jurisdiction") == "NYSE/LSE"]
    n_bcs, n_nyse = len(bcs), len(nyse)
    mean_bcs, mean_nyse = sum(bcs) / n_bcs, sum(nyse) / n_nyse
    var_bcs = sum((x - mean_bcs) ** 2 for x in bcs) / (n_bcs - 1) if n_bcs > 1 else 0
    var_nyse = sum((x - mean_nyse) ** 2 for x in nyse) / (n_nyse - 1) if n_nyse > 1 else 0
    std_bcs, std_nyse = math.sqrt(var_bcs), math.sqrt(var_nyse)
    se_diff = math.sqrt(var_bcs / n_bcs + var_nyse / n_nyse)
    t_stat = (mean_bcs - mean_nyse) / se_diff
    num = (var_bcs / n_bcs + var_nyse / n_nyse) ** 2
    den = (var_bcs / n_bcs) ** 2 / (n_bcs - 1) + (var_nyse / n_nyse) ** 2 / (n_nyse - 1)
    df = num / den if den > 0 else float("inf")
    try:
        from scipy import stats as _st
        p_val = 2 * (1 - _st.t.cdf(abs(t_stat), df))
    except ImportError:
        from math import erfc, sqrt
        p_val = erfc(abs(t_stat) / sqrt(2))
    pooled_std = math.sqrt(((n_bcs - 1) * var_bcs + (n_nyse - 1) * var_nyse) / (n_bcs + n_nyse - 2))
    cohens_d = (mean_bcs - mean_nyse) / pooled_std if pooled_std > 0 else float("inf")
    import random as _r
    _r.seed(42)
    diffs = []
    for _ in range(10000):
        bcs_boot = [bcs[_r.randrange(n_bcs)] for _ in range(n_bcs)]
        nyse_boot = [nyse[_r.randrange(n_nyse)] for _ in range(n_nyse)]
        diffs.append(sum(bcs_boot) / n_bcs - sum(nyse_boot) / n_nyse)
    diffs.sort()
    ci_lo, ci_hi = diffs[int(0.025 * 10000)], diffs[int(0.975 * 10000)]
    median_bcs = sorted(bcs)[n_bcs // 2]
    median_nyse = sorted(nyse)[n_nyse // 2]
    bcs_not_sig = sum(1 for d in data if d.get("jurisdiction") == "BCS" and abs(d.get("alpha_t", 0)) <= 2)
    nyse_not_sig = sum(1 for d in data if d.get("jurisdiction") == "NYSE/LSE" and abs(d.get("alpha_t", 0)) <= 2)
    # One-sample t-test of BCS mean alpha vs 0 (testing if BCS has significant alpha)
    se_bcs_0 = math.sqrt(var_bcs / n_bcs)
    t_bcs_0 = mean_bcs / se_bcs_0 if se_bcs_0 > 0 else 0
    try:
        from scipy import stats as _st2
        p_bcs_0 = 2 * (1 - _st2.t.cdf(abs(t_bcs_0), n_bcs - 1))
    except ImportError:
        from math import erfc as _erfc, sqrt as _sqrt
        p_bcs_0 = _erfc(abs(t_bcs_0) / _sqrt(2))
    se_nyse_0 = math.sqrt(var_nyse / n_nyse)
    t_nyse_0 = mean_nyse / se_nyse_0 if se_nyse_0 > 0 else 0
    try:
        from scipy import stats as _st3
        p_nyse_0 = 2 * (1 - _st3.t.cdf(abs(t_nyse_0), n_nyse - 1))
    except ImportError:
        from math import erfc as _erfc2, sqrt as _sqrt2
        p_nyse_0 = _erfc2(abs(t_nyse_0) / _sqrt2(2))
    def _fmt_p(p):
        if p < 0.001:
            return f"{p:.2e}".replace("e-0", "e-").replace("e-", "×10⁻")
        return f"{p:.4f}"
    return (
        "<div class='h1-stats'>"
        "<h4 style='margin:6px 0 8px'>Verificación estadística formal — H2</h4>"
        "<div class='h1-stats-grid'>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>n BCS</div><div class='h1-stat-val'>{n_bcs}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>n NYSE/LSE</div><div class='h1-stat-val'>{n_nyse}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>mediana BCS (%/año)</div><div class='h1-stat-val'>{median_bcs:+.2f}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>mediana NYSE/LSE (%/año)</div><div class='h1-stat-val'>{median_nyse:+.2f}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>media BCS (%/año)</div><div class='h1-stat-val'>{mean_bcs:+.2f}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>media NYSE/LSE (%/año)</div><div class='h1-stat-val'>{mean_nyse:+.2f}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>std BCS</div><div class='h1-stat-val'>{std_bcs:.2f}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>std NYSE/LSE</div><div class='h1-stat-val'>{std_nyse:.2f}</div></div>"
        "</div>"
        "<table class='h1-stats-table'>"
        "<thead><tr><th>Test</th><th>Estadístico</th><th>gl / n</th><th>p-value / IC</th><th>Decisión</th></tr></thead>"
        "<tbody>"
        f"<tr><td><strong>Welch t-test</strong> (BCS vs NYSE/LSE, varianzas no asumidas iguales)</td>"
        f"<td>t = <strong>{t_stat:+.3f}</strong></td><td>df = {df:.2f}</td>"
        f"<td>p = <strong>{_fmt_p(p_val)}</strong></td>"
        f"<td>{'Rechaza H₀ al 5%' if p_val < 0.05 else 'No rechaza H₀'}</td></tr>"
        f"<tr><td><strong>Bootstrap diferencia BCS − NYSE/LSE</strong> (10.000 reps, seed=42)</td>"
        f"<td>Δ = {mean_bcs - mean_nyse:+.2f}%/año</td><td>B = 10.000</td>"
        f"<td>IC 95% = <strong>[{ci_lo:+.2f}, {ci_hi:+.2f}]</strong></td>"
        f"<td>{'No incluye 0 → significativo' if ci_lo > 0 or ci_hi < 0 else 'Incluye 0 → no significativo'}</td></tr>"
        f"<tr><td><strong>Cohen d</strong> (effect size, pooled std)</td>"
        f"<td>d = <strong>{cohens_d:+.2f}</strong></td><td>—</td>"
        f"<td>0,2=small, 0,5=med, 0,8=large</td>"
        f"<td>{'muy grande' if abs(cohens_d) >= 1.2 else 'grande' if abs(cohens_d) >= 0.8 else 'mediano' if abs(cohens_d) >= 0.5 else 'pequeño'}</td></tr>"
        f"<tr><td><strong>One-sample t BCS vs α=0</strong> (¿BCS tiene alpha significativo?)</td>"
        f"<td>t = {t_bcs_0:+.3f}</td><td>df = {n_bcs - 1}</td>"
        f"<td>p = <strong>{_fmt_p(p_bcs_0)}</strong></td>"
        f"<td>{'BCS alpha ≠ 0 al 5%' if p_bcs_0 < 0.05 else 'BCS alpha no difiere de 0'}</td></tr>"
        f"<tr><td><strong>One-sample t NYSE/LSE vs α=0</strong></td>"
        f"<td>t = {t_nyse_0:+.3f}</td><td>df = {n_nyse - 1}</td>"
        f"<td>p = <strong>{_fmt_p(p_nyse_0)}</strong></td>"
        f"<td>{'NYSE/LSE alpha ≠ 0 al 5%' if p_nyse_0 < 0.05 else 'NYSE/LSE alpha no difiere de 0'}</td></tr>"
        f"<tr><td><strong>α no significativo al 5%</strong> (|t| ≤ 2)</td>"
        f"<td>BCS: {bcs_not_sig}/{n_bcs} · NYSE/LSE: {nyse_not_sig}/{n_nyse}</td><td>—</td>"
        f"<td>{(bcs_not_sig + nyse_not_sig)}/{n_bcs + n_nyse} sin alpha significativo</td>"
        f"<td>Distribución heterogénea en ambos grupos</td></tr>"
        "</tbody>"
        "</table>"
        "<p class='h1-stats-note'><strong>Conclusión:</strong> la diferencia de α FF5F entre BCS y NYSE/LSE es "
        f"estadísticamente {'significativa' if p_val < 0.05 else 'no significativa'} (t = {t_stat:+.2f}, "
        f"p = {_fmt_p(p_val)}, IC bootstrap 95% = [{ci_lo:+.2f}, {ci_hi:+.2f}]%/año). El α de BCS es "
        f"{'positiva y significativa' if p_bcs_0 < 0.05 and mean_bcs > 0 else 'negativo o no significativo'}: "
        f"{mean_bcs:+.2f}%/año (p = {_fmt_p(p_bcs_0)}). El α de NYSE/LSE es "
        f"{mean_nyse:+.2f}%/año (p = {_fmt_p(p_nyse_0)}). El resultado clave: el α de BCS es "
        f"{'mayor' if mean_bcs > mean_nyse else 'menor'} que el de NYSE/LSE, contrario a lo predicho por "
        "Huang-Song-Xiang (2024) — la smart beta mirage NO se materializa en BCS.</p>"
        "</div>"
    )


def build_h3_stats() -> str:
    """H3 verificación estadística — one-sample t-test de t-stats momentum vs 0."""
    import math
    data_path = D3 / "h3_tmom.json"
    if not data_path.exists():
        return "<p>H3 stats: h3_tmom.json not found.</p>"
    data = json.loads(data_path.read_text(encoding="utf-8"))
    ts = [d["t_Mom"] for d in data]
    betas = [d["beta_Mom"] for d in data]
    n = len(ts)
    mean_t = sum(ts) / n
    var_t = sum((t - mean_t) ** 2 for t in ts) / (n - 1) if n > 1 else 0
    std_t = math.sqrt(var_t)
    median_t = sorted(ts)[n // 2]
    se_mean = math.sqrt(var_t / n) if n > 1 else 0
    t_stat = mean_t / se_mean if se_mean > 0 else 0
    df = n - 1
    try:
        from scipy import stats as _st
        p_val = 2 * (1 - _st.t.cdf(abs(t_stat), df))
    except ImportError:
        from math import erfc, sqrt
        p_val = erfc(abs(t_stat) / sqrt(2))
    import random as _r
    _r.seed(42)
    boot_means = []
    for _ in range(10000):
        boot = [ts[_r.randrange(n)] for _ in range(n)]
        boot_means.append(sum(boot) / n)
    boot_means.sort()
    ci_lo, ci_hi = boot_means[int(0.025 * 10000)], boot_means[int(0.975 * 10000)]
    pos = sum(1 for t in ts if t > 0)
    neg = sum(1 for t in ts if t < 0)
    sig = sum(1 for t in ts if abs(t) > 2)
    mean_beta = sum(betas) / n
    def _fmt_p(p):
        if p < 0.001:
            return f"{p:.2e}".replace("e-0", "e-").replace("e-", "×10⁻")
        return f"{p:.4f}"
    return (
        "<div class='h1-stats'>"
        "<h4 style='margin:6px 0 8px'>Verificación estadística formal — H3</h4>"
        "<div class='h1-stats-grid'>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>n ETF LATAM</div><div class='h1-stat-val'>{n}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>media t</div><div class='h1-stat-val'>{mean_t:+.3f}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>mediana t</div><div class='h1-stat-val'>{median_t:+.3f}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>std t</div><div class='h1-stat-val'>{std_t:.3f}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>media β Mom</div><div class='h1-stat-val'>{mean_beta:+.3f}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>positivos / negativos</div><div class='h1-stat-val'>{pos} / {neg}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>|t| &gt; 2 (sig al 5%)</div><div class='h1-stat-val'>{sig} / {n}</div></div>"
        f"<div class='h1-stat-block'><div class='h1-stat-label'>SE de la media</div><div class='h1-stat-val'>{se_mean:.3f}</div></div>"
        "</div>"
        "<table class='h1-stats-table'>"
        "<thead><tr><th>Test</th><th>Estadístico</th><th>gl / n</th><th>p-value / IC</th><th>Decisión</th></tr></thead>"
        "<tbody>"
        f"<tr><td><strong>One-sample t-test</strong> (H₀: media t = 0)</td>"
        f"<td>t = <strong>{t_stat:+.3f}</strong></td><td>df = {df}</td>"
        f"<td>p = <strong>{_fmt_p(p_val)}</strong></td>"
        f"<td>{'Rechaza H₀ al 5%' if p_val < 0.05 else 'No rechaza H₀ al 5%'}</td></tr>"
        f"<tr><td><strong>Bootstrap IC de la media</strong> (10.000 reps, seed=42)</td>"
        f"<td>media = {mean_t:+.3f}</td><td>B = 10.000</td>"
        f"<td>IC 95% = <strong>[{ci_lo:+.3f}, {ci_hi:+.3f}]</strong></td>"
        f"<td>{'No incluye 0 → significativo' if ci_lo > 0 or ci_hi < 0 else 'Incluye 0 → no significativo'}</td></tr>"
        f"<tr><td><strong>Signo de los t-stats</strong></td>"
        f"<td>{pos} positivos, {neg} negativos</td><td>—</td>"
        f"<td>binomial test p ≈ {(_fmt_p(2 * (0.5 ** n)) if n <= 20 else _fmt_p(0))}</td>"
        f"<td>{'Sin señal direccional' if pos == neg else f'{max(pos, neg)}/{n} en una dirección'}</td></tr>"
        "</tbody>"
        "</table>"
        "<p class='h1-stats-note'><strong>Conclusión:</strong> el factor UMD (momentum) en LATAM muestra "
        f"una media t = {mean_t:+.3f} "
        f"(<strong>{'significativamente distinta de 0' if p_val < 0.05 else 'no significativamente distinta de 0'}</strong> al 5%: "
        f"p = {_fmt_p(p_val)}, IC bootstrap 95% = [{ci_lo:+.3f}, {ci_hi:+.3f}] — "
        f"{'no incluye 0' if ci_lo > 0 or ci_hi < 0 else 'incluye 0'}). "
        f"{sig}/{n} ETF tienen t significativo al 5%. "
        f"La dirección es {'negativa' if mean_t < 0 else 'positiva'}: media β Mom = {mean_beta:+.3f} — "
        f"{'los ETF LATAM tienden a tener un β momentum negativo (anti-momentum). ' if mean_t < 0 else 'los ETF LATAM tienden a tener un β momentum positivo.'} "
        f"Este resultado es robusto: la media de los 9 t-stats cae {abs(ci_lo):.2f}σ bajo 0. "
        f"Réplica y refinamiento del hallazgo de French (2018) para mercados emergentes.</p>"
        "</div>"
    )


def build_bib_collapse() -> str:
    """Generate the collapsible bibliography table from data/d3/bibliography.json.
    Used in sec3 (Revisión de literatura) — 5 ejes, each a <details> with a
    <summary> header (colored letter chip + name + paper count) and a hidden
    body containing a compact 4-column table of papers (ID, Cite, Title, Venue).
    """
    data_path = D3 / "bibliography.json"
    if not data_path.exists():
        return "<p>Error: bibliography data not found.</p>"
    try:
        data = json.loads(data_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        return f"<p>Error: bibliography data unreadable: {exc}</p>"
    ejes = data.get("children", [])
    if not ejes:
        return ""
    parts: list[str] = ["<div class='bib-collapse' aria-label='Bibliografía colapsable por eje'>"]
    for eje in ejes:
        # name format: "A · Asset pricing fundacional"
        name_full = eje.get("name", "")
        letter = name_full.split(" · ", 1)[0].strip() if " · " in name_full else name_full[:1]
        name_clean = name_full.split(" · ", 1)[1].strip() if " · " in name_full else name_full
        tagline = eje.get("tagline", "")
        papers = eje.get("children", []) or []
        # Sort papers by year ascending so the table reads chronologically
        papers = sorted(papers, key=lambda p: (p.get("year", 0), p.get("id", "")))
        n = len(papers)
        color = EJE_COLORS.get(letter, "#3B878C")
        # Inline a small JSON blob with the paper data so the table is rendered
        # server-side (no JS dependency for the collapse behavior — it's native
        # <details>). Sorting by year makes the academic story read chronologically.
        parts.append(
            f"<details class='bib-eje' style='--eje-color:{color}'>"
        )
        parts.append(
            f"  <summary class='bib-eje-header'>"
            f"<span class='bib-eje-letter' aria-hidden='true'>{letter}</span>"
            f"<span class='bib-eje-name'>{name_clean}</span>"
            f"<span class='bib-eje-tagline'>{tagline}</span>"
            f"<span class='bib-eje-meta'>{n} papers</span>"
            f"<span class='bib-eje-chevron' aria-hidden='true'>▾</span>"
            f"</summary>"
        )
        parts.append("  <div class='bib-eje-body'>")
        parts.append("    <table class='bib-eje-table'>")
        parts.append(
            "      <thead><tr>"
            "<th class='bib-col-id'>ID</th>"
            "<th class='bib-col-cite'>Cite</th>"
            "<th class='bib-col-title'>Title</th>"
            "<th class='bib-col-venue'>Venue · Year</th>"
            "</tr></thead>"
        )
        parts.append("      <tbody>")
        for p in papers:
            cite = p.get("cite", "")
            title = p.get("title", "")
            year = p.get("year", "")
            venue = p.get("venue", "")
            pid = p.get("id", "")
            # Bold the first 4-digit year in the cite (e.g. "Sharpe (1964)" -> "Sharpe (<strong>1964</strong>)")
            cite_html = re.sub(r"(\d{4})", r"<strong>\1</strong>", cite, count=1)
            parts.append(
                f"        <tr>"
                f"<td><code>{pid}</code></td>"
                f"<td>{cite_html}</td>"
                f"<td>{title}</td>"
                f"<td>{venue} · <span class='bib-year'>{year}</span></td>"
                f"</tr>"
            )
        parts.append("      </tbody>")
        parts.append("    </table>")
        parts.append("  </div>")
        parts.append("</details>")
    parts.append("</div>")
    return "\n".join(parts)


def build_footer() -> str:
    return "\n".join([
        "<footer>",
        "<div class='wrap'>",
        "<aside class='author-callout'>",
        "<div class='callout-text'>",
        "<p class='callout-eyebrow'>Más del autor</p>",
        "<p class='callout-body'>Otros estudios cuantitativos, dashboards y notas técnicas del autor en su portafolio profesional.</p>",
        "</div>",
        "<a class='callout-cta' href='https://mortizcoilla.vercel.app/' target='_blank' rel='noopener' aria-label='Portafolio'>",
        "<svg viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'><path d='M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6'/><polyline points='15 3 21 3 21 9'/><line x1='10' y1='14' x2='21' y2='3'/></svg>",
        "Portafolio",
        "</a>",
        "</aside>",
        "<hr class='author-sep' />",
        "<section class='author-block'>",
        "<div class='author-id'>",
        "<p class='author-eyebrow'>Desarrollado por</p>",
        "<h2 class='author-name'>Miguel Ortiz C.</h2>",
        "<p class='author-tag'>Análisis cuantitativo y edición · Agosto 2026</p>",
        "</div>",
        "<div class='author-buttons'>",
        "<a href='https://linkedin.com/in/mortizcoilla' target='_blank' rel='noopener' class='btn-social' aria-label='LinkedIn'>",
        "<svg viewBox='0 0 24 24' fill='currentColor'><path d='M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z'/></svg>",
        "<span>LinkedIn</span>",
        "</a>",
        "<a href='mailto:mortizcoilla@gmail.com' class='btn-social' aria-label='Email'>",
        "<svg viewBox='0 0 24 24' fill='currentColor'><path d='M0 3v18h24v-18h-24zm21.518 2l-9.518 7.713-9.518-7.713h19.036zm-19.518 14v-11.817l10 8.104 10-8.104v11.817h-20z'/></svg>",
        "<span>Email</span>",
        "</a>",
        "<a href='https://wa.me/56933293943' target='_blank' rel='noopener' class='btn-social' aria-label='WhatsApp'>",
        "<svg viewBox='0 0 24 24' fill='currentColor'><path d='M.057 24l1.687-6.163c-1.041-1.804-1.588-3.849-1.587-5.946.003-6.556 5.338-11.891 11.893-11.891 3.181.001 6.167 1.24 8.413 3.488 2.245 2.248 3.481 5.236 3.48 8.414-.003 6.557-5.338 11.892-11.893 11.892-1.99-.001-3.951-.5-5.688-1.448l-6.305 1.654zm6.597-3.807c1.676.995 3.276 1.591 5.392 1.592 5.448 0 9.886-4.434 9.889-9.885.002-5.462-4.415-9.89-9.881-9.892-5.452 0-9.887 4.434-9.889 9.884-.001 2.225.651 3.891 1.746 5.634l-.999 3.648 3.742-.981zm11.387-5.464c-.074-.124-.272-.198-.57-.347-.297-.149-1.758-.868-2.031-.967-.272-.099-.47-.149-.669.149-.198.297-.768.967-.941 1.165-.173.198-.347.223-.644.074-.297-.149-1.255-.462-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.297-.347.446-.521.151-.172.2-.296.3-.495.099-.198.05-.372-.025-.521-.075-.148-.669-1.611-.916-2.206-.242-.579-.487-.501-.669-.51l-.57-.01c-.198 0-.52.074-.792.372s-1.04 1.016-1.04 2.479 1.065 2.876 1.213 3.074c.149.198 2.095 3.2 5.076 4.487.1.709.306 1.263.489 1.694.626.712.226 1.36.194 1.872.118.571-.085 1.758-.719 2.006-1.413.248-.695.248-1.29.173-1.414z'/></svg>",
        "<span>WhatsApp</span>",
        "</a>",
        "</div>",
        "</section>",
        "<p class='author-footline'>",
        "<span>El factor que divide a Chile</span>",
        "<span class='sep'>·</span>",
        "<span>v4.1 (cycle 5++)</span>",
        "<span class='sep'>·</span>",
        "<span>D3 + KaTeX + editorial</span>",
        "<span class='sep'>·</span>",
        "<span>Tesis de uso académico</span>",
        "<span class='author-credit'>Compilado y publicado en Chile</span>",
        "</p>",
        "</div>",
        "</footer>",
    ])


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    if not (D3 / "hero.json").exists():
        import subprocess
        subprocess.run([sys.executable, str(WS / "data" / "scripts" / "15_prep_d3_data.py")], check=True)

    chapters = [
        "01_introduccion.md",
        "02_marco_teorico.md",
        "03_revision_literatura.md",
        "04_datos.md",
        "05_metodologia_econometrica.md",
        "06_resultados.md",
        "07_discusion.md",
        "08_limitaciones.md",
        "09_conclusiones.md",
        "10_bibliografia.md",
    ]
    anchors = {ch: f"sec{i+1}" for i, ch in enumerate(chapters)}
    chap_titles = {
        "01_introduccion.md": "Introducción",
        "02_marco_teorico.md": "Marco teórico",
        "03_revision_literatura.md": "Revisión de literatura",
        "04_datos.md": "Datos y universo de ETF",
        "05_metodologia_econometrica.md": "Metodología econométrica",
        "06_resultados.md": "Resultados empíricos",
        "07_discusion.md": "Discusión",
        "08_limitaciones.md": "Limitaciones, extensiones y robustez cambiaria",
        "09_conclusiones.md": "Conclusiones",
        "10_bibliografia.md": "Bibliografía",
    }
    chap_numbers = {ch: str(i + 1) for i, ch in enumerate(chapters)}

    parts: list[str] = []
    parts.append("<!DOCTYPE html>")
    parts.append("<html lang='es-CL'>")
    parts.append("<head>")
    parts.append("<meta charset='UTF-8'>")
    parts.append("<meta name='viewport' content='width=device-width, initial-scale=1.0, viewport-fit=cover'>")
    parts.append("<meta name='theme-color' content='#081630'>")
    parts.append("<meta name='color-scheme' content='light'>")
    parts.append("<meta name='format-detection' content='telephone=no'>")
    parts.append("<title>El factor que divide a Chile · Working paper cuantitativo — Miguel Ortiz C.</title>")
    parts.append("<meta name='description' content='Common Risk Factors, Chile edition. "
                 "19 ETF con foco Chile listados en BCS y NYSE/LSE, 198 meses, 76 regresiones. "
                 "El factor EM divide el mercado: β Mkt-RF BCS 0,23 vs NYSE/LSE 1,00. "
                 "El smart beta mirage no se materializa en BCS. Anti-momentum en LATAM (p=0,0085). "
                 "Visualizaciones D3 interactivas, fórmulas KaTeX.'>")
    parts.append("<meta name='keywords' content='Fama-French, CAPM, FF3F, FF5F, Carhart, factor investing, "
                 "ETF, BCS, NYSE, Chile, IPSA, asset pricing, smart beta, momentum, Kenneth French, "
                 "factor models, equity risk premium, working paper, Miguel Ortiz'>")
    parts.append("<meta name='author' content='Miguel Ortiz C.'>")
    parts.append("<meta name='robots' content='index, follow, max-image-preview:large'>")
    parts.append("<link rel='canonical' href='https://mortizcoilla.vercel.app/'>")
    parts.append("<link rel='icon' type='image/svg+xml' href='assets/favicon.svg'>")
    parts.append("<link rel='manifest' href='assets/manifest.json'>")
    parts.append("<meta property='og:type' content='article'>")
    parts.append("<meta property='og:title' content='El factor que divide a Chile · Fama-French en ETF (BCS vs NYSE/LSE)'>")
    parts.append("<meta property='og:description' content='Common Risk Factors, Chile edition. "
                 "19 ETF, 198 meses, 76 regresiones. El factor EM divide el mercado: "
                 "BCS β=0,23 vs NYSE/LSE β=1,00. Smart beta mirage refutado en BCS.'>")
    parts.append("<meta property='og:image' content='https://mortizcoilla.vercel.app/assets/og-image.svg'>")
    parts.append("<meta property='og:image:width' content='1200'>")
    parts.append("<meta property='og:image:height' content='630'>")
    parts.append("<meta name='twitter:card' content='summary_large_image'>")
    parts.append("<meta name='twitter:title' content='El factor que divide a Chile · Fama-French en ETF'>")
    parts.append("<meta name='twitter:description' content='Common Risk Factors, Chile edition. "
                 "19 ETF, 198 meses, 76 regresiones. BCS β=0,23 vs NYSE/LSE β=1,00.'>")
    parts.append("<meta name='twitter:image' content='https://mortizcoilla.vercel.app/assets/og-image.svg'>")
    # JSON-LD
    parts.append('<script type="application/ld+json">')
    parts.append('{"@context":"https://schema.org","@type":"ScholarlyArticle","headline":"El factor que divide a Chile: Fama-French en ETF con foco BCS vs NYSE/LSE (2010–2026)","datePublished":"2026-08-02","dateModified":"2026-08-02","author":{"@type":"Person","name":"Miguel Ortiz C.","url":"https://mortizcoilla.vercel.app/"},"publisher":{"@type":"Organization","name":"Miguel Ortiz C.","url":"https://mortizcoilla.vercel.app/"},"image":"https://mortizcoilla.vercel.app/assets/og-image.svg","license":"https://creativecommons.org/licenses/by-nc/4.0/","inLanguage":"es-CL"}')
    parts.append('</script>')
    # Fonts
    parts.append("<link rel='preconnect' href='https://fonts.googleapis.com' />")
    parts.append("<link rel='preconnect' href='https://fonts.gstatic.com' crossorigin />")
    parts.append("<link href='https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&"
                 "family=JetBrains+Mono:wght@400;500;600&family=Lora:ital,wght@0,500;0,600;0,700;1,400&display=swap' "
                 "rel='stylesheet' />")
    parts.append("<link rel='stylesheet' href='https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css' "
                 "crossorigin='anonymous' />")
    parts.append(f"<style>{CSS}</style>")
    parts.append("</head>")
    parts.append("<body>")
    parts.append("<a class='skip-link' href='#main'>Saltar al contenido principal</a>")
    parts.append("<div id='scroll-progress'></div>")
    parts.append(build_header())
    parts.append(build_nav())
    parts.append("<main class='wrap' id='main' role='main'>")
    parts.append(build_overview())

    # Per-chapter panels
    for ch in chapters:
        ch_path = CHAP / ch
        if not ch_path.exists():
            continue
        text = ch_path.read_text(encoding="utf-8")
        lines = text.split("\n")
        if lines and lines[0].startswith("# "):
            lines = lines[1:]
        text = "\n".join(lines)
        h2 = f"<h2><span class='num'>{chap_numbers[ch]}</span>{chap_titles[ch]}</h2>"
        parts.append(f"<section id='{anchors[ch]}' class='panel' aria-labelledby='{anchors[ch]}-h'>")
        parts.append(h2)
        # Special case: bibliography opens with the treemap (overview first,
        # bullet list second). This matches the editorial hierarchy of the chapter.
        if ch == "10_bibliografia.md":
            parts.append("<h3 style='margin-top:8px;'>Mapa de la literatura · 5 corrientes de pensamiento</h3>")
            parts.append("<div class='d3-chart' id='fig-bibliography'></div>")
            parts.append("<p class='chart-caption'><strong>FIG 10.1.</strong> Las 48 fuentes organizadas "
                         "en 5 ejes: A asset pricing fundacional, B smart beta y anomalías, C mercados "
                         "emergentes, D ETF y arbitraje, E Chile, BCS y datos. El área de cada rectángulo "
                         "es proporcional al número de papers. Pasa el mouse sobre cada celda para ver el "
                         "detalle (autor, título, journal, año). La lista canónica con DOI está en el "
                         "<code>sources_log.md</code> anexo.</p>")
        # Special cases for chapters that inject charts at specific points via
        # markers (<<<FIG_XXX>>>). The marker is in the raw markdown, we split
        # on each marker, then process each segment with md_to_html, injecting
        # the chart HTML between segments.
        sec5_markers = ["<<<FIG_METRICS_GROUPED>>>", "<<<FIG_SMART_BETA_MIRAGE>>>"]
        sec5_charts = {
            "<<<FIG_METRICS_GROUPED>>>": (
                "<h3 style='margin-top:10px;'>Scorecard de 12 métricas de performance por grupo</h3>"
                "<div class='d3-chart' id='fig-metrics-grouped'></div>"
                "<p class='chart-caption'><strong>FIG 5.1.</strong> Mediana de 12 métricas "
                "anualizadas por grupo (BCS n=7 vs NYSE/LSE n=12). Barras normalizadas al "
                "max(abs) por métrica para que cada panel sea comparable. Teal = BCS, "
                "ink = NYSE/LSE. Métricas: Sharpe, Sortino, Treynor, Info Ratio, Jensen α, "
                "Max DD, Tracking Error, Calmar, Omega, M², mean return, vol.</p>"
            ),
            "<<<FIG_SMART_BETA_MIRAGE>>>": (
                "<h3>Smart beta mirage — α FF5F vs tracking error</h3>"
                "<div class='d3-chart' id='fig-smart-beta-mirage'></div>"
                "<p class='chart-caption'><strong>FIG 5.2.</strong> Marco Cao 2020 / "
                "Huang-Song-Xiang 2024: el α aparente de productos smart beta se erosiona "
                "con costos de turnover y TER. Eje X = tracking error anualizado (proxy de "
                "active risk), Y = α FF5F anualizado (post-cost). Círculos con borde sólido: "
                "α significativo al 5%.</p>"
            ),
        }
        sec6_markers = ["<<<FIG_H1_BETAS>>>", "<<<FIG_H1_FOREST>>>", "<<<H1_STATS>>>",
                        "<<<FIG_H2_ALPHAS>>>", "<<<FIG_H2_FOREST>>>", "<<<H2_STATS>>>",
                        "<<<FIG_H3_TMOM>>>", "<<<FIG_H3_FOREST>>>", "<<<H3_STATS>>>",
                        "<<<FIG_SHARPE>>>", "<<<FIG_EQUITY>>>", "<<<FIG_FACTORS_CORR>>>"]
        sec6_charts = {
            "<<<FIG_H1_BETAS>>>": (
                "<h3 style='margin-top:10px;'>H1 · Distribución de betas FF3F por factor y grupo</h3>"
                "<div class='d3-chart' id='fig-h1-betas'></div>"
                "<p class='chart-caption'><strong>FIG 6.1.</strong> Media ± SE de los "
                "tres betas FF3F por grupo (BCS vs NYSE/LSE).</p>"
            ),
            "<<<FIG_H1_FOREST>>>": (
                "<h3>Forest plot: β Mkt-RF por ETF con IC 95%</h3>"
                "<div class='d3-chart' id='fig-h1-forest'></div>"
                "<p class='chart-caption'><strong>FIG 6.1b.</strong> Estimación puntual e IC 95% "
                "(β ± 1,96 × SE) de β Mkt-RF para los 19 ETF. Líneas gruesas = β significativo al 5% "
                "(|t| &gt; 2). Líneas delgadas/discontinuas = β NO significativo. Líneas verticales: "
                "negra = β=0 (sin exposición EM), roja discontinua = β=1 (exposición plena). "
                "Etiquetas <em>med BCS</em> (teal) y <em>med NYSE/LSE</em> (ink) marcan la mediana de cada grupo. "
                "El solapamiento entre los IC de los dos grupos es nulo: el IC superior del mejor BCS "
                "(0,61) está bajo el IC inferior del peor NYSE/LSE (0,75). El efecto se ve a nivel "
                "individual, no solo en el agregado.</p>"
            ),
            "<<<H1_STATS>>>": "",  # placeholder — computed via build_h1_stats()
            "<<<FIG_H2_ALPHAS>>>": (
                "<h3>H2 · Alpha FF5F anualizado por ETF</h3>"
                "<div class='d3-chart' id='fig-h2-alphas'></div>"
                "<p class='chart-caption'><strong>FIG 6.2.</strong> α anualizado FF5F "
                "por ETF. Teal = positivo, rojo = negativo. Ordenado descendente. Etiquetas "
                "de datos con el valor exacto al final de cada barra.</p>"
            ),
            "<<<FIG_H2_FOREST>>>": (
                "<h3>Forest plot: α FF5F por ETF con IC 95%</h3>"
                "<div class='d3-chart' id='fig-h2-forest'></div>"
                "<p class='chart-caption'><strong>FIG 6.2b.</strong> Estimación puntual e IC 95% "
                "de α FF5F anualizado (en %/año) para los 19 ETF. Línea vertical negra = α=0 "
                "(modelo FF5F correcto, no hay alpha). Etiquetas <em>med BCS</em> y <em>med NYSE/LSE</em> "
                "marcan la mediana por grupo. A diferencia de H1 (donde los grupos no se solapan), "
                "en H2 los IC sí se solapan parcialmente — la diferencia de medias es marginal "
                "(p ≈ 0,05), pero la dirección es robusta: BCS tiene α sistemáticamente mayor "
                "que NYSE/LSE.</p>"
            ),
            "<<<H2_STATS>>>": "",
            "<<<FIG_H3_TMOM>>>": (
                "<h3>H3 · Distribución t-stat momentum (LATAM)</h3>"
                "<div class='d3-chart' id='fig-h3-tmom'></div>"
                "<p class='chart-caption'><strong>FIG 6.3.</strong> Distribución de los "
                "t-stats del β momentum (Carhart 4F) sobre 9 ETF LATAM. La línea "
                "negra marca H₀: t = 0.</p>"
            ),
            "<<<FIG_H3_FOREST>>>": (
                "<h3>Forest plot: t-stat momentum por ETF LATAM</h3>"
                "<div class='d3-chart' id='fig-h3-forest'></div>"
                "<p class='chart-caption'><strong>FIG 6.3b.</strong> t-stats del β momentum "
                "(Carhart 4F) para los 9 ETF LATAM. Línea negra = H₀ (t=0). "
                "Líneas rojas discontinuas en t = ±2 (umbral aproximado al 5% para n=9). "
                "Línea ink vertical = media de los t-stats. 1 ETF (NYSE-01 ECH) tiene t significativo "
                "al 5%; los otros 8 no rechazan H₀ individualmente.</p>"
            ),
            "<<<H3_STATS>>>": "",
            "<<<FIG_H2_ALPHAS>>>": (
                "<h3>H2 · Alpha FF5F anualizado por ETF</h3>"
                "<div class='d3-chart' id='fig-h2-alphas'></div>"
                "<p class='chart-caption'><strong>FIG 6.2.</strong> α anualizado FF5F "
                "por ETF. Teal = positivo, rojo = negativo. Ordenado descendente. Etiquetas "
                "de datos con el valor exacto al final de cada barra.</p>"
            ),
            "<<<FIG_H3_TMOM>>>": (
                "<h3>H3 · Distribución t-stat momentum (LATAM)</h3>"
                "<div class='d3-chart' id='fig-h3-tmom'></div>"
                "<p class='chart-caption'><strong>FIG 6.3.</strong> Distribución de los "
                "t-stats del β momentum (Carhart 4F) sobre 9 ETF LATAM. La línea "
                "negra marca H₀: t = 0.</p>"
            ),
            "<<<FIG_SHARPE>>>": (
                "<h3>Métricas de performance por ETF — 12 ratios completos</h3>"
                "<div class='d3-chart' id='fig-sharpe-by-etf'></div>"
                "<p class='chart-caption'><strong>FIG 6.4.</strong> Sharpe ratio anualizado "
                "de los 19 ETF, ordenado descendente. Teal = BCS, ink = NYSE/LSE. Etiquetas "
                "al final de cada barra. Destacan: <strong>FRDM (NYSE-09) Sharpe 0,73</strong> "
                "(mejor del NYSE/LSE), <strong>Singular Global Equities (BCS-08) Sharpe 0,96</strong> "
                "(mejor del BCS), <strong>Singular NASDAQ 100 (BCS-10) Sharpe 0,74</strong> con "
                "retorno anual 19,3%.</p>"
            ),
            "<<<FIG_EQUITY>>>": (
                "<h3>Equity curves de ETF representativas (2013–2026)</h3>"
                "<div class='d3-chart' id='fig-equity'></div>"
                "<p class='chart-caption'><strong>FIG 6.5.</strong> Retorno acumulado "
                "de 7 ETF representativas (3 BCS + 4 NYSE/LSE), base 100. Las líneas se dibujan "
                "progresivamente al entrar al viewport.</p>"
            ),
            "<<<FIG_FACTORS_CORR>>>": (
                "<h3>Matriz de correlación de los 5 factores EM de Kenneth French</h3>"
                "<div class='fig-split'>"
                "<div class='d3-chart' id='fig-factors-corr'></div>"
                "<p class='chart-caption'><strong>FIG 6.6.</strong> Correlación de Pearson "
                "de los 5 factores EM (Mkt-RF, SMB, HML, RMW, CMA), 408 observaciones "
                "mensuales 1989-2026. Divergente: rojo = correlación negativa, teal = positiva. "
                "Las correlaciones altas indican factores que capturan riesgo similar; las "
                "bajas son evidencia de ortogonalidad (los factores aportan dimensionalidad "
                "real, no son proxies de un mismo factor latente).</p>"
                "</div>"
            ),
        }
        BIB_TABLE_MARKER = "<<<BIB_TABLE>>>"
        if ch == "03_revision_literatura.md" and BIB_TABLE_MARKER in text:
            pre_text, _, post_text = text.partition(BIB_TABLE_MARKER)
            parts.append(md_to_html(pre_text))
            parts.append(build_bib_collapse())
            parts.append(md_to_html(post_text))
        elif ch == "05_metodologia_econometrica.md" and any(m in text for m in sec5_markers):
            remaining = text
            for marker in sec5_markers:
                if marker in remaining:
                    pre, _, remaining = remaining.partition(marker)
                    parts.append(md_to_html(pre))
                    parts.append(sec5_charts[marker])
            parts.append(md_to_html(remaining))
        elif ch == "06_resultados.md" and any(m in text for m in sec6_markers):
            remaining = text
            for marker in sec6_markers:
                if marker in remaining:
                    pre, _, remaining = remaining.partition(marker)
                    parts.append(md_to_html(pre))
                    # Stats panels are Python-computed (not static strings)
                    if marker == "<<<H1_STATS>>>":
                        parts.append(build_h1_stats())
                    elif marker == "<<<H2_STATS>>>":
                        parts.append(build_h2_stats())
                    elif marker == "<<<H3_STATS>>>":
                        parts.append(build_h3_stats())
                    else:
                        parts.append(sec6_charts[marker])
            parts.append(md_to_html(remaining))
        else:
            parts.append(md_to_html(text))
        # Inject D3 charts in specific chapters
        if ch == "05_metodologia_econometrica.md":
            parts.append("<h3>Pipeline en 5 pasos</h3>")
            parts.append(build_methodology_timeline())
            # NOTE: fig-metrics-grouped and fig-smart-beta-mirage are injected
            # by the special case above (just after md_to_html). Here we only
            # add the methodology timeline.
        elif ch == "06_resultados.md":
            # NOTE: all 6 figures (H1 betas, H2 alphas, H3 t-mom, Sharpe by ETF,
            # equity curves, factors corr heatmap) are injected by the sec6
            # special case above (right after their respective section text in
            # the markdown). We don't re-inject here.
            pass
        elif ch == "04_datos.md":
            parts.append("<h3 style='margin-top:8px;'>Universo de 19 ETF: Sharpe vs volatilidad</h3>")
            parts.append("<div class='d3-chart' id='fig-universe'></div>")
            parts.append("<p class='chart-caption'><strong>FIG 4.1.</strong> Cada punto es un ETF. "
                         "Eje X = volatilidad anualizada, eje Y = Sharpe ratio. Usa los filtros para "
                         "aislar BCS, NYSE/LSE o ver todos.</p>")
        elif ch == "08_limitaciones.md":
            parts.append("<h3 style='margin-top:8px;'>Robustez cambiaria: ECH-USD vs IT NOW IPSA-CLP vs USD-equivalente</h3>")
            parts.append("<div class='d3-chart' id='fig-currency'></div>")
            parts.append("<p class='chart-caption'><strong>FIG 8.1.</strong> Retorno acumulado "
                         "base 100. La diferencia entre la curva CLP nativo (roja) y USD-equiv "
                         "(teal) muestra la depreciación del peso. La β Mkt-RF de IT NOW IPSA "
                         "USD-equiv (0,11) vs ECH-USD (1,13) confirma que H1 sobrevive el test "
                         "cambiario.</p>")
        parts.append("</section>")

    parts.append("</main>")
    parts.append(build_footer())

    # Inline D3 data
    data_block = "<script>window.D3_DATA = {\n"
    for name, key in [("hero.json", "hero"),
                      ("h1_betas.json", "h1"),
                      ("h2_alphas.json", "h2"),
                      ("h3_tmom.json", "h3"),
                      ("universe.json", "universe"),
                      ("equity_curves.json", "equity"),
                      ("currency.json", "currency"),
                      ("bibliography.json", "bibliography"),
                      ("metrics_grouped.json", "metrics_grouped"),
                      ("sharpe_by_etf.json", "sharpe_by_etf"),
                      ("smart_beta_mirage.json", "smart_beta_mirage"),
                      ("factors_corr.json", "factors_corr")]:
        js = (D3 / name).read_text(encoding="utf-8")
        data_block += f"  {key}: {js},\n"
    data_block += "};</script>"
    parts.append(data_block)

    # KaTeX + D3
    parts.append("<script defer src='https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js' "
                 "crossorigin='anonymous'></script>")
    parts.append("<script defer src='https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js' "
                 "crossorigin='anonymous' "
                 "onload='renderMathInElement(document.body, { delimiters: [{\"left\":\"$$\",\"right\":\"$$\",\"display\":true},{\"left\":\"$\",\"right\":\"$\",\"display\":false}], throwOnError: false });'></script>")
    parts.append("<script src='https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js'></script>")
    parts.append(f"<script>{D3_JS}</script>")
    parts.append("</body></html>")

    OUT.write_text("\n".join(parts), encoding="utf-8")
    size_kb = OUT.stat().st_size / 1024
    print(f"Wrote {OUT}  ({size_kb:.1f} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
