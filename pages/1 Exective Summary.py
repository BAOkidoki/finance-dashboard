
# import streamlit as st
# import pandas as pd

# from utils.styles import load_styles

# from utils.visuals import (
#     financial_health_gauge,
#     profitability_waterfall
# )

# from utils.insights import (
#     health_score_comment
# )

# load_styles()

# # ==================================================
# # PAGE TITLE
# # ==================================================

# st.title("📊 Executive Summary")

# # ==================================================
# # VALIDATION
# # ==================================================

# if "kpi_df" not in st.session_state:

#     st.warning(
#         "Please upload a financial file first."
#     )

#     st.stop()

# kpi_df = st.session_state["kpi_df"]

# # ==================================================
# # HELPER FUNCTION
# # ==================================================

# def get_value(category):

#     row = kpi_df[
#         kpi_df["Category"] == category
#     ]

#     if len(row) == 0:
#         return 0

#     return float(
#         row.iloc[0]["Actual"]
#     )

# def get_budget(category):

#     row = kpi_df[
#         kpi_df["Category"] == category
#     ]

#     if len(row) == 0:
#         return 0

#     return float(
#         row.iloc[0]["Budget"]
#     )


# # ==================================================
# # KPI VALUES
# # ==================================================

# revenue = get_value("Revenue")

# cost_of_sales = get_value(
#     "Cost Of Sales"
# )

# gross_profit = get_value(
#     "Gross Profit"
# )

# tax = get_value("Tax")

# net_profit = get_value(
#     "Net Profit"
# )

# overhead = get_value(
#     "Overhead"
# )

# revenue_budget = get_budget(
#     "Revenue"
# )

# # ==================================================
# # CALCULATED KPIs
# # ==================================================

# gross_margin = 0

# if revenue != 0:

#     gross_margin = (
#         gross_profit
#         /
#         revenue
#     ) * 100

# net_margin = 0

# if revenue != 0:

#     net_margin = (
#         net_profit
#         /
#         revenue
#     ) * 100

# budget_achievement = 0

# if revenue_budget != 0:

#     budget_achievement = (
#         revenue
#         /
#         revenue_budget
#     ) * 100

# expense_ratio = 0

# if revenue != 0:

#     expense_ratio = (
#         abs(overhead)
#         /
#         revenue
#     ) * 100

# # ==================================================
# # HEALTH SCORE
# # ==================================================

# health_score = min(

#     100,

#     (
#         budget_achievement * 0.40
#     )
#     +
#     (
#         gross_margin * 1.50
#     )
#     +
#     (
#         net_margin * 2.00
#     )

# )

# # ==================================================
# # KPI CARDS
# # ==================================================

# col1, col2, col3, col4 = st.columns(4)

# with col1:

#     st.metric(
#         "Revenue",
#         f"LKR {revenue:,.0f}"
#     )

# with col2:

#     st.metric(
#         "Gross Profit",
#         f"LKR {gross_profit:,.0f}"
#     )

# with col3:

#     st.metric(
#         "Net Profit",
#         f"LKR {net_profit:,.0f}"
#     )

# with col4:

#     st.metric(
#         "Gross Margin %",
#         f"{gross_margin:.2f}%"
#     )

# # ==================================================
# # SECOND ROW
# # ==================================================

# col1, col2, col3 = st.columns(3)

# with col1:

#     st.metric(
#         "Budget Achievement %",
#         f"{budget_achievement:.2f}%"
#     )

# with col2:

#     st.metric(
#         "Expense Ratio %",
#         f"{expense_ratio:.2f}%"
#     )

# with col3:

#     st.metric(
#         "Financial Health",
#         f"{health_score:.1f}"
#     )

# st.divider()

# # ==================================================
# # HEALTH ASSESSMENT
# # ==================================================

# col1, col2 = st.columns([1, 1])

# with col1:

#     st.plotly_chart(

#         financial_health_gauge(
#             health_score
#         ),

#         use_container_width=True

#     )

# with col2:

#     st.subheader(
#         "Health Assessment"
#     )

#     st.info(

#         health_score_comment(
#             health_score
#         )

#     )

# # ==================================================
# # WATERFALL
# # ==================================================

# st.subheader(
#     "Profitability Waterfall"
# )

# st.plotly_chart(

#     profitability_waterfall(

#         revenue,

#         abs(cost_of_sales),

#         gross_profit,

#         abs(overhead),

#         net_profit

#     ),

#     use_container_width=True

# )

# # ==================================================
# # KPI TABLE
# # ==================================================

# st.subheader(
#     "Official YTD Figures"
# )

# display_df = pd.DataFrame({

#     "Metric": [

#         "Revenue",

#         "Cost of Sales",

#         "Gross Profit",

#         "Overhead",

#         "Tax",

#         "Net Profit"

#     ],

#     "Actual": [

#         revenue,

#         cost_of_sales,

#         gross_profit,

#         overhead,

#         tax,

#         net_profit

#     ]

# })

# st.dataframe(
#     display_df,
#     use_container_width=True,
#     hide_index=True
# )

# # ==================================================
# # MANAGEMENT SUMMARY
# # ==================================================

# st.divider()

# st.subheader(
#     "Management Summary"
# )

# st.success(

#     f"""
# Revenue: LKR {revenue:,.0f}

# Gross Profit: LKR {gross_profit:,.0f}

# Net Profit: LKR {net_profit:,.0f}

# Gross Margin: {gross_margin:.2f}%

# Budget Achievement: {budget_achievement:.2f}%

# Net Margin: {net_margin:.2f}%
# """
# )

# # ==================================================
# # DEBUG SECTION
# # ==================================================

# with st.expander(
#     "View KPI Source Data"
# ):

#     st.dataframe(
#         kpi_df,
#         use_container_width=True
#     )

import streamlit as st
import pandas as pd

from utils.styles import load_styles
from utils.visuals import (
    financial_health_gauge,
    profitability_waterfall
)
from utils.insights import (
    health_score_comment
)

load_styles()

# ==================================================
# PAGE TITLE
# ==================================================

st.title("📊 Executive Summary")

# ==================================================
# VALIDATION
# ==================================================

if (
    "kpi_df" not in st.session_state
    or st.session_state["kpi_df"] is None
):

    st.warning(
        "Please upload a financial file first."
    )

    st.stop()

kpi_df = st.session_state["kpi_df"]

# ==================================================
# HELPER FUNCTIONS
# ==================================================

def get_value(category):

    row = kpi_df[
        kpi_df["Category"] == category
    ]

    if row.empty:
        return 0

    return float(
        row.iloc[0]["Actual"]
    )


def get_budget(category):

    row = kpi_df[
        kpi_df["Category"] == category
    ]

    if row.empty:
        return 0

    return float(
        row.iloc[0]["Budget"]
    )

# ==================================================
# KPI VALUES (FROM YTD CELLS)
# ==================================================

revenue = get_value("Revenue")

cost_of_sales = get_value(
    "Cost Of Sales"
)

gross_profit = get_value(
    "Gross Profit"
)

overhead = get_value(
    "Overhead"
)

tax = get_value(
    "Tax"
)

net_profit = get_value(
    "Net Profit"
)

revenue_budget = get_budget(
    "Revenue"
)

# ==================================================
# CALCULATED KPIS
# ==================================================

gross_margin = 0

if revenue != 0:

    gross_margin = (
        gross_profit / revenue
    ) * 100

net_margin = 0

if revenue != 0:

    net_margin = (
        net_profit / revenue
    ) * 100

budget_achievement = 0

if revenue_budget != 0:

    budget_achievement = (
        revenue / revenue_budget
    ) * 100

expense_ratio = 0

if revenue != 0:

    expense_ratio = (
        abs(overhead)
        / revenue
    ) * 100

health_score = min(

    100,

    (
        budget_achievement * 0.40
    )
    +
    (
        gross_margin * 1.50
    )
    +
    (
        net_margin * 2.00
    )

)

# ==================================================
# KPI CARDS
# ==================================================

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Revenue",
        f"LKR {revenue:,.0f}"
    )

with col2:

    st.metric(
        "Gross Profit",
        f"LKR {gross_profit:,.0f}"
    )

with col3:

    st.metric(
        "Net Profit",
        f"LKR {net_profit:,.0f}"
    )

with col4:

    st.metric(
        "Gross Margin %",
        f"{gross_margin:.2f}%"
    )

# ==================================================
# SECOND ROW
# ==================================================

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Budget Achievement %",
        f"{budget_achievement:.2f}%"
    )

with col2:

    st.metric(
        "Expense Ratio %",
        f"{expense_ratio:.2f}%"
    )

with col3:

    st.metric(
        "Financial Health",
        f"{health_score:.1f}"
    )

st.divider()

# ==================================================
# HEALTH ASSESSMENT
# ==================================================

col1, col2 = st.columns([1, 1])

with col1:

    st.plotly_chart(
        financial_health_gauge(
            health_score
        ),
        use_container_width=True
    )

with col2:

    st.subheader(
        "Health Assessment"
    )

    st.info(
        health_score_comment(
            health_score
        )
    )

# ==================================================
# WATERFALL
# ==================================================

st.subheader(
    "Profitability Waterfall"
)

st.plotly_chart(

    profitability_waterfall(

        revenue,

        abs(cost_of_sales),

        gross_profit,

        abs(overhead),

        net_profit

    ),

    use_container_width=True

)

# ==================================================
# KPI TABLE
# ==================================================

st.subheader(
    "Official YTD Figures"
)

display_df = pd.DataFrame({

    "Metric": [

        "Revenue",

        "Cost Of Sales",

        "Gross Profit",

        "Overhead",

        "Tax",

        "Net Profit"

    ],

    "Actual": [

        revenue,

        cost_of_sales,

        gross_profit,

        overhead,

        tax,

        net_profit

    ]

})

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)

# ==================================================
# MANAGEMENT SUMMARY
# ==================================================

st.divider()

st.subheader(
    "Management Summary"
)

st.success(
    f"""
Revenue: LKR {revenue:,.0f}

Gross Profit: LKR {gross_profit:,.0f}

Net Profit: LKR {net_profit:,.0f}

Gross Margin: {gross_margin:.2f}%

Budget Achievement: {budget_achievement:.2f}%

Net Margin: {net_margin:.2f}%
"""
)

# ==================================================
# DEBUG
# ==================================================

with st.expander(
    "View KPI Source Data"
):

    st.dataframe(
        kpi_df,
        use_container_width=True
    )
