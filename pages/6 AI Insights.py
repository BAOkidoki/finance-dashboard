# import streamlit as st

# st.title("AI Insights")

# if "pl_df" not in st.session_state:

#     st.warning("Upload file first")
#     st.stop()

# df = st.session_state["pl_df"]

# summary = (

#     df

#     .groupby("Category")[
#         "Variance"
#     ]

#     .sum()

#     .reset_index()

# )

# worst = summary.sort_values(
#     "Variance",
#     ascending=False
# ).head(5)

# best = summary.sort_values(
#     "Variance"
# ).head(5)

# st.subheader(
#     "Top Unfavourable Variances"
# )

# st.dataframe(worst)

# st.subheader(
#     "Top Favourable Variances"
# )

# st.dataframe(best)

import streamlit as st
import pandas as pd

from utils.insights import (
    management_commentary,
    health_score_comment
)

from utils.calculations import (
    calculate_financial_kpis
)

st.title("🤖 AI Business Insights")

# =====================================================
# VALIDATION
# =====================================================

if "pl_df" not in st.session_state:

    st.warning(
        "Please upload a file first."
    )
    st.stop()

df = st.session_state["pl_df"]

# =====================================================
# KPI CALCULATIONS
# =====================================================

kpis = calculate_financial_kpis(df)

# =====================================================
# CATEGORY SUMMARY
# =====================================================

summary = (

    df.groupby("Category")
      .agg({
          "Budget": "sum",
          "Actual": "sum",
          "Variance": "sum"
      })
      .reset_index()

)

summary["Variance %"] = (
    summary["Variance"]
    /
    summary["Budget"].replace(0, 1)
) * 100

# =====================================================
# TOP VARIANCES
# =====================================================

worst = (
    summary
    .sort_values(
        "Variance",
        ascending=False
    )
    .head(5)
)

best = (
    summary
    .sort_values(
        "Variance"
    )
    .head(5)
)

# =====================================================
# EXECUTIVE OVERVIEW
# =====================================================

st.subheader(
    "Executive Financial Assessment"
)

st.markdown(
    management_commentary(df)
)

st.info(
    health_score_comment(
        kpis["health_score"]
    )
)

# =====================================================
# KPI SUMMARY
# =====================================================

st.subheader(
    "Key Financial Indicators"
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "Revenue",
        f"LKR {kpis['revenue']:,.0f}"
    )

with c2:
    st.metric(
        "Gross Profit",
        f"LKR {kpis['gross_profit']:,.0f}"
    )

with c3:
    st.metric(
        "Net Profit",
        f"LKR {kpis['net_profit']:,.0f}"
    )

with c4:
    st.metric(
        "Health Score",
        f"{kpis['health_score']:.1f}"
    )

# =====================================================
# TOP UNFAVOURABLE
# =====================================================

st.subheader(
    "🔴 Top Unfavourable Variances"
)

st.dataframe(
    worst,
    use_container_width=True
)

# =====================================================
# TOP FAVOURABLE
# =====================================================

st.subheader(
    "🟢 Top Favourable Variances"
)

st.dataframe(
    best,
    use_container_width=True
)

# =====================================================
# AUTO GENERATED INSIGHTS
# =====================================================

st.subheader(
    "AI Generated Business Insights"
)

for _, row in worst.iterrows():

    st.error(
        f"""
{row['Category']}

Actual exceeded budget by
LKR {row['Variance']:,.0f}

Variance %:
{row['Variance %']:.2f}%

Recommendation:
Review spending,
investigate root causes,
and implement tighter
cost controls.
"""
    )

for _, row in best.iterrows():

    st.success(
        f"""
{row['Category']}

Savings achieved:
LKR {abs(row['Variance']):,.0f}

Variance %:
{abs(row['Variance %']):.2f}%

Recommendation:
Document best practices
and sustain performance.
"""
    )

# =====================================================
# STRATEGIC RECOMMENDATIONS
# =====================================================

st.subheader(
    "Strategic Recommendations"
)

recommendations = []

if kpis["gross_margin"] < 20:

    recommendations.append(
        "Improve gross margin through pricing reviews and cost control."
    )

if kpis["expense_ratio"] > 70:

    recommendations.append(
        "Operating expenses are high relative to revenue. Conduct expense optimization."
    )

if kpis["revenue_achievement"] < 95:

    recommendations.append(
        "Revenue is below target. Strengthen sales and business development efforts."
    )

if kpis["health_score"] < 60:

    recommendations.append(
        "Financial health score indicates elevated risk requiring management attention."
    )

if len(recommendations) == 0:

    recommendations.append(
        "Financial performance is generally healthy. Continue monitoring and optimization."
    )

for rec in recommendations:

    st.warning(rec)

# =====================================================
# BOARD LEVEL SUMMARY
# =====================================================

st.subheader(
    "Board-Level Summary"
)

st.markdown(
    f"""
### Summary

Revenue:
**LKR {kpis['revenue']:,.0f}**

Net Profit:
**LKR {kpis['net_profit']:,.0f}**

Gross Margin:
**{kpis['gross_margin']:.2f}%**

Expense Ratio:
**{kpis['expense_ratio']:.2f}%**

Financial Health Score:
**{kpis['health_score']:.1f}/100**

Primary management focus should be directed toward
the largest adverse variance categories while
maintaining favorable cost controls in well-performing
areas.
"""
)