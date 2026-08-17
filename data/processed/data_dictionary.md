# Data dictionary — Cycle 3 raw and processed datasets

Generated automatically by `05_download_full.py` on 2026-08-02.

## 1. EM factors (Kenneth French Data Library)

- **Source:** `https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html`
- **Files:** `data/raw/kenneth_french/Emerging_5_Factors.csv`,
  `data/raw/kenneth_french/Emerging_MOM_Factor.csv`
- **Processed:** `data/processed/em_factors.csv`
- **Observations:** 444 months,
  range 1989-07-31 → 2026-06-30
- **Columns:**
  - `Mkt-RF` — Mkt-RF (monthly return, % except RF which is monthly rate %)
  - `SMB` — SMB (monthly return, % except RF which is monthly rate %)
  - `HML` — HML (monthly return, % except RF which is monthly rate %)
  - `RMW` — RMW (monthly return, % except RF which is monthly rate %)
  - `CMA` — CMA (monthly return, % except RF which is monthly rate %)
  - `RF` — RF (monthly return, % except RF which is monthly rate %)
  - `Mom` — Mom (monthly return, % except RF which is monthly rate %)

## 2. ETF prices (Yahoo Finance)

- **Raw:** `data/raw/nyse_lse/*.csv` (12 files), `data/raw/bcs/*.csv` (7 files)
- **Processed returns:** `data/processed/etf_returns_wide.csv` (wide), `etf_returns_long.csv` (long)
- **Wide shape:** 199 months x 19 ETF

### Confirmed (19 ETF)

**NYSE / LSE (12):**
  - `NYSE-01 ECH (USD)` — 198 obs, 2010-02-01 → 2026-07-01
  - `NYSE-02 ILF` — 198 obs, 2010-02-01 → 2026-07-01
  - `NYSE-03 EWZ` — 198 obs, 2010-02-01 → 2026-07-01
  - `NYSE-04 EWW` — 198 obs, 2010-02-01 → 2026-07-01
  - `NYSE-05 ARGT` — 184 obs, 2011-04-01 → 2026-07-01
  - `NYSE-06 EEM` — 198 obs, 2010-02-01 → 2026-07-01
  - `NYSE-07 VWO` — 198 obs, 2010-02-01 → 2026-07-01
  - `NYSE-08 IEMG` — 165 obs, 2012-11-01 → 2026-07-01
  - `NYSE-09 FRDM` — 85 obs, 2019-07-01 → 2026-07-01
  - `NYSE-10 EMXC` — 108 obs, 2017-08-01 → 2026-07-01
  - `LSE-11 LTAM` — 198 obs, 2010-02-01 → 2026-07-01
  - `LSE-12 EIMI` — 146 obs, 2014-06-01 → 2026-07-01

**BCS (7):**
  - `BCS-01 IT NOW S&P IPSA` — 155 obs, 2013-09-01 → 2026-07-01
  - `BCS-03 IT NOW Chile Dividend` — 80 obs, 2019-12-01 → 2026-07-01
  - `BCS-04 Singular Chile Corp` — 90 obs, 2019-02-01 → 2026-07-01
  - `BCS-08 Singular Global Equities` — 90 obs, 2019-02-01 → 2026-07-01
  - `BCS-10 Singular NASDAQ 100` — 57 obs, 2021-11-01 → 2026-07-01
  - `BCS-11 Singular Global Corp` — 51 obs, 2022-05-01 → 2026-07-01
  - `BCS-12 ECH BCS (CLP)` — 168 obs, 2010-02-01 → 2026-07-01

### Not downloaded (5 BCS ETF — data limitation)

The following BCS ETF are in the thesis universe (per `etf_universe.md`)
but could not be sourced from Yahoo Finance. They trade OTC on BCS with
low volume and Yahoo does not carry their price history. Documented in cap 4
as a data limitation; the analysis runs on the 19 confirmed ETF.

  - `BCS-02 IT NOW S&P IPSA ESG` — CFMESGIPSA.SN (búsqueda fallida en Yahoo)
  - `BCS-05 Singular Chile LP` — CFIETFLP.SN (búsqueda fallida en Yahoo)
  - `BCS-06 Singular Chile CP` — CFIETFRFLP.SN (búsqueda fallida en Yahoo)
  - `BCS-07 Singular Chile CP USD` — no ticker Yahoo disponible
  - `BCS-09 Singular S&P 500` — CFIETFUSA.SN (búsqueda fallida en Yahoo)

## 3. FX

- **Raw:** `data/raw/bcs/CLP_X.csv` (USD/CLP)
- **Processed:** `data/processed/usdclp_levels.csv` (level), `usdclp_returns.csv` (return)
- **Last level:** 925.05 CLP per USD (as of 2026-07-01)
