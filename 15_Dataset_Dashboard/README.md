# 15_Dataset_Dashboard — Datasets, Excel dashboard and web dashboard

> Fictional case study. All data is synthetic; every result after go-live is simulated, not a business outcome.

| File | What it is |
|---|---|
| `R360_Analytics_Workbook_v1.0.xlsx` | Excel workbook: README, **Dashboard** (3 filters, KPI cards, KPI table, 5 charts, monthly/channel/category/return-reason tables, all live formulas), **4 pivot-table sheets** (12 real pivot tables), 6 data sheets (orders 180,000; returns 16,413; service contacts 28,612; purchase requests 1,250; stock counts 5,980; weekly zero-sellable counts), and project sheets (KPI baselines and simulated range, leakage lines, simulated cash and sensitivity) |
| `R360_Project_Walkthrough_v1.0.html` | **Start here.** One self-contained page that tells the whole project in 12 steps: question, what was done, a model (context, As-Is/To-Be, state, capability map, architecture, roadmap, test funnel, timeline, charts), what it showed, links to the documents, then the interactive dashboard and a "what is real" section. Click any model to enlarge it |
| `R360_Dashboard_Web_v1.1.html` | One self-contained web page (no internet needed). v1.1 adds a one-line conclusion on every tab, KPI definitions and direction-aware status, filters with reset and shareable link, hover tooltips, view-as-table and CSV download on every chart, a 10th–90th percentile band and break-even marker on the simulation, and data checks against the source files. Tabs: Overview, Returns and service, KPIs vs target, Benefits (simulated), Project status |
| `datasets/*.csv` | The same tables as CSV (orders, returns, service_contacts, purchase_requests, stock_counts, stock_zero_weekly, walkin_sales_monthly) |
| `model/` | Scripts that built the files (`build_xl.py`, `pivots.py`, `build_web.py`, `build_story.py`, `svgs_hand.py`) |

## How the data matches the case study
The data is the cleaned Phase 02 dataset (`02_Business_Investigation/data`), so the numbers agree with the documents: 180,000 orders, AUD 17,998,305 revenue, on-time 75.2%, error rate 7.8%, processing 29.6 h, return decision 87.6 h, approval 58.8 h, first response 10.5 h, satisfaction 56.3%, inventory accuracy 80.3%, stock-out 14.4%. The weekly stock file is summarised (252,590 SKU-weeks into counts by week, category and ABC class). The simulated columns come from Phase 12 (D12.01).

## Notes
- Open the Excel file in Excel; if a pivot looks empty use Data > Refresh All. The pivots were created with LibreOffice and saved as .xlsx, so Excel may restyle them.
- Click-and-collect orders have no delivery date, so they have no late rate ("n/a").
- The Dashboard filters apply to order and return figures; service, stock and approval figures use all data.

AI use: see the main README, section “How AI was used”.
