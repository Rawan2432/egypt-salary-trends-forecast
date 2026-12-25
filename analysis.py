"""Egypt salary trends 2000-2025: nominal vs real vs USD analysis.

Reads data/egypt_salaries.csv (documented anchors, see data/SOURCES.md),
computes purchasing-power (real) wages and CAGRs, writes results/results.md.
Run: python analysis.py
"""
import pandas as pd

df = pd.read_csv("data/egypt_salaries.csv")
jobs = pd.read_csv("data/job_categories.csv")


def cagr(start, end, years):
    """Compound annual growth rate between two values."""
    return (end / start) ** (1 / years) - 1


def row(year):
    return df[df.year == year].iloc[0]


lines = ["# Egypt Salary Trends — Verified Results\n"]

# --- Minimum wage: nominal, real (2025 EGP), USD ---
for y in [2000, 2010, 2014, 2019, 2021, 2024, 2025]:
    r = row(y)
    lines.append(
        f"- {y}: minimum wage EGP {r.min_wage_public_egp_month:,.0f}/month nominal, "
        f"EGP {r.min_wage_real_2025_egp:,.0f} in 2025 purchasing power, "
        f"US${r.min_wage_usd:,.0f} (USD/EGP avg {r.usd_egp_avg})."
    )

r14, r25, r00 = row(2014), row(2025), row(2000)
lines.append(
    f"\n- Nominal minimum wage 2014→2025: EGP {r14.min_wage_public_egp_month:,.0f} → "
    f"{r25.min_wage_public_egp_month:,.0f} ({r25.min_wage_public_egp_month/r14.min_wage_public_egp_month:.1f}x), "
    f"CAGR {cagr(r14.min_wage_public_egp_month, r25.min_wage_public_egp_month, 11)*100:.1f}%/yr."
)
lines.append(
    f"- In USD the same wage went US${r14.min_wage_usd:,.0f} → US${r25.min_wage_usd:,.0f} "
    f"({(r25.min_wage_usd/r14.min_wage_usd-1)*100:+.0f}%) — devaluation ate the nominal gain."
)
lines.append(
    f"- In real terms (2025 EGP): {r14.min_wage_real_2025_egp:,.0f} → {r25.min_wage_real_2025_egp:,.0f} "
    f"({(r25.min_wage_real_2025_egp/r14.min_wage_real_2025_egp-1)*100:+.0f}% purchasing power since 2014)."
)
peak = df.loc[df.min_wage_real_2025_egp.idxmax()]
lines.append(
    f"- Peak real minimum wage: {int(peak.year)} at EGP {peak.min_wage_real_2025_egp:,.0f} "
    f"(2025 prices); 2025 is {(r25.min_wage_real_2025_egp/peak.min_wage_real_2025_egp-1)*100:+.0f}% vs that peak."
)
lines.append(
    f"- Prices 2000→2025 multiplied x{row(2025).cpi_index_2000_100/100:.1f} "
    f"(CPI index 100 → {row(2025).cpi_index_2000_100:,.0f}); worst inflation years: "
    + ", ".join(f"{int(r.year)} ({r.inflation_pct}%)" for r in df.nlargest(3, 'inflation_pct').itertuples()) + "."
)
lines.append(
    f"- USD/EGP annual average: {r00.usd_egp_avg} (2000) → {row(2016).usd_egp_avg} (2016 float year) "
    f"→ {r25.usd_egp_avg} (2025), a {r25.usd_egp_avg/r00.usd_egp_avg:.1f}x move."
)

# --- CAPMAS average wage anchors (only documented years, no interpolation) ---
avg = df.dropna(subset=["avg_wage_capmas_egp_month"])
for r in avg.itertuples():
    lines.append(
        f"- CAPMAS average wage {int(r.year)}: EGP {r.avg_wage_capmas_egp_month:,.0f}/month "
        f"(US${r.avg_wage_capmas_egp_month/r.usd_egp_avg:,.0f})."
    )

# --- Job categories today ---
lines.append("\n## Typical monthly pay by job today (estimates, Cairo formal private sector)\n")
for r in jobs.sort_values("median_egp_month", ascending=False).itertuples():
    lines.append(
        f"- {r.job_title}: EGP {r.min_egp_month:,}–{r.max_egp_month:,} "
        f"(median ~{r.median_egp_month:,}), assumed growth {r.assumed_annual_growth_pct}%/yr."
    )

out = "\n".join(lines) + "\n"
with open("results/results.md", "w") as f:
    f.write(out)
print(out)
