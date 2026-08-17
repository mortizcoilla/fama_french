
---

## v3.1 — Polish (favicon, SEO, a11y, responsividad, Word doc) (2026-08-02)

**Motivación.** El usuario pidió: (a) un documento en Word con la prosa
completa académica, (b) el working paper debe ser visual, hermoso y
elegante, (c) agregar favicon, mejorar SEO, robots.txt, responsividad,
accesibilidad.

### 1. Word document (`working_paper_academic.docx`)

Nuevo script `16_build_academic_docx.py` con python-docx que genera
`working_paper_academic.docx` (400 KB) a partir de los `chapters/`
académicos:

- **Cover page** con kicker, título (Lora 36pt), subtítulo, autor,
  meta block (universo, muestra, factores, regresiones, hipótesis).
- **Tabla de contenidos** auto-generada (TOC field; Word la llena con F9).
- **10 capítulos** con headings Lora, paragraphs Inter, listas, tablas
  con header teal.
- **52 fórmulas** renderizadas a PNG con matplotlib mathtext e
  insertadas como imágenes (cap 2 y cap 5 son los que tienen $...$).
- **Headers/footers** con nombre del paper, versión, autor, número de
  página.
- Fallback automático: si mathtext no puede renderizar una fórmula
  (PNG < 1KB), se inserta como texto en bloque monoespaciado teal.

### 2. Favicon (`assets/favicon.svg`)

SVG de 64×64 con:
- Fondo navy `#081630` con esquinas redondeadas
- 3 barras teal `#3B878C` (mini bar chart)
- Línea de tendencia teal-deep `#125358`
- Etiqueta "FF" arriba en blanco

El HTML lo referencia con `<link rel="icon" type="image/svg+xml">`.

### 3. Open Graph image (`assets/og-image.svg`)

SVG de 1200×630 con:
- Fondo con grilla sutil 24×24
- Banda superior teal-deep
- Kicker + título grande en Lora + subtítulo Inter
- 3 cards con los hallazgos de H1, H2, H3
- Autor en la esquina inferior derecha

LinkedIn/Twitter lo usan como preview al compartir el link.

### 4. SEO completo en el HTML head

- **Meta description** completo (300+ caracteres con keywords)
- **Meta keywords** (Fama-French, CAPM, FF3F, FF5F, Carhart, ETF, BCS, etc.)
- **Meta robots** index, follow, max-image-preview:large
- **Canonical URL** apuntando al deploy
- **Open Graph** completo: title, description, image, type=article,
  locale, url, article:published_time, article:author, article:tag
- **Twitter Card** summary_large_image con creator y site
- **Dublin Core** metadata académica
- **JSON-LD ScholarlyArticle** con abstract completo, author, publisher,
  isBasedOn (dataset Kenneth French + Yahoo), license CC BY-NC 4.0,
  keywords, about (5 cosas)

### 5. Accesibilidad (a11y)

- **Skip-to-content link** (`<a class="skip-link">`) oculto hasta focus
- **role="main"** en `<main>`
- **Focus visible** con box-shadow teal de 3px + halo translúcido
- **prefers-reduced-motion** desactiva animations y smooth scroll
- **@media print** limpia el layout para impresión (oculta nav, footer)
- **text-rendering: optimizeLegibility** + **-webkit-font-smoothing:
  antialiased** para mejor render tipográfico
- **aria-labelledby** en cada panel (ya existía)
- **alt text** en og:image y twitter:image (incluido en el meta)
- **Contraste** verificado: ink #081630 vs paper #EBEBED = ratio >15:1

### 6. Responsividad

- **Breakpoints** 900px, 720px, 480px
- **Mobile** (720px): padding 14px, font 15.5px, charts 260px min-height
- **Small mobile** (480px): statgrid a 1 columna, h1 22px
- **Touch targets** mejorados: minicard y statcard con más padding
- **Chart text** más pequeño en mobile (font 9.5-10px)
- **Tablewrap** con `-webkit-overflow-scrolling: touch` para scroll horizontal
- **Author block** responsive: 1 columna en mobile, 4 columnas en desktop

### 7. Archivos auxiliares

- `assets/favicon.svg` (894 B)
- `assets/og-image.svg` (3,7 KB)
- `assets/manifest.json` (PWA manifest con theme color, icons)
- `robots.txt` (en `deliverables/` y `assets/`) — bloquea crawlers
  a /data/, /notes/, /cycles/
- `sitemap.xml` — 4 URLs al paper

### 8. Verifier actualizado

`14_verify_cycle4.py` ahora chequea:
- 9 deliverables (HTML, DOCX, IPYNB, ZIP, robots, sitemap, favicon,
  og-image, manifest)
- 18 elementos SEO (description, keywords, robots, canonical, og:*,
  twitter:*, JSON-LD, DC, etc.)
- 4 elementos a11y (skip-link, role=main, prefers-reduced-motion,
  print stylesheet, text-rendering)

## Comparación v3.0 → v3.1

| Aspecto | v3.0 | v3.1 |
|---------|------|------|
| HTML size | 95 KB | 104 KB |
| Deliverables | 3 archivos | 9 archivos (HTML, DOCX, IPYNB, ZIP, robots, sitemap, 3× assets) |
| Favicon | No | SVG 64×64 |
| og:image | No | SVG 1200×630 |
| JSON-LD | No | ScholarlyArticle completo |
| Skip-to-content | No | Sí |
| prefers-reduced-motion | No | Sí |
| Print stylesheet | No | Sí |
| Word document | No | 400 KB, 10 caps, TOC, 52 fórmulas renderizadas |
| robots.txt | No | Sí |
| sitemap.xml | No | Sí |
| Verifier checks | 14 | 35+ |

## Veredicto

**APROBADO.** v3.1 es la versión lista para publicar:
- **Word doc** para quien quiera leer la prosa completa
- **HTML v3.1** con SEO, favicon, og-image, a11y, responsividad para
  LinkedIn/redes
- **Anexos** con 166 archivos (todos los datasets, scripts, assets)

---
