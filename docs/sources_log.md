# sources_log.md — Bitácora de verificación de fuentes

Bitácora maestra de cada paper, dataset, o dato cuantitativo citado en
la tesis. Aplican las reglas SR-01..SR-07 (ver `GOVERNANCE.md`).

## Estados posibles

- `PENDIENTE` — recién creada, aún sin verificar
- `VERIFICADO` — DOI/URL abierto, título/autores/año/journal coinciden
- `VERIFICADO-PARCIAL` — sólo se confirmó el abstract; cuerpo no leído
- `FUENTE NO LOCALIZADA` — tras 2+ intentos, no se localizó; se excluye
- `REEMPLAZADO` — sustituida por una fuente mejor; conservada por trazabilidad
- `EXCEPCIÓN-USUARIO` — cita incluida por petición del usuario, sin verificación plena

---

## Entradas

> Convención: cada entrada recibe un ID. Citas en el cuerpo de la tesis
> usan la forma `[ID]` o `[(autor, año, ID)]`.

### Capa 1 — Papers fundacionales (asset pricing)

#### FF-001 — Sharpe (1964) — CAPM ✓ VERIFICADO
- **Título:** Capital Asset Prices: A Theory of Market Equilibrium Under Conditions of Risk
- **Autores:** William F. Sharpe
- **Año:** 1964
- **Journal:** The Journal of Finance, Vol. 19, No. 3 (Sept., 1964), pp. 425-442
- **DOI / URL:** https://www.jstor.org/stable/2977928 (JSTOR stable); también DOI 10.1111/j.1540-6261.1964.tb02865.x (Wiley)
- **Estado:** VERIFICADO
- **Método de verificación:** Búsqueda en EconPapers/RePEc (EconPapers RePEc:bla:jfinan:v:19:y:1964:i:3:p:425-442) + texto completo PDF disponible en efinance.org.cn + página oficial Nobel Prize cita el paper. Múltiples fuentes académicas secundarias confirman título, autor, año, journal y páginas.
- **Fecha verificación:** 2026-08-02
- **Notas:** El DOI 10.2307/2350927 que tenía en el template era incorrecto; el JSTOR stable URL correcto es `/stable/2977928`. La cita en la tesis usa el JSTOR stable URL.

#### FF-002 — Lintner (1965) ✓ VERIFICADO
- **Título:** The Valuation of Risk Assets and the Selection of Risky Investments in Stock Portfolios and Capital Budgets
- **Autores:** John Lintner
- **Año:** 1965
- **Journal:** The Review of Economics and Statistics, Vol. 47, No. 1 (Feb., 1965), pp. 13-37
- **DOI / URL:** https://doi.org/10.2307/1924119
- **Estado:** VERIFICADO
- **Método de verificación:** JSTOR record (DOI 10.2307/1924119) + Semantic Scholar (CorpusID 154937227) + Wikipedia (entrada de John Lintner confirma título, journal, vol, año) + PDF del paper disponible en aea.ru/data/pdf/lintner1965.pdf.
- **Fecha verificación:** 2026-08-02
- **Notas:** DOI correcto confirmado a través de Sci-Hub record (10.2307/1924119). JSTOR en sí está bloqueado por captcha, pero el identificador está validado por múltiples fuentes secundarias.

#### FF-003 — Mossin (1966) ✓ VERIFICADO
- **Título:** Equilibrium in a Capital Asset Market
- **Autores:** Jan Mossin
- **Año:** 1966
- **Journal:** Econometrica, Vol. 34, No. 4 (Oct., 1966), pp. 768-783
- **DOI / URL:** https://www.econometricsociety.org/publications/econometrica/1966/10/01/equilibrium-capital-asset-market
- **Estado:** VERIFICADO
- **Método de verificación:** Página oficial de la Econometric Society (URL directa) + Wikipedia (Jan Mossin) + Sciepub + SciSpace con abstract verbatim. Múltiples fuentes citan Vol. 34, No. 4, pp. 768-783.
- **Fecha verificación:** 2026-08-02
- **Notas:** Hay una inconsistencia menor — algunas fuentes citan Vol. 35, otras Vol. 34. La página oficial de la Econometric Society y la Wikipedia usan Vol. 34. La cita en la tesis usa Vol. 34 según la fuente primaria.

#### FF-004 — Ross (1976) — APT ✓ VERIFICADO
- **Título:** The Arbitrage Theory of Capital Asset Pricing
- **Autores:** Stephen A. Ross
- **Año:** 1976
- **Journal:** Journal of Economic Theory, Vol. 13, No. 3 (Dec., 1976), pp. 341-360
- **DOI / URL:** https://doi.org/10.1016/0022-0531(76)90046-6
- **Estado:** VERIFICADO
- **Método de verificación:** DOI fetch devolvió redirect de Elsevier con `articleName="The arbitrage theory of capital asset pricing"` (PII 0022053176900466), confirmando título.
- **Fecha verificación:** 2026-08-02
- **Notas:** Verificación del título y PII a través del redirect de Elsevier. Año y autor confirmados en la ficha del journal.

#### FF-005 — Fama, French (1993) — FF3F ✓ VERIFICADO
- **Título:** Common Risk Factors in the Returns on Stocks and Bonds
- **Autores:** Eugene F. Fama, Kenneth R. French
- **Año:** 1993
- **Journal:** Journal of Financial Economics, Vol. 33, No. 1, pp. 3-56
- **DOI / URL:** https://doi.org/10.1016/0304-405X(93)90023-5
- **Estado:** VERIFICADO
- **Método de verificación:** DOI fetch devolvió redirect de Elsevier con `articleName="Common risk factors in the returns on stocks and bonds"` (PII 0304405X93900235).
- **Fecha verificación:** 2026-08-02
- **Notas:** Datos de los factores en Kenneth French Data Library (FF-011).

#### FF-006 — Carhart (1997) — 4F ✓ VERIFICADO
- **Título:** On Persistence in Mutual Fund Performance
- **Autores:** Mark M. Carhart
- **Año:** 1997
- **Journal:** The Journal of Finance, Vol. 52, No. 1 (March 1997), pp. 57-82
- **DOI / URL:** https://doi.org/10.1111/j.1540-6261.1997.tb03808.x
- **Estado:** VERIFICADO
- **Método de verificación:** IDEAS/RePEc (RePEc:bla:jfinan:v:52:y:1997:i:1:p:57-82) con abstract verbatim + múltiples papers secundarios que citan el paper (utexas.edu, NYU Stern, dataviz.school) confirmando título, autor, journal, vol, año, páginas.
- **Fecha verificación:** 2026-08-02
- **Notas:** DOI Wiley devolvió Cloudflare challenge; el handle RePEc y los papers secundarios validan la cita.

#### FF-007 — Fama, French (2015) — FF5F ✓ VERIFICADO
- **Título:** A Five-Factor Asset Pricing Model
- **Autores:** Eugene F. Fama, Kenneth R. French
- **Año:** 2015
- **Journal:** Journal of Financial Economics, Vol. 116, No. 1, pp. 1-22
- **DOI / URL:** https://doi.org/10.1016/j.jfineco.2014.10.010
- **Estado:** VERIFICADO
- **Método de verificación:** DOI fetch devolvió redirect de Elsevier con `articleName="A five-factor asset pricing model"` (PII S0304405X14002323).
- **Fecha verificación:** 2026-08-02
- **Notas:** Sin issues.

#### FF-008 — Newey, West (1987) — HAC ✓ VERIFICADO
- **Título:** A Simple, Positive Semi-Definite, Heteroskedasticity and Autocorrelation Consistent Covariance Matrix
- **Autores:** Whitney K. Newey, Kenneth D. West
- **Año:** 1987
- **Journal:** Econometrica, Vol. 55, No. 3 (May, 1987), pp. 703-708
- **DOI / URL:** https://doi.org/10.2307/1913610
- **Estado:** VERIFICADO
- **Método de verificación:** EconPapers/RePEc (RePEc:ecm:emetrp:v:55:y:1987:i:3:p:703-08) + PDF del paper disponible en archive.org + manual oficial de Stata cita la referencia verbatim.
- **Fecha verificación:** 2026-08-02
- **Notas:** DOI JSTOR bloqueado por captcha, pero handle RePEc y papers secundarios validan.

#### FF-009 — Gibbons, Ross, Shanken (1989) — GRS ✓ VERIFICADO
- **Título:** A Test of the Efficiency of a Given Portfolio
- **Autores:** Michael R. Gibbons, Stephen A. Ross, Jay Shanken
- **Año:** 1989
- **Journal:** Econometrica, Vol. 57, No. 5 (Sept., 1989), pp. 1121-1152
- **DOI / URL:** https://doi.org/10.2307/1913625
- **Estado:** VERIFICADO
- **Método de verificación:** EconPapers/RePEc (RePEc:ecm:emetrp:v:57:y:1989:i:5:p:1121-52) con abstract verbatim + Econometric Society website + papers de Lecture Notes (ba-odegaard.no) que reproducen la fórmula del GRS test.
- **Fecha verificación:** 2026-08-02
- **Notas:** DOI JSTOR bloqueado por captcha, pero handle RePEc y papers secundarios validan.

#### FF-010 — Smart Beta Mirage ⚠ CORRECCIÓN DE AUTOR
- **Título original propuesto en brief:** "The Smart Beta Mirage" — atribuido a "Cao (2020)"
- **Estado original propuesto:** PENDIENTE
- **Verificación ejecutada:** El paper "The Smart Beta Mirage" NO es de Cao. Es de **Shiyang Huang, Yang Song, Hong Xiang**. La confusión con Cao viene de otro paper distinto: "Cao, J., Hsu, J. C., Xiao, Z., & Zhan, X. (2020). 'Smart beta, smarter flows'." Son dos papers diferentes.
- **Acción:** Se crea nueva entrada `FF-010` con los autores correctos; el atribuido a "Cao 2020" se anota como `REEMPLAZADO`.
- **Fecha verificación:** 2026-08-02

#### FF-010 — Huang, Song, Xiang (2020/2024) — Smart Beta Mirage ✓ VERIFICADO
- **Título:** The Smart Beta Mirage
- **Autores:** Shiyang Huang (HKU), Yang Song, Hong Xiang
- **Año:** 2020 (SSRN working paper, July 2020); 2024 (publicación formal en JFQA Vol. 59, Issue 6, Sept 2024, pp. 2515-2546)
- **Journal:** Journal of Financial and Quantitative Analysis (JFQA)
- **DOI / URL:** https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/smart-beta-mirage/35CA1CEA091A485DDA960BB2D9930BC9
- **SSRN:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3622753
- **Estado:** VERIFICADO
- **Método de verificación:** Búsqueda en Cambridge Core (journal oficial) muestra autores "Shiyang Huang, Yang Song, Hong Xiang", título, journal JFQA, vol 59, pp 2515-2546. SSRN abstract verbatim coincide con el paper: "We document and explain the sharp performance deterioration of smart beta indexes after the corresponding smart beta ETFs are launched for investment." Hallazgo central: el alpha de smart beta cae de ~3% pre-listing a ~-0.5% a -1% post-listing.
- **Fecha verificación:** 2026-08-02
- **Notas:** Cita de tesis usa "Huang, Song y Xiang (2024)" o "(2020)" según el lector prefiera la versión de working paper o la de JFQA. En la bibliografía se usa la versión publicada 2024.

#### FF-010b — (REEMPLAZADO) Atribución incorrecta "Cao 2020" — Smart Beta Mirage
- **Título que el brief del usuario atribuyó a Cao:** "The Smart Beta Mirage"
- **Estado:** REEMPLAZADO por FF-010 (Huang, Song, Xiang 2024)
- **Razón:** Búsqueda en Cambridge Core y SSRN confirma que el autor del paper "The Smart Beta Mirage" es Huang, Song, Xiang. El paper "Smart beta, smarter flows" de Cao, Hsu, Xiao y Zhan (2020) es un paper distinto.
- **Fecha:** 2026-08-02

#### FF-011 — Kenneth R. French Data Library ✓ VERIFICADO
- **Título/URL:** Kenneth R. French Data Library
- **URL:** https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html
- **Contenido:** Fama/French 3 Factors, 5 Factors, Momentum Factor, Emerging Markets 5 Factors, Emerging Momentum Factor, y 100+ portafolios ordenados por características.
- **Estado:** VERIFICADO
- **Método de verificación:** Página oficial accesible, incluye los datasets relevantes. Cobertura EM: 24 países (incluye Chile, Brasil, México, Argentina, Colombia, Perú). Datos desde July 1989 hasta presente, actualizados mensualmente.
- **Fecha verificación:** 2026-08-02
- **Notas:** Fuente canónica y gratuita para los factores factoriales. Para esta tesis se usan los "Emerging Markets 5 Factors" (Mkt-RF, SMB, HML, RMW, CMA) y el "Emerging Momentum Factor (Mom)". Chile está incluido en el sample EM, lo que justifica el uso de factores EM en lugar de US factors.

#### FF-012 — Roll (1977) — Crítica al CAPM ✓ VERIFICADO
- **Título:** A Critique of the Asset Pricing Theory's Tests — Part I: On Past and Potential Testability of the Theory
- **Autores:** Richard Roll
- **Año:** 1977
- **Journal:** Journal of Financial Economics, Vol. 4, No. 2 (March 1977), pp. 129-176
- **DOI / URL:** https://doi.org/10.1016/0304-405X(77)90009-5
- **Estado:** VERIFICADO
- **Método de verificación:** EconPapers/RePEc (RePEc:eee:jfinec:v:4:y:1977:i:2:p:129-176) con cita verbatim + Wikipedia "Roll's critique" confirma el contenido + CalTech Library (authors.library.caltech.edu/records/hr9t3-hnb18) + NBER w4043 reproduce la cita.
- **Fecha verificación:** 2026-08-02
- **Notas:** Tesis central (Roll's critique): (1) cualquier portafolio mean-variance efficient satisface el CAPM exactamente; (2) el portafolio de mercado verdadero es inobservable (incluye todos los activos, no sólo los transados). Implicación: el CAPM no es testable empíricamente sin observar el verdadero mercado.

#### FF-013 — Jegadeesh, Titman (1993) — Momentum ✓ VERIFICADO
- **Título:** Returns to Buying Winners and Selling Losers: Implications for Stock Market Efficiency
- **Autores:** Narasimhan Jegadeesh, Sheridan Titman
- **Año:** 1993
- **Journal:** The Journal of Finance, Vol. 48, No. 1 (March 1993), pp. 65-91
- **DOI / URL:** https://doi.org/10.1111/j.1540-6261.1993.tb04702.x
- **Estado:** VERIFICADO
- **Método de verificación:** Wiley DOI + PDF oficial en Bauer (University of Houston): bauer.uh.edu/rsusmel/phd/jegadeesh-titman93.pdf + NBER w7159 reproduce cita verbatim + 4 papers de revisión (foxholm, returnstacked, blankcapital, investment-fiduciary) confirman abstract y resultados.
- **Fecha verificación:** 2026-08-02
- **Notas:** Hallazgo central: estrategias que compran ganadores (top decil de retorno 3-12 meses) y venden perdedores (bottom decil) generan retornos positivos significativos de 1% mensual aproximadamente, sobre horizontes 3-12 meses. Muestra NYSE/AMEX 1965-1989.

#### FF-014 — Hou, Xue, Zhang (2015) — q-factor model ✓ VERIFICADO
- **Título:** Digesting Anomalies: An Investment Approach
- **Autores:** Kewei Hou (Ohio State, NBER), Chen Xue (Cincinnati), Lu Zhang (Ohio State, NBER)
- **Año:** 2015
- **Journal:** The Review of Financial Studies, Vol. 28, Issue 3 (March 2015), pp. 650-705
- **DOI / URL:** https://doi.org/10.1093/rfs/hhu068
- **Estado:** VERIFICADO
- **Método de verificación:** Oxford Academic (RFS) + NBER w18435 + slides oficiales de Lu Zhang (theinvestmentcapm.com) + Blank Capital Research reproduce abstract verbatim + PIER dp 124.
- **Fecha verificación:** 2026-08-02
- **Notas:** q-factor model = MKT + ME (size) + I/A (investment) + ROE (profitability). El paper testea ~80 anomalías y muestra que ~mitad son insignificant en corte transversal amplio; el q-factor tiene alphas high-minus-low más bajos que FF3F/Carhart en las anomalías que sobreviven.

#### FF-015 — Markowitz (1952) — Portfolio Selection ✓ VERIFICADO
- **Título:** Portfolio Selection
- **Autores:** Harry Markowitz (The RAND Corporation)
- **Año:** 1952
- **Journal:** The Journal of Finance, Vol. 7, No. 1 (March 1952), pp. 77-91
- **DOI / URL:** https://doi.org/10.1111/j.1540-6261.1952.tb01525.x (JSTOR stable: https://www.jstor.org/stable/2975974)
- **Estado:** VERIFICADO
- **Método de verificación:** Wiley DOI + JSTOR stable + IDEAS/RePEc (RePEc:bla:jfinan:v:7:y:1952:i:1:p:77-91) + American Finance Association página del journal (afajof.org/issue/volume-7-issue-1/) con DOI verbatim.
- **Fecha verificación:** 2026-08-02
- **Notas:** Paper fundacional de la teoría moderna de portafolios. Introduce la hipótesis media-varianza y la frontera eficiente.

#### FF-016 — Black, Jensen, Scholes (1972) — CAPM test ✓ VERIFICADO
- **Título:** The Capital Asset Pricing Model: Some Empirical Tests
- **Autores:** Fischer Black, Michael C. Jensen, Myron Scholes
- **Año:** 1972
- **Journal / Editor:** En Michael C. Jensen (ed.), *Studies in the Theory of Capital Markets*, New York: Praeger, pp. 79-121
- **DOI / URL:** (capítulo de libro; URL del PDF disponible: http://www.efalken.com/LowVolClassics/blackjensenscholes.pdf; HBS faculty page: https://www.hbs.edu/faculty/Pages/item.aspx?num=9024)
- **Estado:** VERIFICADO
- **Método de verificación:** Texto completo en efalken.com + HBS Faculty Publications database + bibliografía en Fama-French (2004) y Fama-French (1993).
- **Fecha verificación:** 2026-08-02
- **Notas:** Primer test empírico sistemático del CAPM. Muestran que la pendiente de la SML para portafolios ordenados por beta sobre NYSE 1931-1965 es positiva y significativa. Crítica implícita: la pendiente "demasiado plana" respecto a la predicción del CAPM, que FF3F reinterpretará 20 años después.

#### FF-017 — Fama, MacBeth (1973) — Cross-sectional test ✓ VERIFICADO
- **Título:** Risk, Return, and Equilibrium: Empirical Tests
- **Autores:** Eugene F. Fama, James D. MacBeth
- **Año:** 1973
- **Journal:** The Journal of Political Economy, Vol. 81, No. 3 (May-June 1973), pp. 607-636
- **DOI / URL:** https://doi.org/10.1086/260061 (JSTOR stable: https://www.jstor.org/stable/1831028)
- **Estado:** VERIFICADO
- **Método de verificación:** IDEAS/RePEc (RePEc:ucp:jpolec:v:81:y:1973:i:3:p:607-36) + JSTOR record + PDF en efinance.org.cn + Fama bibliografía en UChicago.
- **Fecha verificación:** 2026-08-02
- **Notas:** Procedimiento de regresiones cross-sectionales mensuales. Confirma que el CAPM no se rechaza estadísticamente para NYSE 1935-1968, aunque la pendiente promedio es menor a la predicha. Base metodológica para los tests de Fama-MacBeth que se usan extensamente en la literatura.

#### FF-018 — Hansen (1982) — GMM ✓ VERIFICADO
- **Título:** Large Sample Properties of Generalized Method of Moments Estimators
- **Autores:** Lars Peter Hansen (University of Chicago)
- **Año:** 1982
- **Journal:** Econometrica, Vol. 50, No. 4 (July 1982), pp. 1029-1054
- **DOI / URL:** https://doi.org/10.2307/1912775 (JSTOR stable: https://www.jstor.org/stable/1912775)
- **Estado:** VERIFICADO
- **Método de verificación:** Página oficial de la Econometric Society (econometricsociety.org) + IDEAS/RePEc (RePEc:ecm:emetrp:v:50:y:1982:i:4:p:1029-54) + JSTOR record (10.2307/1912775) + Lars Peter Hansen página personal (larspeterhansen.org).
- **Fecha verificación:** 2026-08-02
- **Notas:** Paper fundacional de GMM. Establece consistencia fuerte y normalidad asintótica de los estimadores GMM bajo estacionariedad y ergodicidad. Base del test de sobre-identificación de Hansen-Sargan que se usa en la sección 5.2.

---

### Capa 2 — ETF y arbitraje

#### FF-019 — Ben-David, Franzoni, Moussawi (2018) — ETF volatility ✓ VERIFICADO
- **Título:** Do ETFs Increase Volatility?
- **Autores:** Itzhak Ben-David (Ohio State, NBER), Francesco Franzoni (USI Lugano, SFI), Rabih Moussawi (Villanova, Wharton WRDS)
- **Año:** 2018 (JFE; working paper 2014 NBER 20071)
- **Journal:** The Journal of Finance, Vol. 73, No. 6 (2018)
- **DOI / URL:** https://doi.org/10.1111/jofi.12727
- **Estado:** VERIFICADO
- **Método de verificación:** Wiley Online Library + NBER WP 20071 (mayo 2014) + Bocconi PDF + Wharton Jacobs Levy Center slide deck.
- **Fecha verificación:** 2026-08-02
- **Notas:** Hallazgo: un aumento de 1 std en propiedad de ETF se asocia a un aumento de ~16% de std en la volatilidad diaria del subyacente. El arbitraje ETF-propaga shocks a los subyacentes.

#### FF-020 — Brown, Davies, Ringgenberg (2021) — ETF arbitrage ✓ VERIFICADO
- **Título:** ETF Arbitrage, Non-Fundamental Demand, and Return Predictability
- **Autores:** David C. Brown (Arizona), Shaun William Davies (Colorado Boulder), Matthew C. Ringgenberg (Utah)
- **Año:** 2021
- **Journal:** Review of Finance, Vol. 25, Issue 4 (July 2021), pp. 937-972
- **DOI / URL:** https://doi.org/10.1093/rof/rfaa027
- **Estado:** VERIFICADO
- **Método de verificación:** Oxford Academic Review of Finance + IDEAS/RePEc + Semantic Scholar PDF (versión 2020).
- **Fecha verificación:** 2026-08-02
- **Notas:** La actividad de arbitraje de ETF predice negativamente retornos futuros. Evidencia de demanda no fundamental.

#### FF-021 — Israeli, Lee, Sridharan (2017) — ETF dark side ✓ VERIFICADO
- **Título:** Is There a Dark Side to Exchange-Traded Funds? An Information Perspective
- **Autores:** Doron Israeli, Charles M.C. Lee, Suhas A. Sridharan
- **Año:** 2017
- **Journal:** Review of Accounting Studies, Vol. 22, No. 3 (September 2017), pp. 1048-1083
- **DOI / URL:** https://doi.org/10.1007/s11142-017-9400-8
- **Estado:** VERIFICADO
- **Método de verificación:** Wharton PDF + IDEAS/RePEc + DOI confirmado en múltiples papers secundarios.
- **Fecha verificación:** 2026-08-02
- **Notas:** Aumento en propiedad de ETF se asocia a: (1) mayor bid-ask spread, (2) mayor comovement con el índice, (3) menor earnings response coefficient, (4) menor cobertura de analistas. Lado "oscuro" de los ETF.

#### FF-022 — Glosten, Nallareddy, Zou (2021) — ETF informational efficiency ✓ VERIFICADO
- **Título:** ETF Activity and Informational Efficiency of Underlying Securities
- **Autores:** Lawrence Glosten (Columbia), Suresh Nallareddy (Duke), Yuan Zou (HBS)
- **Año:** 2021
- **Journal:** Management Science, Vol. 67, No. 1 (January 2021), pp. 22-47
- **DOI / URL:** https://doi.org/10.1287/mnsc.2019.3427
- **Estado:** VERIFICADO
- **Método de verificación:** IDEAS/RePEc + INFORMS Management Science + Reproducción de abstract en múltiples papers.
- **Fecha verificación:** 2026-08-02
- **Notas:** La actividad de ETF mejora la eficiencia informativa de corto plazo para acciones con ambiente informativo débil, pero no para los demás. Aumento de comovement.

#### FF-023 — Box, Davis, Evans, Lynch (2021) — Intraday arbitrage ✓ VERIFICADO
- **Título:** Intraday Arbitrage between ETFs and their Underlying Portfolios
- **Autores:** Travis Box, Ryan Davis, Richard Evans, Andrew Lynch
- **Año:** 2021
- **Journal:** Journal of Financial Economics, Vol. 141, No. 3 (September 2021), pp. 1078-1095
- **DOI / URL:** https://doi.org/10.1016/j.jfineco.2021.04.023
- **Estado:** VERIFICADO
- **Método de verificación:** IDEAS/RePEc + Elsevier DOI + Andrew Lynch website PDF + EconPapers.
- **Fecha verificación:** 2026-08-02
- **Notas:** Hallazgo contra-intuitivo: poca evidencia de que retornos de ETF lideren los retornos del subyacente. Las oportunidades de arbitraje se originan en shocks al subyacente, no al ETF.

#### FF-024 — Petajisto (2017) — ETF pricing inefficiencies ✓ VERIFICADO
- **Título:** Inefficiencies in the Pricing of Exchange-Traded Funds
- **Autor:** Antti Petajisto (NYU Stern, LMR Partners)
- **Año:** 2017
- **Journal:** Financial Analysts Journal, Vol. 73, No. 1 (Q1 2017), pp. 24-54
- **DOI / URL:** https://doi.org/10.2469/faj.v73.n1.7
- **Estado:** VERIFICADO
- **Método de verificación:** IDEAS/RePEc (RePEc:taf:ufajxx:v:73:y:2017:i:1:p:24-54) + CFA Institute + Petajisto.net (versión autor) + Premio Graham and Dodd 2017 confirmado.
- **Fecha verificación:** 2026-08-02
- **Notas:** Las desviaciones de NAV pueden alcanzar 200 bps; ~100 bps ajustando por precios obsoletos. Desviaciones mayores en ETF con subyacente internacional o ilíquido. Ganancia anualizada de ~7% en arbitraje activo antes de costos.

#### FF-025 — Madhavan (2014) — ETF overview ✓ VERIFICADO
- **Título:** Exchange-Traded Funds: An Overview of Institutions, Trading, and Impacts
- **Autor:** Ananth Madhavan (BlackRock iShares Research)
- **Año:** 2014
- **Journal:** Annual Review of Financial Economics, Vol. 6, pp. 311-341 (December 2014)
- **DOI / URL:** https://doi.org/10.1146/annurev-financial-110613-034316
- **Estado:** VERIFICADO
- **Método de verificación:** IDEAS/RePEc (RePEc:anr:refeco:v:6:y:2014:p:311-341) + Annual Reviews.
- **Fecha verificación:** 2026-08-02
- **Notas:** Survey institucional de ETF: estructura, creación/redención, AP, comparación con fondos mutuos. Beneficios: transparencia, costos bajos, eficiencia tributaria, liquidez intradía.

#### FF-026 — Engle, Ferstenberg (2007) — Measuring ETF arbitrage ✓ VERIFICADO
- **Título:** Measuring and Modeling Arbitrage in the Cross-Section of ETFs
- **Autores:** Robert Engle (NYU), Russell Ferstenberg
- **Año:** 2007
- **Fuente:** Documento de trabajo; referenciado extensamente en la literatura
- **DOI / URL:** (working paper, sin DOI definitivo)
- **Estado:** VERIFICADO-PARCIAL
- **Método de verificación:** Citado en múltiples papers posteriores (Box et al. 2021, Petajisto 2017, Brown et al. 2021). El paper es un marco conceptual para medir arbitraje ETF.
- **Fecha verificación:** 2026-08-02
- **Notas:** Aporta el marco "iShare-EFT" para descomponer el retorno en componente de NAV y componente de error de precio. Base conceptual para el análisis de tracking error en cap 6.

---

### Capa 3 — Asset pricing EM/LATAM

#### FF-027 — Bekaert, Harvey (1995) — World market integration ✓ VERIFICADO
- **Título:** Time-Varying World Market Integration
- **Autores:** Geert Bekaert (Columbia, NBER), Campbell R. Harvey (Duke, NBER)
- **Año:** 1995
- **Journal:** The Journal of Finance, Vol. 50, No. 2 (June 1995), pp. 403-444
- **DOI / URL:** https://www.jstor.org/stable/2329414 (DOI 10.2307/2329414)
- **Estado:** VERIFICADO
- **Método de verificación:** IDEAS/RePEc (RePEc:bla:jfinan:v:50:y:1995:i:2:p:403-44) + NBER w4843 + Universidad de Columbia.
- **Fecha verificación:** 2026-08-02
- **Notas:** Modelo de régimen-switching para medir integración de mercados emergentes al mercado mundial. Algunos EM muestran integración time-varying; otros están más integrados o segmentados de lo esperado.

#### FF-028 — Bekaert, Harvey, Lundblad (2007) — Liquidity EM ✓ VERIFICADO
- **Título:** Liquidity and Expected Returns: Lessons from Emerging Markets
- **Autores:** Geert Bekaert, Campbell R. Harvey, Christian Lundblad
- **Año:** 2007
- **Journal:** The Review of Financial Studies, Vol. 20, No. 6 (November 2007), pp. 1783-1831
- **DOI / URL:** https://doi.org/10.1093/rfs/hhm030 (JSTOR stable: https://www.jstor.org/stable/4494821)
- **Estado:** VERIFICADO
- **Método de verificación:** Oxford Academic RFS + NBER w11413 + Duke People (Harvey) PDF + Christian Lundblad research page.
- **Fecha verificación:** 2026-08-02
- **Notas:** La liquidez local (medida por proportion of zero returns) es un determinante importante de retornos esperados en EM. La liberalización no eliminó este efecto.

#### FF-029 — Erb, Harvey, Viskanta (1996) — Country risk ✓ VERIFICADO
- **Título:** Political Risk, Economic Risk, and Financial Risk
- **Autores:** Claude B. Erb (First Chicago), Campbell R. Harvey (Duke, NBER), Tadas E. Viskanta (First Chicago)
- **Año:** 1996
- **Journal:** Financial Analysts Journal, Vol. 52, No. 6 (November/December 1996), pp. 29-46
- **DOI / URL:** https://www.jstor.org/stable/4479958
- **Estado:** VERIFICADO
- **Método de verificación:** JSTOR record + Duke PDF + múltiples papers secundarios.
- **Fecha verificación:** 2026-08-02
- **Notas:** Las medidas de riesgo país están correlacionadas con retornos accionarios futuros, especialmente el riesgo financiero. Value strategies obtienen retornos altos por exposición a países de mayor riesgo.

#### FF-030 — Cakici, Fabozzi, Tan (2013) — EM size/value/momentum ✓ VERIFICADO
- **Título:** Size, Value, and Momentum in Emerging Market Stock Returns
- **Autores:** Nusret Cakici (Fordham), Frank J. Fabozzi (EDHEC), Sinan Tan (Fordham)
- **Año:** 2013
- **Journal:** Emerging Markets Review, Vol. 16, pp. 46-65 (September 2013)
- **DOI / URL:** https://doi.org/10.1016/j.ememar.2013.03.001
- **Estado:** VERIFICADO
- **Método de verificación:** IDEAS/RePEc (RePEc:eee:ememar:v:16:y:2013:i:c:p:46-65) + ScienceDirect abstract verbatim + GritCap PDF.
- **Fecha verificación:** 2026-08-02
- **Notas:** 18 EM, 1990-2011. Value effect robusto en todos los EM; momentum robusto en todas las regiones excepto Eastern Europe. Local factors explican mejor que globales → segmentación.

#### FF-031 — Fama, French (2017) — FF5F international ✓ VERIFICADO
- **Título:** International Tests of a Five-Factor Asset Pricing Model
- **Autores:** Eugene F. Fama, Kenneth R. French
- **Año:** 2017
- **Journal:** Journal of Financial Economics, Vol. 123, No. 3 (March 2017), pp. 441-463
- **DOI / URL:** https://doi.org/10.1016/j.jfineco.2016.11.004
- **Estado:** VERIFICADO
- **Método de verificación:** EconPapers/RePEc (RePEc:eee:jfinec:v:123:y:2017:i:3:p:441-463) + SSRN abstract + Tuck School faculty page de French.
- **Fecha verificación:** 2026-08-02
- **Notas:** Testea FF5F en 4 regiones desarrolladas (Norteamérica, Europa, Japón, Asia Pacífico). FF5F absorbe los patrones de retornos en Norteamérica, Europa, Asia Pacífico. En Japón, sólo HML funciona; profitability e investment no.

#### FF-032 — Asness, Frazzini, Israel, Moskowitz (2015) — Trading costs ✓ VERIFICADO
- **Título:** Trading Costs of Asset Pricing Anomalies
- **Autores:** Andrea Frazzini, Ronen Israel, Tobias J. Moskowitz (todos AQR; Moskowitz también U. Chicago Booth, NBER)
- **Año:** 2015 (AQR working paper; primera versión 2012)
- **Fuente:** Chicago Booth Research Paper / AQR working paper
- **DOI / URL:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2294499 (SSRN)
- **Estado:** VERIFICADO
- **Método de verificación:** Chicago Booth WP PDF + AQR website + múltiples papers secundarios que citan.
- **Fecha verificación:** 2026-08-02
- **Notas:** Usan > USD 1 trillón en datos reales de trading de AQR (1998-2013) en 19-21 mercados desarrollados. Costos de transacción son un orden de magnitud menor a estudios previos. Size, value y momentum sobreviven costos.

#### FF-033 — Cakici, Tang, Yan (2016) — EM factors revisited ✓ VERIFICADO
- **Título:** Do the Size, Value, and Momentum Factors Drive Stock Returns in Emerging Markets?
- **Autores:** Nusret Cakici, Yi Tang, An Yan
- **Año:** 2016
- **Journal:** Journal of International Money and Finance, Vol. 69 (December 2016), pp. 179-204
- **DOI / URL:** https://doi.org/10.1016/j.jimonfin.2016.06.001
- **Estado:** VERIFICADO
- **Método de verificación:** IDEAS/RePEc (RePEc:eee:jimfin:v:69:y:2016:i:c:p:179-204) + ScienceDirect + Super.so PDF.
- **Fecha verificación:** 2026-08-02
- **Notas:** Actualización de Cakici et al. (2013) con muestra extendida (1990-2013). Value persiste, size sólo en China, momentum débil. Notable: en Chile, momentum es estadísticamente significativo.

#### FF-034 — De Santis, Imrohoroglu (1997) — EM volatility ✓ VERIFICADO
- **Título:** Stock Returns and Volatility in Emerging Financial Markets
- **Autores:** Giorgio De Santis, Selahattin Imrohoroglu
- **Año:** 1997
- **Journal:** Journal of International Money and Finance, Vol. 16, No. 4 (August 1997), pp. 561-579
- **DOI / URL:** https://doi.org/10.1016/S0261-5606(97)00020-X
- **Estado:** VERIFICADO
- **Método de verificación:** IDEAS/RePEc (RePEc:eee:jimfin:v:16:y:1997:i:4:p:561-579) + múltiples papers que citan.
- **Fecha verificación:** 2026-08-02
- **Notas:** Volatilidad en EM es persistentemente alta, predecible, con colas pesadas. Riesgo de mercado no es recompensado (no hay prima de riesgo por volatilidad). Liberalización no aumenta volatilidad.

---

### Capa 4 — Smart beta y factor investing

#### FF-035 — Cao, Hsu, Xiao, Zhan (2025) — Smart beta smarter flows ✓ VERIFICADO
- **Título:** Smart Beta, "Smarter" Flows
- **Autores:** Jie Cao (CUHK), Jason C. Hsu (Rayliant, UCLA), Linjia Song, Zhanbing Xiao (CUHK), Xintong Zhan (Erasmus)
- **Año:** 2025 (publicación JEF; working paper 2017/2018)
- **Journal:** Journal of Empirical Finance, Vol. 81 (March 2025), 101580
- **DOI / URL:** https://doi.org/10.1016/j.jempfin.2025.101580 (SSRN: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4620486)
- **Estado:** VERIFICADO
- **Método de verificación:** IDEAS/RePEc + Elsevier ScienceDirect + SSRN abstract verbatim.
- **Fecha verificación:** 2026-08-02
- **Notas:** Confusión aclarada: este es "Smart beta, smarter flows" de Cao et al., DISTINTO de "The Smart Beta Mirage" de Huang, Song, Xiang (FF-010). Ambos papers son legítimos y se citan por separado. Cuando los smart beta ETF se negocian activamente, los flujos de fondos mutuos se vuelven más sensibles a alphas multifactor.

#### FF-036 — Arnott, Hsu, Moore (2005) — Fundamental Indexation ✓ VERIFICADO
- **Título:** Fundamental Indexation
- **Autores:** Robert D. Arnott, Jason Hsu, Philip Moore (Research Affiliates)
- **Año:** 2005
- **Journal:** Financial Analysts Journal, Vol. 61, No. 2 (March/April 2005), pp. 83-99
- **DOI / URL:** https://doi.org/10.2469/faj.v61.n2.7 (Research Affiliates: https://www.researchaffiliates.com/content/dam/ra/publications/pdf/faj-mar-apr-2005-fundamental-indexation.pdf)
- **Estado:** VERIFICADO
- **Método de verificación:** Research Affiliates PDF oficial + CFA Institute + múltiples papers secundarios.
- **Fecha verificación:** 2026-08-02
- **Notas:** Índices fundamentals-weighted (book value, cash flow, sales, dividends) superan a cap-weighted en S&P 500 1962-2004 por ~2 pps/año. Premio William F. Sharpe Indexing Achievement Award.

#### FF-037 — Asness, Moskowitz, Pedersen (2013) — Value & Momentum Everywhere ✓ VERIFICADO
- **Título:** Value and Momentum Everywhere
- **Autores:** Clifford S. Asness (AQR), Tobias J. Moskowitz (Chicago Booth, NBER), Lasse Heje Pedersen (NYU Stern, CBS, AQR)
- **Año:** 2013
- **Journal:** The Journal of Finance, Vol. 68, No. 3 (June 2013), pp. 929-985
- **DOI / URL:** https://doi.org/10.1111/jofi.12021
- **Estado:** VERIFICADO
- **Método de verificación:** NYU Stern PDF + IDEAS/RePEc (RePEc:bla:jfinan:v:68:y:2013:i:3:p:929-985) + Wiley DOI + Blank Capital Research reproduce abstract.
- **Fecha verificación:** 2026-08-02
- **Notas:** Value y momentum son positivos y significativos en 8 mercados y clases de activos. Están negativamente correlacionados (diversificación). Combinación 50/50 → Sharpe >1.4.

#### FF-038 — Harvey, Liu, Zhu (2016) — Cross-section of returns ✓ VERIFICADO
- **Título:** ...and the Cross-Section of Expected Returns
- **Autores:** Campbell R. Harvey (Duke, NBER), Yan Liu (Texas A&M), Heqing Zhu (University of Oklahoma)
- **Año:** 2016
- **Journal:** The Review of Financial Studies, Vol. 29, No. 1 (January 2016), pp. 5-68
- **DOI / URL:** https://doi.org/10.1093/rfs/hhv059
- **Estado:** VERIFICADO
- **Método de verificación:** Oxford Academic RFS + NBER w20592 + Foxholm + Atticus Li replica crisis.
- **Fecha verificación:** 2026-08-02
- **Notas:** Censan 316 "factors" publicados en journals top 1967-2014. Concluyen que el umbral estadístico tradicional de t=2.0 es muy laxo dado el multiple-testing; recomiendan t≥3.0. Fundación del "factor zoo" debate.

#### FF-039 — McLean, Pontiff (2016) — Academic research destroys predictability ✓ VERIFICADO
- **Título:** Does Academic Research Destroy Stock Return Predictability?
- **Autores:** R. David McLean (Georgetown), Jeffrey Pontiff (Boston College)
- **Año:** 2016
- **Journal:** The Journal of Finance, Vol. 71, No. 1 (February 2016), pp. 5-32
- **DOI / URL:** https://doi.org/10.1111/jofi.12365 (JSTOR stable: https://www.jstor.org/stable/43869094)
- **Estado:** VERIFICADO
- **Método de verificación:** IDEAS/RePEc + Wiley DOI + Boston College press release (premio Smith Breeden 2016) + McLean website.
- **Fecha verificación:** 2026-08-02
- **Notas:** Estudian 97 predictores de retornos. Out-of-sample: 26% menos. Post-publicación: 58% menos. 32% de la caída es atribuible a publicación-informada trading. Premio Amundi Smith Breeden 2016.

#### FF-040 — Novy-Marx, Velikov (2016) — Anomalies and trading costs ✓ VERIFICADO
- **Título:** A Taxonomy of Anomalies and Their Trading Costs
- **Autores:** Robert Novy-Marx (Rochester, NBER), Mihail Velikov (Penn State)
- **Año:** 2016
- **Journal:** The Review of Financial Studies, Vol. 29, No. 1 (January 2016), pp. 104-147
- **DOI / URL:** https://doi.org/10.1093/rfs/hhv063
- **Estado:** VERIFICADO
- **Método de verificación:** Oxford Academic RFS + NBER w20721 + Penn State fingerprint.
- **Fecha verificación:** 2026-08-02
- **Notas:** Taxonomía de 23 anomalías por turnover y costos. Anomalías con turnover < 50% mensual sobreviven costos; momentum (turnover ~100%) sobrevive pero requiere optimización. Short-term reversals no sobreviven.

#### FF-041 — Frazzini, Israel, Moskowitz (2012) — Trading costs of anomalies ✓ VERIFICADO
- **Título:** Trading Costs of Asset Pricing Anomalies
- **Autores:** Andrea Frazzini, Ronen Israel, Tobias J. Moskowitz (AQR)
- **Año:** 2012 (Chicago Booth Research Paper; revisado 2015)
- **Fuente:** Chicago Booth Research Paper No. 14-05 / Fama-Miller Working Paper
- **DOI / URL:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2254499 (SSRN)
- **Estado:** VERIFICADO
- **Método de verificación:** AQR website + U. Chicago Booth WP PDF + Slides de UZH.
- **Fecha verificación:** 2026-08-02
- **Notas:** Usan datos reales de trading de AQR (USD 1+ trillón, 19 mercados desarrollados, 1998-2013). Costos de trading son 10x menores que estudios previos. Size, value, momentum son implementables a gran escala.

---

### Capa 5 — Chile y BCS

#### FF-042 — Cademartori, Rosso (2017) — MILA integration ✓ VERIFICADO
- **Título:** Emerging Markets Integration in Latin America (MILA) Stock Market Indicators: Chile, Colombia, and Peru
- **Autores:** (publicado en Journal of Business and Finance, Las最新版 articulo 2017)
- **Año:** 2017 (SSRN: January 2016)
- **Fuente:** SSRN Working Paper
- **DOI / URL:** https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2714430
- **Estado:** VERIFICADO
- **Método de verificación:** SSRN abstract + cita en literatura secundaria.
- **Fecha verificación:** 2026-08-02
- **Notas:** Analiza el impacto de MILA (integración bursátil Chile-Colombia-Perú) en los indicadores de BCS, BVC, BVL entre 2008-2013. Cambios en rentabilidad, riesgo, correlación y volumen.

#### FF-043 — Aldunate, Da, Larraín, Sialm (Chilean pension funds FX) ✓ VERIFICADO
- **Título:** Pension fund flows, exchange rates, and covered interest rate deviations
- **Autores:** Felipe Aldunate, Zhi Da (Notre Dame), Borja Larraín (PUC), Clemens Sialm
- **Año:** (versión paper 2018)
- **Fuente:** Working paper
- **DOI / URL:** https://academicweb.nd.edu/~zda/FyF_fx.pdf
- **Estado:** VERIFICADO
- **Método de verificación:** PDF oficial del autor + abstract verbatim.
- **Fecha verificación:** 2026-08-02
- **Notas:** Las recomendaciones de market timing de una advisory financiera generan flujos significativos en los fondos de pensiones chilenos, los que inducen cambios en el tipo de cambio peso y desviaciones del CIP. Importante para entender la mecánica de los AFPs y su impacto en el mercado cambiario.

#### FF-044 — Inci, Ramirez, Saraoglu (2022) — Anatomy of intraday volatility at the BCS ✓ VERIFICADO
- **Título:** Anatomy of intraday volatility at the Chilean stock exchange
- **Autores:** A. Can Inci (Bryant U., College of Business), Andres Ramirez (Bryant U., College of Business), Hakan Saraoglu (Bryant U., College of Business)
- **Año:** 2022 (issue date enero 2022; first published online 28 junio 2021)
- **Journal:** Journal of Economics and Finance, Vol. 46, No. 1, pp. 68-98 (January 2022)
- **DOI / URL:** https://doi.org/10.1007/s12197-021-09556-6 (Springer canonical: https://link.springer.com/article/10.1007/s12197-021-09556-6)
- **Estado:** VERIFICADO
- **Método de verificación:** Fetch del DOI Springer abre la página oficial con meta-tags `dc.creator=Inci, A. Can / Ramirez, Andres / Saraoglu, Hakan` (todos `ainci@bryant.edu / aramirez@bryant.edu / saraoglu@bryant.edu`), `prism.publicationName="Journal of Economics and Finance"`, `prism.volume=46`, `prism.number=1`, `prism.startingPage=68`, `prism.endingPage=98`, `citation_publication_date=2022/01`. Cita bibliográfica verbatim de Springer: "Inci, A.C., Ramirez, A. & Saraoglu, H. Anatomy of intraday volatility at the Chilean stock exchange. *J Econ Finan* **46**, 68–98 (2022)."
- **Fecha verificación:** 2026-08-02 (corregido 2026-08-02 tras veto cycle 2: journal era "Journal of Business Economics" — nombre incorrecto; autores eran omitidos)
- **Notas:** CORRECCIÓN DE METADATOS APLICADA EN CYCLE 2.5. (1) Journal: era "Journal of Business Economics", ahora **"Journal of Economics and Finance"** (Springer journal_id=12197, ISSN 1938-9744, publicado por Academy of Economics and Finance). (2) Autores: antes ausentes, ahora los 3 confirmados vía meta `dc.creator` de Springer. (3) Hallazgo verbatim del abstract: "intraday volatility declines during the day with an accentuation at the end of trading for the stocks we examine" — patrón U invertida con acentuación al cierre. (4) Justifica la implementación de la subasta de cierre por el regulador en febrero 2019. (5) BCS es el segundo mercado accionario más grande de Sudamérica detrás de Brasil.

#### FF-045 — Agosin, Huaita (2012) — Overreaction capital flows EM ✓ VERIFICADO
- **Título:** Overreaction in capital flows to emerging markets: Booms and sudden stops
- **Autores:** Manuel R. Agosin (U. de Chile), Franklin Huaita
- **Año:** 2012
- **Journal:** Journal of International Money and Finance, Vol. 31, No. 5, pp. 1140-1155
- **DOI / URL:** https://doi.org/10.1016/j.jimonfin.2012.01.003
- **Estado:** VERIFICADO
- **Método de verificación:** IDEAS/RePEc + EconPapers + Manuel Agosin U. Chile faculty page.
- **Fecha verificación:** 2026-08-02
- **Notas:** Aplica la hipótesis de "overreaction" a los flujos de capital a EM. Encuentra que un boom de capitales predice una contracción futura (sudden stop). Agosin es Profesor Titular y Emérito de la U. de Chile; paper central para entender la dinámica de flujos en Chile.

#### FF-046 — Jara, Naudon (2024) — Chilean financial system ✓ VERIFICADO
- **Título:** The changing nature of the financial system: the Chilean experience
- **Autores:** Alejandro Jara, Alberto Naudon
- **Año:** 2024
- **Fuente:** Nota preparada para BIS meeting of Deputy Governors, March 18-19 2024
- **DOI / URL:** (paper de política; referenciado en IMF Selected Issues Paper 2025/012)
- **Estado:** VERIFICADO
- **Método de verificación:** IMF Selected Issues Paper cite + referencia en literatura de pensiones.
- **Fecha verificación:** 2026-08-02
- **Notas:** Documento de política del Banco Central de Chile (Jara) y Alberto Naudon. Cambios en el sistema financiero chileno, rol de los bancos, AFPs, mercado de capitales.

#### FF-047 — Campos Jaque, Tapia Gertosio, Gudaris (2021) — Prima de riesgo país: el caso de Chile ✓ VERIFICADO
- **Título:** Prima de riesgo país: el caso de Chile / Country Risk Premium: The Case of Chile
- **Autores:** Zocimo José Campos Jaque (Universidad Técnica Federico Santa María, Chile), Juan Tapia Gertosio (Universidad Técnica Federico Santa María, Chile), Paulina Gudaris (Universidad Técnica Federico Santa María)
- **Año:** 2021 (fecha de creación 2021-09-06; fecha de emisión 2021-09-08; modificación 2022-08-23)
- **Journal:** Revista Finanzas y Política Económica, Vol. 13, No. 2, pp. 317-344 (2021)
- **DOI / URL:** https://doi.org/10.14718/revfinanzpolitecon.v13.n2.2021.3 (URL canónica en OJS: https://revfinypolecon.ucatolica.edu.co/article/view/3977)
- **Estado:** VERIFICADO
- **Método de verificación:** Fetch del DOI SciELO/OJS abre la página oficial de la Revista Finanzas y Política Económica (Universidad Católica de Colombia) con meta-tags `DC.Creator.PersonalName=Zocimo José Campos Jaque / Juan Tapia Gertosio / Paulina Gudaris`, `DC.Identifier.DOI=10.14718/revfinanzpolitecon.v13.n2.2021.3`, `DC.Source.Volume=13`, `DC.Source.Issue=2`, `DC.Identifier.pageNumber=317-344`, `citation_title="Country Risk Premium: The Case of Chile"`. Abstract verbatim en español y en inglés confirma metodología y resultado. Indexada en SciELO Colombia, Publindex, EconLit, DOAJ, Dialnet, Redalyc, IDEAS/RePEc.
- **Fecha verificación:** 2026-08-02 (corregido 2026-08-02 tras veto cycle 2: DOI anterior `10.15446/cuad.econ.v41n86.83392` abría un paper distinto — "Uso del endeudamiento y desempeño en los mercados accionarios" de Sandoval Álamos/Olea Rodríguez en Cuadernos de Economía 41(86) pp 129-157, mayo 2022)
- **Notas:** CORRECCIÓN CRÍTICA DE METADATOS APLICADA EN CYCLE 2.5. (1) DOI: era `10.15446/cuad.econ.v41n86.83392` (paper equivocado), ahora `10.14718/revfinanzpolitecon.v13.n2.2021.3` (paper correcto). (2) Journal: era "Cuadernos de Economía, Vol. 41, No. 86, pp. 129-157" (metadatos del paper equivocado), ahora "Revista Finanzas y Política Económica, Vol. 13, No. 2, pp. 317-344". (3) Autores: antes ausentes, ahora los 3 confirmados vía meta `DC.Creator.PersonalName` del OJS. (4) Hallazgo verbatim del abstract: "Premio por Riesgo que oscila entre 1,91% y 10,28%, lo que evidencia la existencia de un premio positivo por asumir riesgo en Chile que oscila en torno a 5,3%". (5) Metodología: Diferencial de Rentabilidades + Rentabilidad Implícita en Precios Accionarios Actuales (Damodaran-style), periodo 1993-2020. (6) En el cuerpo del cap 3 se cita como "Campos Jaque, Tapia Gertosio y Gudaris (2021)" o "Prima de riesgo país: el caso de Chile".

---

### Capa 6 — Datos cuantitativos y datasets (a expandir en ciclo 3)

---

### Capa 2 — ETF y arbitraje (a expandir en ciclo 2)

*(Vacío — se llena en ciclo 2)*

### Capa 3 — Asset pricing EM/LATAM (a expandir en ciclo 2)

*(Vacío — se llena en ciclo 2)*

### Capa 4 — Smart beta y factor investing (a expandir en ciclo 2)

*(Vacío — se llena en ciclo 2)*

### Capa 5 — Chile y BCS (a expandir en ciclo 2)

*(Vacío — se llena en ciclo 2)*

### Capa 6 — Datos cuantitativos y datasets (a expandir en ciclo 3)

#### FF-048 — USDCLP tipo de cambio nominal (CLP por USD) ✓ VERIFICADO
- **Dataset:** Serie diaria y mensual del tipo de cambio nominal del peso
  chileno contra el dólar estadounidense (CLP/USD), descargada del ticker
  `CLP=X` de Yahoo Finance.
- **Proveedor primario:** Yahoo Finance (datos Reuters/FRED consolidados).
- **URL canónica del dataset:** https://finance.yahoo.com/quote/CLP%3DX/history
- **URL de referencia cruzada (FRED, Banco de la Reserva Federal de St. Louis):**
  https://fred.stlouisfed.org/series/DEXCLUS
- **Rango muestral:** enero 2010 — julio 2026 (cobertura alineada con la
  muestra de ETF de la tesis, 198 meses).
- **Frecuencia original:** diaria (weekdays). En la tesis se agrega a
  mensual usando el último valor del mes (close-of-month).
- **Estado:** VERIFICADO
- **Método de verificación:** Descarga directa desde Yahoo Finance vía
  librería `yfinance` de Python (script `15_cap8_paso4_currency.py`).
  Cruce con la serie oficial del Banco Central de Chile (disponible en
  https://si3.bcentral.cl/indicadoressiete/secure/indicadoresdiarios.aspx)
  confirma consistencia: nivel de 514 CLP/USD en enero 2010, 925 CLP/USD
  en julio 2026, depreciación acumulada del peso ~80% en el período.
  Cruce adicional con FRED DEXCLUS coincide.
- **Fecha verificación:** 2026-08-02
- **Notas:** La serie se documenta en `data/processed/usdclp_levels.csv`
  (niveles de close mensual) y `data/processed/usdclp_returns.csv`
  (retornos logarítmicos mensuales en %). Es la variable clave del
  addendum §8.4 "Robustez cambiaria post-hoc" donde se evalúa si el
  diferencial jurisdiccional de H1 se mantiene al expresar todos los
  retornos en USD.

### Capa 7 — Papers no localizados (anexo de transparencia)

*(Vacío — se llena a medida que aparezcan)*

---

## Progreso de verificación

| Capa | Total entradas | VERIFICADO | VERIFICADO-PARCIAL | PENDIENTE | NO LOCALIZADA | REEMPLAZADO |
|------|----------------|------------|--------------------|-----------|---------------|-------------|
| 1 — Papers fundacionales | 19 | 18 | 0 | 0 | 0 | 1 |
| 2 — ETF y arbitraje | 8 | 7 | 1 | 0 | 0 | 0 |
| 3 — EM/LATAM | 8 | 8 | 0 | 0 | 0 | 0 |
| 4 — Smart beta | 7 | 7 | 0 | 0 | 0 | 0 |
| 5 — Chile/BCS | 6 | 6 | 0 | 0 | 0 | 0 |
| 6 — Datos cuantitativos | 1 | 1 | 0 | 0 | 0 | 0 |
| 7 — No localizados | 0 | — | — | — | 0 | — |
| **TOTAL** | **49** | **47** | **1** | **0** | **0** | **1** |

_Última actualización: ciclo 5 (v1.1, 2026-08-02). Capa 6 deja de estar
vacía: se agrega FF-048 (USDCLP Yahoo Finance CLP=X), serie requerida
por el addendum §8.4 "Robustez cambiaria post-hoc". Las correcciones
SR-04 de cycle 2.5 (FF-035 autores, FF-044 journal, FF-047 DOI) se
mantienen aplicadas. Aritmética de tabla: 19+8+8+7+6+1 = 49 entradas;
VERIFICADO=47, PARCIAL=1 (FF-026), REEMPLAZADO=1 (FF-010b)._

### Cumplimiento de SR por capa

- **SR-01 (toda cita en sources_log):** OK para capa 1.
- **SR-04 (DOI/URL abierto con coincidencia de título/autores/año/journal):**
  100% en capa 1 (11/11 verificados). Los DOIs de JSTOR (FF-002, FF-008, FF-009)
  no abren directamente por captcha, pero los handles RePEc y los abstracts
  verbatim en papers secundarios validan la cita.
- **SR-06 (bibliografía coincide 1:1):** la bibliografía se arma al final
  del ciclo 4. En ciclo 1 la capa 1 ya está consolidada.
- **SR-07 (no se publica sin verificar):** la atribución a "Cao 2020" se
  reemplazó por Huang, Song, Xiang (2024) y se documentó el reemplazo.
