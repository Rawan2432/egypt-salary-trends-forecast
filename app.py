"""Streamlit app: Egypt salary history + personal salary forecast.
Run: streamlit run app.py
"""
import pandas as pd
import plotly.express as px
import streamlit as st

from forecast import forecast

st.set_page_config(page_title="Egypt Salary Trends & Forecast", layout="wide")
st.title("🇪🇬 Egypt Salaries: 2000 → Today → Your Future")
st.caption("Documented anchors (ILO / CAPMAS / World Bank) + clearly-labelled estimates. See data/SOURCES.md.")

hist = pd.read_csv("data/egypt_salaries.csv")
jobs = pd.read_csv("data/job_categories.csv")

st.header("1) The story so far: nominal vs real vs USD minimum wage")
c1, c2 = st.columns(2)
fig = px.line(hist, x="year", y=["min_wage_public_egp_month", "min_wage_real_2025_egp"],
              labels={"value": "EGP / month", "variable": "Series"},
              title="Minimum wage: nominal EGP vs purchasing power (2025 EGP)")
c1.plotly_chart(fig, use_container_width=True)
fig2 = px.line(hist, x="year", y="min_wage_usd",
               labels={"min_wage_usd": "US$ / month"},
               title="Minimum wage in US dollars")
c2.plotly_chart(fig2, use_container_width=True)
st.dataframe(hist, use_container_width=True)

st.header("2) Typical pay by job today (estimates, Cairo formal private sector)")
fig3 = px.bar(jobs.sort_values("median_egp_month"), x="median_egp_month", y="job_title",
              orientation="h", labels={"median_egp_month": "Median EGP / month", "job_title": ""})
st.plotly_chart(fig3, use_container_width=True)

st.header("3) Forecast your salary")
job = st.selectbox("Your job title", jobs.job_title)
row = jobs[jobs.job_title == job].iloc[0]
st.caption(f"Typical range today: EGP {row.min_egp_month:,}–{row.max_egp_month:,} "
           f"(median ~{row.median_egp_month:,}). Assumed market growth {row.assumed_annual_growth_pct}%/yr — {row.growth_rationale}.")
salary = st.number_input("Your current monthly salary (EGP)", 1000, 500000, int(row.median_egp_month), step=500)
exp = st.slider("Years of experience", 0, 30, 2)

fc = forecast(job, salary, exp, horizons=tuple(range(0, 11)))
fig4 = px.line(fc, x="year", y="salary_nominal_egp", color="scenario", markers=True,
               labels={"salary_nominal_egp": "Monthly salary (EGP, nominal)"},
               title=f"{job}: nominal salary forecast by scenario")
st.plotly_chart(fig4, use_container_width=True)
st.dataframe(fc[fc.years_ahead.isin([1, 5, 10])], use_container_width=True)
st.info("Purchasing-power note: 'salary_real_today_egp' shows what the future salary would "
        "feel like in today's money after inflation. A salary that only grows with inflation "
        "keeps you in place; real progress needs growth above inflation — skills, seniority, "
        "or moving to a higher-paying market segment.")
