# Egypt Salary Trends & Forecast 🇪🇬

How have salaries in Egypt really changed since 2000 — in pounds, in purchasing
power, and in dollars — and what might *your* salary look like in 1, 5, and 10 years?

**Author:** Rawan Alaa — [github.com/Rawan2432](https://github.com/Rawan2432)

## Questions answered
1. How did Egypt's minimum wage evolve from 2000 to 2025?
2. Did wage rises beat inflation (real purchasing power) or just chase it?
3. What is the same wage worth in US dollars after the floats of 2016, 2022–2024?
4. What do common jobs typically pay today (data, software, medicine, teaching, …)?
5. Given your job title, current salary, and experience — what could you earn in
   1/5/10 years under conservative / base / optimistic scenarios?

## Data & honesty notes
Built from **documented anchor points**, not invented series (full detail in
[`data/SOURCES.md`](data/SOURCES.md)):
- **Minimum wage:** ILO series + National Wages Council decisions. EGP 35/month was
  frozen from the 1990s until 2009; then 400 (2010), 700 (2011), 1,200 (2014),
  2,000 (2019), 2,400 (2021), 3,000 (2022), 4,000 (2023), 6,000 (2024), 7,000 (2025).
  A separate private-sector floor only exists since 2022.
- **Average wage:** no clean official yearly series is public, so only CAPMAS
  bulletin anchors are included — EGP 4,284 (2022), 5,005 (2023), 6,336 (2024) —
  other years are left blank on purpose, never interpolated.
- **Inflation & USD/EGP:** World Bank WDI (FP.CPI.TOTL.ZG, PA.NUS.FCRF).
- **Job pay ranges:** clearly-labelled **estimates** for Cairo formal private-sector
  roles from public salary guides; public-sector pay is typically far lower.

## Verified findings (from `analysis.py`, see `results/results.md`)
- Minimum wage 2014→2025 rose **5.8x nominally** (EGP 1,200 → 7,000, CAGR 17.4%/yr),
  yet in dollars it **fell 16%** (US$170 → US$142) — devaluation ate the gain.
- In purchasing power (2025 EGP) it went 6,014 (2014) → 4,932 (2019, **−18%** after
  the 2016 float and 29.5% inflation in 2017) → 7,000 (2025), only **+16% vs 2014**
  after 11 years.
- Prices multiplied **x15.8** from 2000 to 2025; worst inflation: 2023 (33.9%),
  2017 (29.5%), 2024 (28.3%). USD/EGP annual average moved 3.47 → 49.23 (**14.2x**).
- CAPMAS average wage rose nominally 4,284 → 6,336 EGP (2022→2024) while its dollar
  value fell US$224 → US$140.
- Highest typical medians today (estimates): AI/ML Engineer ~EGP 35,000,
  Software Engineer ~30,000, Doctor (private) ~28,000; lowest: Teacher (private
  school) ~10,000, Accountant ~13,000.

## Forecast method & limitations
Transparent compounding model a junior can explain:
`future = current × (1 + g)^years`, where `g` = category market-growth assumption
(per job, with rationale in `data/job_categories.csv`) + a fading experience
premium (~4%/yr early career → ~1% senior). Three scenarios vary inflation
(14% / 10% / 7%) and category growth (60% / 100% / 130% of assumption); real
values deflate by scenario inflation so you see purchasing power, not just pounds.

Example (verified): a Data Analyst on EGP 15,000 with 2 years' experience →
base scenario **EGP 33,453 in 5 years** (20,772 in today's money) and
**EGP 74,606 in 10 years** (28,764 today-money); conservative 10-year value is
EGP 45,762 nominal but only 12,344 in today's money — inflation is the story.

**Limitations:** scenario assumptions, not predictions; category growth rates are
modelling assumptions; a new currency float, policy change, or job switch can
break any trend; ranges hide huge variation by company, city, and English level.

## How to run
```bash
pip install -r requirements.txt
python analysis.py                          # writes results/results.md
python forecast.py "Data Analyst" 15000 2   # CLI forecast demo
streamlit run app.py                        # interactive app
```
In the app: explore nominal vs real vs USD history, compare job medians, then
enter your job title, current salary, and experience for a scenario forecast
chart + table with a purchasing-power note.

## Skills demonstrated
Data sourcing & documentation, pandas analysis, real-vs-nominal (CPI deflation)
reasoning, CAGR, scenario forecasting, Streamlit + Plotly interactive dashboard.

## Project structure
```
data/egypt_salaries.csv   yearly 2000–2025 series with source notes
data/job_categories.csv   15 jobs: pay ranges, growth assumptions, labels
data/SOURCES.md           every source URL + what is estimated vs official
analysis.py               trends, real-wage erosion, CAGRs → results/
forecast.py               3-scenario salary forecast + CLI
app.py                    Streamlit interactive app
results/results.md        verified output numbers
```
