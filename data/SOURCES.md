# Data sources & honesty notes

## egypt_salaries.csv (2000–2025)
- **Minimum wage (public sector, year-end value):** EGP 35/month frozen 1996–2009, then documented
  decision anchors: 400 (2010), 700 (Jul 2011), 1,200 (Jan 2014), 2,000 (2019), 2,400 (2021),
  3,000 (Oct 2022), 4,000 (Oct 2023), 6,000 (2024), 7,000 (2025). Sources: ILO monthly minimum
  wage series via Statizoid (https://labour.statizoid.com/stat/monthly-minimum-wage/egypt-arab-rep/),
  National Wages Council decisions reported by Egypt's State Information Service
  (https://sis.gov.eg/en/media-center/news/egypt-to-increase-private-sector-minimum-wage-to-le-6-000/)
  and Ministry of International Cooperation (https://moic.gov.eg/news/1998).
- **Minimum wage (private sector):** only exists as a separate floor since Jan 2022
  (2,400 → 2,700 Jan 2023 → 3,000 Jul 2023 → 3,500 Jan 2024 → 6,000 May 2024 → 7,000 Mar 2025);
  the CSV stores the year-end value and leaves earlier years blank — not zero.
- **Average wage:** Egypt has no single clean official yearly average-wage series in the public
  domain. The CSV therefore contains only documented CAPMAS Annual Bulletin of Employment, Wages
  and Working Hours anchors (public + private): EGP 4,284 (2022), 5,005 (2023), 6,336 (2024).
  Other years are intentionally blank rather than interpolated. Note a different series, the
  CAPMAS Labour Force Survey mean via ILOSTAT (2,913 in 2021; 3,241 in 2022; 3,889 in 2023;
  4,954 in 2024), covers informal/part-time workers too and is not mixed into this column.
  Sources: https://hellopebl.com/resources/blog/average-salary-egypt/ ,
  https://www.outsourceaccelerator.com/articles/average-salary-in-egypt/
- **Inflation (CPI, annual %):** World Bank World Development Indicators, FP.CPI.TOTL.ZG.
  https://fred.stlouisfed.org/data/FPCPITOTLZGEGY
- **USD/EGP (annual average):** World Bank WDI, PA.NUS.FCRF.
  https://dataqia.com/en-us/finance/official-exchange-rate-egypt/
- **Derived columns** (`cpi_index_2000_100`, `min_wage_real_2025_egp`, `min_wage_usd`) are computed
  in this project from the sourced columns above; formulas are in analysis.py.

## job_categories.csv
Typical monthly ranges for Cairo formal private-sector roles, compiled as **estimates** from public
salary guides (Take-Off Egypt tech bands 2026, Glints Egypt hiring guide, Paylab ranges reported by
HelloPebl, U Hirable Cairo ad ranges):
- https://www.takeoff-egypt.com/insights/tech-salary-bands-in-egypt-2026-software-data-devops-cybersecurity
- https://talenthub.glints.com/hiring-guide/egypt/
- https://hellopebl.com/resources/blog/average-salary-egypt/
- https://uhirable.com/egypt
These are market estimates, not official statistics. Public-sector pay (teachers, doctors) is
typically far below these ranges. `assumed_annual_growth_pct` is this project's modelling
assumption per category, with the rationale stated in the file.
