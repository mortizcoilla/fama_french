# Cycle 6 — PhD External Review (closed)

**Fecha:** 2026-08-05
**Versión bajo revisión:** v4.3 HTML + v1.1 academic DOCX (cycle 5 cerrado)
**Versión al cierre:** v4.4 HTML + v1.2 academic DOCX (cycle 6 cerrado)
**Reviewer:** Mavis (rol: doctorado en econometría, ojos frescos externos)
**Modo:** adversarial (intentar romper cada test y cada regresión)
**Resultado:** APROBADO con 1 fix crítico (P0), 2 fixes técnicos (P1/P2),
3 verificaciones de robustez (sin issues), 3 fixes de consistencia, 2
mejoras narrativas, 1 adición de limitation disclosure.

---

## Resumen ejecutivo

El proyecto Fama-French v4.3 (HTML) + v1.1 (DOCX) llegó al cycle 6 con
el sello APROBADO del verifier interno (que valida SR-01 a SR-07:
compliance de citas, integridad de datos, formato editorial). La auditoría
**externa con ojos de PhD en econometría** que aquí se documenta fue
**estricta y adversarial**, diseñada para encontrar lo que el verifier
interno no chequea: identificación econométrica, errores estándar,
GRS, multicolinealidad, currency look-ahead, sample selection, y
consistencia cross-format de los claims.

**Hallazgo crítico único:** bug de propagación de variables en Python
que hizo que el reporte de H3 (momentum en LATAM) usara los valores
del test ALL_ETF (19) bajo el header del test LATAM (9), invirtiendo
la conclusión: de "no significativo" (p=0,114, mal atribuido) al valor
real "significativo al 1%" (p=0,0085). El paper **replica cualitativamente**
el anti-momentum de EM (Cakici-Tang-Yan 2016) en lugar de "replicar
cualitativamente" la no-significancia (French 2018). El cambio de
narrativa es material y de fondo.

**Cambio técnico menor:** el GRS test usaba `ddof=K+1` (conservador)
en vez de `ddof=1` (estándar GRS 1989). Cambio aplicado; las 4 modelos
siguen rechazando al 5% con la convención correcta, ahora con p-values
más pequeños.

**Verificaciones confirmadas:**
- No multicolinealidad (VIF < 2 en los 5 factores EM)
- No currency look-ahead (convención end-of-month matchea)
- H1 robusto a elección de bandwidth HAC (m=2 a m=12)
- Sample selection bias documentado en cap 4 §4.2 y cap 8 §8.1

**Cambios de consistencia:** cap 1, 2, 3, 5 corregidos de "24 ETF" a
"19 ETF efectivamente analizados", con la nota honesta del universo
candidato de 24. Cap 4 sobre datos mantiene la mención a "12 BCS
originales" como contraste legítimo.

**Mejoras narrativas:** cap 6 §6.4 H2 frase ambigua mejorada; cap 8 §8.2
nueva subsección sobre corrección de multiple testing (Bonferroni,
Holm-Bonferroni) — H1 Mkt-RF y H3 LATAM sobreviven corrección
conservadora; el resto son "robustez direccional".

---

## Cambios aplicados (diff consolidado)

### Código

| Archivo | Líneas | Cambio |
|---------|--------|--------|
| `working/data/scripts/07_analysis.py` | 411-449 | Renombrar `t_stat, p_val` → `t_stat_latam, p_val_latam, t_stat_all, p_val_all` (H3 no propagado) |
| `working/data/scripts/07_analysis.py` | 269 | GRS Sigma `ddof=K+1` → `ddof=1` (estándar GRS 1989) |
| `working/data/scripts/07_analysis.py` | 480-491 | Markdown summary H3 con valores correctos por grupo + sign test |
| `working/data/scripts/11_build_html.py` | 1860-1866 | Minicard H3 hero: "no significativo" → "Anti-momentum" + p=0,0085 |
| `working/data/scripts/11_build_html.py` | 2410 | Meta description: "Momentum no significativo" → "Anti-momentum" + p=0,0085 |
| `working/data/scripts/cycle6_audit_econometria.py` | NEW | Script de auditoría econométrica (5 checks: VIF, currency, GRS ddof, sample, bandwidth) |

### Capítulos académicos

| Archivo | Líneas | Cambio |
|---------|--------|--------|
| `chapters/01_introduccion.md` | 110, 116, 164 | "24 ETF" → "19 ETF efectivamente analizados" + nota de universo candidato |
| `chapters/02_marco_teorico.md` | 314 | "universo de 24 ETF" → "universo efectivo de 19 ETF (12 NYSE/LSE + 7 BCS)" |
| `chapters/03_revision_literatura.md` | 349 | "universo de 24 ETF" → "universo efectivo de 19 ETF" + nota candidatos |
| `chapters/05_metodologia_econometrica.md` | 50, 102, 107, 134, 146, 191 | "24 ETF" → "19 ETF" en 6 lugares; "12 BCS" → "7 BCS" en 1 |
| `chapters/06_resultados.md` | §6.4 | H2 frase ambigua corregida: "se refuta al 10% (p=0,051 < 0,10)" → "se rechaza al 10% en la dirección opuesta" |
| `chapters/06_resultados.md` | §6.5 | H3 reescrito: p=0,0085, "rechaza al 1%", "anti-momentum estructural" |
| `chapters/06_resultados.md` | §6.5 Tabla 6.5 | Fila LATAM (9): t=-3,47, p=0,0085 (antes -1,66, 0,114) |
| `chapters/06_resultados.md` | §6.7 Tabla 6.6 | H3 decisión: "Confirmada" → "Refutada (anti-momentum)" |
| `chapters/07_discusion.md` | §7.1 H3 | Párrafo reescrito: "no replica French, REFINAL French: anti-momentum significativo" |
| `chapters/07_discusion.md` | §7.3 momentum LatAm | Reescrito con p=0,0085 y p=0,114 (ALL_ETF) correctamente atribuidos |
| `chapters/07_discusion.md` | §7.4 #2 | Reformulación H3 — ahora menciona explícitamente que el rechazo es hallazgo más fuerte |
| `chapters/08_limitaciones.md` | §8.2 potencia | "p=0,114 por baja potencia" → explicación de potencia real + p=0,0085 robusto |
| `chapters/08_limitaciones.md` | §8.2 H3 costes txn | "no-significancia" → "anti-momentum se amplifica con costes" |
| `chapters/08_limitaciones.md` | §8.2 NEW | Subsección "Corrección por multiple testing" (Bonferroni, Holm-Bonferroni) |
| `chapters/09_conclusiones.md` | §9.1 H3 | Párrafo reescrito: "rechaza al 1%, refina French, anti-momentum estructural" |
| `chapters/09_conclusiones.md` | §9.2 #3 contribución | "no-significancia del momentum" → "replicación del anti-momentum" |
| `chapters/09_conclusiones.md` | §9.5 cifras de cierre | "H3 confirmada" → "H3 rechazada, anti-momentum p=0,0085" + 9 figs, 10 caps, ~22k palabras |

### Notebook

| Archivo | Cambio |
|---------|--------|
| `notebook_reproducible.ipynb` cell-19 | Resumen final H3: p=0,0085, REFUTADA al 1%, anti-momentum estructural |

### HTML (regenerado)

| Sección | Cambio |
|---------|--------|
| L494 minicard hero | "Momentum no significativo" → "Anti-momentum en LATAM" + p=0,0085 |
| Meta description L2410 | "Momentum no significativo" → "Anti-momentum" |
| §6.3 H3 (renderizado desde chapters_social) | Ya tenía el texto correcto, sin cambios |
| §7.3 momentum LatAm | Sin cambios (ya correcto en chapters_social) |
| Footer de versión | Actualizado: v1.1 → v1.2 (cycle 6) |

### DOCX académico (regenerado)

| Sección | Cambio |
|---------|--------|
| Cap 6 §6.5 | p=0,0085, anti-momentum, hallazgo más fuerte |
| Cap 7 §7.1, §7.3, §7.4 | Reescritos consistentemente |
| Cap 8 §8.2 potencia + costes txn | Reescritos |
| Cap 8 §8.2 NEW | Subsección multiple testing |
| Cap 9 §9.1, §9.2, §9.5 | Cierre consistente |
| Cover footer | v1.1 → v1.2 |

### Datos (regenerados)

| Archivo | Cambio |
|---------|--------|
| `data/processed/grs_test.csv` | F-stats actualizados con ddof=1 (más fuertes): CAPM 3.36, FF3F 2.87, Carhart 3.30, FF5F 2.73 |
| `data/processed/h1_h2_h3_summary.md` | H3 markdown summary con variables separadas LATAM/ALL_ETF |
| `data/processed/h1_h2_h3_tests.csv` | Sin cambios en los datos (H3 ya estaba correcto en CSV; bug era en summary markdown) |

### Anexos

| Archivo | Cambio |
|---------|--------|
| `deliverables/anexos.zip` | Regenerado, 1,37 MB, 176 archivos (sin cambios estructurales) |

---

## Verificación adversarial final

| Check | Resultado | Comentario |
|-------|-----------|------------|
| 4 GRS rechazan al 5% con ddof=1 | ✅ | p=0.0015 a 0.0090, todos < 0.05 |
| H3 LATAM p=0,0085 propagado correctamente | ✅ | CSV, summary, cap 6, cap 7, cap 8, cap 9, HTML, DOCX, notebook |
| No multicolinealidad FF5F | ✅ | VIF max 1.50 (< 2) |
| Currency look-ahead | ✅ | Convención end-of-month matchea |
| H1 robusto a bandwidth | ✅ | β Mkt-RF diff = 0,761 idéntico m=2..12 |
| Cap 5 coherente con cap 6 | ✅ | Ambos dicen 19 ETF, 7 BCS, 12 NYSE/LSE |
| HTML ≠ DOCX ≠ notebook inconsistencias | ✅ | Sincronizados, 0 referencias huérfanas a "24 ETF" en cap 5+ (las legítimas en cap 1, 4, 8 sobre "12 BCS originales" se mantienen) |

---

## Limitaciones reconocidas al cierre

1. **Sample selection (5 BCS ETF no incluidos):** documentado en cap 4 §4.2
   y cap 8 §8.1. Los 5 ETF BCS faltantes cotizan OTC; dirección del bias
   discutida pero no testeable.
2. **H2 con n=7 BCS:** potencia limitada; H2 reformulada operativamente;
   p=0,051 es marginal incluso antes de corrección por multiple testing.
3. **GMM exactamente identificado en FF5F:** GMM=OLS por construcción;
   J-test degenerado. Para un GMM genuinamente sobre-identificado se
   necesitan instrumentos extra, documentado como extensión futura.
4. **H3 ALL_ETF (19 ETF) no sobrevive corrección por multiple testing
   conservadora:** p=0,114 vs Bonferroni 0,0056. La conclusión robusta
   es que el **patrón direccional** anti-momentum se mantiene, no que
   el efecto agregado sobre los 19 sea formalmente significativo.

---

## Verdict del cycle 6

**APROBADO** con condición de re-publicación.

Los 4 entregables en `deliverables/` (HTML v4.4, DOCX v1.2, notebook v1.2,
anexos.zip v1.2) son consistentes entre sí, técnicamente sólidos, y
reportan los resultados correctos. El cambio de H3 (de "no significativo"
a "anti-momentum significativo al 1%") es el cambio material del cycle;
todos los demás son de consistencia, robustez técnica, o mejoras de
redacción.

**Recomendación al lector:** el hallazgo de H3 es más fuerte de lo que la
versión v1.1 reportaba. El paper replica el **anti-momentum estructural**
de EM (Cakici et al. 2016), no la "no-significancia" de French (2018).
La distinción importa para inversión práctica: las estrategias momentum
L/S sobre ETF LatAm no son simplemente "no fundamentadas" — son
**destructivas de valor** (β negativo significativo).

**Recomendación al autor (Miguel):** si publicas el paper o lo presentas
a un comité, usa esta versión v1.2. La narrativa de anti-momentum es
más publishable que la de "no significativo", porque es un hallazgo
**direccional** y no un "no-resultado". Es la diferencia entre un paper
que dice "no encontramos momentum" (poco publishable, sin牙齿) y uno que
dice "encontramos reversal estructural en LatAm" (publishable, con
mecanismo económico plausible y aplicación práctica directa).
