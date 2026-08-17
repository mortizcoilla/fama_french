# Cycle 7 — Correcciones econométricas (revisión externa)

**Fecha:** 2026-08-05
**Base:** `reviews/review_econometrica_externa.md`
**Script:** `scripts/17_corrections_cycle7.py` (regenera todos los CSV de `data/processed/`)
**Backup pre-corrección:** `archive/processed_v1_pre_cycle7/`

---

## 1. Correcciones aplicadas

| # | Corrección | Detalle |
|---|-----------|---------|
| P0-1 | **Signo conversión cambiaria** | `r_USD = (1+r_CLP)/(1+r_USDCLP) − 1` (antes se sumaba `r_USDCLP`, invirtiendo el efecto de la depreciación) |
| P0-2 | **RF coherente por jurisdicción** | BCS: TPM del Banco Central de Chile (mindicador.cl, descargada 2026-08-05, `data/raw/macro/tpm_clp_monthly.csv`, media 0,335%/mes); NYSE/LSE: RF de Kenneth French (T-bill USA) |
| P0-3 | **Tablas regeneradas desde CSV** | Tabla 6.1 y párrafos de cap. 6 ahora calculados desde `etf_regressions.csv` |
| P1-1 | **Calidad de datos + Dimson** | `data_quality.csv` (% retornos cero) y `dimson_betas.csv` (β con lead/lag del mercado) |
| P1-2 | **Bootstrap de bloques** | IC 95% para H1/H2/H3 (`bootstrap_inference.csv`, B=500, bloque=12, seed=42) |
| P1-4 | **Binomial H3** | p correcto = 0,1797 (el HTML decía 0,0039) |
| P1-5 | **GRS: convención estándar** | Divisor T−K−1 (`ddof=K+1`), estándar GRS (1989) / Cochrane (2005). Se revierte el "fix" del cycle 6. Ω sin constante. Validado: con la convención antigua el código reproduce F=3,2903 exacto |
| P1-6 | **GRS por sub-universo** | `grs_subuniverses.csv` (prometido en cap. 5 §5.3) |
| — | **Métricas 11-12** | upside/downside capture añadidas (faltaban) |
| — | **Holm** | corrección por multiple testing integrada en `h1_h2_h3_tests.csv` |

## 2. Resultados corregidos (canónicos, cycle 7)

### H1 — diferencial de betas (nativo)

| Factor | β BCS | β NYSE/LSE | diff | t | p | MW p | Holm 5% | Bootstrap IC 95% |
|--------|-------|------------|------|---|---|-----|--------|------------------|
| Mkt-RF | 0,238 | 0,995 | 0,756 | 5,75 | 0,0008 | <0,001 | **Sí** | [0,582; 0,874] ✓ |
| SMB | 0,199 | −0,098 | −0,297 | −2,99 | 0,0135 | 0,0098 | No | — |
| HML | 0,091 | 0,472 | 0,381 | 2,01 | 0,0607 | 0,2614 | No | — |

**Descomposición cambiaria (nueva):** componente de denominación ≈ **+0,44 a +0,51** por ETF BCS (media +0,47). β BCS USD-equivalente ≈ 0,71 → diferencial jurisdiccional residual ≈ **0,28** (62% del diferencial bruto es denominación, 38% microestructura).

**Par ECH controlado por subyacente:** IT NOW USD-equiv β=1,040 ≈ ECH-USD β=0,993 (diferencial ≈ 0). Y con betas de Dimson, BCS-12 ECH-CLP β: 0,604 → **0,982** ≈ ECH-USD 0,962: el diferencial residual del par es **trading no sincrónico** (18% de retornos cero), no riesgo fundamental.

### H2 — smart beta mirage

| | OLD (RF inconsistente) | NEW (RF coherente) |
|---|---|---|
| α FF5F BCS | +4,11%/año | **+1,57%/año** |
| α FF5F NYSE/LSE | −1,68%/año | −1,68%/año |
| t / p | −2,31 / 0,051 | −1,32 / **0,226** |
| Bootstrap IC 95% | — | [−2,09; 7,64] incluye 0 |

**Decisión nueva:** H2 **no concluyente**. ~60% del alpha BCS era artefacto de la RF.

### H3 — momentum LATAM

| | OLD | NEW |
|---|---|---|
| media t-Mom | −0,944 | −0,905 |
| p (1-muestra) | 0,0085 | 0,0103 |
| Binomial (7/9) | 0,1797 (HTML decía 0,0039 ✗) | 0,1797 |
| Holm 5% | Sí (marginal) | **No** (umbral 0,0100, falla por 0,0003) |
| Bootstrap bloques IC 95% | — | [−2,125; 0,547] incluye 0 |

**Decisión nueva:** evidencia **sugerente** de anti-momentum (significativa al 5% sin corregir, 7/9 negativos), pero **no sobrevive** corrección por multiple testing ni bootstrap de bloques.

### GRS

| Modelo | OLD F (p) — RF inconsistente | NEW F (p) — RF coherente |
|--------|------------------------------|--------------------------|
| CAPM | 3,29 (0,0018) | 0,53 (0,926) |
| FF3F | 2,70 (0,0085) | 0,72 (0,765) |
| Carhart | 3,03 (0,0042) | 0,88 (0,606) |
| FF5F | 2,45 (0,0172) | 0,92 (0,573) |

**Decisión nueva:** con RF coherente, **ningún modelo se rechaza** (tampoco en sub-universos). El rechazo original era en gran parte artefacto de descontar la RF USD a retornos CLP. Advertencia: cond(Σ) ≈ 2,6×10⁴–3,8×10⁴ (N=19, T=50) → test con baja potencia y mal condicionado; la no-rechazo no es evidencia fuerte de pricing correcto.

### Robustez cambiaria §8.4 (corregida)

| Serie | Media %/m | β(Mkt-RF) FF3F | α FF3F %/año |
|-------|-----------|----------------|--------------|
| ECH-USD | 0,379 | 0,993 | −6,87 |
| IT NOW IPSA (CLP) | 0,581 | 0,588 | −3,42 |
| IT NOW IPSA (USD-equiv) | **0,340** | **1,040** | −7,71 |

(OLD incorrecto: USD-equiv 1,04%/m, β=0,11, α=+8,20%/año.)

## 3. Cambios de conclusión que se propagan a los textos

1. **H1:** confirmada en moneda nativa, pero se descompone: 62% denominación cambiaria + 38% microestructura (trading no sincrónico documentado con Dimson). Nueva lectura: *"el factor que divide a Chile es primero el peso y la liquidez, no el riesgo fundamental"*.
2. **H2:** de "refutada al 10%" a **no concluyente**.
3. **H3:** de "anti-momentum al 1%" a **sugerente** (no sobrevive Holm ni bootstrap).
4. **GRS:** de "4/4 modelos rechazan" a **no se rechaza con RF coherente** (test mal condicionado).
5. **§8.4:** de "H1 sobrevive el test cambiario" a **"el diferencial del par es denominación + trading no sincrónico"**.
6. **Tabla 6.1:** R² y alphas regenerados (los R² reportados eran ~5× menores que los reales).
7. **JB:** rechaza en 27/76 al 0,1% (41/76 al 5%), no "en todas".

## 4. Fuente nueva

- **TPM Chile** — mindicador.cl API (datos Banco Central de Chile), descargada 2026-08-05. Proxy de la tasa de depósitos a plazo a 30 días prometida en cap. 5 §5.1. `data/raw/macro/tpm_clp_monthly.csv`.
