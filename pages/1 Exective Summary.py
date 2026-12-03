# import streamlit as st

# st.title("Executive Summary")

# if "pl_df" not in st.session_state:

#     st.warning("Upload file first")
#     st.stop()

# df = st.session_state["pl_df"]


# def total(category):

#     data = df[
#         df["Category"] == category
#     ]

#     if len(data) == 0:
#         return 0

#     return data["Actual"].sum()


# revenue = total("Revenue")

# gp = total("Gross Profit")

# cost_sales = total("Cost Of Sales")

# tax = total("Tax")

# gross_margin = 0

# if revenue != 0:

#     gross_margin = (
#         gp/revenue
#     ) * 100

# c1,c2,c3,c4 = st.columns(4)

# with c1:
#     st.metric(
#         "Revenue",
#         f"{revenue:,.0f}"
#     )

# with c2:
#     st.metric(
#         "Gross Profit",
#         f"{gp:,.0f}"
#     )

# with c3:
#     st.metric(
#         "Gross Margin %",
#         f"{gross_margin:.2f}%"
#     )

# with c4:
#     st.metric(
#         "Tax",
#         f"{tax:,.0f}"
#     )

# st.divider()

# st.dataframe(df)

import streamlit as st
import pandas as pd

from utils.calculations import (
    calculate_financial_kpis
)

from utils.visuals import (
    financial_health_gauge,
    profitability_waterfall,
    variance_bar_chart
)

from utils.insights import (
    management_commentary,
    health_score_comment
)

# ==================================================
# PAGE TITLE
# ==================================================

st.title("📊 Executive Summary")

# ==================================================
# VALIDATION
# ==================================================

if "pl_df" not in st.session_state:

    st.warning(
        "Please upload a financial file first."
    )
    st.stop()

df = st.session_state["pl_df"]

# ==================================================
# KPI CALCULATIONS
# ==================================================

kpis = calculate_financial_kpis(df)

# ==================================================
# KPI SECTION
# ==================================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Revenue",
        f"LKR {kpis['revenue']:,.0f}"
    )

with col2:
    st.metric(
        "Gross Profit",
        f"LKR {kpis['gross_profit']:,.0f}"
    )

with col3:
    st.metric(
        "Net Profit",
        f"LKR {kpis['net_profit']:,.0f}"
    )

with col4:
    st.metric(
        "Gross Margin %",
        f"{kpis['gross_margin']:.2f}%"
    )

# ==================================================
# SECOND KPI ROW
# ==================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Budget Achievement %",
        f"{kpis['revenue_achievement']:.2f}%"
    )

with col2:
    st.metric(
        "Expense Ratio %",
        f"{kpis['expense_ratio']:.2f}%"
    )

with col3:
    st.metric(
        "Financial Health",
        f"{kpis['health_score']:.1f}"
    )

st.divider()

# ==================================================
# HEALTH GAUGE
# ==================================================

col1, col2 = st.columns([1, 1])

with col1:

    st.plotly_chart(
        financial_health_gauge(
            kpis["health_score"]
        ),
        use_container_width=True
    )

with col2:

    st.subheader(
        "Health Assessment"
    )

    st.info(
        health_score_comment(
            kpis["health_score"]
        )
    )

# ==================================================
# PROFITABILITY WATERFALL
# ==================================================

st.subheader(
    "Profitability Waterfall"
)

st.plotly_chart(
    profitability_waterfall(
        kpis["revenue"],
        kpis["cost_of_sales"],
        kpis["gross_profit"],
        kpis["opex"],
        kpis["net_profit"]
    ),
    use_container_width=True
)

# ==================================================
# VARIANCE ANALYSIS
# ==================================================

st.subheader(
    "Budget vs Actual Variance"
)

variance_df = (

    df.groupby("Category")
      .agg({
          "Budget": "sum",
          "Actual": "sum",
          "Variance": "sum",
          "Variance %": "mean"
      })
      .reset_index()

)

st.plotly_chart(
    variance_bar_chart(
        variance_df
    ),
    use_container_width=True
)

# ==================================================
# MANAGEMENT SUMMARY
# ==================================================

st.divider()

st.markdown(
    management_commentary(df)
)

# ==================================================
# TOP VARIANCE TABLE
# ==================================================

st.subheader(
    "Top Variance Categories"
)

top_variances = (

    variance_df
    .sort_values(
        "Variance",
        ascending=False
    )
    .head(10)

)

st.dataframe(
    top_variances,
    use_container_width=True
)

# ==================================================
# DATA PREVIEW
# ==================================================

with st.expander(
    "View Raw Data"
):

    st.dataframe(
        df,
        use_container_width=True
    )

