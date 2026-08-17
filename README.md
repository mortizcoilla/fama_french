# Fama-French en ETF con foco Chile — Estado del proyecto

> **Tesis cuantitativa doctoral** sobre la aplicabilidad de los modelos
> factoriales (CAPM, FF3F, FF5F, Carhart 4F) a un universo de ETF con
> foco Chile. Versión canónica: **v1.3 académico + v4.5 HTML** (cycle 7
> cerrado, agosto 2026). **Title:** *El factor que divide a Chile*.
> **Subtítulo:** *Common Risk Factors, Chile edition* (eco invertido de
> Fama-French 1993).

---

## 📌 Estado actual (cycle 7, agosto 2026)

| Entregable | Versión | Tamaño | SHA256 (primeros 8) | Status |
|---|---|---|---|---|
| `deliverables/working_paper.html` | v4.5 producto | 234 KB | `E1C5A82A` | ✅ LinkedIn-ready, D3 charts, KaTeX |
| `deliverables/working_paper_academic.docx` | v1.3 académico | 284 KB | `E1C5A82A` | ✅ Template académico publishable |
| `deliverables/notebook_reproducible.ipynb` | v1.3 | 43 KB | `E1C5A82A` | ✅ Ejecutable, 25 celdas |
| `deliverables/anexos.zip` | v1.3 | 1,68 MB | n/a | ✅ 168+ archivos |

**Cambio fundamental en cycle 7:** las conclusiones de las 3 hipótesis se
volvieron más conservadoras y honestas después de la revisión externa
(`reviews/review_econometrica_externa.md`). El rechazo de los modelos en
conjunto (GRS) desapareció cuando se corrigió la inconsistencia de la RF
entre jurisdicciones. La H1 se confirma pero con descomposición 62%
denominación cambiaria + 38% microestructura.

---

## 🗂️ Estructura del proyecto (reorganizada en cycle 7)

```
Fama-French/
├── README.md                  ← este archivo
├── GOVERNANCE.md              ← reglas SR-01..SR-07 y flujo de ciclos
├── OUTLINE.md                 ← outline detallado de los 10 capítulos
│
├── manuscript/                ← fuente académica (md)
│   ├── chapters/              ← versión académica completa (10 caps, ~22k palabras)
│   ├── chapters_social/       ← versión social media (3k palabras, alimenta HTML)
│   └── notes/                 ← borradores excluidos del manuscrito final
│
├── scripts/                   ← pipeline reproducible (Python 3.11+)
│   ├── 01-06: descarga y limpieza de datos
│   ├── 07_analysis.py         ← regresiones + GRS + H1-H2-H3
│   ├── 08_figures.py          ← figuras PNG (legacy)
│   ├── 11_build_html.py       ← genera working_paper.html con D3 + KaTeX
│   ├── 12_build_notebook.py   ← genera notebook reproducible
│   ├── 13_build_anexos.py     ← genera anexos.zip
│   ├── 16_build_academic_docx.py ← genera DOCX académico
│   ├── 17_corrections_cycle7.py  ← regenera todos los CSV corregidos
│   ├── 18-21: cycle 7 (tabla agregados, notebook, HTML patch, anexos)
│   ├── cycle6_audit_econometria.py  ← audit PhD externo (cycle 6)
│   └── cycle6_docx_diag.py    ← diagnóstico del DOCX
│
├── data/
│   ├── raw/                   ← datos crudos (Yahoo, KF, mindicador.cl, etc.)
│   └── processed/             ← CSVs limpios + JSON para D3
│       ├── bootstrap_inference.csv   ← IC 95% bootstrap bloques
│       ├── data_quality.csv         ← % retornos cero por ETF
│       ├── dimson_betas.csv         ← β con lead/lag del mercado
│       ├── grs_subuniverses.csv     ← GRS por sub-universo (BCS, NYSE/LSE)
│       ├── regression_diagnostics.csv
│       ├── etf_regressions.csv      ← 76 regresiones (19 ETF × 4 modelos)
│       ├── metrics/                 ← 12 métricas de performance
│       ├── regressions/             ← output del 07_analysis
│       └── gmm/                     ← robustez GMM
│
├── notebooks/
│   └── notebook_reproducible.ipynb   ← entregable ejecutable
│
├── assets/                    ← favicon, og-image, math_png (PNG de ecuaciones)
├── figures/                   ← charts PNG legacy (cap 4-8)
│
├── deliverables/              ← productos finales (4 archivos)
│   ├── working_paper.html
│   ├── working_paper_academic.docx
│   ├── notebook_reproducible.ipynb
│   └── anexos.zip
│
├── docs/                      ← documentación estable
│   ├── etf_universe.md         ← universo candidato BCS + NYSE/LSE
│   └── sources_log.md         ← bitácora de 48 papers verificados
│
├── reviews/                   ← bitácora de auditorías externas
│   ├── review_econometrica_externa.md  ← revisión del cycle 7 (severo)
│   ├── cycle_7_corrections.md          ← fixes aplicados en cycle 7
│   └── cycle_6_phd_review/             ← outputs del cycle 6
│
└── archive/                   ← snapshots históricos
    ├── working_paper.html             ← v4.4 (pre-cycle 7)
    ├── working_paper_academic.docx    ← v1.2 (pre-cycle 7)
    ├── cycles/                        ← cycles 1-5 cerrados
    └── processed_v1_pre_cycle7/      ← CSVs anteriores a las correcciones
```

---

## 📜 Historial de cycles

| Cycle | Foco | Estado al cierre |
|---|---|---|
| 1 | Fundación: estructura, sources_log, universo ETF, caps 1-2 | ✅ Cerrado |
| 2 | Revisión literatura (40-60 papers), caps 3 y 5 | ✅ Cerrado |
| 3 | Datos (descarga, limpieza), caps 4 y 6 (v1 resultados) | ✅ Cerrado |
| 4 | Discusión, working paper HTML, notebook, zip | ✅ Cerrado (v1.0) |
| 5 | Robustez cambiaria post-hoc, formato editorial, social media | ✅ Cerrado (v1.1 académico + v3.0 HTML) |
| 5+ a 5+++++ | Polish editorial (hero, KaTeX, D3 treemap, sec3 colapsable) | ✅ Cerrado (v4.3 HTML) |
| **6** | **PhD external review (ojos frescos, adversarial)** | ✅ **Cerrado (v1.2 + v4.4)** |
| **7** | **Correcciones econométricas (signo conversión, RF coherente, Dimson, bootstrap, GRS estándar)** | ✅ **Cerrado (v1.3 + v4.5)** |

---

## 🔬 Hallazgos clave consolidados (cycle 7, canónicos)

### H1 — Diferencial jurisdiccional de β Mkt-RF (CONFIRMADA con descomposición)

| Grupo | β Mkt-RF (FF3F) | t | p | Bootstrap IC 95% |
|---|---|---|---|---|
| BCS (n=7) | 0,238 | — | — | — |
| NYSE/LSE (n=12) | 0,995 | — | — | — |
| **Diferencial** | **0,756** | 5,75 | 0,0008 | [0,582; 0,874] ✓ |

**Descomposición del diferencial (nueva, cycle 7):**
- **~62% denominación cambiaria** (componente de denominación
  +0,44 a +0,51 por ETF BCS, media +0,47)
- **~38% microestructura** (trading no sincrónico, 18% retornos cero en BCS)
- **Lectura refinada:** *"el factor que divide a Chile es primero el
  peso y la liquidez, no el riesgo fundamental"*

**Par ECH controlado por subyacente:**
- IT NOW IPSA (USD-equiv) β=1,040 ≈ ECH-USD β=0,993 (diferencial ≈ 0)
- El diferencial **del par** es denominación + trading no sincrónico,
  no riesgo fundamental

### H2 — Smart beta mirage (NO CONCLUYENTE)

| | OLD (RF inconsistente) | NEW (RF coherente) |
|---|---|---|
| α FF5F BCS | +4,11%/año | **+1,57%/año** |
| α FF5F NYSE/LSE | −1,68%/año | −1,68%/año |
| t / p | −2,31 / 0,051 | −1,32 / **0,226** |
| Bootstrap IC 95% | — | [−2,09; 7,64] incluye 0 |

~60% del alpha BCS era artefacto de descontar la RF USD a retornos CLP.

### H3 — Momentum LATAM (SUGERENTE, no sobrevive Holm)

| | OLD | NEW |
|---|---|---|
| media t-Mom | −0,944 | −0,905 |
| p (1-muestra) | 0,0085 | 0,0103 |
| Binomial (7/9) | 0,1797 | 0,1797 |
| Holm 5% | Sí (marginal) | **No** (umbral 0,0100, falla por 0,0003) |
| Bootstrap bloques IC 95% | — | [−2,125; 0,547] incluye 0 |

Evidencia sugerente de anti-momentum (significativa al 5% sin corregir,
7/9 negativos), pero **no sobrevive** corrección por multiple testing
ni bootstrap de bloques.

### GRS — Con RF coherente, ningún modelo se rechaza

| Modelo | OLD F (p) | NEW F (p) |
|---|---|---|
| CAPM | 3,29 (0,0018) | 0,53 (0,926) |
| FF3F | 2,70 (0,0085) | 0,72 (0,765) |
| Carhart | 3,03 (0,0042) | 0,88 (0,606) |
| FF5F | 2,45 (0,0172) | 0,92 (0,573) |

**Advertencia:** cond(Σ) ≈ 2,6×10⁴–3,8×10⁴ (N=19, T=50) → test con baja
potencia y mal condicionado; la no-rechazo no es evidencia fuerte de
pricing correcto.

### Robustez cambiaria §8.4 (corregida)

| Serie | Media %/m | β(Mkt-RF) FF3F | α FF3F %/año |
|---|---|---|---|
| ECH-USD | 0,379 | 0,993 | −6,87 |
| IT NOW IPSA (CLP) | 0,581 | 0,588 | −3,42 |
| IT NOW IPSA (USD-equiv) | **0,340** | **1,040** | −7,71 |

(OLD incorrecto: USD-equiv 1,04%/m, β=0,11, α=+8,20%/año — el bug P0-1
invertía el signo de la conversión).

---

## 🛠️ Scripts disponibles (cómo regenerar todo)

```bash
# Pipeline core
python scripts/07_analysis.py          # 76 regresiones + GRS + H1-H2-H3
python scripts/17_corrections_cycle7.py # regenera todos los CSV corregidos
python scripts/18_table_aggregates.py  # tablas agregadas desde CSV
python scripts/15_prep_d3_data.py      # JSON para visualizaciones D3
python scripts/15_prep_d3_extra.py     # JSON extra (bibliografía, métricas)

# Build deliverables
python scripts/19_build_notebook_cycle7.py # notebook ejecutable
python scripts/20_patch_html_cycle7.py    # HTML con correcciones
python scripts/21_build_anexos_cycle7.py   # zip de anexos
python scripts/11_build_html.py           # HTML base (alternativa)
python scripts/16_build_academic_docx.py   # DOCX académico

# Audit
python scripts/cycle6_audit_econometria.py # 5 checks: VIF, currency, GRS, etc.
python scripts/cycle6_docx_diag.py         # diagnóstico DOCX
```

---

## 📚 Bibliografía

- 48 papers en `docs/sources_log.md` (FF-001 a FF-048), 47 VERIFICADO + 1 PARCIAL
- Citas en el cuerpo: FF-001, FF-005, FF-006, FF-007, FF-008, FF-009, FF-010,
  FF-011, FF-013, FF-014, FF-018, FF-027, FF-028, FF-030, FF-031, FF-033,
  FF-036, FF-037, FF-040, FF-042, FF-048 (todos en log)
- 4 ejes temáticos: Asset pricing foundations, Smart beta mirage, EM
  integration & LATAM, Value & momentum

---

## 🐛 Lecciones aprendidas (lo que NO se debe repetir)

1. **Auditoría interna ≠ auditoría externa con ojos frescos.** El
   verifier interno del proyecto (que valida SR-01..SR-07: compliance
   de citas, integridad de datos, formato) **NO** verifica la
   corrección econométrica de fondo (signos, unidades, RF coherente,
   consistencia de unidades). El cycle 6 (PhD interno) tampoco lo
   detectó completamente; el cycle 7 (revisor externo independiente)
   encontró 3 P0 que cambiaban conclusiones.

2. **HAC y "no look-ahead" no es lo mismo que "signo correcto".** El
   cycle 6 auditó que la convención de fechas no generaba look-ahead
   bias, pero **no auditó el signo de la capitalización compuesta** de
   la conversión cambiaria. La fórmula `r_USD = r_CLP + r_USDCLP` está
   mal; lo correcto es `r_USD = (1+r_CLP)/(1+r_USDCLP) - 1`.

3. **"Estándar GRS" tiene dos versiones.** El cycle 6 cambió
   `ddof=K+1` → `ddof=1` citando GRS 1989; la revisión externa del
   cycle 7 mostró que el estándar de GRS 1989 / Cochrane 2005 es
   `ddof=K+1`. El cycle 7 revirtió ese cambio. Cuando un audit externo
   contradice un audit interno, **el externo gana** salvo justificación
   técnica explícita.

4. **Tablas hardcodeadas en el texto = tierra fértil para drift entre
   texto y pipeline.** Cycle 7 regeneró la Tabla 6.1 desde CSV.
   Próximo paso: que TODO número en los capítulos se calcule
   programáticamente desde los CSV.

5. **El notebook entregable debe ser ejecutable de verdad.** Cycle 6
   dijo "corregido" pero el notebook tenía `NameError` en una
   ejecución limpia. El cycle 7 lo regeneró de cero
   (`19_build_notebook_cycle7.py`).

---

## 🚀 Pendientes (post-cycle 7)

Ordenados por valor/esfuerzo según `reviews/review_econometrica_externa.md`:

1. **Implementar promesas del cap 5 que no se entregaron:** GRS por
   sub-universo (✅ en cycle 7), test de cartera mimic UMD, H2 con
   pre/post-listing, constantes trimestrales, terciles de AUM, rolling
   betas.
2. **Fama-MacBeth con corrección de Shanken** para inferencia
   transversal de H1/H2/H3 (responde P1-2 del review externo).
3. **GMM sobre-identificado de verdad** (instrumentos con rezagos y
   macro) para hacer el J-test interpretable.
4. **Rolling betas 36m + GRS rodante + Bai-Perron** en betas BCS
   post-2019 (estallido social + pandemia + retiros AFP son
   candidatos de quiebre).
5. **q-factor (Hou-Xue-Zhang)** para ETF con subyacente no-EM
   (NASDAQ 100, Global Equities) cuyos alphas de +10-14%/año son
   probablemente misspecification, no mirage invertido.

---

## 🤖 Agentes Mavis

- **Mavis** (orquestador): este agente
- **Mortadelo** 🐱, **Teodoro**, **Pancho**, **Pilita**: equipo clínico CESFAM Raúl Cuevas (proyecto Login-Automation, no relacionado)
- **Coder**, **Verifier**, **General**: herramientas de uso general

---

## 📅 Línea de tiempo

- **2026-08-01** — Cycle 1: fundación del proyecto
- **2026-08-01** — Cycle 2: revisión de literatura + metodología
- **2026-08-02** — Cycles 3-5: datos, resultados, robustez, formato
  editorial, social media. **v4.3 HTML + v1.1 académico cerrados**
- **2026-08-05** — Cycle 6: PhD external review (Mavis como doctorado
  en econometría). v1.2 + v4.4.
- **2026-08-05** — Cycle 7: correcciones econométricas del revisor
  externo. v1.3 + v4.5. Reestructuración completa del repo
  (`working/` → `manuscript/`, `notebooks/`, `scripts/`, `assets/`,
  `reviews/`, `archive/`).

---

## 📄 Licencia y uso

Tesis de uso académico. No se redistribuye sin autorización del autor.
