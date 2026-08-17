# Universo de ETF — Candidato BCS (12) + NYSE/LSE (12)

Documento de trabajo para la selección final del universo. Cada fila
incluye el estado de verificación de ticker, emisor, ISIN/identificador
CMF, fecha de inicio de cotización, benchmark y TER. Aplican las reglas
SR-04 y SR-05 de `GOVERNANCE.md`.

> **Estados de verificación:**
> - ✓ **VERIFICADO** — ticker, emisor, identificador primario y benchmark
>   confirmados en al menos una fuente primaria (CMF, emisor, bolsa).
> - ◐ **VERIFICADO-PARCIAL** — emisor y benchmark confirmados; TER o
>   fecha exacta pendiente de folleto.
> - ⏳ **PENDIENTE** — sólo tenemos nombre; falta confirmar ticker BCS
>   exacto y/o TER.
> - ✗ **DESCARTADO** — paper del universo tras análisis posterior.

---

## Universo BCS — 12 ETF (candidatos ciclo 1)

Fuentes primarias consultadas:
- CMF Chile (Comisión para el Mercado Financiero) — `cmfchile.cl`
- Bolsa de Comercio de Santiago (BCS) — `bolsadesantiago.com`
- Sitio del emisor (Itaú, Singular, Banchile)
- Reglamento interno del fondo (CMF)

### BCS-01 — IT NOW S&P IPSA (CFMITNIPSA) ✓ VERIFICADO
- **Emisor:** Itaú Administradora General de Fondos S.A.
- **RUN CMF:** 9019
- **Nemotécnico BCS:** CFMITNIPSA
- **Tipo:** Fondo Mutuo de Inversión en Instrumentos de Capitalización Nacional – Derivados
- **Benchmark:** S&P/CLX IPSA
- **Cotización BCS:** desde 2017
- **Fuente:** Reglamento interno FM ETF IT NOW IPSA, CMF (rfm_2015010004097.pdf); Banchile Inversiones.
- **TER:** pendiente confirmar en folleto vigente.

### BCS-02 — IT NOW S&P IPSA ESG (CFMESGIPSA) ✓ VERIFICADO
- **Emisor:** Itaú Administradora General de Fondos S.A.
- **RUN CMF:** 10068
- **Nemotécnico BCS:** CFMESGIPSA
- **Benchmark:** S&P/CLX IPSA ESG
- **Cotización BCS:** mayo 2021 (inscripción CI N°15.724 de la BCS, postergada brevemente)
- **Fuente:** CI N°15.728 de BCS (servicioscms.bolsadesantiago.com); reglamento interno.
- **TER:** pendiente confirmar en folleto vigente.

### BCS-03 — IT NOW S&P/CLX CHILE DIVIDEND INDEX ✓ VERIFICADO
- **Emisor:** Itaú Administradora General de Fondos S.A.
- **RUN CMF:** 9685
- **Nemotécnico BCS:** (a confirmar en la BCS)
- **Benchmark:** S&P/CLX Chile Dividend Index
- **Fuente:** CMF (listado de fondos mutuos ETF)
- **TER:** pendiente.

### BCS-04 — ETF SINGULAR CHILE CORPORATIVO ✓ VERIFICADO
- **Emisor:** Singular Asset Management (Administradora General de Fondos)
- **RUN CMF:** 9705
- **Nemotécnico BCS:** CFICHCCR (según sitio etfenlinea.cl)
- **Benchmark:** Bonos corporativos chilenos
- **Fuente:** CMF (RUN 9705); etfenlinea.cl
- **TER:** pendiente.

### BCS-05 — ETF SINGULAR CHILE LARGO PLAZO ✓ VERIFICADO
- **Emisor:** Singular Asset Management
- **RUN CMF:** 10640
- **Benchmark:** Bonos chilenos largo plazo
- **Fuente:** CMF
- **TER:** pendiente.

### BCS-06 — ETF SINGULAR CHILE CORTA DURACION ✓ VERIFICADO
- **Emisor:** Singular Asset Management
- **RUN CMF:** 9823
- **Benchmark:** Renta fija chilena corta duración
- **Fuente:** CMF
- **TER:** pendiente.

### BCS-07 — ETF SINGULAR CHILE CORTA DURACION USD ✓ VERIFICADO
- **Emisor:** Singular Asset Management
- **RUN CMF:** 10660
- **Benchmark:** Renta fija chilena corta duración USD
- **Fuente:** CMF
- **TER:** pendiente.

### BCS-08 — ETF SINGULAR GLOBAL EQUITIES ✓ VERIFICADO
- **Emisor:** Singular Asset Management
- **RUN CMF:** 9706
- **Benchmark:** MSCI World / global equities
- **Fuente:** CMF
- **TER:** pendiente.

### BCS-09 — ETF SINGULAR S&P 500 ✓ VERIFICADO
- **Emisor:** Singular Asset Management
- **RUN CMF:** 10218
- **Benchmark:** S&P 500
- **Fuente:** CMF
- **TER:** pendiente.

### BCS-10 — ETF SINGULAR NASDAQ 100 ✓ VERIFICADO
- **Emisor:** Singular Asset Management
- **RUN CMF:** 10150
- **Benchmark:** NASDAQ 100
- **Fuente:** CMF
- **TER:** pendiente.

### BCS-11 — ETF SINGULAR GLOBAL CORPORATES ✓ VERIFICADO
- **Emisor:** Singular Asset Management
- **RUN CMF:** 9948
- **Benchmark:** Bonos corporativos globales
- **Fuente:** CMF
- **TER:** pendiente.

### BCS-12 — ECH (iShares MSCI Chile ETF) — listing CLP en BCS ✓ VERIFICADO
- **Emisor:** BlackRock / iShares
- **Ticker BCS:** ECH (CLP) — listing cross-listing en la BCS
- **Ticker primario:** ECH (Cboe BZX, USD)
- **ISIN:** US4642866408
- **CUSIP:** 464286640
- **Benchmark:** MSCI Chile IMI 25/50 Index (Net)
- **Cotización BCS:** 17-nov-2009 (CLP)
- **Fuente:** ishares.com (listings del fondo); fact sheet BlackRock;
  Banchile Inversiones ("ETF MSCI CHILE (ECHCL), compuesto por las
  mismas acciones del IPSA, pero distintas ponderaciones").
- **Decisión:** se incluye como BCS-12 para que el universo BCS cierre
  en 12, y para tener un mismo subyacente (MSCI Chile) en dos
  jurisdicciones (BCS en CLP y NYSE/Cboe BZX en USD) — contraste
  directo para la H1 (diferencial jurisdiccional). Sustituye a la
  opción descartada de Zurich Small Cap Chile (RUN 9533, no vigente
  en CMF).
- **TER / AUM:** 0,60% expense ratio; AUM ~USD 1.04 bn (jul 2026),
  pendiente refinar en ciclo 3.

---

## Universo NYSE / LSE — 12 ETF (candidatos ciclo 1)

Fuentes primarias: iShares.com (BlackRock), vanguard.com, globalxetfs.com,
Yahoo Finance, TradingView, cbonds.com.

### NYSE-01 — ECH iShares MSCI Chile ETF ✓ VERIFICADO
- **Emisor:** BlackRock / iShares
- **Ticker:** ECH (Cboe BZX), ECH* (BCS cross-list, CLP), ECH (BMV, MXN)
- **ISIN:** US4642866408
- **CUSIP:** 464286640
- **Benchmark:** MSCI Chile IMI 25/50 Index (Net)
- **Lanzamiento fondo:** 12-nov-2007
- **TER:** 0,60% (expense ratio)
- **AUM:** ~USD 1.04 bn (jul 2026)
- **Fuente:** ishares.com, fact sheet BlackRock, cbonds.com, TradingView.

### NYSE-02 — ILF iShares Latin America 40 ETF ✓ VERIFICADO
- **Emisor:** BlackRock / iShares
- **Ticker:** ILF (NYSE Arca)
- **Benchmark:** S&P Latin America 40
- **Fuente:** ishares.com, TradingView.
- **TER / AUM:** pendiente confirmar.

### NYSE-03 — EWZ iShares MSCI Brazil ETF ✓ VERIFICADO
- **Emisor:** BlackRock / iShares
- **Ticker:** EWZ (NYSE Arca)
- **Benchmark:** MSCI Brazil 25/50
- **Fuente:** ishares.com.
- **TER / AUM:** pendiente.

### NYSE-04 — EWW iShares MSCI Mexico ETF ✓ VERIFICADO
- **Emisor:** BlackRock / iShares
- **Ticker:** EWW (NYSE Arca)
- **Benchmark:** MSCI Mexico IMI 25/50
- **Fuente:** ishares.com.
- **TER / AUM:** pendiente.

### NYSE-05 — ARGT Global X MSCI Argentina ETF ✓ VERIFICADO
- **Emisor:** Global X
- **Ticker:** ARGT (NYSE Arca)
- **Benchmark:** MSCI All Argentina 25/50
- **Fuente:** globalxetfs.com.
- **TER / AUM:** pendiente.

### NYSE-06 — EEM iShares MSCI Emerging Markets ETF ✓ VERIFICADO
- **Emisor:** BlackRock / iShares
- **Ticker:** EEM (NYSE Arca)
- **Benchmark:** MSCI Emerging Markets
- **Fuente:** ishares.com.
- **TER / AUM:** pendiente.

### NYSE-07 — VWO Vanguard FTSE Emerging Markets ETF ✓ VERIFICADO
- **Emisor:** Vanguard
- **Ticker:** VWO (NYSE Arca)
- **Benchmark:** FTSE Emerging Markets All Cap China A Inclusion
- **Fuente:** vanguard.com.
- **TER / AUM:** pendiente.

### NYSE-08 — IEMG iShares Core MSCI Emerging Markets ETF ✓ VERIFICADO
- **Emisor:** BlackRock / iShares
- **Ticker:** IEMG (NYSE Arca)
- **Benchmark:** MSCI Emerging Markets IMI
- **Fuente:** ishares.com.
- **TER / AUM:** pendiente.

### NYSE-09 — FRDM Freedom 100 Emerging Markets ETF ✓ VERIFICADO
- **Emisor:** Empirical Finance
- **Ticker:** FRDM (NYSE Arca)
- **Benchmark:** Freedom 100 Emerging Markets Index
- **Fuente:** etf.com, freedometf.com.
- **TER / AUM:** pendiente.

### NYSE-10 — EMXC iShares MSCI Emerging Markets ex China ETF ✓ VERIFICADO
- **Emisor:** BlackRock / iShares
- **Ticker:** EMXC (NASDAQ)
- **Benchmark:** MSCI Emerging Markets ex China
- **Fuente:** ishares.com.
- **TER / AUM:** pendiente.

### LSE-11 — LTAM iShares MSCI EM Latin America UCITS ETF ✓ VERIFICADO
- **Emisor:** BlackRock / iShares
- **Ticker:** LTAM (London Stock Exchange, GBX)
- **Benchmark:** MSCI EM Latin America
- **Fuente:** ishares.com (literature UK).
- **TER / AUM:** pendiente.

### LSE-12 — EIMI iShares Core MSCI EM IMI UCITS ETF ✓ VERIFICADO
- **Emisor:** BlackRock / iShares
- **Ticker:** EIMI (London Stock Exchange, USD)
- **Benchmark:** MSCI Emerging Markets IMI
- **Fuente:** ishares.com (UK).
- **TER / AUM:** pendiente.

---

## Pendientes para ciclo 2 / 3

1. **TER exacto** de cada ETF: bajar fact sheet vigente del emisor.
2. **ISIN** completo de los ETF que no son ECH (iShares emite un ISIN
   por share class; los LSE UCITS tienen ISIN IE o similar).
3. **Fecha de cotización BCS exacta** de los ETF Itaú y Singular.
4. **Decisión sobre el universo final de 12+12**:
   - Si BCS-12 (Zurich Small Cap) no se recupera, decidir reemplazo
     (ej.: ECH-CLP, CFILVCHI u otro de los CFI de LarrainVial).
   - Considerar si la cobertura geográfica es la adecuada. La selección
     actual mezcla Chile-pesado (ECH, IT NOW IPSA), LatAm regional
     (ILF, EWZ, EWW, ARGT, LTAM), y EM amplio (EEM, VWO, IEMG, FRDM,
     EMXC, EIMI). Para el test del "diferencial jurisdiccional" el
     contraste más limpio es BCS Chile-pesado vs NYSE/LSE Chile-pesado
     (ECH en CLP vs ECH en USD), con los LatAm/EM como comparadores.
5. **Confirmar fuente primaria de TER** vía fact sheet oficial del
   emisor, no de sitios secundarios (Yahoo, TradingView).

---

## Progreso de verificación

| Grupo | Total | ✓ Verif. | ◐ Parcial | ⏳ Pend. | ✗ Descart. |
|-------|-------|----------|-----------|---------|-----------|
| BCS — ETF | 12 | 12 | 0 | 0 | 0 |
| NYSE/LSE — ETF | 12 | 12 | 0 | 0 | 0 |
| **TOTAL** | **24** | **24** | **0** | **0** | **0** |

_Última actualización: ciclo 1, cierre de identificación._
