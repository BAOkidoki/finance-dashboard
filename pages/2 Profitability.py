

# import streamlit as st
# import pandas as pd

# from utils.styles import load_styles

# from utils.visuals import (
#     profitability_waterfall,
#     financial_health_gauge
# )

# load_styles()

# # ==================================================
# # PAGE TITLE
# # ==================================================

# st.title("📈 Profitability Analysis")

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
# # HELPER FUNCTIONS
# # ==================================================

# def get_actual(category):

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

# revenue = get_actual(
#     "Revenue"
# )

# cost_of_sales = get_actual(
#     "Cost Of Sales"
# )

# gross_profit = get_actual(
#     "Gross Profit"
# )

# overhead = get_actual(
#     "Overhead"
# )

# tax = get_actual(
#     "Tax"
# )

# net_profit = get_actual(
#     "Net Profit"
# )

# # ==================================================
# # MARGINS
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

# # ==================================================
# # KPI CARDS
# # ==================================================

# c1, c2, c3, c4 = st.columns(4)

# with c1:

#     st.metric(
#         "Revenue",
#         f"LKR {revenue:,.0f}"
#     )

# with c2:

#     st.metric(
#         "Gross Profit",
#         f"LKR {gross_profit:,.0f}"
#     )

# with c3:

#     st.metric(
#         "Gross Margin %",
#         f"{gross_margin:.2f}%"
#     )

# with c4:

#     st.metric(
#         "Net Margin %",
#         f"{net_margin:.2f}%"
#     )

# st.divider()

# # ==================================================
# # ADDITIONAL KPIs
# # ==================================================

# c1, c2, c3 = st.columns(3)

# with c1:

#     st.metric(
#         "Overhead Expenses",
#         f"LKR {abs(overhead):,.0f}"
#     )

# with c2:

#     st.metric(
#         "Tax",
#         f"LKR {abs(tax):,.0f}"
#     )

# with c3:

#     st.metric(
#         "Net Profit",
#         f"LKR {net_profit:,.0f}"
#     )

# # ==================================================
# # WATERFALL
# # ==================================================

# st.subheader(
#     "Profitability Waterfall"
# )

# waterfall_fig = profitability_waterfall(

#     revenue,

#     abs(cost_of_sales),

#     gross_profit,

#     abs(overhead),

#     net_profit

# )

# st.plotly_chart(
#     waterfall_fig,
#     use_container_width=True
# )

# # ==================================================
# # PROFITABILITY BREAKDOWN
# # ==================================================

# st.subheader(
#     "Profitability Breakdown"
# )

# breakdown_df = pd.DataFrame({

#     "Metric": [

#         "Revenue",

#         "Cost Of Sales",

#         "Gross Profit",

#         "Overhead Expenses",

#         "Tax",

#         "Net Profit"

#     ],

#     "YTD Actual": [

#         revenue,

#         cost_of_sales,

#         gross_profit,

#         overhead,

#         tax,

#         net_profit

#     ]

# })

# st.dataframe(
#     breakdown_df,
#     use_container_width=True,
#     hide_index=True
# )

# # ==================================================
# # HEALTH SCORE
# # ==================================================

# health_score = min(

#     100,

#     (

#         gross_margin * 2

#         +

#         net_margin * 3

#     )

# )

# st.subheader(
#     "Profitability Health"
# )

# st.plotly_chart(

#     financial_health_gauge(
#         health_score
#     ),

#     use_container_width=True

# )

# # ==================================================
# # MANAGEMENT COMMENTARY
# # ==================================================

# st.subheader(
#     "Management Commentary"
# )

# if gross_margin > 25:

#     st.success(
#         "Gross margin is performing strongly."
#     )

# elif gross_margin > 15:

#     st.warning(
#         "Gross margin is stable but should be monitored."
#     )

# else:

#     st.error(
#         "Gross margin is below expected levels."
#     )

# if net_profit > 0:

#     st.success(
#         f"""
# Business generated a net profit of
# LKR {net_profit:,.0f}
# """
#     )

# else:

#     st.error(
#         f"""
# Business generated a net loss of
# LKR {abs(net_profit):,.0f}
# """
#     )

# # ==================================================
# # SOURCE VALUES
# # ==================================================

# with st.expander(
#     "View KPI Source Values"
# ):

#     st.dataframe(
#         kpi_df,
#         use_container_width=True
#     )

import streamlit as st
import pandas as pd

from utils.styles import load_styles

from utils.visuals import (
    profitability_waterfall,
    financial_health_gauge
)

load_styles()

# ==================================================
# PAGE TITLE
# ==================================================

st.title("📈 Profitability Analysis")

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

def get_actual(category):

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
# YTD VALUES FROM EXCEL
# ==================================================

revenue = get_actual(
    "Revenue"
)

cost_of_sales = get_actual(
    "Cost Of Sales"
)

gross_profit = get_actual(
    "Gross Profit"
)

overhead = get_actual(
    "Overhead"
)

tax = get_actual(
    "Tax"
)

net_profit = get_actual(
    "Net Profit"
)

# ==================================================
# CALCULATED RATIOS
# ==================================================

gross_margin = 0

if revenue != 0:

    gross_margin = (
        gross_profit
        /
        revenue
    ) * 100

net_margin = 0

if revenue != 0:

    net_margin = (
        net_profit
        /
        revenue
    ) * 100

expense_ratio = 0

if revenue != 0:

    expense_ratio = (
        abs(overhead)
        /
        revenue
    ) * 100

# ==================================================
# TOP KPI CARDS
# ==================================================

c1, c2, c3, c4 = st.columns(4)

with c1:

    st.metric(
        "Revenue",
        f"LKR {revenue:,.0f}"
    )

with c2:

    st.metric(
        "Gross Profit",
        f"LKR {gross_profit:,.0f}"
    )

with c3:

    st.metric(
        "Gross Margin %",
        f"{gross_margin:.2f}%"
    )

with c4:

    st.metric(
        "Net Margin %",
        f"{net_margin:.2f}%"
    )

st.divider()

# ==================================================
# SECOND ROW KPIs
# ==================================================

c1, c2, c3 = st.columns(3)

with c1:

    st.metric(
        "Overhead Expenses",
        f"LKR {abs(overhead):,.0f}"
    )

with c2:

    st.metric(
        "Tax",
        f"LKR {abs(tax):,.0f}"
    )

with c3:

    st.metric(
        "Net Profit",
        f"LKR {net_profit:,.0f}"
    )

# ==================================================
# WATERFALL CHART
# ==================================================

st.subheader(
    "Profitability Waterfall"
)

waterfall_fig = profitability_waterfall(

    revenue,

    abs(cost_of_sales),

    gross_profit,

    abs(overhead),

    net_profit

)

st.plotly_chart(
    waterfall_fig,
    use_container_width=True
)

# ==================================================
# BREAKDOWN TABLE
# ==================================================

st.subheader(
    "Profitability Breakdown"
)

breakdown_df = pd.DataFrame({

    "Metric": [

        "Revenue",

        "Cost Of Sales",

        "Gross Profit",

        "Overhead Expenses",

        "Tax",

        "Net Profit"

    ],

    "YTD Actual": [

        revenue,

        cost_of_sales,

        gross_profit,

        overhead,

        tax,

        net_profit

    ]

})

st.dataframe(
    breakdown_df,
    use_container_width=True,
    hide_index=True
)

# ==================================================
# HEALTH SCORE
# ==================================================

health_score = min(

    100,

    (

        gross_margin * 2

        +

        net_margin * 3

    )

)

st.subheader(
    "Profitability Health"
)

st.plotly_chart(

    financial_health_gauge(
        health_score
    ),

    use_container_width=True

)

# ==================================================
# COMMENTARY
# ==================================================

st.subheader(
    "Management Commentary"
)

if gross_margin > 25:

    st.success(
        "Gross margin is performing strongly."
    )

elif gross_margin > 15:

    st.warning(
        "Gross margin is stable but should be monitored."
    )

else:

    st.error(
        "Gross margin is below expected levels."
    )

if net_profit > 0:

    st.success(
        f"""
Business generated a net profit of
LKR {net_profit:,.0f}
"""
    )

else:

    st.error(
        f"""
Business generated a net loss of
LKR {abs(net_profit):,.0f}
"""
    )

# ==================================================
# ADDITIONAL INSIGHTS
# ==================================================

st.subheader(
    "Profitability Indicators"
)

c1, c2 = st.columns(2)

with c1:

    st.metric(
        "Expense Ratio %",
        f"{expense_ratio:.2f}%"
    )

with c2:

    st.metric(
        "Net Margin %",
        f"{net_margin:.2f}%"
    )

# ==================================================
# SOURCE VALUES
# ==================================================

with st.expander(
    "View KPI Source Values"
):

    st.dataframe(
        kpi_df,
        use_container_width=True
    )