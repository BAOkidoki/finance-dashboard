# import streamlit as st

# from utils.visuals import expense_pie_chart

# st.title("Expense Drivers")

# if "pl_df" not in st.session_state:

#     st.warning("Upload file first")
#     st.stop()

# df = st.session_state["pl_df"]

# expense_df = (

#     df

#     .groupby("Category")[
#         "Actual"
#     ]

#     .sum()

#     .reset_index()

# )

# fig = expense_pie_chart(
#     expense_df.rename(
#         columns={
#             "Actual":"Actual"
#         }
#     )
# )

# st.plotly_chart(
#     fig,
#     use_container_width=True
# )

# st.dataframe(
#     expense_df
# )

import streamlit as st
import pandas as pd

from utils.visuals import (
    expense_pie_chart,
    pareto_chart,
    ranking_chart
)

st.title("💸 Expense Drivers")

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
# EXPENSE CATEGORIES
# =====================================================

expense_categories = [
    "Personnel",
    "Professional",
    "HR",
    "Communication",
    "General",
    "Bad Debt",
    "Bank Charges",
    "Tax"
]

expense_df = (

    df[df["Category"].isin(expense_categories)]
      .groupby("Category")
      .agg({
          "Actual": "sum",
          "Budget": "sum",
          "Variance": "sum"
      })
      .reset_index()

)

# =====================================================
# KPI CARDS
# =====================================================

total_expense = expense_df["Actual"].sum()

largest_expense = expense_df.loc[
    expense_df["Actual"].idxmax()
]

largest_category = largest_expense["Category"]

largest_value = largest_expense["Actual"]

avg_expense = expense_df["Actual"].mean()

c1, c2, c3 = st.columns(3)

with c1:

    st.metric(
        "Total Expenses",
        f"LKR {total_expense:,.0f}"
    )

with c2:

    st.metric(
        "Largest Expense",
        largest_category
    )

with c3:

    st.metric(
        "Largest Amount",
        f"LKR {largest_value:,.0f}"
    )

st.divider()

# =====================================================
# PIE CHART
# =====================================================

st.subheader(
    "Expense Composition"
)

pie_fig = expense_pie_chart(
    expense_df
)

st.plotly_chart(
    pie_fig,
    use_container_width=True
)

# =====================================================
# PARETO ANALYSIS
# =====================================================

st.subheader(
    "Pareto Analysis (80/20 Rule)"
)

pareto_fig = pareto_chart(
    expense_df[["Category", "Actual"]]
)

st.plotly_chart(
    pareto_fig,
    use_container_width=True
)

# =====================================================
# EXPENSE RANKING
# =====================================================

st.subheader(
    "Expense Ranking"
)

rank_fig = ranking_chart(
    expense_df,
    "Actual",
    "Highest Expense Categories"
)

st.plotly_chart(
    rank_fig,
    use_container_width=True
)

# =====================================================
# EXPENSE TABLE
# =====================================================

st.subheader(
    "Expense Breakdown"
)

expense_view = expense_df.copy()

expense_view["Variance %"] = (
    expense_view["Variance"]
    /
    expense_view["Budget"].replace(0, 1)
) * 100

st.dataframe(
    expense_view.sort_values(
        "Actual",
        ascending=False
    ),
    use_container_width=True
)

# =====================================================
# MANAGEMENT INSIGHT
# =====================================================

st.subheader(
    "Management Insight"
)

top3 = (

    expense_df
    .sort_values(
        "Actual",
        ascending=False
    )
    .head(3)

)

top3_percentage = (
    top3["Actual"].sum()
    /
    total_expense
) * 100

st.info(
    f"""
The top 3 expense categories account for
{top3_percentage:.2f}% of total expenses.

Largest expense category:
{largest_category}

Actual Spend:
LKR {largest_value:,.0f}

Management should prioritize cost reviews
within these categories for the highest
financial impact.
"""
)

# =====================================================
# RAW DATA
# =====================================================

with st.expander(
    "View Expense Dataset"
):

    st.dataframe(
        expense_df,
        use_container_width=True
    )