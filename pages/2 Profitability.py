# import streamlit as st

# from utils.visuals import profitability_waterfall

# st.title("Profitability")

# if "pl_df" not in st.session_state:

#     st.warning("Upload file first")
#     st.stop()

# df = st.session_state["pl_df"]


# def total(category):

#     return df[
#         df["Category"] == category
#     ]["Actual"].sum()


# revenue = total("Revenue")

# cost = total("Cost Of Sales")

# gp = total("Gross Profit")

# expense = (

#     total("Personnel")

#     + total("Professional")

#     + total("Communication")

#     + total("HR")

#     + total("General")

#     + total("Bad Debt")

#     + total("Opex")

# )

# np = gp - expense

# fig = profitability_waterfall(
#     revenue,
#     cost,
#     gp,
#     expense,
#     np
# )

# st.plotly_chart(
#     fig,
#     use_container_width=True
# )

import streamlit as st

from utils.visuals import (
    profitability_waterfall,
    financial_health_gauge
)

from utils.calculations import (
    gross_margin,
    net_margin
)

st.title("📈 Profitability Analysis")

# ==========================================
# VALIDATION
# ==========================================

if "pl_df" not in st.session_state:

    st.warning("Please upload a financial file first.")
    st.stop()

df = st.session_state["pl_df"]

# ==========================================
# HELPER
# ==========================================

def total(category):

    data = df[
        df["Category"] == category
    ]

    if len(data) == 0:
        return 0

    return data["Actual"].sum()


# ==========================================
# FINANCIALS
# ==========================================

revenue = total("Revenue")

cost_of_sales = total("Cost Of Sales")

gross_profit = total("Gross Profit")

opex = total("Opex")

tax = total("Tax")

bank_charges = total("Bank Charges")

net_profit = (

    gross_profit
    - opex
    - tax
    - bank_charges

)

# ==========================================
# RATIOS
# ==========================================

gross_margin_pct = gross_margin(
    gross_profit,
    revenue
)

net_margin_pct = net_margin(
    net_profit,
    revenue
)

# ==========================================
# KPI CARDS
# ==========================================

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
        f"{gross_margin_pct:.2f}%"
    )

with c4:
    st.metric(
        "Net Margin %",
        f"{net_margin_pct:.2f}%"
    )

st.divider()

# ==========================================
# WATERFALL
# ==========================================

st.subheader(
    "Profitability Waterfall"
)

waterfall_fig = profitability_waterfall(
    revenue,
    cost_of_sales,
    gross_profit,
    opex,
    net_profit
)

st.plotly_chart(
    waterfall_fig,
    use_container_width=True
)

# ==========================================
# PROFITABILITY BREAKDOWN
# ==========================================

st.subheader(
    "Profitability Breakdown"
)

breakdown_df = {
    "Metric": [
        "Revenue",
        "Cost Of Sales",
        "Gross Profit",
        "Operating Expenses",
        "Bank Charges",
        "Tax",
        "Net Profit"
    ],
    "Amount": [
        revenue,
        cost_of_sales,
        gross_profit,
        opex,
        bank_charges,
        tax,
        net_profit
    ]
}

st.dataframe(
    breakdown_df,
    use_container_width=True
)

# ==========================================
# HEALTH INDICATOR
# ==========================================

health_score = max(
    0,
    min(
        100,
        (gross_margin_pct * 0.6)
        + ((100 - abs(net_margin_pct)) * 0.4)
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

# ==========================================
# COMMENTARY
# ==========================================

st.subheader(
    "Management Commentary"
)

if gross_margin_pct > 30:

    st.success(
        "Gross profit margin is healthy and indicates strong profitability."
    )

elif gross_margin_pct > 15:

    st.warning(
        "Gross margin is moderate. Monitor cost of sales closely."
    )

else:

    st.error(
        "Gross margin is low. Immediate margin improvement initiatives are recommended."
    )

if net_profit > 0:

    st.success(
        f"Business generated a net profit of LKR {net_profit:,.0f}."
    )

else:

    st.error(
        f"Business generated a net loss of LKR {abs(net_profit):,.0f}."
    )