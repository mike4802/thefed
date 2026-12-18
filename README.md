# thefed

Interactive dashboard for exploring the Federal Reserve's weekly H.4.1 balance sheet using FRED data and Chart.js.

## Quick Start

### 1. Fetch 10 years of H.4.1 data

Export your FRED API key and run `newfrbcsv.py`:

```bash
export FRED_API_KEY="your_api_key_here"
.venv/bin/python newfrbcsv.py
```

This pulls the last **10 years** (`YEARS = 10`) of weekly Wednesday observations from the FRED API and saves them to `h41_balance_sheet.csv`.

- Uses only Python's standard library (`urllib`, `json`, `datetime`) plus `pandas`.
- Re-run whenever you want to refresh `h41_balance_sheet.csv` with the latest weekly release.

### 2. Open `index.html`

- **Direct open (no server):** Open [index.html](index.html) in your browser and drag-and-drop `h41_balance_sheet.csv` (or `FRB_H41.csv`) onto the page.
- **Auto-load:** Serve this directory locally and open `http://localhost:8000` — `index.html` automatically loads `h41_balance_sheet.csv` if present (or falls back to `FRB_H41.csv`):

  ```bash
  python3 -m http.server 8000
  ```

> **Why a CSV step?** Browsers block direct `fetch()` requests to `api.stlouisfed.org` due to CORS, so `newfrbcsv.py` fetches from FRED and `index.html` visualizes the CSV locally with no build step.

## Features in `index.html`

- **Dual CSV support:** Reads both `h41_balance_sheet.csv` (from `newfrbcsv.py`) and the `FRB_H41.csv` format.
- **Controls:**
  - **Time range:** `13W`, `26W`, `1Y`, `2Y`, `5Y`, `10Y`, `All`
  - **Display units:** `$T`, `$B`, `$M`
- **KPI Summary Cards:** Latest reading and week-over-week (`WoW`) change for core balance sheet items. Click any card to open the Series Guide drawer for that item.
- **Interactive Charts (Chart.js):**
  - **Total Assets & Major Components:** Line chart with clickable legend items to toggle series on/off.
  - **Securities Held Outright:** Stacked area chart of U.S. Treasuries, MBS, and Federal Agency Debt.
  - **Major Liabilities & Liquidity:** Multi-line chart of Reserve Balances, Currency in Circulation, TGA, and Reverse Repo.
  - **MBS Runoff Tracker:** Dedicated agency MBS (`WSHOMCB`) tracker featuring:
    - Peak balance & date, current balance & date, total shed from peak (`$B` and `%`), and latest monthly change.
    - **MBS Balance vs. Peak** line chart with a dashed peak reference line and drawdown tooltip.
    - **Monthly Net Change** bar chart (month-end to month-end in `$B`).
  - **Week-over-Week Change:** Bar chart for any selected series with a dropdown and **? Explain** button.
- **Series Guide Drawer:** Slide-out panel from the right explaining all 9 series (FRED ID, Asset/Liability side, live reading & WoW delta, what it is, why it matters, and what rising vs. falling moves mean). Open it via **Series Guide** in the header, **? Explain** / **? Explain MBS**, or by clicking any KPI card.
- **Recent Observations Table:** Collapsible table of the latest 20 weeks in the selected unit.

## Tracked H.4.1 Series

| FRED ID | Label | Side |
| --- | --- | --- |
| `WALCL` | Total Assets | Asset |
| `WSHOSHO` | Securities Held Outright | Asset |
| `TREAST` | U.S. Treasury Securities | Asset |
| `WSHOFADSL` | Federal Agency Debt Securities | Asset |
| `WSHOMCB` | Mortgage-Backed Securities (MBS) | Asset |
| `WCICL` | Currency in Circulation | Liability |
| `WDTGAL` | U.S. Treasury General Account (TGA) | Liability |
| `WLRRAL` | Reverse Repurchase Agreements | Liability |
| `WRBWFRBL` | Reserve Balances with F.R. Banks | Liability |
