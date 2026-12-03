# import streamlit as st

# from utils.visuals import monthly_trend_chart

# st.title("Monthly Trends")

# if "pl_df" not in st.session_state:

#     st.warning("Upload file first")
#     st.stop()

# df = st.session_state["pl_df"]

# revenue_df = df[
#     df["Category"] == "Revenue"
# ]

# fig = monthly_trend_chart(
#     revenue_df,
#     "Budget",
#     "Actual",
#     "Revenue Trend"
# )

# st.plotly_chart(
#     fig,
#     use_container_width=True
# )

# st.dataframe(
#     revenue_df
# )

import streamlit as st

from utils.visuals import (
    monthly_trend_chart
)

st.title("📅 Monthly Trends")

# =====================================================
# VALIDATION
# =====================================================

if "pl_df" not in st.session_state:

    st.warning(
        "Please upload a financial file first."
    )
    st.stop()

df = st.session_state["pl_df"]

# =====================================================
# CATEGORY SELECTION
# =====================================================

categories = sorted(
    df["Category"].unique()
)

selected_category = st.selectbox(
    "Select Financial Category",
    categories,
    index=categories.index("Revenue")
    if "Revenue" in categories
    else 0
)

# =====================================================
# FILTER
# =====================================================

filtered_df = df[
    df["Category"] == selected_category
]

# =====================================================
# KPI CARDS
# =====================================================

total_budget = filtered_df["Budget"].sum()

total_actual = filtered_df["Actual"].sum()

variance = (
    total_actual -
    total_budget
)

variance_pct = 0

if total_budget != 0:

    variance_pct = (
        variance /
        total_budget
    ) * 100

c1, c2, c3, c4 = st.columns(4)

with c1:

    st.metric(
        "Budget",
        f"LKR {total_budget:,.0f}"
    )

with c2:

    st.metric(
        "Actual",
        f"LKR {total_actual:,.0f}"
    )

with c3:

    st.metric(
        "Variance",
        f"LKR {variance:,.0f}"
    )

with c4:

    st.metric(
        "Variance %",
        f"{variance_pct:.2f}%"
    )

st.divider()

# =====================================================
# MONTHLY TREND CHART
# =====================================================

st.subheader(
    f"{selected_category} Monthly Trend"
)

fig = monthly_trend_chart(
    filtered_df,
    "Budget",
    "Actual",
    f"{selected_category} Budget vs Actual"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =====================================================
# MONTHLY DETAILS
# =====================================================

detail_df = filtered_df.copy()

detail_df["Variance"] = (
    detail_df["Actual"]
    -
    detail_df["Budget"]
)

detail_df["Variance %"] = (
    detail_df["Variance"]
    /
    detail_df["Budget"].replace(0, 1)
) * 100

st.subheader(
    "Monthly Performance"
)

st.dataframe(
    detail_df[
        [
            "Month",
            "Budget",
            "Actual",
            "Variance",
            "Variance %"
        ]
    ],
    use_container_width=True
)

# =====================================================
# PEAK MONTH
# =====================================================

max_month = detail_df.loc[
    detail_df["Actual"].idxmax()
]

min_month = detail_df.loc[
    detail_df["Actual"].idxmin()
]

st.subheader(
    "Trend Insights"
)

st.info(
    f"""
Highest Actual Month:
**{max_month['Month']}**
(LKR {max_month['Actual']:,.0f})

Lowest Actual Month:
**{min_month['Month']}**
(LKR {min_month['Actual']:,.0f})

Total Actual:
LKR {total_actual:,.0f}

Total Budget:
LKR {total_budget:,.0f}
"""
)

# =====================================================
# MONTHLY VARIANCE TABLE
# =====================================================

st.subheader(
    "Monthly Variance Analysis"
)

variance_view = detail_df[
    [
        "Month",
        "Budget",
        "Actual",
        "Variance",
        "Variance %"
    ]
].sort_values("Month")

st.dataframe(
    variance_view,
    use_container_width=True
)

# =====================================================
# DOWNLOAD VIEW
# =====================================================

with st.expander(
    "View Raw Data"
):

    st.dataframe(
        filtered_df,
        use_container_width=True
    )