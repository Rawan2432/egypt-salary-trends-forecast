"""Salary forecast for a job in Egypt under 3 scenarios.

Transparent junior-explainable model:
  future_salary = current_salary * (1 + g) ** years
where g blends the job category's assumed market growth with an inflation
scenario. Experience adds a small premium that fades as you get senior
(each extra year of experience is worth less than the previous one).

Scenarios differ in assumed average inflation (next decade):
  conservative: inflation 14%, category growth at 60% of assumption
  base:         inflation 10%, category growth as assumed
  optimistic:   inflation  7%, category growth at 130% of assumption
Real (today's-money) values deflate the nominal forecast by scenario inflation.

CLI demo: python forecast.py "Data Analyst" 15000 2
"""
import sys
import pandas as pd

SCENARIOS = {
    "conservative": {"inflation": 0.14, "growth_factor": 0.6},
    "base": {"inflation": 0.10, "growth_factor": 1.0},
    "optimistic": {"inflation": 0.07, "growth_factor": 1.3},
}
BASE_YEAR = 2025


def experience_premium(years_experience: float) -> float:
    """Extra annual growth from gaining experience; fades with seniority.
    ~4%/yr early career, ~1%/yr after 10 years."""
    return max(0.01, 0.04 - 0.003 * years_experience)


def forecast(job_title: str, current_salary: float, years_experience: float,
             horizons=(1, 5, 10)) -> pd.DataFrame:
    jobs = pd.read_csv("data/job_categories.csv")
    match = jobs[jobs.job_title.str.lower() == job_title.lower()]
    if match.empty:
        raise ValueError(f"Unknown job '{job_title}'. Options: {list(jobs.job_title)}")
    cat_growth = match.iloc[0].assumed_annual_growth_pct / 100
    exp_premium = experience_premium(years_experience)

    rows = []
    for name, s in SCENARIOS.items():
        # Nominal growth = market growth for the category + experience premium,
        # but never below half of inflation (wages partially catch up to prices).
        g = max(cat_growth * s["growth_factor"] + exp_premium, s["inflation"] * 0.5)
        for h in horizons:
            nominal = current_salary * (1 + g) ** h
            real = nominal / (1 + s["inflation"]) ** h  # in today's purchasing power
            rows.append({
                "scenario": name, "year": BASE_YEAR + h, "years_ahead": h,
                "assumed_growth_pct": round(g * 100, 1),
                "assumed_inflation_pct": s["inflation"] * 100,
                "salary_nominal_egp": round(nominal),
                "salary_real_today_egp": round(real),
            })
    return pd.DataFrame(rows)


if __name__ == "__main__":
    job = sys.argv[1] if len(sys.argv) > 1 else "Data Analyst"
    salary = float(sys.argv[2]) if len(sys.argv) > 2 else 15000
    exp = float(sys.argv[3]) if len(sys.argv) > 3 else 2
    print(f"Forecast for {job}, current EGP {salary:,.0f}/month, {exp:.0f} yrs experience\n")
    print(forecast(job, salary, exp).to_string(index=False))
