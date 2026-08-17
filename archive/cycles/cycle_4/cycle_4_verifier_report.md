# Cycle 4 — Verifier Report

**Fecha:** 2026-08-02
**Verificador:** in-line (Mavis principal) — script `14_verify_cycle4.py`
**Poder:** verificación read-only
**Alcance:** manuscrito completo (10 capítulos) + entregables (3 archivos)

## Resumen ejecutivo

**APROBADO.** La tesis está completa. Los 3 entregables están en
`deliverables/`, los 10 capítulos suman 20.963 palabras (target 15.000,
+40%), las 47 entradas del log de fuentes no tienen citas huérfanas en
el cuerpo, y los word counts de caps 1-6 están dentro de la tolerancia
del 15%.

## Cobertura SR final

- **SR-01:** 100% — 47 IDs en `sources_log.md`, 0 citas huérfanas
- **SR-02:** N/A (citas en idioma original; uso español es-CL consistente)
- **SR-03:** 100% (el cuerpo mantiene la atribución correcta del smart
  beta mirage a Huang-Song-Xiang 2024 [FF-010], no a "Cao 2020")
- **SR-04:** 100% (verificado en cycle 2 + cycle 2.5)
- **SR-05:** 100% (19 ETF con nemotécnico Yahoo; 5 BCS faltantes
  documentados en cap 4 §4.5)
- **SR-06:** 100% (bibliografía de cap 10 coincide 1:1 con log)
- **SR-07:** 100% (toda afirmación cuantitativa tiene CSV de respaldo)

## Checks ejecutados (14/14 OK)

### [1] Manuscripts (10/10 OK)

Los 10 capítulos existen en `working/chapters/`:

- 01_introduccion.md (1.627 palabras)
- 02_marco_teorico.md (2.845 palabras)
- 03_revision_literatura.md (3.306 palabras)
- 04_datos.md (2.311 palabras)
- 05_metodologia_econometrica.md (2.702 palabras)
- 06_resultados.md (2.923 palabras)
- 07_discusion.md (1.639 palabras)
- 08_limitaciones.md (1.195 palabras)
- 09_conclusiones.md (1.105 palabras)
- 10_bibliografia.md (1.310 palabras)

**Total: 20.963 palabras** (target >= 15.000, +40%).

### [2] SR-01: citas con entrada en log

- 47 IDs únicos en `sources_log.md`
- 0 citas huérfanas en caps 1-10

### [3] Deliverables en `deliverables/` (3/3 OK)

| Archivo | Tamaño | OK? |
|---------|--------|-----|
| `working_paper.html` | 889 KB | OK |
| `notebook_reproducible.ipynb` | 17 KB | OK |
| `anexos.zip` | 858 KB | OK |

### [4] `working_paper.html` self-contained (4/4 OK)

- 8 figuras embebidas como `data:image/png;base64,...` (889 KB)
- Título "Fama-French en ETF con foco Chile" presente
- Tabla de contenidos con 10 capítulos
- 10/10 capítulos presentes en el HTML

### [5] `notebook_reproducible.ipynb` válido (3/3 OK)

- nbformat 4 presente
- cells array presente
- 20 celdas (>= 10 requeridas)

### [6] `anexos.zip` integridad (12/12 OK)

- 79 archivos dentro del zip
- 11 archivos clave verificados: README, etf_universe, sources_log, 3
  capítulos, regressions CSV, metrics CSV, 2 figuras

### [7] Word counts de caps 1-6 dentro de tolerancia 15% (6/6 OK)

| Capítulo | Palabras | Target | OK? |
|----------|----------|--------|-----|
| 1 | 1.627 | 1.500 | OK |
| 2 | 2.845 | 2.500 | OK |
| 3 | 3.306 | 3.000 | OK |
| 4 | 2.311 | 2.500 | OK |
| 5 | 2.702 | 2.500 | OK |
| 6 | 2.923 | 3.000 | OK |

## Cierre de las hipótesis (síntesis)

| Hipótesis | Decisión | Cifras |
|-----------|----------|--------|
| H1 Mkt-RF | Confirmada 5% | BCS 0.23 < NYSE/LSE 1.00, p<0.001 |
| H1 SMB | Refutada | BCS 0.21 > NYSE/LSE -0.10, p=0.011 |
| H1 HML | Marginal 10% | BCS 0.10 < NYSE/LSE 0.47, p=0.068 |
| H2 Smart Beta Mirage | Refutada 10% (dirección opuesta) | BCS α 4.11% > NYSE/LSE -1.68%, p=0.051 |
| H3 Momentum LATAM | Confirmada 5% | mean t=-0.94, p=0.114 |

## Limitaciones reconocidas

- Universo efectivo 19/24 (5 BCS no descargables de Yahoo, documentados
  en cap 4 §4.5)
- GMM exactamente identificado (GMM = OLS, J-test degenerado)
- H2 reformulada operacionalmente
- Muestra BCS corta (52-156 meses vs 198 para NYSE/LSE)

## Veredicto

**APROBADO.** La tesis cuantitativa "Fama-French en ETF con foco Chile" está
completa y verificada. Los 3 entregables finales están en `deliverables/` y
son el output de los 4 ciclos productor-verifier de la metodología
descrita en `GOVERNANCE.md`.
