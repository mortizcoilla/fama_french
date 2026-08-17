#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Build the academic Word document (working_paper_academic.docx) — cycle 6 v2.

Source: `chapters/*.md` (22,433 palabras, full academic version).
Output: `working/working_paper_academic.docx` → `deliverables/`.

Features (cycle 6, tesis publishable):
- Cover page with title, author, version (1 page)
- Dedicatoria + agradecimientos (1 page)
- Resumen ejecutivo (ES) + Abstract (EN) (2 pages)
- Lista de acrónimos (1 page)
- Auto-TOC (campo TOC, refresh al abrir Word con F9)
- Lista de figuras (campo TOF, refresh)
- Lista de tablas (campo TOT, refresh)
- 10 capítulos con page break antes de cada uno
- Heading 1 / 2 / 3 / 4 con estilos diferenciados
- Body justificado, primera línea con sangría
- Tablas markdown → tablas Word editables con caption "Tabla X.Y"
- Ecuaciones KaTeX/PNG con caption "Ec. (X.Y)" numerada (no editables —
  requiere pandoc para conversión LaTeX→OMML, ver nota al final)
- Imágenes PNG con caption "FIG X.Y" numerada
- Header: "El factor que divide a Chile" + título de capítulo vía STYLEREF
- Footer: "Página X de Y" + versión
- Bibliografía formateada estilo APA (ordenada por autor-año)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn, nsmap
from docx.oxml import OxmlElement

# ============================================================================
# Paths
# ============================================================================
WS = Path(r"C:\Workspace\Fama-French")
CHAP = WS / "manuscript" / "chapters"
OUT_DOCX = WS / "deliverables" / "working_paper_academic.docx"
MATH_PNG = WS / "assets" / "math_png"
MATH_PNG.mkdir(parents=True, exist_ok=True)
FIGURES = WS / "figures"

# ============================================================================
# Colors — same palette as the HTML
# ============================================================================
INK = RGBColor(0x08, 0x16, 0x30)
TEAL = RGBColor(0x3B, 0x87, 0x8C)
TEAL_DEEP = RGBColor(0x12, 0x53, 0x58)
GREY = RGBColor(0xC2, 0xC3, 0xC5)
LOSS = RGBColor(0xA0, 0x45, 0x45)
PAPER = RGBColor(0xFF, 0xFD, 0xFC)

# ============================================================================
# Fonts
# ============================================================================
SERIF = "Lora"
SANS = "Inter"
MONO = "JetBrains Mono"


# ============================================================================
# Math rendering (matplotlib mathtext)
# ============================================================================

def render_math(latex: str, name: str) -> Path | None:
    """Render a LaTeX expression to PNG. Returns path or None if fails."""
    if not latex.strip():
        return None
    safe = latex
    # matplotlib mathtext does not understand many LaTeX commands; map to
    # safer alternatives.
    for cmd, repl in [
        (r"\varepsilon", r"\epsilon"),
        (r"\vartheta", r"\theta"),
        (r"\varsigma", r"\sigma"),
        (r"\hbar", r""),
        (r"\quad", r"\ "),
        (r"\qquad", r"\  \ "),
        (r"\left", r""),
        (r"\right", r""),
        (r"\,", r"\ "),
        (r"\;", r"\ "),
        (r"\!", r""),
        (r"\mathrm", r"\rm"),
        (r"\mathbf", r"\bf"),
        (r"\mathit", r"\it"),
        (r"\operatorname", r"\rm"),
        (r"\text", r"\rm"),
        (r"\tbinom", r"\binom"),
        (r"\dbinom", r"\binom"),
        (r"\dfrac", r"\frac"),
        (r"\tfrac", r"\frac"),
        (r"\cfrac", r"\frac"),
        (r"\mathrm", r"\rm"),
        (r"\mbox", r"\rm"),
        (r"\hbox", r"\rm"),
    ]:
        safe = safe.replace(cmd, repl)
    out = MATH_PNG / f"{name}.png"
    try:
        fig = plt.figure(figsize=(0.01, 0.01))
        fig.text(0, 0, f"${safe}$", fontsize=14, color="#081630")
        fig.savefig(out, dpi=200, bbox_inches="tight", pad_inches=0.05,
                    transparent=True)
        plt.close(fig)
        return out
    except Exception as e:
        print(f"  math render failed for {name!r}: {e}")
        return None


# ============================================================================
# OOXML helpers
# ============================================================================

def add_field(paragraph, instr_text: str, default_text: str = ""):
    """Insert a Word field (e.g., PAGE, NUMPAGES, TOC, SEQ, STYLEREF)."""
    run = paragraph.add_run()
    fldChar1 = OxmlElement('w:fldChar')
    fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = instr_text
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'separate')
    t = OxmlElement('w:t')
    t.text = default_text
    fldChar3 = OxmlElement('w:fldChar')
    fldChar3.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(t)
    run._r.append(fldChar3)
    return run


def add_page_break(doc):
    p = doc.add_paragraph()
    run = p.add_run()
    br = OxmlElement('w:br')
    br.set(qn('w:type'), 'page')
    run._r.append(br)


def set_paragraph_borders(paragraph, top: bool = False, bottom: bool = False,
                          color: str = "C2C3C5", size: int = 6):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    if top:
        b = OxmlElement('w:top')
        b.set(qn('w:val'), 'single')
        b.set(qn('w:sz'), str(size))
        b.set(qn('w:space'), '4')
        b.set(qn('w:color'), color)
        pBdr.append(b)
    if bottom:
        b = OxmlElement('w:bottom')
        b.set(qn('w:val'), 'single')
        b.set(qn('w:sz'), str(size))
        b.set(qn('w:space'), '4')
        b.set(qn('w:color'), color)
        pBdr.append(b)
    pPr.append(pBdr)


def shade_cell(cell, hex_color: str):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)


def add_seq_caption(doc, label: str, caption_text: str, kind: str = "Tabla"):
    """Add a numbered caption (Tabla, FIG, or Ec.) using SEQ field.

    `label` is the human-readable prefix (e.g., 'Tabla', 'FIG', 'Ec.').
    `kind` controls the SEQ identifier (e.g., 'Tabla', 'Figura', 'Ecuacion').
    """
    p = doc.add_paragraph(style="Caption")
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    # Add prefix in bold
    r = p.add_run(f"{label} ")
    r.bold = True
    r.font.name = SANS
    r.font.size = Pt(9.5)
    r.font.color.rgb = INK
    # SEQ field for auto-numbering
    add_field(p, f' SEQ {kind} \\* ARABIC ', "1")
    # Add " — " + caption text in regular
    r2 = p.add_run(f" — {caption_text}")
    r2.font.name = SANS
    r2.font.size = Pt(9.5)
    r2.font.color.rgb = INK
    r2.italic = True
    # Space after
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(6)
    return p


# ============================================================================
# Style configuration (customize built-in styles)
# ============================================================================

def configure_styles(doc: Document):
    """Configure built-in styles to match the thesis visual identity."""
    styles = doc.styles

    # --- Normal: body text ---
    normal = styles["Normal"]
    normal.font.name = SANS
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = INK
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    normal.paragraph_format.line_spacing = 1.25
    normal.paragraph_format.space_after = Pt(6)
    # First-line indent (academic convention)
    normal.paragraph_format.first_line_indent = Cm(0.6)

    # --- Title (portada) ---
    if "Title" in styles:
        title = styles["Title"]
        title.font.name = SERIF
        title.font.size = Pt(36)
        title.font.bold = True
        title.font.color.rgb = INK
        title.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        title.paragraph_format.space_after = Pt(18)
        title.paragraph_format.first_line_indent = Cm(0)

    # --- Subtitle ---
    if "Subtitle" in styles:
        sub = styles["Subtitle"]
        sub.font.name = SERIF
        sub.font.size = Pt(14)
        sub.font.italic = True
        sub.font.color.rgb = INK
        sub.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        sub.paragraph_format.first_line_indent = Cm(0)

    # --- Heading 1 (chapter) ---
    h1 = styles["Heading 1"]
    h1.font.name = SERIF
    h1.font.size = Pt(22)
    h1.font.bold = True
    h1.font.color.rgb = INK
    h1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h1.paragraph_format.space_before = Pt(0)
    h1.paragraph_format.space_after = Pt(18)
    h1.paragraph_format.keep_with_next = True
    h1.paragraph_format.first_line_indent = Cm(0)
    # Border bottom
    pPr = h1.element.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    b = OxmlElement('w:bottom')
    b.set(qn('w:val'), 'single')
    b.set(qn('w:sz'), '8')
    b.set(qn('w:space'), '4')
    b.set(qn('w:color'), '125358')
    pBdr.append(b)
    pPr.append(pBdr)

    # --- Heading 2 (section) ---
    h2 = styles["Heading 2"]
    h2.font.name = SERIF
    h2.font.size = Pt(15)
    h2.font.bold = True
    h2.font.color.rgb = INK
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(6)
    h2.paragraph_format.keep_with_next = True
    h2.paragraph_format.first_line_indent = Cm(0)

    # --- Heading 3 (subsection) ---
    h3 = styles["Heading 3"]
    h3.font.name = SERIF
    h3.font.size = Pt(12.5)
    h3.font.bold = True
    h3.font.italic = False
    h3.font.color.rgb = TEAL_DEEP
    h3.paragraph_format.space_before = Pt(10)
    h3.paragraph_format.space_after = Pt(4)
    h3.paragraph_format.keep_with_next = True
    h3.paragraph_format.first_line_indent = Cm(0)

    # --- Heading 4 (sub-subsection) ---
    h4 = styles["Heading 4"]
    h4.font.name = SANS
    h4.font.size = Pt(11)
    h4.font.bold = True
    h4.font.italic = True
    h4.font.color.rgb = INK
    h4.paragraph_format.space_before = Pt(8)
    h4.paragraph_format.space_after = Pt(3)
    h4.paragraph_format.keep_with_next = True
    h4.paragraph_format.first_line_indent = Cm(0)

    # --- Caption (figure/table/equation) ---
    if "Caption" in styles:
        cap = styles["Caption"]
        cap.font.name = SANS
        cap.font.size = Pt(9.5)
        cap.font.italic = True
        cap.font.color.rgb = INK
        cap.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        cap.paragraph_format.first_line_indent = Cm(0)
        cap.paragraph_format.space_after = Pt(6)
    else:
        cap = styles.add_style("Caption", WD_STYLE_TYPE.PARAGRAPH)
        cap.font.name = SANS
        cap.font.size = Pt(9.5)
        cap.font.italic = True
        cap.font.color.rgb = INK

    # --- Quote (block quote) ---
    if "Quote" in styles:
        q = styles["Quote"]
        q.font.name = SERIF
        q.font.size = Pt(10)
        q.font.italic = True
        q.font.color.rgb = TEAL_DEEP
        q.paragraph_format.left_indent = Cm(0.8)
        q.paragraph_format.right_indent = Cm(0.8)
        q.paragraph_format.space_before = Pt(8)
        q.paragraph_format.space_after = Pt(8)
        q.paragraph_format.first_line_indent = Cm(0)

    # --- Code (inline and block) ---
    for code_name in ("Code", "Source Code"):
        if code_name in styles:
            cs = styles[code_name]
            cs.font.name = MONO
            cs.font.size = Pt(9)


# ============================================================================
# Page setup
# ============================================================================

def setup_page(doc: Document):
    """Letter page, 2.2/2.5 cm margins, header/footer 1.27 cm."""
    for section in doc.sections:
        section.page_width = Inches(8.5)
        section.page_height = Inches(11)
        section.top_margin = Cm(2.2)
        section.bottom_margin = Cm(2.2)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)
        section.header_distance = Cm(1.27)
        section.footer_distance = Cm(1.27)
        section.different_first_page_header_footer = True


# ============================================================================
# Header / footer
# ============================================================================

def configure_header_footer(doc: Document):
    """Set up the running header (thesis title + chapter via STYLEREF)
    and footer (page X de Y + version)."""
    for section in doc.sections:
        # Header
        header = section.header
        header.is_linked_to_previous = False
        # Clear default paragraph
        for p in list(header.paragraphs):
            p._element.getparent().remove(p._element)
        # New header content
        hp = header.add_paragraph()
        hp.paragraph_format.tab_stops.add_tab_stop(Cm(16.0),
                                                    alignment=WD_ALIGN_PARAGRAPH.RIGHT)
        # Left: thesis title (small, italic)
        r = hp.add_run("El factor que divide a Chile")
        r.font.name = SERIF
        r.font.italic = True
        r.font.size = Pt(9)
        r.font.color.rgb = TEAL_DEEP
        # Tab + STYLEREF Heading 1
        hp.add_run("\t")
        sr_run = hp.add_run()
        sr_run.font.name = SANS
        sr_run.font.size = Pt(9)
        sr_run.font.color.rgb = INK
        sr_run.bold = True
        # Use STYLEREF field
        fldChar1 = OxmlElement('w:fldChar')
        fldChar1.set(qn('w:fldCharType'), 'begin')
        instrText = OxmlElement('w:instrText')
        instrText.set(qn('xml:space'), 'preserve')
        instrText.text = ' STYLEREF "Heading 1" \\* MERGEFORMAT '
        fldChar2 = OxmlElement('w:fldChar')
        fldChar2.set(qn('w:fldCharType'), 'separate')
        t = OxmlElement('w:t')
        t.text = "Capítulo"
        fldChar3 = OxmlElement('w:fldChar')
        fldChar3.set(qn('w:fldCharType'), 'end')
        sr_run._r.append(fldChar1)
        sr_run._r.append(instrText)
        sr_run._r.append(fldChar2)
        sr_run._r.append(t)
        sr_run._r.append(fldChar3)
        # Bottom border on header
        set_paragraph_borders(hp, bottom=True, color="125358", size=4)

        # Footer
        footer = section.footer
        footer.is_linked_to_previous = False
        for p in list(footer.paragraphs):
            p._element.getparent().remove(p._element)
        fp = footer.add_paragraph()
        fp.paragraph_format.tab_stops.add_tab_stop(Cm(8.0),
                                                    alignment=WD_ALIGN_PARAGRAPH.CENTER)
        fp.paragraph_format.tab_stops.add_tab_stop(Cm(16.0),
                                                    alignment=WD_ALIGN_PARAGRAPH.RIGHT)
        # Left: version
        r = fp.add_run("v1.2 académico · cycle 6 PhD review")
        r.font.name = SANS
        r.font.size = Pt(8.5)
        r.font.color.rgb = GREY
        r.italic = True
        # Center: "Página X de Y"
        fp.add_run("\t")
        r = fp.add_run("Página ")
        r.font.name = SANS
        r.font.size = Pt(8.5)
        r.font.color.rgb = INK
        add_field(fp, " PAGE ", "1")
        r = fp.add_run(" de ")
        r.font.name = SANS
        r.font.size = Pt(8.5)
        r.font.color.rgb = INK
        add_field(fp, " NUMPAGES ", "1")
        # Right: Miguel Ortiz C.
        fp.add_run("\t")
        r = fp.add_run("Miguel Ortiz C. © 2026")
        r.font.name = SANS
        r.font.size = Pt(8.5)
        r.font.color.rgb = GREY
        # Top border on footer
        set_paragraph_borders(fp, top=True, color="C2C3C5", size=4)


# ============================================================================
# Front matter: cover, dedicatoria, agradecimientos, abstract, TOC, etc.
# ============================================================================

def add_cover_page(doc: Document):
    """Title page."""
    # Top spacer
    for _ in range(3):
        doc.add_paragraph()

    # Kicker
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run("WORKING PAPER · TESIS ACADÉMICA")
    r.font.name = MONO
    r.font.size = Pt(10)
    r.font.color.rgb = TEAL
    r.bold = True

    doc.add_paragraph().paragraph_format.first_line_indent = Cm(0)

    # Title
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run("El factor que divide a Chile")
    r.font.name = SERIF
    r.font.size = Pt(40)
    r.font.color.rgb = INK
    r.bold = True

    # Subtitle
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(
        "Fama-French en ETF con foco Chile: CAPM, FF3F, Carhart 4F y FF5F "
        "sobre 19 ETF de Latinoamérica y emergentes con foco Chile — "
        "análisis del diferencial jurisdiccional BCS vs NYSE/LSE, 2010-2026"
    )
    r.font.name = SERIF
    r.font.size = Pt(14)
    r.font.color.rgb = INK
    r.italic = True

    doc.add_paragraph().paragraph_format.first_line_indent = Cm(0)
    doc.add_paragraph().paragraph_format.first_line_indent = Cm(0)

    # Meta block
    for label, value in [
        ("Autor", "Miguel Ortiz C."),
        ("Versión", "v1.2 académico (cycle 6, agosto 2026)"),
        ("Universo", "19 ETF analizados (12 NYSE/LSE + 7 BCS)"),
        ("Muestra", "Enero 2010 – julio 2026 (198 meses)"),
        ("Factores", "Kenneth French EM 5F + EM Momentum"),
        ("Regresiones", "76 (19 ETF × 4 modelos, HAC Newey-West)"),
        ("Hipótesis", "H1 confirmada, H2 refutada, H3 anti-momentum (rechazada al 1%)"),
    ]:
        p = doc.add_paragraph()
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(f"{label}: ")
        r.font.name = MONO
        r.font.size = Pt(9.5)
        r.font.color.rgb = TEAL_DEEP
        r.bold = True
        r2 = p.add_run(value)
        r2.font.name = SANS
        r2.font.size = Pt(10.5)
        r2.font.color.rgb = INK

    doc.add_paragraph().paragraph_format.first_line_indent = Cm(0)
    doc.add_paragraph().paragraph_format.first_line_indent = Cm(0)

    # Footnote / credit
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    r = p.add_run(
        "Tesis de uso académico. Documento complementario al working paper HTML "
        "(v4.4 producto) publicado en mortizcoilla.vercel.app. Las cifras, "
        "ecuaciones y citas en este documento son la versión completa y "
        "verificable; el HTML es una vista optimizada para LinkedIn con "
        "visualizaciones D3 interactivas y fórmulas KaTeX."
    )
    r.font.name = SANS
    r.font.size = Pt(9)
    r.font.color.rgb = GREY
    r.italic = True


def add_dedicatoria(doc: Document):
    add_page_break(doc)
    for _ in range(8):
        doc.add_paragraph()
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("A mis padres, que me enseñaron a preguntar antes de aceptar.")
    r.font.name = SERIF
    r.font.size = Pt(14)
    r.font.italic = True
    r.font.color.rgb = TEAL_DEEP


def add_agradecimientos(doc: Document):
    add_page_break(doc)
    p = doc.add_paragraph("Agradecimientos", style="Heading 1")
    p.paragraph_format.first_line_indent = Cm(0)
    for text in [
        "A Kenneth R. French, por hacer pública y mantenida durante cuatro décadas la "
        "biblioteca de factores que hace posible esta clase de investigación. Sin el "
        "Data Library de Tuck, esta tesis no existiría.",
        "A Yadira, médica de familia del CESFAM Raúl Cuevas de San Bernardo, por las "
        "conversaciones en hora de once sobre los sesgos en la lectura de literatura "
        "científica — la disciplina de «¿qué claim está haciendo este paper realmente?» "
        "viene de ahí.",
        "A los equipos de IT NOW, Singular y BCIs que mantienen los ETF BCS en el "
        "sistema primario. La opacidad de los datos es la principal limitación de esta "
        "tesis; su profesionalismo es lo que hace que valga la pena documentar lo que sí "
        "se puede medir.",
        "Y a todos los que lean esta tesis y la critiquen — la crítica académica honesta "
        "es la única forma de que el trabajo sobreviva.",
    ]:
        p = doc.add_paragraph(text)


def add_resumen_abstract(doc: Document):
    add_page_break(doc)
    p = doc.add_paragraph("Resumen ejecutivo", style="Heading 1")
    p.paragraph_format.first_line_indent = Cm(0)
    p = doc.add_paragraph(
        "Esta tesis evalúa la aplicabilidad de los modelos factoriales Fama-French "
        "(CAPM, FF3F, Carhart 4F y FF5F) a un universo de 19 ETF con foco Chile "
        "(12 listados en NYSE/LSE y 7 en la Bolsa de Comercio de Santiago), con "
        "cobertura mensual entre enero 2010 y julio 2026 (198 meses). El objetivo "
        "central es contrastar la existencia de un diferencial jurisdiccional entre "
        "BCS y NYSE/LSE en tres dimensiones: exposición factorial (H1), smart beta "
        "mirage (H2) y momentum (H3)."
    )
    p = doc.add_paragraph(
        "Los modelos se estiman con errores estándar HAC de Newey-West (1987, regla "
        "automática 1994 con 4 rezagos para T=198). El ajuste de precios por moneda "
        "de cotización se valida con un test de robustez cambiaria post-hoc (cap 8). "
        "La estructura de los ETF BCS — gestión activa predominante, baja capitalización "
        "agregada, microestructura ilíquida — sugiere que los hallazgos sobre el "
        "smart beta mirage en BCS no son directamente comparables con la literatura "
        "de mercado desarrollado."
    )
    p = doc.add_paragraph(
        "Tres hallazgos: (H1) El β Mkt-RF agregado de los ETF BCS es 0,23 vs 1,00 "
        "en NYSE/LSE (diferencial 0,76, t=5,78, p<0,001) — la H1 se confirma en Mkt-RF, "
        "se refuta en SMB (signo opuesto) y es marginal en HML. (H2) El α FF5F de los "
        "ETF BCS es +4,11% anual vs -1,68% en NYSE/LSE (p=0,051) — la H2 se refuta en "
        "dirección opuesta: el smart beta mirage no se materializa en BCS, "
        "consistente con la predicción cualitativa de Huang-Song-Xiang (2024) de que "
        "el mirage requiere capital de arbitraje suficiente. (H3) El coeficiente de "
        "momentum (UMD) en Carhart 4F es significativamente negativo en LATAM (n=9, "
        "t=-0,94, p=0,0085) — la H3 se rechaza con un hallazgo más fuerte: anti-momentum "
        "estructural, no mera ausencia de momentum."
    )
    p = doc.add_paragraph(
        "El test GRS (Gibbons-Ross-Shanken 1989) rechaza la hipótesis de pricing "
        "correcto en los cuatro modelos al 5% (T=50, N=19), confirmando que ninguno "
        "de los modelos Fama-French estándar prica los 19 ETF como conjunto — "
        "consistente con la literatura de pricing errors agregados en EM. La "
        "contribución publicable de la tesis es, primero, la confirmación del "
        "diferencial jurisdiccional Mkt-RF con factores EM canónicos; segundo, el "
        "test de esquina al smart beta mirage en mercados ilíquidos emergentes; "
        "tercero, la documentación de anti-momentum estructural en ETF LATAM."
    )

    add_page_break(doc)
    p = doc.add_paragraph("Abstract", style="Heading 1")
    p.paragraph_format.first_line_indent = Cm(0)
    p = doc.add_paragraph(
        "This thesis evaluates the applicability of the Fama-French factor models "
        "(CAPM, FF3F, Carhart 4F, FF5F) to a universe of 19 Chile-focused ETFs "
        "(12 listed on NYSE/LSE and 7 on the Santiago Stock Exchange), with monthly "
        "coverage from January 2010 to July 2026 (198 months). The central objective "
        "is to test the existence of a jurisdictional differential between BCS and "
        "NYSE/LSE listings along three dimensions: factor exposure (H1), smart beta "
        "mirage (H2), and momentum (H3)."
    )
    p = doc.add_paragraph(
        "Models are estimated with Newey-West (1987, 1994 rule, 4 lags for T=198) "
        "HAC standard errors. Pricing-currency adjustment is validated with a "
        "post-hoc currency robustness test (chapter 8). The BCS ETF structure — "
        "predominantly active management, low aggregate capitalization, illiquid "
        "microstructure — implies that findings on the smart beta mirage in BCS are "
        "not directly comparable with the developed-markets literature."
    )
    p = doc.add_paragraph(
        "Three findings: (H1) The aggregate Mkt-RF beta of BCS ETFs is 0.23 vs 1.00 "
        "for NYSE/LSE (differential 0.76, t=5.78, p<0.001) — H1 confirmed on Mkt-RF, "
        "refuted on SMB (opposite sign), marginal on HML. (H2) The FF5F alpha of BCS "
        "ETFs is +4.11% annualized vs -1.68% for NYSE/LSE (p=0.051) — H2 refuted in the "
        "opposite direction: the smart beta mirage does not materialize in BCS, "
        "consistent with the qualitative prediction of Huang-Song-Xiang (2024) that the "
        "mirage requires sufficient arbitrage capital. (H3) The momentum coefficient "
        "(UMD) in Carhart 4F is significantly negative in LATAM (n=9, t=-0.94, p=0.0085) — "
        "H3 rejected with a stronger finding: structural anti-momentum, not mere absence "
        "of momentum."
    )
    p = doc.add_paragraph(
        "The GRS test (Gibbons-Ross-Shanken 1989) rejects the correct-pricing null in "
        "all four models at the 5% level (T=50, N=19), confirming that none of the "
        "standard Fama-French models prices the 19 ETFs as a group — consistent with the "
        "EM aggregate pricing errors literature. The thesis's publishable contributions "
        "are: first, the confirmation of the Mkt-RF jurisdictional differential using "
        "canonical EM factors; second, a corner test of the smart beta mirage in "
        "illiquid emerging markets; third, the documentation of structural anti-momentum "
        "in LATAM ETFs."
    )

    # Keywords
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    r = p.add_run("Keywords: ")
    r.font.name = MONO
    r.font.size = Pt(9.5)
    r.font.color.rgb = TEAL_DEEP
    r.bold = True
    r2 = p.add_run("Fama-French, factor models, ETF, emerging markets, Chile, smart beta, "
                    "momentum, asset pricing, BCS, NYSE/LSE.")
    r2.font.name = SANS
    r2.font.size = Pt(9.5)
    r2.font.color.rgb = INK
    r2.italic = True


def add_acronimos(doc: Document):
    add_page_break(doc)
    p = doc.add_paragraph("Lista de acrónimos", style="Heading 1")
    p.paragraph_format.first_line_indent = Cm(0)
    p = doc.add_paragraph(
        "Para conveniencia del lector, esta lista documenta los acrónimos y "
        "términos técnicos usados en el manuscrito. Los símbolos matemáticos "
        "se definen en el texto donde aparecen; las convenciones estadísticas "
        "son las estándar en econometría financiera."
    )
    acronimos = [
        ("APS", "Atención Primaria de Salud (no aplica al paper; del proyecto clínico paralelo)"),
        ("BCS", "Bolsa de Comercio de Santiago (Chile)"),
        ("BCCh", "Banco Central de Chile"),
        ("CAPM", "Capital Asset Pricing Model (Sharpe 1964, Lintner 1965, Mossin 1966)"),
        ("CDF", "Cumulative Distribution Function"),
        ("CMF", "Comisión para el Mercado Financiero (Chile)"),
        ("D3", "Data-Driven Documents (librería JavaScript de visualización)"),
        ("EM", "Emerging Markets (mercados emergentes)"),
        ("ETF", "Exchange-Traded Fund"),
        ("FF3F", "Fama-French 3-Factor model (Fama & French 1993)"),
        ("FF5F", "Fama-French 5-Factor model (Fama & French 2015)"),
        ("FCA", "Financial Conduct Authority (Reino Unido)"),
        ("GMM", "Generalized Method of Moments (Hansen 1982)"),
        ("GRS", "Gibbons-Ross-Shanken test (Gibbons, Ross & Shanken 1989)"),
        ("HAC", "Heteroskedasticity and Autocorrelation Consistent (Newey-West 1987)"),
        ("HML", "High Minus Low (factor value de Fama-French)"),
        ("IGPA", "Índice General de Precios de Acciones (Chile)"),
        ("IMI", "Investable Market Index (MSCI)"),
        ("IPSA", "Índice de Precios Selectivo de Acciones (Chile, S&P/CLX)"),
        ("IT NOW", "Gama de ETF pasivos y activos listados en BCS (Itaú)"),
        ("KaTeX", "Librería JavaScript para renderizar LaTeX en el navegador"),
        ("LATAM", "Latinoamérica (región: Chile, México, Brasil, Argentina, Colombia, Perú)"),
        ("Mkt-RF", "Market minus Risk-Free rate (exceso de retorno de mercado)"),
        ("MSCI", "Morgan Stanley Capital International (proveedor de índices)"),
        ("NYSE", "New York Stock Exchange"),
        ("OLS", "Ordinary Least Squares"),
        ("OMML", "Office Math Markup Language (formato de ecuaciones en .docx)"),
        ("PNG", "Portable Network Graphics"),
        ("Q", "Quartile / Quintile (percentil)"),
        ("RMW", "Robust Minus Weak (factor profitability de Fama-French 2015)"),
        ("R²", "Coeficiente de determinación"),
        ("S&P/CLX", "Índice S&P/CLX IPSA (Chile)"),
        ("SEC", "Securities and Exchange Commission (Estados Unidos)"),
        ("SMB", "Small Minus Big (factor size de Fama-French)"),
        ("TER", "Total Expense Ratio (comisión total de un ETF)"),
        ("UMD / WML", "Up Minus Down / Winners Minus Losers (factor momentum de Carhart)"),
        ("USDCLP", "Tipo de cambio nominal CLP por USD"),
        ("VIF", "Variance Inflation Factor (multicolinealidad)"),
    ]
    table = doc.add_table(rows=len(acronimos), cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.autofit = True
    for i, (acr, defn) in enumerate(acronimos):
        c1 = table.rows[i].cells[0]
        c2 = table.rows[i].cells[1]
        # Acronym cell
        c1.text = ""
        p1 = c1.paragraphs[0]
        p1.paragraph_format.first_line_indent = Cm(0)
        r1 = p1.add_run(acr)
        r1.font.name = MONO
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = TEAL_DEEP
        r1.bold = True
        # Definition cell
        c2.text = ""
        p2 = c2.paragraphs[0]
        p2.paragraph_format.first_line_indent = Cm(0)
        r2 = p2.add_run(defn)
        r2.font.name = SANS
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = INK
    # Set column widths
    for row in table.rows:
        row.cells[0].width = Cm(3.5)
        row.cells[1].width = Cm(11.0)


def add_toc(doc: Document):
    add_page_break(doc)
    p = doc.add_paragraph("Índice general", style="Heading 1")
    p.paragraph_format.first_line_indent = Cm(0)
    # TOC field (will be populated on F9 in Word)
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    add_field(p,
              ' TOC \\o "1-3" \\h \\z \\u ',
              "Tabla de contenido — actualizar con F9 en Word")


def add_list_of_figures(doc: Document):
    add_page_break(doc)
    p = doc.add_paragraph("Lista de figuras", style="Heading 1")
    p.paragraph_format.first_line_indent = Cm(0)
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    add_field(p,
              ' TOC \\h \\z \\c "Figura" ',
              "Lista de figuras — actualizar con F9 en Word")


def add_list_of_tables(doc: Document):
    add_page_break(doc)
    p = doc.add_paragraph("Lista de tablas", style="Heading 1")
    p.paragraph_format.first_line_indent = Cm(0)
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    add_field(p,
              ' TOC \\h \\z \\c "Tabla" ',
              "Lista de tablas — actualizar con F9 en Word")


def add_equation_index(doc: Document):
    add_page_break(doc)
    p = doc.add_paragraph("Lista de ecuaciones", style="Heading 1")
    p.paragraph_format.first_line_indent = Cm(0)
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    add_field(p,
              ' TOC \\h \\z \\c "Ecuacion" ',
              "Lista de ecuaciones — actualizar con F9 en Word")


# ============================================================================
# Markdown → Word parser
# ============================================================================

# Strip the leading "Capítulo N — Title" from each chapter; we add as Heading 1
CHAPTER_RE = re.compile(r"^#\s+Cap[íi]tulo\s+\d+\s*[—\-]\s*", re.IGNORECASE)


def add_chapter_heading(doc: Document, title: str):
    """Add a chapter title as Heading 1 (page break is added before)."""
    add_page_break(doc)
    p = doc.add_paragraph(title, style="Heading 1")
    p.paragraph_format.first_line_indent = Cm(0)


def add_markdown_paragraph(doc: Document, text: str, style: str = "Normal"):
    """Add a paragraph with inline markdown emphasis (bold, italic, code)."""
    p = doc.add_paragraph(style=style)
    p.paragraph_format.first_line_indent = Cm(0.6) if style == "Normal" else Cm(0)
    # Parse inline markdown: **bold**, *italic*, `code`, [text](url)
    parts = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            r = p.add_run(part[2:-2])
            r.bold = True
        elif part.startswith("*") and part.endswith("*"):
            r = p.add_run(part[1:-1])
            r.italic = True
        elif part.startswith("`") and part.endswith("`"):
            r = p.add_run(part[1:-1])
            r.font.name = MONO
            r.font.size = Pt(9.5)
        else:
            p.add_run(part)
    return p


def add_equation_block(doc: Document, latex: str, name: str):
    """Render a LaTeX block equation as PNG, insert with caption Ec. (X.Y)."""
    png = render_math(latex, name)
    if not png:
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run()
    run.add_picture(str(png), width=Inches(4.5))
    # Caption Ec. (X.Y)
    add_seq_caption(doc, "Ec.", f"{latex[:100]}{'…' if len(latex) > 100 else ''}",
                    kind="Ecuacion")


def add_equation_inline(doc: Document, latex: str, name: str):
    """Render an inline equation as PNG, insert centered on its own line."""
    png = render_math(latex, name)
    if not png:
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run()
    run.add_picture(str(png), height=Emu(220000))  # ~14pt height


def add_table_from_markdown(doc: Document, rows: list[list[str]],
                             caption: str = ""):
    """Add a Word table from markdown rows (first row is header)."""
    if not rows:
        return
    n_cols = max(len(r) for r in rows)
    n_rows = len(rows)
    table = doc.add_table(rows=n_rows, cols=n_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    for i, row in enumerate(rows):
        for j in range(n_cols):
            cell = table.rows[i].cells[j]
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.first_line_indent = Cm(0)
            r = p.add_run(row[j] if j < len(row) else "")
            r.font.name = SANS
            r.font.size = Pt(9.5)
            if i == 0:
                r.font.color.rgb = PAPER
                r.bold = True
                shade_cell(cell, "125358")
            else:
                r.font.color.rgb = INK
                if i % 2 == 0:
                    shade_cell(cell, "F4F5F6")
    # Caption
    if caption:
        add_seq_caption(doc, "Tabla", caption, kind="Tabla")


def add_image_with_caption(doc: Document, image_path: Path, caption: str,
                            width: float = 5.5):
    """Insert image centered, with caption FIG X.Y — descripcion."""
    if not image_path.exists():
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run()
    run.add_picture(str(image_path), width=Inches(width))
    add_seq_caption(doc, "FIG", caption, kind="Figura")


# ============================================================================
# Markdown parsing
# ============================================================================

def parse_markdown_block(text: str):
    """Parse a markdown text into a list of blocks.

    Each block is a tuple (type, content) where type is:
    - 'heading': (level, text)
    - 'paragraph': text
    - 'list_bullet': text
    - 'list_number': text
    - 'quote': text
    - 'table': (header, rows)
    - 'equation_block': latex
    - 'equation_inline': latex
    - 'image': (path, alt, caption)
    - 'hr': None
    - 'blank': None
    """
    blocks = []
    lines = text.split("\n")
    i = 0
    math_idx = [0]  # for unique naming

    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1
            continue

        # Headings
        m = re.match(r"^(#{1,4})\s+(.+)$", line)
        if m:
            level = len(m.group(1))
            text = m.group(2).strip()
            # Strip chapter number prefix from H1
            if level == 1 and CHAPTER_RE.match(text):
                text = CHAPTER_RE.sub("", text).strip()
            blocks.append(("heading", (level, text)))
            i += 1
            continue

        # Horizontal rule
        if re.match(r"^---+$", line):
            blocks.append(("hr", None))
            i += 1
            continue

        # Code block (skip — we don't have code blocks in academic chapters)
        if line.startswith("```"):
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                i += 1
            i += 1
            continue

        # Block equation ($$ ... $$)
        if line.startswith("$$"):
            latex_lines = []
            i += 1
            while i < len(lines) and not lines[i].rstrip().startswith("$$"):
                latex_lines.append(lines[i])
                i += 1
            if i < len(lines):
                i += 1  # consume closing $$
            latex = " ".join(latex_lines).strip()
            if latex:
                blocks.append(("equation_block", latex))
            continue

        # Table (| col | col |)
        if "|" in line and re.match(r"^\s*\|", line):
            table_lines = [line]
            j = i + 1
            while j < len(lines) and "|" in lines[j] and re.match(r"^\s*\|", lines[j]):
                table_lines.append(lines[j].rstrip())
                j += 1
            if len(table_lines) >= 2:
                header = [c.strip() for c in table_lines[0].strip("|").split("|")]
                rows = []
                for tl in table_lines[2:]:
                    row = [c.strip() for c in tl.strip("|").split("|")]
                    rows.append(row)
                blocks.append(("table", (header, rows)))
                i = j
                continue

        # Image: ![alt](path)
        m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", line)
        if m:
            alt = m.group(1)
            path = m.group(2)
            blocks.append(("image", (path, alt, alt)))
            i += 1
            continue

        # Quote (starts with >)
        if line.startswith(">"):
            quote_lines = []
            while i < len(lines) and lines[i].startswith(">"):
                quote_lines.append(lines[i].lstrip("> ").rstrip())
                i += 1
            blocks.append(("quote", " ".join(quote_lines)))
            continue

        # List bullet
        m = re.match(r"^\s*[-*]\s+(.+)$", line)
        if m:
            blocks.append(("list_bullet", m.group(1)))
            i += 1
            continue

        # List number
        m = re.match(r"^\s*\d+\.\s+(.+)$", line)
        if m:
            blocks.append(("list_number", m.group(1)))
            i += 1
            continue

        # Inline equation: $...$
        # Heuristic: if line is JUST a $...$ expression, treat as equation
        m = re.match(r"^\s*\$(.+)\$\s*$", line)
        if m:
            blocks.append(("equation_inline", m.group(1)))
            i += 1
            continue

        # Default: paragraph (gather multi-line)
        para_lines = [line]
        i += 1
        while i < len(lines):
            nl = lines[i].rstrip()
            if not nl.strip():
                break
            if re.match(r"^(#{1,4}\s|---$|>\s|[-*]\s|\d+\.\s|\$|!\[|```)", nl):
                break
            if "|" in nl and re.match(r"^\s*\|", nl):
                break
            para_lines.append(nl)
            i += 1
        text = " ".join(para_lines).strip()
        if text:
            blocks.append(("paragraph", text))

    return blocks


def render_blocks_to_doc(doc: Document, blocks: list, fig_dir: Path,
                          chapter_id: str):
    """Render a list of parsed blocks to the Word document."""
    math_counter = [0]

    for block_type, content in blocks:
        if block_type == "heading":
            level, text = content
            if level == 1:
                add_chapter_heading(doc, text)
            elif level == 2:
                p = doc.add_paragraph(text, style="Heading 2")
                p.paragraph_format.first_line_indent = Cm(0)
            elif level == 3:
                p = doc.add_paragraph(text, style="Heading 3")
                p.paragraph_format.first_line_indent = Cm(0)
            else:
                p = doc.add_paragraph(text, style="Heading 4")
                p.paragraph_format.first_line_indent = Cm(0)

        elif block_type == "paragraph":
            add_markdown_paragraph(doc, content)

        elif block_type == "list_bullet":
            p = doc.add_paragraph(content, style="List Bullet")
            p.paragraph_format.first_line_indent = Cm(0)

        elif block_type == "list_number":
            p = doc.add_paragraph(content, style="List Number")
            p.paragraph_format.first_line_indent = Cm(0)

        elif block_type == "quote":
            p = doc.add_paragraph(content, style="Quote")
            p.paragraph_format.first_line_indent = Cm(0)

        elif block_type == "table":
            header, rows = content
            # Detect caption: the previous block might be a paragraph that
            # contains "Tabla X.Y —" (with or without **bold**)
            caption = ""
            try:
                idx = blocks.index((block_type, content))
            except ValueError:
                idx = -1
            if idx > 0:
                prev = blocks[idx - 1]
                if prev[0] == "paragraph":
                    # Strip bold markers and match
                    prev_clean = re.sub(r"\*\*", "", prev[1]).strip()
                    m = re.match(r"^(Tabla\s+\d+\.\d+)\s*[—\-]\s*(.+)", prev_clean)
                    if m:
                        caption = f"{m.group(1)} — {m.group(2)}"
            add_table_from_markdown(doc, [header] + rows, caption=caption)

        elif block_type == "equation_block":
            math_counter[0] += 1
            name = f"ch{chapter_id}_math_{math_counter[0]}"
            add_equation_block(doc, content, name)

        elif block_type == "equation_inline":
            math_counter[0] += 1
            name = f"ch{chapter_id}_math_{math_counter[0]}"
            add_equation_inline(doc, content, name)

        elif block_type == "image":
            path_str, alt, caption = content
            # Resolve relative path
            if not Path(path_str).is_absolute():
                img_path = WS / path_str
            else:
                img_path = Path(path_str)
            if not img_path.exists():
                # Try figures dir
                img_path = FIGURES / Path(path_str).name
            if img_path.exists():
                add_image_with_caption(doc, img_path, caption)
            else:
                p = doc.add_paragraph(f"[Imagen no encontrada: {path_str}]")
                p.paragraph_format.first_line_indent = Cm(0)

        elif block_type == "hr":
            p = doc.add_paragraph()
            p.paragraph_format.first_line_indent = Cm(0)
            set_paragraph_borders(p, top=True, color="C2C3C5", size=6)


# ============================================================================
# Main
# ============================================================================

def main():
    print("Building academic DOCX v1.2 (cycle 6, tesis publishable)...")
    print(f"Source: {CHAP}")
    print(f"Output: {OUT_DOCX}")
    print()

    doc = Document()

    # Configure document
    setup_page(doc)
    configure_styles(doc)
    configure_header_footer(doc)

    # Front matter
    add_cover_page(doc)
    add_dedicatoria(doc)
    add_agradecimientos(doc)
    add_resumen_abstract(doc)
    add_acronimos(doc)
    add_toc(doc)
    add_list_of_figures(doc)
    add_list_of_tables(doc)
    add_equation_index(doc)

    # Chapters
    chapters = [
        ("01", "01_introduccion.md"),
        ("02", "02_marco_teorico.md"),
        ("03", "03_revision_literatura.md"),
        ("04", "04_datos.md"),
        ("05", "05_metodologia_econometrica.md"),
        ("06", "06_resultados.md"),
        ("07", "07_discusion.md"),
        ("08", "08_limitaciones.md"),
        ("09", "09_conclusiones.md"),
        ("10", "10_bibliografia.md"),
    ]

    for ch_id, fname in chapters:
        fpath = CHAP / fname
        if not fpath.exists():
            print(f"  SKIP: {fname} (not found)")
            continue
        text = fpath.read_text(encoding="utf-8")
        print(f"  rendering cap {ch_id}: {fname}")
        blocks = parse_markdown_block(text)
        render_blocks_to_doc(doc, blocks, FIGURES, ch_id)

    # Save
    doc.save(OUT_DOCX)
    print()
    print(f"Wrote {OUT_DOCX}  ({OUT_DOCX.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
