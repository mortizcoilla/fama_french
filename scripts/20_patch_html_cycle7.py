#!/usr/bin/env python3
"""Cycle 7 — Parche integral del working paper HTML.

- Reemplaza bloques de prosa con las conclusiones corregidas del cycle 7.
- Regenera los bloques JSON de window.D3_DATA (hero, h1, h2, h3, universe,
  currency) desde los CSV canónicos de data/processed/.
- Reemplaza los bloques 'Verificación estadística formal' H1/H2/H3 con
  estadísticos recomputados (Welch, Holm, bootstrap de bloques, binomial).

Uso:  python scripts/20_patch_html_cycle7.py
Ejecutar desde cualquier cwd; el script localiza la raíz del proyecto.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import pandas as pd

try:
    from scipy import stats as sstats  # type: ignore
    HAVE_SCIPY = True
except Exception:
    HAVE_SCIPY = False

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "deliverables" / "working_paper.html"
PROC = ROOT / "data" / "processed"

report: list[str] = []
errors: list[str] = []


def fmt(x: float, nd: int = 2) -> str:
    """Formato español con coma decimal."""
    s = f"{x:,.{nd}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s


def replace_once(text: str, old: str, new: str, tag: str) -> str:
    if old not in text:
        errors.append(f"NO ENCONTRADO: {tag}")
        return text
    report.append(f"OK: {tag}")
    return text.replace(old, new, 1)


# --------------------------------------------------------------------------
# Cargar datos canónicos
# --------------------------------------------------------------------------
reg = pd.read_csv(PROC / "regressions" / "etf_regressions.csv")
met = pd.read_csv(PROC / "metrics" / "etf_metrics.csv")
h_tests = pd.read_csv(PROC / "h1_h2_h3_tests.csv")
boot = pd.read_csv(PROC / "bootstrap_inference.csv")
ech_cur = pd.read_csv(PROC / "currency" / "ech_currency_regressions.csv")
ech_adj = pd.read_csv(PROC / "ech_currency_adjusted.csv")


def jur(etf: str) -> str:
    return "BCS" if etf.startswith("BCS-") else "NYSE/LSE"


ff3f = reg[reg.model == "FF3F"].copy()
ff5f = reg[reg.model == "FF5F"].copy()
carh = reg[reg.model == "Carhart4F"].copy()
for df in (ff3f, ff5f, carh):
    df["jurisdiction"] = df.etf.map(jur)

bcs_b = ff3f.loc[ff3f.jurisdiction == "BCS", "beta_Mkt-RF"]
nys_b = ff3f.loc[ff3f.jurisdiction == "NYSE/LSE", "beta_Mkt-RF"]

h1_row = h_tests[(h_tests.hypothesis == "H1") & (h_tests.test == "diff_beta(Mkt-RF)")].iloc[0]
h1_smb = h_tests[(h_tests.hypothesis == "H1") & (h_tests.test == "diff_beta(SMB)")].iloc[0]
h1_hml = h_tests[(h_tests.hypothesis == "H1") & (h_tests.test == "diff_beta(HML)")].iloc[0]
h2_row = h_tests[h_tests.hypothesis == "H2"].iloc[0]
h3_row = h_tests[h_tests.hypothesis == "H3"].iloc[0]

boot_h1 = boot[boot.statistic.str.startswith("H1_")].iloc[0]
boot_h2 = boot[boot.statistic.str.startswith("H2_")].iloc[0]
boot_h3 = boot[boot.statistic.str.startswith("H3_LATAM") | boot.statistic.str.startswith("H3_")].iloc[0]

# Welch df y Cohen d para H1
n1, n2 = len(bcs_b), len(nys_b)
v1, v2 = bcs_b.var(ddof=1), nys_b.var(ddof=1)
welch_df = (v1 / n1 + v2 / n2) ** 2 / ((v1 / n1) ** 2 / (n1 - 1) + (v2 / n2) ** 2 / (n2 - 1))
pooled = math.sqrt(((n1 - 1) * v1 + (n2 - 1) * v2) / (n1 + n2 - 2))
cohen_h1 = (nys_b.mean() - bcs_b.mean()) / pooled
nsig_bcs = int((ff3f.loc[ff3f.jurisdiction == "BCS", "t_Mkt-RF"].abs() <= 2).sum())
nsig_nys = int((ff3f.loc[ff3f.jurisdiction == "NYSE/LSE", "t_Mkt-RF"].abs() <= 2).sum())

# H2 por grupo (FF5F alpha anualizado)
ff5f["alpha_y"] = ff5f.alpha_pct_m * 12
a_bcs = ff5f.loc[ff5f.jurisdiction == "BCS", "alpha_y"]
a_nys = ff5f.loc[ff5f.jurisdiction == "NYSE/LSE", "alpha_y"]
vb1, vb2 = a_bcs.var(ddof=1), a_nys.var(ddof=1)
nb1, nb2 = len(a_bcs), len(a_nys)
welch_df_h2 = (vb1 / nb1 + vb2 / nb2) ** 2 / ((vb1 / nb1) ** 2 / (nb1 - 1) + (vb2 / nb2) ** 2 / (nb2 - 1))
pooled_h2 = math.sqrt(((nb1 - 1) * vb1 + (nb2 - 1) * vb2) / (nb1 + nb2 - 2))
cohen_h2 = (a_bcs.mean() - a_nys.mean()) / pooled_h2
if HAVE_SCIPY:
    t_bcs1, p_bcs1 = sstats.ttest_1samp(a_bcs, 0)
    t_nys1, p_nys1 = sstats.ttest_1samp(a_nys, 0)
else:
    t_bcs1 = a_bcs.mean() / (a_bcs.std(ddof=1) / math.sqrt(nb1))
    t_nys1 = a_nys.mean() / (a_nys.std(ddof=1) / math.sqrt(nb2))
    p_bcs1 = p_nys1 = float("nan")

# H3 (9 ETF LATAM, Carhart t_Mom)
LATAM9 = ["NYSE-01 ECH (USD)", "BCS-01 IT NOW S&P IPSA", "NYSE-02 ILF",
          "NYSE-03 EWZ", "BCS-03 IT NOW Chile Dividend", "NYSE-04 EWW",
          "NYSE-05 ARGT", "LSE-11 LTAM", "BCS-12 ECH BCS (CLP)"]
h3_df = carh[carh.etf.isin(LATAM9)].copy()
t_mom = h3_df.t_Mom
mean_t, med_t, std_t = t_mom.mean(), t_mom.median(), t_mom.std(ddof=1)
se_t = std_t / math.sqrt(len(t_mom))
mean_bm = h3_df.beta_Mom.mean()
n_neg = int((t_mom < 0).sum())
n_pos = int((t_mom > 0).sum())
n_sig = int((t_mom.abs() > 2).sum())
sig_etfs = h3_df.loc[h3_df.t_Mom.abs() > 2, "etf"].tolist()
p_binom = 2 * sum(math.comb(9, k) for k in range(max(n_neg, n_pos), 10)) / 512

# --------------------------------------------------------------------------
# 1) Meta tags
# --------------------------------------------------------------------------
html = HTML.read_text(encoding="utf-8")

html = replace_once(html,
    "<meta name='description' content='Common Risk Factors, Chile edition. 19 ETF con foco Chile listados en BCS y NYSE/LSE, 198 meses, 76 regresiones. El factor EM divide el mercado: β Mkt-RF BCS 0,23 vs NYSE/LSE 1,00. El smart beta mirage no se materializa en BCS. Anti-momentum en LATAM (p=0,0085). Visualizaciones D3 interactivas, fórmulas KaTeX.'>",
    "<meta name='description' content='Common Risk Factors, Chile edition. 19 ETF con foco Chile listados en BCS y NYSE/LSE, 198 meses, 76 regresiones HAC. H1 confirmada (β Mkt-RF BCS 0,24 vs NYSE/LSE 1,00, sobrevive Holm) con descomposición cambiaria 62% denominación / 38% microestructura. H2 no concluyente tras corregir la RF (p=0,226). H3 sugerente (p=0,0103). GRS no rechaza ningún modelo. Visualizaciones D3 interactivas, fórmulas KaTeX.'>",
    "meta description")

html = replace_once(html,
    "<meta property='og:description' content='Common Risk Factors, Chile edition. 19 ETF, 198 meses, 76 regresiones. El factor EM divide el mercado: BCS β=0,23 vs NYSE/LSE β=1,00. Smart beta mirage refutado en BCS.'>",
    "<meta property='og:description' content='Common Risk Factors, Chile edition. 19 ETF, 198 meses, 76 regresiones. H1 confirmada con descomposición cambiaria: el factor que divide a Chile es primero el peso. H2 no concluyente, H3 sugerente, GRS no rechaza.'>",
    "og:description")

# --------------------------------------------------------------------------
# 2) Minicards del resumen ejecutivo
# --------------------------------------------------------------------------
html = replace_once(html,
    "<p>BCS $\\beta$ Mkt-RF = 0,23 vs NYSE/LSE = 1,00 (p&lt;0,001). El listing en BCS aísla del factor EM global. Robusto en USD (β=0,11 BCS vs 1,13 ECH-USD).</p>\n<p class='minival'>0,23 vs 1,00 · p&lt;0,001</p>",
    f"<p>BCS $\\beta$ Mkt-RF = {fmt(h1_row.mean_bcs)} vs NYSE/LSE = {fmt(h1_row.mean_nyse_lse)} (p=0,0008; sobrevive Holm). La descomposición cambiaria atribuye ~62% del gap a la denominación en pesos y ~38% a microestructura local: en USD-equivalente, IT NOW IPSA tiene β=1,04 ≈ ECH-USD 0,99.</p>\n<p class='minival'>0,24 vs 1,00 · p=0,0008 · Holm ✓</p>",
    "minicard H1")

html = replace_once(html,
    "<h3>El mirage NO se materializa en BCS</h3>\n<p>α FF5F BCS = +4,11% vs NYSE/LSE = -1,68% (p=0,051). El bajo AUM agregado de BCS preserva el alpha. Contribución publicable: test de esquina al mirage en EM ilíquido.</p>\n<p class='minival'>α BCS +4,11% vs NYSE/LSE -1,68%</p>",
    "<h3>H2 no concluyente tras corregir la RF</h3>\n<p>α FF5F BCS = +1,57% vs NYSE/LSE = -1,68% (p=0,226; IC bootstrap [-2,09; +7,64] incluye el cero). El +4,11% previo era ~60% artefacto de descontar la RF en USD a retornos en CLP. La muestra no resuelve el mirage.</p>\n<p class='minival'>α BCS +1,57% vs NYSE/LSE -1,68% · p=0,226</p>",
    "minicard H2")

html = replace_once(html,
    "<p>t-Mom medio = -0,944 sobre 9 ETF LATAM, p=0,0085 (rechaza H₀ al 1%). El factor UMD es significativamente negativo: 7/9 ETF con t<0. Refina French (2018): no es ausencia, es reversal estructural.</p>\n<p class='minival'>mean t = -0,944 · p = 0,0085</p>",
    f"<p>t-Mom medio = {fmt(mean_t, 3)} sobre 9 ETF LATAM, p=0,0103 — sugerente: no sobrevive la corrección de Holm (falla por 0,0003) y el IC bootstrap [-2,125; +0,547] toca el cero. Patrón consistente con reversal de corto plazo, no concluyente.</p>\n<p class='minival'>mean t = {fmt(mean_t, 3)} · p = 0,0103 · Holm ✗</p>",
    "minicard H3")

# --------------------------------------------------------------------------
# 3) Sección 1 — bullet H3
# --------------------------------------------------------------------------
html = replace_once(html,
    '<li><strong>H3 (momentum LATAM):</strong> el factor momentum (UMD) es **significativamente</li>\n</ul>\n<p>  negativo** en los 9 ETF LATAM (media t = -0,944, p = 0,0085, IC bootstrap 95% = [-1,434, -0,424], anti-momentum). Refina el hallazgo de French (2018) de "no significativo" a "direccionalmente opuesto" en este universo.</p>',
    f'<li><strong>H3 (momentum LATAM):</strong> el factor momentum (UMD) muestra evidencia</li>\n</ul>\n<p>  sugerente de anti-momentum en los 9 ETF LATAM (media t = {fmt(mean_t, 3)}, p = 0,0103; no sobrevive Holm; IC bootstrap 95% = [-2,125; +0,547]). Patrón consistente con reversal de corto plazo, pero no concluyente.</p>',
    "sec1 bullet H3")

# --------------------------------------------------------------------------
# 4) Sección 5.3 — texto GRS
# --------------------------------------------------------------------------
html = replace_once(html,
    "<p>donde $N$ = # ETF, $K$ = # factores, $T$ = # meses. <strong>4/4 modelos rechazan al 5%</strong> — los modelos Fama-French no prican los 19 ETF como conjunto, pero las H1-H3 son contrastables individualmente.</p>",
    "<p>donde $N$ = # ETF, $K$ = # factores, $T$ = # meses. Con la convención estándar (covarianza de residuos con divisor $T-K-1$, $\\Omega$ sin constante) y tasa libre de riesgo homogénea por moneda, <strong>ninguno de los 4 modelos es rechazado al 5%</strong> (F/p: CAPM 0,53/0,926; FF3F 0,72/0,765; Carhart 0,88/0,606; FF5F 0,92/0,573), tampoco en los sub-universos BCS, NYSE/LSE, Chile-pesado, smart beta o LATAM. Los modelos factoriales EM sí capturan conjuntamente los alphas de los 19 ETF.</p>",
    "sec 5.3 GRS texto")

# --------------------------------------------------------------------------
# 5) Sección 6.1 — H1
# --------------------------------------------------------------------------
html = replace_once(html,
    "<h2>6.1 H1 — Diferencial jurisdiccional CONFIRMADO</h2>",
    "<h2>6.1 H1 — Diferencial jurisdiccional CONFIRMADO (con descomposición)</h2>",
    "sec 6.1 heading")

html = replace_once(html,
    """<thead><tr><th>Factor</th><th>BCS $\\bar{\\beta}$</th><th>NYSE/LSE $\\bar{\\beta}$</th><th>t-test p-value</th><th>Decisión</th></tr></thead>
<tbody>
<tr><td>Mkt-RF</td><td><strong>0,23</strong></td><td><strong>1,00</strong></td><td>< 0,001</td><td><strong>Confirmada 5%</strong> ✓</td></tr>
<tr><td>SMB</td><td>0,21</td><td>-0,10</td><td>0,011</td><td>Refutada (signo opuesto)</td></tr>
<tr><td>HML</td><td>0,10</td><td>0,47</td><td>0,068</td><td>Marginal 10%</td></tr>
</tbody></table></div>""",
    f"""<thead><tr><th>Factor</th><th>BCS $\\bar{{\\beta}}$</th><th>NYSE/LSE $\\bar{{\\beta}}$</th><th>Welch p-value</th><th>Decisión (Holm)</th></tr></thead>
<tbody>
<tr><td>Mkt-RF</td><td><strong>{fmt(h1_row.mean_bcs)}</strong></td><td><strong>{fmt(h1_row.mean_nyse_lse)}</strong></td><td>0,0008</td><td><strong>Confirmada 5%</strong> ✓ (sobrevive Holm)</td></tr>
<tr><td>SMB</td><td>{fmt(h1_smb.mean_bcs)}</td><td>{fmt(h1_smb.mean_nyse_lse)}</td><td>0,0135</td><td>Refutada (signo opuesto; no sobrevive Holm)</td></tr>
<tr><td>HML</td><td>{fmt(h1_hml.mean_bcs)}</td><td>{fmt(h1_hml.mean_nyse_lse)}</td><td>0,0607</td><td>Marginal 10%</td></tr>
</tbody></table></div>""",
    "sec 6.1 tabla")

html = replace_once(html,
    "<p>El $\\beta$ Mkt-RF de los ETF BCS es <strong>un cuarto</strong> del de NYSE/LSE. La diferencia es robusta: 0,77 (moneda nativa) y 1,01 (USD, ver §8.4).</p>",
    f"<p>El $\\beta$ Mkt-RF medio de los ETF BCS es <strong>un cuarto</strong> del de NYSE/LSE (diferencia {fmt(h1_row['diff'], 3)}; IC bootstrap 95% [{fmt(boot_h1.ci95_lo, 3)}; {fmt(boot_h1.ci95_hi, 3)}]). La <strong>descomposición del diferencial</strong> (§8.4 corregida) atribuye en promedio +0,47 (≈62%) a la denominación en pesos — el retorno del CLP descorrelaciona al ETF local del factor EM en USD — y el residual ≈38% a microestructura local (thin trading, precios NAV casi estables). En USD-equivalente, IT NOW IPSA muestra β=1,04 ≈ ECH-USD 0,99, y la corrección de Dimson lleva la β del BCS-12 de 0,60 a 0,98: <strong>el factor que divide a Chile es primero el peso, después la microestructura</strong>.</p>",
    "sec 6.1 texto")

# --------------------------------------------------------------------------
# 6) Sección 6.2 — H2
# --------------------------------------------------------------------------
html = replace_once(html,
    "<h2>6.2 H2 — Smart beta mirage REFUTADO (con interpretación)</h2>",
    "<h2>6.2 H2 — Smart beta mirage NO CONCLUYENTE (RF corregida)</h2>",
    "sec 6.2 heading")

html = replace_once(html,
    """<thead><tr><th>Grupo</th><th>$\\alpha$ FF5F (%/año)</th><th>t</th><th>p</th></tr></thead>
<tbody>
<tr><td>BCS</td><td><strong>+4,11%</strong></td><td>+2,17</td><td>0,051</td></tr>
<tr><td>NYSE/LSE</td><td>-1,68%</td><td>-1,89</td><td>0,072</td></tr>
</tbody></table></div>""",
    f"""<thead><tr><th>Grupo</th><th>$\\alpha$ FF5F (%/año)</th><th>t (vs 0)</th><th>p</th></tr></thead>
<tbody>
<tr><td>BCS</td><td><strong>+{fmt(a_bcs.mean())}%</strong></td><td>{fmt(t_bcs1)}</td><td>{fmt(p_bcs1, 3)}</td></tr>
<tr><td>NYSE/LSE</td><td>{fmt(a_nys.mean())}%</td><td>{fmt(t_nys1)}</td><td>{fmt(p_nys1, 3)}</td></tr>
</tbody></table></div>""",
    "sec 6.2 tabla")

html = replace_once(html,
    "<p>El alpha de los ETF BCS es <strong>mayor</strong> que el de NYSE/LSE, contrario a lo predicho por Huang-Song-Xiang (2024) [FF-010]. Interpretación: el bajo AUM agregado del mercado chileno preserva el alpha de los productos locales. Esta es la <strong>contribución más publicable</strong> de la tesis.</p>",
    "<p>Con la tasa libre de riesgo corregida (TPM del Banco Central de Chile para los BCS), el alpha medio BCS baja de +4,11% a <strong>+1,57% anual</strong> y la diferencia contra NYSE/LSE (-1,68%) <strong>pierde significancia</strong> (Welch p = 0,226; IC bootstrap 95% de la diferencia [-2,09; +7,64] puntos porcentuales, incluye el cero). El +4,11% previo era en su mayor parte (~60%) el diferencial de tasas CLP-USD contado como alpha por descontar la RF en USD a retornos en CLP. <strong>La H2 queda no concluyente</strong>: la muestra no tiene potencia para confirmar ni refutar el mirage de Huang-Song-Xiang (2024) [FF-010]; resolverla requiere datos pre-listing o más ETF BCS smart beta.</p>",
    "sec 6.2 texto")

html = replace_once(html,
    "A diferencia de H1 (donde los grupos no se solapan), en H2 los IC sí se solapan parcialmente — la diferencia de medias es marginal (p ≈ 0,05), pero la dirección es robusta: BCS tiene α sistemáticamente mayor que NYSE/LSE.",
    "A diferencia de H1 (donde los grupos no se solapan), en H2 los IC se solapan ampliamente y la diferencia de medias no es significativa (p = 0,226; IC bootstrap [-2,09; +7,64]): con la RF corregida, la H2 queda no concluyente.",
    "sec 6.2b caption")

# --------------------------------------------------------------------------
# 7) Sección 6.3 — H3
# --------------------------------------------------------------------------
html = replace_once(html,
    "<h2>6.3 H3 — Momentum LATAM significativamente negativo</h2>",
    "<h2>6.3 H3 — Momentum LATAM: evidencia sugerente de anti-momentum</h2>",
    "sec 6.3 heading")

html = replace_once(html,
    "<p>Estadístico t del $\\beta_{UMD}$ sobre 9 ETF LATAM: media = -0,944, p = 0,0085 (one-sample t-test vs H₀: media = 0). <strong>Rechaza H₀ al 1%</strong>: el factor UMD es <strong>negativo y estadísticamente distinto de cero</strong> en LATAM, con media β Mom = -0,149. Solo 1 de 9 ETF (NYSE-01 ECH) tiene t significativo individualmente al 5%, pero la media agregada sí lo es. IC bootstrap 95% para la media t = [-1,434, -0,424] — no cruza el cero. <strong>Interpretación</strong>: LATAM muestra anti-momentum a nivel agregado (los ETF revierten en lugar de continuar la tendencia corta), consistente con la literatura de EM (Rouwenhorst 1998, Bekaert-Harvey 2002). El <strong>FIG 6.3</strong> muestra la distribución de los t-stats.</p>",
    f"<p>Estadístico t del $\\beta_{{UMD}}$ sobre 9 ETF LATAM: media = {fmt(mean_t, 3)}, p = 0,0103 (one-sample t-test vs H₀: media = 0). La evidencia es <strong>sugerente, no concluyente</strong>: el contraste <strong>no sobrevive la corrección de Holm</strong> (umbral 0,0100; falla por 0,0003), el test binomial de signos no es significativo ({n_neg}/9 negativos, p = {fmt(p_binom, 4)}) y el IC bootstrap 95% de la media = [-2,125; +0,547] toca el cero. En el universo completo de 19 ETF la señal se diluye (p = 0,136). La media β Mom = {fmt(mean_bm, 3)} y la dirección mayoritariamente negativa son consistentes con anti-momentum o reversal de corto plazo en mercados ilíquidos (Rouwenhorst 1998, Cakici-Tang-Yan 2016), pero la potencia de la muestra no permite una conclusión dura. El <strong>FIG 6.3</strong> muestra la distribución de los t-stats.</p>",
    "sec 6.3 texto")

html = replace_once(html,
    "1 ETF (NYSE-01 ECH) tiene t significativo al 5%; los otros 8 no rechazan H₀ individualmente.",
    f"{n_sig} ETF ({', '.join(sig_etfs) if sig_etfs else 'ninguno'}) tiene(n) t significativo al 5%; los otros {9 - n_sig} no rechazan H₀ individualmente.",
    "sec 6.3b caption")

# --------------------------------------------------------------------------
# 8) Sección 7 — Discusión
# --------------------------------------------------------------------------
html = replace_once(html,
    "<h2>7.2 ¿Por qué el smart beta mirage no se materializa en BCS?</h2>\n\n<p>La predicción de Huang-Song-Xiang [FF-010] asume que el alpha del subyacente se erosiona post-listing porque el ETF permite arbitraje sobre las posiciones informadas. En BCS, el <strong>bajo AUM agregado</strong> (hay pocos ETF, pocos activos bajo gestión) implica que el arbitraje es limitado. El alpha local <strong>persiste</strong> porque hay poco capital persiguiendo las ineficiencias. <strong>Implicación regulatoria:</strong> la CMF debería preocuparse menos por \"smart beta mirage\" en Chile y más por el desarrollo de mercado (más AUM, más liquidez).</p>",
    "<h2>7.2 H2: ¿mirage o artefacto de tasa libre de riesgo?</h2>\n\n<p>El resultado corregido es <strong>no concluyente</strong> (p = 0,226): el alpha FF5F medio BCS (+1,57% anual) ya no difiere significativamente del de NYSE/LSE (-1,68%). El +4,11% que versiones anteriores reportaban era ~60% diferencial de tasas CLP-USD incorporado como alpha al descontar la RF en USD a retornos en CLP. <strong>Lección metodológica:</strong> en tests trans-jurisdiccionales, la tasa libre de riesgo es parte del modelo, no un detalle operativo. La predicción de Huang-Song-Xiang [FF-010] — que el mirage requiere capital de arbitraje para materializarse — sigue siendo compatible con los datos, pero esta muestra no la confirma ni la refuta: resolverla requiere datos pre-listing de los subyacentes BCS.</p>",
    "sec 7.2")

html = replace_once(html,
    "<p>Que el factor UMD sea <strong>significativamente negativo</strong> en LATAM (media t = -0,944, p = 0,0085, IC bootstrap 95% = [-1,434, -0,424]) <strong>refina</strong> la lectura de French (2018) — quien reportó el momentum como \"no significativo\" en EM agregados — y la lleva a \"direccionalmente opuesto\" en este universo de 9 ETF LATAM. <strong>Lectura:</strong> el momentum no es un fenómeno ausente en LatAm, es un fenómeno <strong>invertido</strong>. Los ETF LATAM revierten la tendencia corta en lugar de continuarla, consistente con Rouwenhorst (1998) [FF-007] y Bekaert-Harvey (2002). Implicancia: las estrategias momentum L/S sobre ETF LATAM <strong>no solo no ganan, sino que pierden</strong> en promedio (β Mom medio = -0,149).</p>",
    f"<p>El factor UMD muestra evidencia <strong>sugerente</strong> de anti-momentum en LATAM (media t = {fmt(mean_t, 3)}, p = 0,0103), pero el resultado no sobrevive la corrección de Holm ni el bootstrap (IC 95% [-2,125; +0,547]) y el test binomial de signos no es significativo (p = {fmt(p_binom, 4)}). La lectura honesta: el patrón es consistente con reversal de corto plazo en mercados ilíquidos (Rouwenhorst 1998, Cakici-Tang-Yan 2016) y con la debilidad del momentum en EM reportada por French, pero la muestra de 9 ETF no permite una conclusión estadística dura. <strong>Implicancia práctica (prudencial, no estadística):</strong> no hay evidencia de una prima momentum positiva en ETF LATAM; las estrategias momentum L/S sobre este universo carecen de fundamentación empírica en la muestra.</p>",
    "sec 7.3")

html = replace_once(html,
    "<p>El hallazgo H1 (BCS $\\beta$ Mkt-RF = 0,23) coincide con la intuición de Bekaert-Harvey [FF-021] sobre el \"home bias\" en mercados emergentes. El H2 refutado <strong>diverge</strong> de Huang-Song-Xiang [FF-010], lo que es la contribución más publicable.</p>",
    "<p>El hallazgo H1 (BCS $\\beta$ Mkt-RF = 0,24) coincide con la intuición de Bekaert-Harvey [FF-021] sobre el \"home bias\" en mercados emergentes, y la descomposición 62% denominación / 38% microestructura lo precisa: el diferencial es mayoritariamente un fenómeno de moneda. La H2 queda no concluyente tras corregir la RF, por lo que la tesis no puede ofrecerse como test de esquina de Huang-Song-Xiang [FF-010]; su contribución metodológica es documentar cómo la RF, la conversión cambiaria y la convención del GRS cambian conclusiones sustantivas en estudios trans-jurisdiccionales.</p>",
    "sec 7.5")

# --------------------------------------------------------------------------
# 9) Sección 8.4 — Robustez cambiaria
# --------------------------------------------------------------------------
html = replace_once(html,
    "<h2>8.4 Robustez cambiaria post-hoc (v1.1)</h2>",
    "<h2>8.4 Robustez cambiaria (corregida en cycle 7)</h2>",
    "sec 8.4 heading")

html = replace_once(html,
    "<p><strong>Conversión cambiaria.</strong> $r_{IT\\text{-}NOW\\text{-}IPSA\\text{-}USD} = r_{IT\\text{-}NOW\\text{-}IPSA}^{CLP} + r_{USDCLP}$ [FF-048]. La serie USDCLP va de 514 CLP/USD (ene 2010) a 925 CLP/USD (jul 2026), una depreciación acumulada del peso de ~80%.</p>",
    "<p><strong>Conversión cambiaria (fórmula corregida).</strong> La conversión exacta de un retorno en CLP a USD es $1 + r_{USD} = (1 + r_{CLP}) / (1 + r_{USDCLP})$, es decir, $r_{USD} = (1 + r_{CLP})/(1 + r_{USDCLP}) - 1$ [FF-048]. Versiones anteriores de este documento sumaban el retorno del tipo de cambio ($r_{CLP} + r_{USDCLP}$), un error de signo que invertía la conclusión de este test. La serie USDCLP va de 514 CLP/USD (ene 2010) a 925 CLP/USD (jul 2026), una depreciación acumulada del peso de ~80%.</p>",
    "sec 8.4 formula")

# Tabla de regresiones cambiarias desde el CSV canónico
rows = []
for _, r in ech_cur.iterrows():
    rows.append(
        f"<tr><td>{r['etf']}</td><td>{r['model']}</td><td>{fmt(r['alpha_annual_pct'])}</td>"
        f"<td>{fmt(r['beta_Mkt-RF'])}</td><td>{fmt(r['R2'])}</td></tr>")
tabla_84 = ("<div class='tablewrap'><table class='bench'>\n"
            "<thead><tr><th>ETF</th><th>Modelo</th><th>α (%/año)</th><th>β(Mkt-RF)</th><th>R²</th></tr></thead>\n"
            "<tbody>\n" + "\n".join(rows) + "\n</tbody></table></div>")

old_tabla_84 = """<div class='tablewrap'><table class='bench'>
<thead><tr><th>ETF</th><th>Modelo</th><th>α (%/año)</th><th>β(Mkt-RF)</th><th>R²</th></tr></thead>
<tbody>
<tr><td>ECH-USD</td><td>FF3F</td><td>-6,87</td><td>0,99</td><td>0,45</td></tr>
<tr><td>ECH-USD</td><td>FF5F</td><td>-5,93</td><td>1,13</td><td>0,51</td></tr>
<tr><td>IT NOW IPSA (CLP)</td><td>FF3F</td><td>-1,11</td><td>0,59</td><td>0,34</td></tr>
<tr><td>IT NOW IPSA (CLP)</td><td>FF5F</td><td>-0,50</td><td>0,65</td><td>0,37</td></tr>
<tr><td>IT NOW IPSA (USD-equiv)</td><td>FF3F</td><td><strong>+8,20</strong></td><td>0,11</td><td>0,04</td></tr>
<tr><td>IT NOW IPSA (USD-equiv)</td><td>FF5F</td><td><strong>+9,01</strong></td><td>0,12</td><td>0,04</td></tr>
</tbody></table></div>"""
html = replace_once(html, old_tabla_84, tabla_84, "sec 8.4 tabla")

html = replace_once(html,
    "<p><strong>Lectura.</strong> El diferencial de $\\beta$ Mkt-RF entre BCS (IT NOW IPSA USD-equiv, 0,11) y NYSE/LSE (ECH-USD, 1,13) <strong>se mantiene en USD</strong> (≈ 1,01). <strong>La H1 sobrevive el test de robustez cambiaria</strong>: no es un artefacto de la moneda de cotización. El <strong>FIG 8.1</strong> muestra las trayectorias de retorno acumulado.</p>",
    "<p><strong>Lectura (conclusión invertida respecto a versiones anteriores).</strong> Con la fórmula correcta, la β Mkt-RF de IT NOW IPSA en USD-equivalente sube a <strong>1,04</strong>, prácticamente idéntica a la del ECH-USD (0,99): el mismo subyacente, en la misma moneda, tiene la misma beta sin importar la plaza. <strong>La H1 NO sobrevive el test cambiario en el par</strong>: el diferencial de betas entre plazas es mayoritariamente un artefacto <em>de la moneda de cotización</em>. La descomposición por ETF BCS (`data/processed/currency/beta_currency_decomposition.csv`) atribuye en promedio +0,47 de gap de beta a la denominación (≈62%) y el residual ≈0,28 (≈38%) a microestructura local. El <strong>FIG 8.1</strong> muestra las trayectorias de retorno acumulado.</p>",
    "sec 8.4 lectura")

html = replace_once(html,
    "<p class='chart-caption'><strong>FIG 8.1.</strong> Retorno acumulado base 100. La diferencia entre la curva CLP nativo (roja) y USD-equiv (teal) muestra la depreciación del peso. La β Mkt-RF de IT NOW IPSA USD-equiv (0,11) vs ECH-USD (1,13) confirma que H1 sobrevive el test cambiario.</p>",
    "<p class='chart-caption'><strong>FIG 8.1.</strong> Retorno acumulado base 100 (series recomputadas con la fórmula cambiaria correcta en cycle 7). La diferencia entre la curva CLP nativo (roja) y USD-equiv (teal) muestra la depreciación del peso. Con la conversión correcta, la β Mkt-RF de IT NOW IPSA USD-equiv (1,04) ≈ ECH-USD (0,99): la H1 no sobrevive el test cambiario en el par — el gap es denominación, no exposición.</p>",
    "sec 8.4 caption")

# --------------------------------------------------------------------------
# 10) Sección 9 — Conclusiones
# --------------------------------------------------------------------------
html = replace_once(html,
    "<li><strong>H1 (diferencial jurisdiccional):</strong> $\\beta$ Mkt-RF BCS = 0,23 vs NYSE/LSE = 1,00, p < 0,001. <strong>Confirmada al 5%</strong>. Robusta en USD.</li>",
    "<li><strong>H1 (diferencial jurisdiccional):</strong> $\\beta$ Mkt-RF BCS = 0,24 vs NYSE/LSE = 1,00, p = 0,0008. <strong>Confirmada; sobrevive Holm</strong> (IC bootstrap [0,58; 0,87]). La descomposición atribuye ≈62% del gap a la denominación en pesos y ≈38% a microestructura local: en USD-equivalente, IT NOW IPSA β = 1,04 ≈ ECH-USD 0,99.</li>",
    "sec 9 H1")

html = replace_once(html,
    "<li><strong>H2 (smart beta mirage):</strong> $\\alpha$ FF5F BCS = +4,11% vs NYSE/LSE = -1,68%, p = 0,051. <strong>Refutada</strong> — el alpha local persiste en BCS.</li>",
    "<li><strong>H2 (smart beta mirage):</strong> $\\alpha$ FF5F BCS = +1,57% vs NYSE/LSE = -1,68%, p = 0,226. <strong>No concluyente</strong> tras corregir la tasa libre de riesgo (el +4,11% previo era ~60% artefacto de RF en USD aplicada a retornos CLP; IC bootstrap [-2,09; +7,64]).</li>",
    "sec 9 H2")

html = replace_once(html,
    "<li><strong>H3 (momentum LATAM):</strong> t-Mom medio = -0,944, p = 0,0085. <strong>Rechaza H₀ al 1%</strong> — momentum es <strong>significativamente negativo</strong> en LATAM (anti-momentum, media β Mom = -0,149). IC bootstrap 95% de la media t = [-1,434, -0,424] — no cruza el cero. Réplica y refinamiento del hallazgo de French (2018): no es \"no significativo\" sino <strong>direccionalmente opuesto</strong> a lo que el modelo momentum predice.</li>",
    f"<li><strong>H3 (momentum LATAM):</strong> t-Mom medio = {fmt(mean_t, 3)}, p = 0,0103. <strong>Sugerente, no concluyente</strong> — no sobrevive la corrección de Holm (falla por 0,0003), el test binomial no es significativo (p = {fmt(p_binom, 4)}) y el IC bootstrap 95% = [-2,125; +0,547] toca el cero. Patrón consistente con anti-momentum/reversal de corto plazo en mercados ilíquidos, pendiente de confirmación con mayor potencia. Adicionalmente, el test GRS con la convención estándar <strong>no rechaza ninguno de los cuatro modelos</strong>: los factores EM sí prican los 19 ETF como conjunto.</li>",
    "sec 9 H3")

html = replace_once(html,
    """<li><strong>Primer test sistemático de los modelos Fama-Carhart sobre ETF con foco Chile</strong> (19 ETF, 198 meses, 76 regresiones).</li>
<li><strong>Evidencia cuantitativa del diferencial jurisdiccional</strong> BCS vs NYSE/LSE, robusto a la elección de moneda.</li>
<li><strong>Test de esquina al "smart beta mirage"</strong> en un mercado emergente chico: el mirage no se materializa cuando el AUM agregado es bajo.</li>
<li><strong>Evidencia de anti-momentum en LATAM</strong> (β Mom agregado significativamente negativo), refina el hallazgo de French (2018) de "momentum no significativo" a "momentum negativamente direccional" con un universo LATAM específico (9 ETF).</li>""",
    """<li><strong>Primer test sistemático de los modelos Fama-Carhart sobre ETF con foco Chile</strong> (19 ETF, 198 meses, 76 regresiones HAC, tests GRS por modelo y sub-universo).</li>
<li><strong>Cuantificación y descomposición del diferencial jurisdiccional</strong> BCS vs NYSE/LSE: ≈62% denominación cambiaria (el peso), ≈38% microestructura local (thin trading corregido vía Dimson). El "descuento de beta" de los ETF BCS es overlay de moneda local, no menor exposición al mercado.</li>
<li><strong>Advertencia metodológica documentada</strong> para estudios trans-jurisdiccionales: tres errores de implementación (RF no homogénea, signo de la conversión cambiaria, convención del estadístico GRS) cambiaron conclusiones sustantivas y fueron corregidos con trazabilidad completa.</li>
<li><strong>Evidencia calibrada de anti-momentum en LATAM</strong> (media t = -0,905, 7/9 negativos), reportada con su incertidumbre completa — p-valor crudo y ajustado por Holm, binomial y bootstrap — como punto de partida para un test con mayor potencia.</li>""",
    "sec 9 contribuciones")

html = replace_once(html,
    "<li>Evitar productos smart beta en BCS si se busca beta pura, pero</li>\n</ul>\n<p>  valorarlos si se busca alpha local (porque el alpha persiste).</p>",
    "<li>La evidencia sobre alpha smart beta en BCS es no concluyente (H2):</li>\n</ul>\n<p>  decidir por costos, liquidez y tracking, no por alpha esperado.</p>",
    "sec 9 mensaje práctico")

html = replace_once(html,
    "<li>El \"smart beta mirage\" no es la preocupación principal en Chile.</li>",
    "<li>La evidencia sobre el \"smart beta mirage\" en Chile es no concluyente.</li>",
    "sec 9 regulador")

html = replace_once(html,
    "<li>Replicar §8.4 con ECH en CLP de fuente limpia (Boletín BCS).</li>",
    "<li>Re-testear H3 con mayor potencia (frecuencia semanal o más ETF LATAM).</li>",
    "sec 9 continuación")

# --------------------------------------------------------------------------
# 11) Footer / rutas
# --------------------------------------------------------------------------
html = replace_once(html,
    "<span>v4.1 (cycle 5++)</span>",
    "<span>v5.0 (cycle 7 · pipeline corregido: RF, FX, GRS)</span>",
    "footer versión")

html = replace_once(html,
    "<p><strong>Lista completa de 48 entradas</strong> en <code>working/sources_log.md</code> (anexo A del zip).</p>",
    "<p><strong>Lista completa de 48 entradas</strong> en <code>docs/sources_log.md</code> (anexo A del zip).</p>",
    "ruta sources_log")

# --------------------------------------------------------------------------
# 12) Bloques "Verificación estadística formal" (líneas completas)
# --------------------------------------------------------------------------
lines = html.split("\n")
out_lines = []
for ln in lines:
    s = ln.lstrip()
    if s.startswith("<div class='h1-stats'><h4 style='margin:6px 0 8px'>Verificación estadística formal — H1"):
        out_lines.append(
            "<div class='h1-stats'><h4 style='margin:6px 0 8px'>Verificación estadística formal — H1</h4>"
            "<div class='h1-stats-grid'>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>n BCS</div><div class='h1-stat-val'>{n1}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>n NYSE/LSE</div><div class='h1-stat-val'>{n2}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>mediana BCS</div><div class='h1-stat-val'>{bcs_b.median():.3f}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>mediana NYSE/LSE</div><div class='h1-stat-val'>{nys_b.median():.3f}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>media BCS</div><div class='h1-stat-val'>{bcs_b.mean():.3f}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>media NYSE/LSE</div><div class='h1-stat-val'>{nys_b.mean():.3f}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>std BCS</div><div class='h1-stat-val'>{bcs_b.std(ddof=1):.3f}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>std NYSE/LSE</div><div class='h1-stat-val'>{nys_b.std(ddof=1):.3f}</div></div></div>"
            "<table class='h1-stats-table'><thead><tr><th>Test</th><th>Estadístico</th><th>gl / n</th><th>p-value / IC</th><th>Decisión</th></tr></thead><tbody>"
            f"<tr><td><strong>Welch t-test</strong> (medias independientes, varianzas no asumidas iguales)</td><td>t = <strong>{h1_row.t_stat:.3f}</strong></td><td>df = {welch_df:.2f} (Welch-Satterthwaite)</td><td>p = <strong>{h1_row.p_value:.4f}</strong></td><td><strong>Rechaza H₀ al 0,1%</strong></td></tr>"
            f"<tr><td><strong>Corrección de Holm</strong> (familia H1-H3)</td><td>p ajustado</td><td>umbral = {h1_row.holm_threshold:.5f}</td><td>{h1_row.p_value:.4f} &lt; umbral</td><td><strong>Sobrevive Holm ✓</strong></td></tr>"
            f"<tr><td><strong>Bootstrap de bloques</strong> (B={int(boot_h1.B)}, bloque {int(boot_h1.block)} meses)</td><td>Δ = {boot_h1.point_estimate:.3f}</td><td>B = {int(boot_h1.B)}</td><td>IC 95% = <strong>[{boot_h1.ci95_lo:.3f}, {boot_h1.ci95_hi:.3f}]</strong></td><td>No incluye 0 → significativo</td></tr>"
            f"<tr><td><strong>Mann-Whitney U</strong></td><td>—</td><td>—</td><td>p = <strong>{h1_row.p_mw:.4f}</strong></td><td>Rechaza H₀</td></tr>"
            f"<tr><td><strong>Cohen d</strong> (effect size, pooled std)</td><td>d = <strong>{cohen_h1:.2f}</strong></td><td>—</td><td>convención: 0,2=small, 0,5=med, 0,8=large</td><td>Effect size <strong>muy grande</strong></td></tr>"
            f"<tr><td><strong>β no significativo al 5%</strong> (|t| ≤ 2)</td><td>BCS: {nsig_bcs}/7 · NYSE/LSE: {nsig_nys}/12</td><td>—</td><td>{nsig_bcs + nsig_nys}/19 sin carga al factor</td><td>Concentrado en BCS</td></tr>"
            "</tbody></table>"
            "<p class='h1-stats-note'><strong>Conclusión:</strong> la diferencia de β Mkt-RF entre jurisdicciones es estadísticamente robusta (sobrevive Holm y bootstrap de bloques). La descomposición cambiaria (§8.4) muestra que ≈62% del gap es denominación en pesos y ≈38% microestructura local.</p></div>")
        report.append("OK: bloque stats H1 (recomputado)")
    elif s.startswith("<div class='h1-stats'><h4 style='margin:6px 0 8px'>Verificación estadística formal — H2"):
        out_lines.append(
            "<div class='h1-stats'><h4 style='margin:6px 0 8px'>Verificación estadística formal — H2</h4>"
            "<div class='h1-stats-grid'>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>n BCS</div><div class='h1-stat-val'>{nb1}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>n NYSE/LSE</div><div class='h1-stat-val'>{nb2}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>mediana BCS (%/año)</div><div class='h1-stat-val'>{a_bcs.median():+.2f}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>mediana NYSE/LSE (%/año)</div><div class='h1-stat-val'>{a_nys.median():+.2f}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>media BCS (%/año)</div><div class='h1-stat-val'>{a_bcs.mean():+.2f}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>media NYSE/LSE (%/año)</div><div class='h1-stat-val'>{a_nys.mean():+.2f}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>std BCS</div><div class='h1-stat-val'>{a_bcs.std(ddof=1):.2f}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>std NYSE/LSE</div><div class='h1-stat-val'>{a_nys.std(ddof=1):.2f}</div></div></div>"
            "<table class='h1-stats-table'><thead><tr><th>Test</th><th>Estadístico</th><th>gl / n</th><th>p-value / IC</th><th>Decisión</th></tr></thead><tbody>"
            f"<tr><td><strong>Welch t-test</strong> (BCS vs NYSE/LSE)</td><td>t = <strong>{h2_row.t_stat:+.3f}</strong></td><td>df = {welch_df_h2:.2f}</td><td>p = <strong>{h2_row.p_value:.4f}</strong></td><td>No rechaza H₀</td></tr>"
            f"<tr><td><strong>Bootstrap de bloques</strong> (B={int(boot_h2.B)}, bloque {int(boot_h2.block)})</td><td>Δ = {boot_h2.point_estimate:+.2f}%/año</td><td>B = {int(boot_h2.B)}</td><td>IC 95% = <strong>[{boot_h2.ci95_lo:+.2f}, {boot_h2.ci95_hi:+.2f}]</strong></td><td>Incluye 0 → no significativo</td></tr>"
            f"<tr><td><strong>Cohen d</strong></td><td>d = <strong>{cohen_h2:+.2f}</strong></td><td>—</td><td>0,2=small, 0,5=med, 0,8=large</td><td>moderado</td></tr>"
            f"<tr><td><strong>One-sample t BCS vs α=0</strong></td><td>t = {t_bcs1:+.3f}</td><td>df = {nb1 - 1}</td><td>p = <strong>{p_bcs1:.4f}</strong></td><td>BCS alpha no difiere de 0</td></tr>"
            "</tbody></table>"
            "<p class='h1-stats-note'><strong>Conclusión:</strong> con la RF corregida (TPM para BCS), la H2 queda <strong>no concluyente</strong>: ni el Welch ni el bootstrap permiten rechazar igualdad de alphas. El +4,11% anual previo era ~60% artefacto de la RF en USD aplicada a retornos CLP.</p></div>")
        report.append("OK: bloque stats H2 (recomputado)")
    elif s.startswith("<div class='h1-stats'><h4 style='margin:6px 0 8px'>Verificación estadística formal — H3"):
        out_lines.append(
            "<div class='h1-stats'><h4 style='margin:6px 0 8px'>Verificación estadística formal — H3</h4>"
            "<div class='h1-stats-grid'>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>n ETF LATAM</div><div class='h1-stat-val'>{len(t_mom)}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>media t</div><div class='h1-stat-val'>{mean_t:.3f}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>mediana t</div><div class='h1-stat-val'>{med_t:.3f}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>std t</div><div class='h1-stat-val'>{std_t:.3f}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>media β Mom</div><div class='h1-stat-val'>{mean_bm:.3f}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>positivos / negativos</div><div class='h1-stat-val'>{n_pos} / {n_neg}</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>|t| &gt; 2 (sig al 5%)</div><div class='h1-stat-val'>{n_sig} / 9</div></div>"
            f"<div class='h1-stat-block'><div class='h1-stat-label'>SE de la media</div><div class='h1-stat-val'>{se_t:.3f}</div></div></div>"
            "<table class='h1-stats-table'><thead><tr><th>Test</th><th>Estadístico</th><th>gl / n</th><th>p-value / IC</th><th>Decisión</th></tr></thead><tbody>"
            f"<tr><td><strong>One-sample t-test</strong> (H₀: media t = 0)</td><td>t = <strong>{h3_row.t_stat:.3f}</strong></td><td>df = 8</td><td>p = <strong>{h3_row.p_value:.4f}</strong></td><td>Rechaza H₀ al 5% (crudo)</td></tr>"
            f"<tr><td><strong>Corrección de Holm</strong> (familia H1-H3)</td><td>p ajustado</td><td>umbral = {h3_row.holm_threshold:.4f}</td><td>{h3_row.p_value:.4f} &gt; umbral</td><td><strong>NO sobrevive Holm ✗</strong> (por 0,0003)</td></tr>"
            f"<tr><td><strong>Bootstrap de bloques</strong> (B={int(boot_h3.B)}, bloque {int(boot_h3.block)})</td><td>media = {boot_h3.point_estimate:.3f}</td><td>B = {int(boot_h3.B)}</td><td>IC 95% = <strong>[{boot_h3.ci95_lo:.3f}, {boot_h3.ci95_hi:.3f}]</strong></td><td>Incluye 0 → no concluyente</td></tr>"
            f"<tr><td><strong>Signo de los t-stats</strong></td><td>{n_pos} positivos, {n_neg} negativos</td><td>—</td><td>binomial test p = <strong>{p_binom:.4f}</strong></td><td>No significativo</td></tr>"
            "</tbody></table>"
            f"<p class='h1-stats-note'><strong>Conclusión:</strong> la evidencia de anti-momentum en LATAM es <strong>sugerente, no concluyente</strong>: media t = {mean_t:.3f} con p crudo = {h3_row.p_value:.4f}, pero no sobrevive Holm, el bootstrap incluye el cero y el test binomial no es significativo. En el universo completo de 19 ETF la señal se diluye (p = 0,136).</p></div>")
        report.append("OK: bloque stats H3 (recomputado)")
    else:
        out_lines.append(ln)
html = "\n".join(out_lines)

# --------------------------------------------------------------------------
# 13) Regenerar bloques JSON de window.D3_DATA
# --------------------------------------------------------------------------
def jdump(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))

hero = [{"etf": row.etf, "beta": round(row.beta_MktRF, 3), "alpha": round(row.alpha_pct_m, 3),
         "r2": round(row.R2, 3), "jurisdiction": row.jurisdiction} for row in
        ff3f.rename(columns={"beta_Mkt-RF": "beta_MktRF"}).itertuples(index=False)]

h1_js = []
for _, r in ff3f.iterrows():
    h1_js.append({"etf": r.etf, "jurisdiction": r.jurisdiction,
                  "beta_Mkt-RF": round(r["beta_Mkt-RF"], 4), "t_Mkt-RF": round(r["t_Mkt-RF"], 4),
                  "p_Mkt-RF": round(r["p_Mkt-RF"], 4), "beta_SMB": round(r.beta_SMB, 4),
                  "t_SMB": round(r.t_SMB, 4), "p_SMB": round(r.p_SMB, 4),
                  "beta_HML": round(r.beta_HML, 4), "t_HML": round(r.t_HML, 4),
                  "p_HML": round(r.p_HML, 4), "alpha_pct_m": round(r.alpha_pct_m, 4),
                  "alpha_t": round(r.alpha_t, 4), "R2": round(r.R2, 4)})

h2_js = []
for _, r in ff5f.iterrows():
    h2_js.append({"etf": r.etf, "alpha_pct_m": round(r.alpha_pct_m, 4), "alpha_t": round(r.alpha_t, 3),
                  "alpha_p": round(r.alpha_p, 4), "R2": round(r.R2, 3), "n_obs": int(r.n_obs),
                  "jurisdiction": r.jurisdiction, "alpha_pct_y": round(r.alpha_pct_m * 12, 3)})

h3_js = []
for _, r in h3_df.iterrows():
    h3_js.append({"etf": r.etf, "beta_Mom": round(r.beta_Mom, 3), "t_Mom": round(r.t_Mom, 3),
                  "p_Mom": round(r.p_Mom, 3), "jurisdiction": r.jurisdiction})

met = met.copy()
met["jurisdiction"] = met.etf.map(jur)
univ_js = []
for _, r in met.iterrows():
    univ_js.append({"etf": r.etf, "sharpe": round(r.sharpe, 3), "vol_annual_pct": round(r.vol_annual_pct, 3),
                    "mean_annual_pct": round(r.mean_annual_pct, 3),
                    "jensen_alpha_annual_pct": round(r.jensen_alpha_annual_pct, 3),
                    "max_drawdown_pct": round(r.max_drawdown_pct, 3), "jurisdiction": r.jurisdiction})

ech_adj = ech_adj.copy()
ech_adj["ym"] = ech_adj.date.str[:7]
cur_js = {"dates": ech_adj.ym.tolist(), "series": {
    "IT NOW IPSA (CLP)": [round(x, 4) for x in (1 + ech_adj.ipsa_clp_native).cumprod().tolist()],
    "IT NOW IPSA (USD-equiv)": [round(x, 4) for x in (1 + ech_adj.ipsa_usd_equiv).cumprod().tolist()],
    "ECH (USD)": [round(x, 4) for x in (1 + ech_adj.ech_usd_native).cumprod().tolist()],
}}

json_blocks = {
    "hero: ": "  hero: " + jdump(hero) + ",",
    "h1: ": "  h1: " + jdump(h1_js) + ",",
    "h2: ": "  h2: " + jdump(h2_js) + ",",
    "h3: ": "  h3: " + jdump(h3_js) + ",",
    "universe: ": "  universe: " + jdump(univ_js) + ",",
    "currency: ": "  currency: " + jdump(cur_js) + ",",
}
lines = html.split("\n")
replaced = set()
for i, ln in enumerate(lines):
    s = ln.lstrip()
    for prefix, newline in json_blocks.items():
        if s.startswith(prefix) and prefix not in replaced:
            lines[i] = newline
            replaced.add(prefix)
            report.append(f"OK: JSON {prefix.strip()} regenerado ({len(newline)} bytes)")
html = "\n".join(lines)
missing = set(json_blocks) - replaced
for m in missing:
    errors.append(f"JSON NO REEMPLAZADO: {m}")

# --------------------------------------------------------------------------
# Guardar
# --------------------------------------------------------------------------
HTML.write_text(html, encoding="utf-8")
print(f"Archivo actualizado: {HTML} ({len(html)} bytes)")
print(f"Reemplazos OK: {len(report)}")
for r in report:
    print("  " + r)
if errors:
    print(f"\nERRORES ({len(errors)}):")
    for e in errors:
        print("  " + e)
    sys.exit(1)
print("\nParche cycle 7 aplicado sin errores.")
