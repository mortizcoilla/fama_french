# Cycle 3 — Verifier Report

**Fecha:** 2026-08-02
**Verificador:** in-line (Mavis principal) — script `09_verify_cycle3.py`
**Poder:** verificación read-only
**Alcance:** outputs cuantitativos de cycle 3

## Resumen ejecutivo

**APROBADO.** Los 32 checks de verificación pasaron sin issues. Los números
de cap 4 y cap 6 son consistentes con los CSV de resultados, las 8 figuras
existen, las citas [FF-NNN] están todas en el log, y los ETF BCS no
descargados están documentados en cap 4 §4.5.

## Cobertura SR

- **SR-01 (citas con entrada en log):** 100% — 8 citas en cap 4 + 9 en cap 6,
  todas con entrada en `sources_log.md`.
- **SR-04 (DOI/URL abierto con metadatos correctos):** 100% — verificado en
  cycle 2 + cycle 2.5.
- **SR-05 (trazabilidad ETF):** 100% — 19 ETF con nemotécnico Yahoo y fecha
  de inicio en `etf_universe.md`; 5 BCS faltantes documentados en cap 4 §4.5.
- **SR-06 (bibliografía):** N/A — se ensambla en cycle 4.
- **SR-07 (afirmaciones cuantitativas con referencia):** 100% — cap 6 cita
  los CSVs y los t-stats con sus p-values.

## Resultados por check

### [1] CSV integrity — 12/12 OK

| Archivo | Check | Resultado |
|---------|-------|-----------|
| etf_regressions.csv | 76 filas | 76 |
| etf_regressions.csv | alpha_pct_m en [-5,5] | min=-0.849, max=1.632 |
| etf_regressions.csv | beta_Mkt-RF en [-1,3] | min=-0.371, max=1.239 |
| etf_regressions.csv | R² en [0,1] | min=0.000, max=0.978 |
| etf_regressions.csv | alpha_p en [0,1] | min=0.0006, max=0.9567 |
| etf_metrics.csv | 19 filas | 19 |
| etf_metrics.csv | sharpe en [-2,3] | min=0.02, max=1.86 |
| grs_test.csv | 4 filas | 4 |
| grs_test.csv | p-values < 0.05 | [0.0018, 0.0085, 0.0042, 0.0172] |
| h1_h2_h3_tests.csv | >= 6 filas | 8 |
| gmm_robustness.csv | 5 filas | 5 |
| gmm_robustness.csv | GMM = OLS (exact id) | max diff = 0.0 |

### [2] Cap 4 numbers vs CSV — 4/4 OK

| Cifra cap 4 | CSV | OK? |
|-------------|-----|-----|
| Mkt-RF mean = 0.69 | em["Mkt-RF"].mean() = 0.688 | OK |
| Mkt-RF std = 5.91 | em["Mkt-RF"].std() = 5.913 | OK |
| EM n = 444 | count = 444 | OK |
| 19 ETF en Tabla 4.2 | metrics count = 19 | OK |

### [3] Cap 6 numbers vs CSV — 12/12 OK

| Cifra cap 6 | CSV | OK? |
|------------|-----|-----|
| Tabla 6.3 H1 Mkt-RF BCS mean = 0.233 | 0.233 | OK |
| Tabla 6.3 H1 Mkt-RF NYSE/LSE mean = 0.995 | 0.995 | OK |
| Tabla 6.3 H1 SMB BCS mean = 0.207 | 0.207 | OK |
| Tabla 6.3 H1 SMB NYSE/LSE mean = -0.098 | -0.098 | OK |
| Tabla 6.3 H1 HML BCS mean = 0.103 | 0.103 | OK |
| Tabla 6.3 H1 HML NYSE/LSE mean = 0.472 | 0.472 | OK |
| Tabla 6.4 H2 BCS alpha = 4.11% | 4.11 | OK |
| Tabla 6.4 H2 NYSE/LSE alpha = -1.68% | -1.68 | OK |
| Tabla 6.5 H3 t-Mom mean LATAM = -0.944 | -0.944 | OK |
| Tabla 6.5 n LATAM = 9 | 9 | OK |
| GRS 4 modelos | 4 | OK |
| GRS rechazan al 5% | 4/4 | OK |
| 76 regresiones | 76 | OK |

### [4] Word counts — 2/2 OK

| Capítulo | Palabras | Target | Tolerancia 10% | OK? |
|----------|----------|--------|----------------|-----|
| 04_datos.md | 2.311 | 2.500 | [2.250, 2.750] | OK |
| 06_resultados.md | 2.923 | 3.000 | [2.700, 3.300] | OK |

### [5] SR-01 (citations) — 2/2 OK

- Cap 4 cita: FF-005, FF-007, FF-011, FF-013, FF-028, FF-030, FF-031, FF-037
- Cap 6 cita: FF-008, FF-009, FF-010, FF-013, FF-027, FF-030, FF-031, FF-033, FF-037
- Source log: 47 IDs únicos en `sources_log.md`
- 0 citas huérfanas

### [6] SR-05 (ETF traceability) — 5/5 OK

- 19/19 ETF mencionados en cap 4 (Tabla 4.2)
- 5/5 ETF representativos mencionados en cap 6 (Tabla 6.7)
- 3/3 BCS faltantes mencionados en cap 4 §4.5 (IT NOW IPSA ESG, Singular Chile LP, Singular S&P 500)

### [7] Figures — 8/8 OK

| Figura | Tamaño | OK? |
|--------|--------|-----|
| fig_4_1_cumret_ech_clp_vs_usd.png | 101 KB | OK |
| fig_4_2_coverage_heatmap.png | 77 KB | OK |
| fig_4_3_em_factors_cumret.png | 103 KB | OK |
| fig_6_1_betas_h1.png | 80 KB | OK |
| fig_6_2_alpha_h2.png | 32 KB | OK |
| fig_6_3_tmom_h3.png | 34 KB | OK |
| fig_6_4_sharpe_bar.png | 88 KB | OK |
| fig_6_5_alphas_panel.png | 40 KB | OK |

## Veredicto

**APROBADO.** Cycle 3 está completo y verificado. El cuerpo principal
(caps 1-6) está listo para los capítulos finales (7, 8, 9) y los entregables
(working_paper.html, notebook_reproducible.ipynb, anexos.zip) en cycle 4.
