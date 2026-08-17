# Outline detallado — 9 capítulos + bibliografía + anexos

Conteo objetivo total: **~15.000-20.000 palabras** en el cuerpo
principal (capítulos 1-9), excluyendo bibliografía y anexos.

---

## Capítulo 1 — Introducción (~1.500 palabras)

- 1.1 Contexto: la industria global de ETF y el caso Chile
  - Crecimiento global (2010-2025)
  - Mercado chileno: AUM, número de ETF, participación demercado
  - El inversionista chileno: ¿BCS o NYSE/LSE?
- 1.2 Problema de investigación
  - Asimetrías de información, liquidez y arbitraje entre BCS y NYSE/LSE
  - Aplicabilidad de modelos factoriales a mercados emergentes chicos
- 1.3 Pregunta de investigación
  - ¿Existe un diferencial jurisdiccional significativo en la
    performance ajustada por riesgo de ETF con foco Chile listados
    en BCS vs NYSE/LSE durante 2010-2025?
- 1.4 Hipótesis (H1, H2, H3)
  - H1: Los ETF NYSE/LSE muestran mayor exposición a los factores
    clásicos (Mkt-RF, SMB, HML) y mejor ajuste por mayor liquidez.
  - H2: Los ETF BCS exhiben "Smart Beta Mirage" (Cao 2020) por
    menor arbitraje y tracking error elevado.
  - H3: El momentum (UMD) no es estadísticamente significativo en
    ETF LATAM, replicando el hallazgo de French (Emerging 5F).
- 1.5 Objetivos
  - General
  - Específicos (5)
- 1.6 Metodología (resumen 1 párrafo)
- 1.7 Contribuciones esperadas
  - Literatura académica
  - Regulación (CMF, SEC, FCA)
  - Inversionistas retail e institucionales
- 1.8 Estructura de la tesis

---

## Capítulo 2 — Marco Teórico (~2.500 palabras)

- 2.1 Teoría de portafolios y CAPM
  - 2.1.1 Markowitz (1952)
  - 2.1.2 Sharpe (1964), Lintner (1965), Mossin (1966)
  - 2.1.3 CML y SML
  - 2.1.4 Crítica de Roll (1977)
- 2.2 Teoría de Arbitraje (APT)
  - 2.2.1 Ross (1976): multifactor
  - 2.2.2 Diferencias con CAPM
- 2.3 Modelo de Tres Factores de Fama-French (FF3F)
  - 2.3.1 Fama, French (1993)
  - 2.3.2 Mkt-RF, SMB, HML: construcción
  - 2.3.3 Evidencia empírica
- 2.4 Modelo de Cuatro Factores de Carhart
  - 2.4.1 Carhart (1997)
  - 2.4.2 UMD (momentum) — construcción
- 2.5 Modelo de Cinco Factores (FF5F)
  - 2.5.1 Fama, French (2015)
  - 2.5.2 RMW (profitability), CMA (investment)
  - 2.5.3 FF5F vs FF3F: cuándo gana uno u otro
- 2.6 Estructura y mecánica del ETF
  - 2.6.1 Creación / redención in-kind
  - 2.6.2 Authorized Participants (AP)
  - 2.6.3 Tracking error: definición, descomposición
- 2.7 Smart beta y factor investing
  - 2.7.1 Definición
  - 2.7.2 El "Smart Beta Mirage" (Cao 2020)
  - 2.7.3 Implicaciones para el inversionista

---

## Capítulo 3 — Revisión de Literatura (~3.000 palabras)

5 ejes, 40-60 papers en total:

- **Eje A — Modelos factoriales clásicos y extensiones**
  (8-10 papers): FF3F, FF5F, Carhart, q-factor (HXZ), mispricing
  (Stambaugh), etc.
- **Eje B — Asset pricing en mercados emergentes y LATAM**
  (8-10 papers): Bekaert-Harvey, Bley-Saad, papers sobre Chile,
  Brasil, México, etc.
- **Eje C — Estructura, arbitraje y pricing de ETF**
  (8-10 papers): Ben-David et al., Brown et al., Israeli et al.,
  Glosten et al., Box et al., Petajisto, etc.
- **Eje D — Smart beta, factor investing y momentum**
  (8-10 papers): Cao (2020), Asness, Arnott, Harvey-Liu-Zhu, etc.
- **Eje E — Chile, BCS y mercado local**
  (8-10 papers): Papers sobre mercado accionario chileno, IPSA,
  fondos de pensiones (AFPs), regulación CMF, etc.

Por cada paper: cita, hallazgo principal, muestra/periodo, aporte a la
tesis. Conclusión del capítulo: posicionamiento de la tesis en la
literatura y gap que cubre.

---

## Capítulo 4 — Datos y Universo de ETF (~2.000 palabras)

- 4.1 Criterios de selección del universo
  - Foco Chile (≥ 50% exposición a activos chilenos o LATAM heavy)
  - Listado continuo entre 2010-2025 (o disponible al menos 5 años)
  - AUM mínimo
- 4.2 Universo BCS (12 ETF)
  - Tabla con: ticker BCS, nombre, emisor, ISIN, fecha listado, TER,
    benchmark, AUM (último), fuente
- 4.3 Universo NYSE/LSE (12 ETF)
  - Tabla con: ticker, exchange, nombre, emisor, ISIN, fecha listado,
    TER, benchmark, AUM, fuente
- 4.4 Datos de mercado y factores
  - Kenneth French Data Library (FF3F, FF5F, UMD, Emerging 5F)
  - BCS / Bloomberg / Refinitiv para precios BCS
  - Yahoo Finance / Stooq para precios NYSE/LSE
  - Frecuencia: diaria → agregada a mensual
- 4.5 Limpieza y tratamiento
  - Outliers (winsorización 1% / 99%)
  - Splits y dividendos
  - Datos faltantes (forward-fill o interpolación)
- 4.6 Estadísticas descriptivas
  - Tabla con retorno medio, desv. estándar, skewness, kurtosis, Jarque-Bera
  - Matriz de correlación

---

## Capítulo 5 — Metodología Econométrica (~2.500 palabras)

- 5.1 Especificación general
  - Regresión de series temporales: R_{i,t} - R_{f,t} = α + β·(Mkt-RF) + γ·SMB + δ·HML + ε
  - Variantes: FF3F, FF5F, Carhart 4F
- 5.2 Estimadores
  - OLS como baseline
  - **Newey-West HAC** (1994) para corregir autocorrelación y heterocedasticidad
  - **GMM** (Hansen 1982) para sistemas de ecuaciones
- 5.3 Tests de validación
  - **GRS test** (Gibbons, Ross, Shanken 1989) para comparar ajuste entre modelos
  - Test de sobreeidentificación de Sargan-Hansen
  - Test de estacionariedad (ADF) sobre residuos
- 5.4 Métricas de performance (12 métricas)
  - Sharpe ratio
  - Sortino ratio
  - Treynor ratio
  - Information Ratio (IR)
  - Jensen's α
  - Maximum drawdown
  - Tracking error
  - + 5 métricas complementarias (calmar, omega, upside/downside
    capture ratio, M², T²)
- 5.5 Test de Smart Beta Mirage (Cao 2020)
  - Comparación α pre-cost vs α post-cost
  - Decomposición de la diferencia
- 5.6 Test de momentum en LATAM (Emerging 5F)
  - Regresión del retorno ETF sobre UMD
  - Comparación con Mkt-RF, SMB, HML
- 5.7 Análisis del diferencial jurisdiccional
  - Tests de diferencia de medias entre BCS y NYSE/LSE
  - Bootstrap para inferencia

---

## Capítulo 6 — Resultados Empíricos (~3.000 palabras)

- 6.1 Resultados CAPM
  - Tabla con α, β, R², p-valores por ETF
  - Discusión de los coeficientes
- 6.2 Resultados FF3F
  - Tabla con α, β(Mkt-RF), β(SMB), β(HML), R² ajustado
- 6.3 Resultados FF5F
  - Tabla con α, β(Mkt-RF), β(SMB), β(HML), β(RMW), β(CMA), R²
- 6.4 Resultados Carhart 4F
  - Tabla con α, β(Mkt-RF), β(SMB), β(HML), β(UMD), R²
- 6.5 Comparación entre modelos (GRS test)
  - Tabla con p-valores GRS por modelo
  - Ranking de modelos por poder explicativo
- 6.6 Métricas de performance
  - Tabla resumen con las 12 métricas por ETF
- 6.7 Diferencial jurisdiccional BCS vs NYSE/LSE
  - Tabla comparativa
  - Gráfico (boxplot o radar)
- 6.8 Smart Beta Mirage
  - Gráfico: α pre-cost vs α post-cost
  - Estimación del mirage
- 6.9 Momentum en LATAM
  - Coeficientes UMD
  - Significancia estadística

---

## Capítulo 7 — Discusión (~2.000 palabras)

- 7.1 ¿Se confirman las hipótesis?
  - H1, H2, H3: confirmación o rechazo
- 7.2 Interpretación económica
  - ¿Por qué los ETF NYSE/LSE muestran mejor ajuste?
  - ¿Por qué los ETF BCS exhiben smart beta mirage?
- 7.3 Comparación con literatura previa
  - Consonancia y disonancia con estudios EM/LATAM
- 7.4 Implicancias para el inversionista chileno
  - Asset allocation entre BCS y NYSE/LSE
  - Costos de transacción, impuestos, restricciones
- 7.5 Implicancias regulatorias
  - Para CMF: transparencia, TER, disclosure
  - Para SEC/FCA: listing standards de ETF

---

## Capítulo 8 — Conclusiones (~1.000 palabras)

- 8.1 Síntesis de hallazgos
- 8.2 Contribuciones
- 8.3 Mensaje práctico para inversionista
- 8.4 Mensaje para el regulador

---

## Capítulo 9 — Limitaciones y Futuras Líneas (~500 palabras)

- 9.1 Limitaciones
  - Muestra pequeña (24 ETF)
  - Período 2010-2025 incluye shocks (COVID, estallido social)
  - ETF BCS: series cortas
  - Supervivencia del ETF (survivorship bias)
- 9.2 Futuras líneas
  - Extender a otros mercados LATAM
  - Inclusión de cripto-ETF
  - Modelos no lineales (machine learning)
  - ESG y preferencias del inversionista chileno

---

## Bibliografía

Listada alfabéticamente, sólo con entradas `VERIFICADO` o
`VERIFICADO-PARCIAL` en `sources_log.md`.

## Anexos

- Anexo A — `sources_log.md` completo
- Anexo B — Universo de ETF detallado
- Anexo C — Estadísticas descriptivas extendidas
- Anexo D — Especificación técnica del notebook
- Anexo E — Lista de papers no localizados con justificación
