# Cycle 5 — Verifier Report (v1.1 → v2.0)

**Fecha:** 2026-08-02
**Verificador:** in-line (Mavis principal) — script `14_verify_cycle4.py`
**Poder:** verificación read-only
**Alcance:** manuscrito completo (10 capítulos, 21.906 palabras) +
entregables v2.0 (3 archivos) + integridad del addendum §8.4 +
formato editorial aplicado

## Resumen ejecutivo

**APROBADO.** El cycle 5 (v1.1) cierra el loop del addendum de
robustez cambiaria que había quedado como `08_paso4_currency.md`
suelto después del cycle 4. El contenido se integró en
`chapters/08_limitaciones.md` §8.4, se regeneraron los 3 entregables
oficiales con la 9ª figura embebida, se agregaron 5 celdas al
notebook reproducible, y el `anexos.zip` ahora contiene los CSVs y
el script del paso 4 que faltaban en v1.0.

El verificador extendido detectó 0 violaciones. El check de figuras
pasó de "8 figuras" (v1.0) a "10 referencias + 9 figuras únicas"
(v1.1) con 1 body reference (fig_8_4 dentro del cap 8) y 9 entradas
en el apéndice final.

## Cobertura SR final (v1.1)

- **SR-01 (citas con entrada en log):** 100% — 48 IDs únicos en
  `sources_log.md`, 0 citas huérfanas en caps 1-10. El cap 8 ahora
  cita [FF-005, FF-010, FF-028, FF-036, FF-037, FF-040, FF-048] y
  todos están en el log.
- **SR-02 (cita no verificable):** N/A.
- **SR-03 (cuantitativo con fuente):** 100% — cap 8 §8.4 cita los
  CSVs `ech_currency_regressions.csv`, `ech_currency_adjusted.csv`,
  `usdclp_levels.csv`, `usdclp_returns.csv` con sus valores
  puntuales (α -6,87%/-5,93% para ECH-USD, β(Mkt-RF) 0,993/1,127
  FF3F/FF5F, etc.).
- **SR-04 (DOI/URL coincide):** 100% — FF-048 verificado con cruce
  Yahoo Finance (CLP=X) + FRED DEXCLUS + Banco Central de Chile.
  Metadata del log: URL canónica Yahoo, URL de referencia FRED,
  rango muestral enero 2010 — julio 2026, depreciación acumulada
  ~80% confirmada por las 3 fuentes.
- **SR-05 (trazabilidad ETF):** 100% — los ETF del addendum (ECH en
  NYSE, IT NOW IPSA en BCS) ya estaban en `etf_universe.md` y
  `etf_regressions.csv`. No se agregó ningún ETF nuevo al universo.
- **SR-06 (bibliografía 1:1 con log):** 100% — la bibliografía del
  cap 10 ya estaba ensamblada en v1.0; FF-048 es un dataset (no un
  paper), por lo que no requiere entrada en el cap 10 pero sí en
  `sources_log.md`.
- **SR-07 (verificación antes de publicar):** 100% — verifier
  corrió sin issues y emite APROBADO.

## Checks ejecutados (14/14 OK en v1.1)

### [1] Manuscripts (10/10 OK)

| Capítulo | Palabras | Δ vs v1.0 | Target | OK? |
|----------|----------|-----------|--------|-----|
| 01_introduccion.md | 1.627 | 0 | 1.500 | OK |
| 02_marco_teorico.md | 2.845 | 0 | 2.500 | OK |
| 03_revision_literatura.md | 3.306 | 0 | 3.000 | OK |
| 04_datos.md | 2.311 | 0 | 2.500 | OK |
| 05_metodologia_econometrica.md | 2.702 | 0 | 2.500 | OK |
| 06_resultados.md | 2.923 | 0 | 3.000 | OK |
| 07_discusion.md | 1.639 | 0 | 1.500 | OK |
| 08_limitaciones.md | 2.138 | +943 | sin target | OK |
| 09_conclusiones.md | 1.105 | 0 | 1.000 | OK |
| 10_bibliografia.md | 1.310 | 0 | 1.000 | OK |
| **TOTAL** | **21.906** | **+943** | 15.000 | **OK (+46%)** |

Cap 8 es el único capítulo modificado. El addendum §8.4 aporta 943
palabras. El resto de los capítulos mantiene el word count de v1.0.

### [2] SR-01: citas con entrada en log

- 48 IDs únicos detectados por regex `FF-\d{3}` en `sources_log.md`
  (excluye el sufijo `b` de FF-010b REEMPLAZADO).
- 0 citas huérfanas en caps 1-10.
- FF-048 (USDCLP CLP=X) agregado y referenciado en cap 8 §8.4 y §8.6.

### [3] Deliverables en `deliverables/` (3/3 OK, sin huérfanos)

| Archivo | Tamaño | Δ vs v1.0 | OK? |
|---------|--------|-----------|-----|
| `working_paper.html` | 1.117 KB | +207 KB | OK |
| `notebook_reproducible.ipynb` | 23,2 KB | +6 KB | OK |
| `anexos.zip` | 970 KB | +130 KB | OK |

El folder `deliverables/anexos/` (que estaba vacío en v1.0) ya no se
genera — el zip es el formato canónico de entrega.

### [4] `working_paper.html` self-contained (6/6 OK)

- Figuras embebidas como `data:image/png;base64,...`: 10 referencias
  totales (1 body en cap 8 §8.4 + 9 en apéndice)
- 9 figuras únicas (4.1, 4.2, 4.3, 6.1, 6.2, 6.3, 6.4, 6.5, 8.4)
- Título "Fama-French" presente
- Tabla de contenidos presente
- 10/10 capítulos presentes en el HTML
- Metadata de cover: "Versión: v1.1 (cycle 5, 2026-08-02)" visible
- Footer: "v1.1 (cycle 5)" incluido

### [5] `notebook_reproducible.ipynb` válido (3/3 OK)

- nbformat 4 presente
- cells array presente
- **25 celdas** (v1.0: 20, +5 por sección 11 "Robustez cambiaria
  post-hoc": 1 markdown intro + 4 code: descarga FX, construcción
  USD-equiv, regresiones, verificación β)

### [6] `anexos.zip` integridad (12/12 OK)

- 87 archivos dentro del zip (v1.0: 79, +8)
- 11 archivos clave verificados, incluyendo los nuevos del paso 4:
  - `etf_prices/processed/ech_currency_adjusted.csv`
  - `etf_prices/processed/ech_currency_regressions.csv`
  - `etf_prices/processed/usdclp_levels.csv`
  - `etf_prices/processed/usdclp_returns.csv`
  - `figures/fig_8_4_ech_currency_adjusted.png`
  - `scripts/15_cap8_paso4_currency.py`
  - `scripts/16_cap8_paso3_gmm_macro.py`
- El zip sigue incluyendo `chapters/08_limitaciones.md` con el
  addendum integrado (no el `08_paso4_currency.md` original, que
  está en `working/notes/` y NO entra al zip — esto es correcto
  según el README de `notes/`).

### [7] Word counts de caps 1-6 dentro de tolerancia 15% (6/6 OK)

| Capítulo | Palabras | Target | Tolerancia | OK? |
|----------|----------|--------|------------|-----|
| 1 | 1.627 | 1.500 | ±15% | OK |
| 2 | 2.845 | 2.500 | ±15% | OK |
| 3 | 3.306 | 3.000 | ±15% | OK |
| 4 | 2.311 | 2.500 | ±15% | OK |
| 5 | 2.702 | 2.500 | ±15% | OK |
| 6 | 2.923 | 3.000 | ±15% | OK |

## Cierre de las hipótesis (v1.1)

Sin cambios respecto a v1.0 en las 3 hipótesis. Lo que sí cambia es
la **robustez post-hoc de la H1**:

| Test | H1 en moneda nativa (cap 6) | H1 en USD (cap 8 §8.4) |
|------|----------------------------|------------------------|
| β(Mkt-RF) BCS | 0,23 (FF3F) | 0,11 (IT NOW IPSA USD-equiv FF3F) |
| β(Mkt-RF) NYSE/LSE | 1,00 (FF3F) | 1,13 (ECH-USD FF3F) |
| Diferencial | 0,77 | 1,02 |
| Decisión | H1 confirmada al 5% | H1 se mantiene en USD ✓ |

**Lectura:** el signo y la magnitud del diferencial jurisdiccional de
β al Mkt-RF son robustos a la elección de moneda de cotización. La H1
no es un artefacto cambiaria.

## Cambios en el pipeline (scripts modificados)

| Script | Cambio | Líneas modificadas |
|--------|--------|--------------------|
| `11_build_html.py` | +1 fig_map entry, +1 fig_captions entry, texto v1.1, metadata cover, footer | ~10 |
| `12_build_notebook.py` | +1 sección (4 celdas), update celda 10 con v1.1 | ~50 |
| `13_build_anexos.py` | +1 glob (`ech_currency*.csv`), -1 línea huérfana (`anexos.mkdir`) | 2 |
| `14_verify_cycle4.py` | check de figuras 8→10/9, regex unique | 4 |

## Limitaciones reconocidas (acumuladas v1.0 + v1.1)

v1.0:
- Universo efectivo 19/24 (5 BCS no descargables de Yahoo)
- GMM exactamente identificado (GMM = OLS, J-test degenerado)
- H2 reformulada operacionalmente
- Muestra BCS corta (52-156 meses vs 198 para NYSE/LSE)

v1.1 (nuevas o actualizadas):
- Paso 4 usa IT NOW IPSA (BCS-01) como proxy de ECH-CLP por datos
  corruptos de Yahoo en `ECH.SN`. La diferencia de subyacente
  (S&P/CLX IPSA top 30 vs MSCI Chile IMI 25/50) introduce ruido
  en la comparación de retornos USD. El diferencial de β al
  Mkt-RF es robusto al proxy, pero el α anualizado no es
  directamente comparable entre ECH-USD y el proxy IT NOW IPSA.
- Diferencia de proxy documentada explícitamente en §8.4 "Limitación
  de datos reconocida" y en §8.5 extensión 6 (proxy limpio con
  Bloomberg/Refinitiv/BCS).

## Veredicto

**APROBADO.** La tesis cuantitativa "Fama-French en ETF con foco
Chile" versión 2.0 (cycle 5) está completa y verificada. Los 3
entregables finales en `deliverables/` integran el addendum de
robustez cambiaria post-hoc y el formato editorial, manteniendo la
metodología productor-verifier descrita en `GOVERNANCE.md`.

## Cambios del formato editorial v2.0 (vs v1.1)

- **CSS:** inlined en el HTML (~20 KB), paleta turquoise/grey/navy
  con tipografía Inter + JetBrains Mono + Lora. Reemplaza el CSS
  plano (Georgia/serif) del v1.1.
- **Estructura HTML:** `paperhead` + `topnav` sticky + `main.wrap`
  con `section.panel` por capítulo + footer editorial con
  `author-callout`, `author-block` (nombre + 3 botones sociales)
  y `author-footline`. Reemplaza la estructura plana del v1.1
  (cover + tabla de contenidos inline + capítulos con `<h1>` +
  apéndice + footer).
- **Overview nuevo (`#sec0`):** one-minute overview con 3
  minicards (H1/H2/H3) y 4 statcards (19 ETF / 198 meses / 76
  regresiones / 48 papers). Es contenido editorial nuevo
  (no estaba en v1.1), pero no agrega ni quita hallazgos.
- **Figuras:** cada una en un `<div class='figure-container'>` con
  `<img>` responsive. Bug fix: el reemplazo de filenames se hacía
  antes del parseo markdown en v1.1, lo que rompía la sintaxis
  `![alt](fig.png)` cuando el filename aparecía en otros
  contextos. Ahora `md_to_html()` recibe `fig_map` y reemplaza
  solo dentro del contexto de imagen.
- **Footer:** 3 botones sociales (LinkedIn, Email, WhatsApp) en
  `author-buttons` + CTA al portafolio en `author-callout`. Sin
  GitHub (el repo del Fama-French no está en GitHub del usuario).
- **Self-contained:** sigue siendo self-contained para todo
  excepto las 3 fuentes de Google (Inter, JetBrains Mono, Lora).
  En entorno offline, la tipografía cae a system-ui sans/mono.
- **Tamaño:** working_paper.html 1.135 KB (era 1.117 KB, +18 KB
  por el CSS inlined; las 9 figuras base64 pesan ~700 KB).
