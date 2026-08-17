"""Cycle 6 — DOCX format diagnostic.

Inspects the academic Word document for common format issues:
- Styles in use (Title, Heading 1/2/3, body, captions, code)
- Headings distribution per chapter
- Page size, margins, headers/footers
- Fonts in use
- Image embedding
- Tables and figure/table captions
"""
from __future__ import annotations
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

DOCX = Path(r"C:\Workspace\Fama-French\deliverables\working_paper_academic.docx")
NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def main():
    with zipfile.ZipFile(DOCX) as z:
        names = z.namelist()
        print("=" * 70)
        print("DOCX archive contents (top 20 by size)")
        print("=" * 70)
        infos = sorted(
            [(z.getinfo(n).file_size, n) for n in names], reverse=True
        )
        for sz, n in infos[:20]:
            print(f"  {sz:>8} bytes  {n}")
        print(f"  ... and {len(names) - 20} more files")

        with z.open("word/document.xml") as f:
            tree = ET.parse(f)

    root = tree.getroot()
    body = root.find(f"{NS}body")
    paras = body.findall(f".//{NS}p")
    tables = body.findall(f".//{NS}tbl")
    sectPr = body.find(f".//{NS}sectPr")

    # Headings
    hcount = Counter()
    for p in paras:
        pPr = p.find(f"{NS}pPr")
        if pPr is not None:
            pStyle = pPr.find(f"{NS}pStyle")
            if pStyle is not None:
                style = pStyle.get(f"{NS}val")
                if style and (style.startswith("Heading") or "Title" in style):
                    hcount[style] += 1

    print()
    print("=" * 70)
    print("Document structure")
    print("=" * 70)
    print(f"  Paragraphs: {len(paras)}")
    print(f"  Tables: {len(tables)}")

    print()
    print("=" * 70)
    print("Headings distribution")
    print("=" * 70)
    for k, v in sorted(hcount.items()):
        print(f"  {k}: {v}")

    # All styles
    all_styles = Counter()
    for pStyle in root.iter(f"{NS}pStyle"):
        s = pStyle.get(f"{NS}val")
        if s:
            all_styles[s] += 1
    print()
    print("=" * 70)
    print("All paragraph styles used (top 20)")
    print("=" * 70)
    for s, c in all_styles.most_common(20):
        print(f"  {s}: {c}")

    # Page layout
    print()
    print("=" * 70)
    print("Section / page layout")
    print("=" * 70)
    if sectPr is not None:
        pgSz = sectPr.find(f"{NS}pgSz")
        pgMar = sectPr.find(f"{NS}pgMar")
        if pgSz is not None:
            w = pgSz.get(f"{NS}w")
            h = pgSz.get(f"{NS}h")
            print(f"  page size: {w} x {h} twips ({int(w)/567:.2f} cm x {int(h)/567:.2f} cm)")
        if pgMar is not None:
            for attr in ["top", "right", "bottom", "left", "header", "footer", "gutter"]:
                v = pgMar.get(f"{NS}{attr}")
                if v:
                    cm = int(v) / 567
                    print(f"  margin {attr}: {v} twips ({cm:.2f} cm)")

    # Headers/footers
    print()
    print("=" * 70)
    print("Headers / Footers")
    print("=" * 70)
    headers = [n for n in names if "header" in n.lower() and n.endswith(".xml")]
    footers = [n for n in names if "footer" in n.lower() and n.endswith(".xml")]
    print(f"  headers: {len(headers)} -> {headers}")
    print(f"  footers: {len(footers)} -> {footers}")

    # Fonts
    print()
    print("=" * 70)
    print("Fonts in use")
    print("=" * 70)
    fonts = Counter()
    for rFonts in root.iter(f"{NS}rFonts"):
        for attr in ["ascii", "hAnsi", "eastAsia", "cs"]:
            f = rFonts.get(f"{NS}{attr}")
            if f:
                fonts[f] += 1
    for f, c in fonts.most_common(10):
        print(f"  {f}: {c}")

    # Media
    print()
    print("=" * 70)
    print("Media files (images)")
    print("=" * 70)
    media = [n for n in names if n.startswith("word/media/")]
    print(f"  {len(media)} media files")
    for m in media[:20]:
        sz = next((s for s, nm in infos if nm == m), 0)
        print(f"    {m} ({sz} bytes)")

    # Captions (look for "FIG" or "Tabla" prefixes)
    print()
    print("=" * 70)
    print("Captions and references")
    print("=" * 70)
    text_paras = []
    for p in paras:
        texts = [t.text for t in p.iter(f"{NS}t") if t.text]
        text_paras.append("".join(texts))
    fig_captions = [t for t in text_paras if re.search(r"\bFIG\b\s*\d", t)]
    tab_captions = [t for t in text_paras if re.search(r"\bTabla\s*\d", t, re.IGNORECASE)]
    eq_captions = [t for t in text_paras if re.search(r"\bEc\.?\s*\d", t, re.IGNORECASE)]
    print(f"  FIG captions found: {len(fig_captions)}")
    for c in fig_captions[:5]:
        print(f"    {c[:120]}")
    print(f"  Tabla captions found: {len(tab_captions)}")
    for c in tab_captions[:5]:
        print(f"    {c[:120]}")
    print(f"  Ecuacion captions: {len(eq_captions)}")

    # TOC presence
    print()
    print("=" * 70)
    print("TOC (table of contents)")
    print("=" * 70)
    has_toc = "TOC" in "\n".join(text_paras[:200]) or any(
        "fldChar" in ET.tostring(p, encoding="unicode") for p in paras[:200]
    )
    has_toc_field = any("fldChar" in ET.tostring(p, encoding="unicode") for p in paras[:50])
    print(f"  TOC field in document.xml: {has_toc_field}")
    print(f"  TOC text mentioned in early paragraphs: {has_toc}")

    # Sections / chapter divisions
    print()
    print("=" * 70)
    print("Section breaks")
    print("=" * 70)
    n_sectPr = len(root.findall(f".//{NS}sectPr"))
    print(f"  sectPr elements: {n_sectPr}")

    # Check if there is a cover page
    print()
    print("=" * 70)
    print("Cover / title page")
    print("=" * 70)
    first_5 = text_paras[:8]
    print("  First paragraphs:")
    for i, p in enumerate(first_5):
        if p.strip():
            print(f"    [{i}] {p[:100]}")


import re

if __name__ == "__main__":
    main()
