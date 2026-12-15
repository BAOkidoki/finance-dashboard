# import streamlit as st
# import pandas as pd
# import numpy as np

# import plotly.express as px
# import plotly.graph_objects as go

# from utils.styles import load_styles


# # =====================================================
# # PAGE SETUP
# # =====================================================

# load_styles()

# st.title("💸 Expense Drivers")

# st.caption(
#     "YTD Expense Performance and Annual Budget Utilization"
# )


# # =====================================================
# # VALIDATION
# # =====================================================

# if (
#     "kpi_df" not in st.session_state
#     or st.session_state["kpi_df"] is None
# ):
#     st.warning(
#         "Please upload a financial file first."
#     )
#     st.stop()


# df = st.session_state["kpi_df"].copy()


# required_columns = [
#     "Category",
#     "Annual Budget",
#     "Budget",
#     "Actual"
# ]

# missing_columns = [
#     col for col in required_columns
#     if col not in df.columns
# ]

# if missing_columns:
#     st.error(
#         "Missing columns: "
#         + ", ".join(missing_columns)
#         + ". Please update loader.py and re-upload the Excel file."
#     )
#     st.stop()


# # =====================================================
# # EXPENSE CATEGORIES
# # =====================================================

# expense_categories = [
#     "Personnel",
#     "Professional",
#     "HR",
#     "Communication",
#     "General",
#     "Bad Debt",
#     "Opex",
#     "Bank Charges"
# ]


# expense_df = df[
#     df["Category"].isin(expense_categories)
# ].copy()


# if expense_df.empty:
#     st.warning(
#         "No expense categories were found in the uploaded file."
#     )
#     st.stop()


# # =====================================================
# # PREPARE FINANCIAL VALUES
# # =====================================================

# # Preserve the original signed Excel values.
# # Use positive magnitudes for expense visualization.

# expense_df["Annual Budget Amount"] = (
#     expense_df["Annual Budget"].abs()
# )

# expense_df["YTD Budget Amount"] = (
#     expense_df["Budget"].abs()
# )

# expense_df["YTD Actual Amount"] = (
#     expense_df["Actual"].abs()
# )


# # =====================================================
# # CALCULATED MEASURES
# # =====================================================

# # Positive variance means actual spending exceeds budget.

# expense_df["YTD Variance"] = (
#     expense_df["YTD Actual Amount"]
#     - expense_df["YTD Budget Amount"]
# )


# expense_df["YTD Variance %"] = (
#     expense_df["YTD Variance"]
#     / expense_df["YTD Budget Amount"].replace(
#         0, np.nan
#     )
# ) * 100


# # Annual Budget Utilization

# expense_df["Annual Budget Utilization %"] = (
#     expense_df["YTD Actual Amount"]
#     / expense_df["Annual Budget Amount"].replace(
#         0, np.nan
#     )
# ) * 100


# # YTD Budget Utilization

# expense_df["YTD Budget Utilization %"] = (
#     expense_df["YTD Actual Amount"]
#     / expense_df["YTD Budget Amount"].replace(
#         0, np.nan
#     )
# ) * 100


# # Annual Budget Remaining

# expense_df["Annual Budget Remaining"] = (
#     expense_df["Annual Budget Amount"]
#     - expense_df["YTD Actual Amount"]
# )


# # Expense Contribution

# total_ytd_actual = (
#     expense_df["YTD Actual Amount"].sum()
# )

# expense_df["Expense Contribution %"] = (
#     expense_df["YTD Actual Amount"]
#     / total_ytd_actual * 100
#     if total_ytd_actual > 0
#     else 0
# )


# # =====================================================
# # TOTAL VALUES
# # =====================================================

# total_annual_budget = (
#     expense_df["Annual Budget Amount"].sum()
# )

# total_ytd_budget = (
#     expense_df["YTD Budget Amount"].sum()
# )

# total_ytd_variance = (
#     total_ytd_actual - total_ytd_budget
# )

# annual_utilization = (
#     total_ytd_actual / total_annual_budget * 100
#     if total_annual_budget > 0
#     else np.nan
# )

# ytd_utilization = (
#     total_ytd_actual / total_ytd_budget * 100
#     if total_ytd_budget > 0
#     else np.nan
# )

# annual_remaining = (
#     total_annual_budget - total_ytd_actual
# )


# # =====================================================
# # FORMATTING FUNCTIONS
# # =====================================================

# def format_money(value):

#     if pd.isna(value):
#         return "N/A"

#     return f"LKR {value:,.0f}"


# def format_pct(value):

#     if pd.isna(value):
#         return "N/A"

#     return f"{value:.2f}%"


# # =====================================================
# # KPI CARDS
# # =====================================================

# st.subheader("Expense Performance Overview")

# c1, c2, c3, c4 = st.columns(4)

# with c1:
#     st.metric(
#         "Annual Expense Budget",
#         format_money(total_annual_budget)
#     )

# with c2:
#     st.metric(
#         "YTD Expense Budget",
#         format_money(total_ytd_budget)
#     )

# with c3:
#     st.metric(
#         "YTD Actual Expense",
#         format_money(total_ytd_actual)
#     )

# with c4:
#     st.metric(
#         "YTD Budget Variance",
#         format_money(total_ytd_variance),
#         delta=format_money(total_ytd_variance),
#         delta_color="inverse"
#     )


# # =====================================================
# # BUDGET UTILIZATION KPIS
# # =====================================================

# st.divider()

# st.subheader("Budget Utilization")

# c1, c2, c3 = st.columns(3)

# with c1:
#     st.metric(
#         "Annual Budget Utilization",
#         format_pct(annual_utilization)
#     )

# with c2:
#     st.metric(
#         "YTD Budget Utilization",
#         format_pct(ytd_utilization)
#     )

# with c3:
#     st.metric(
#         "Annual Budget Remaining",
#         format_money(annual_remaining)
#     )


# # =====================================================
# # ANNUAL BUDGET UTILIZATION CHART
# # =====================================================

# st.divider()

# st.subheader(
#     "Annual Budget Utilization by Expense Category"
# )

# plot_df = expense_df.dropna(
#     subset=["Annual Budget Utilization %"]
# ).sort_values(
#     "Annual Budget Utilization %",
#     ascending=True
# ).copy()


# if not plot_df.empty:

#     plot_df["Utilization Label"] = (
#         plot_df["Annual Budget Utilization %"]
#         .apply(format_pct)
#     )

#     fig = px.bar(
#         plot_df,
#         x="Annual Budget Utilization %",
#         y="Category",
#         orientation="h",
#         text="Utilization Label",
#         color="Annual Budget Utilization %",
#         color_continuous_scale=[
#             "#22c55e",
#             "#f59e0b",
#             "#ef4444"
#         ],
#         custom_data=[
#             "Annual Budget Amount",
#             "YTD Actual Amount",
#             "YTD Budget Amount"
#         ]
#     )

#     fig.update_traces(
#         textposition="outside",
#         hovertemplate=(
#             "<b>%{y}</b><br>"
#             "Annual Budget Used: %{x:.2f}%<br>"
#             "Annual Budget: LKR %{customdata[0]:,.0f}<br>"
#             "YTD Actual: LKR %{customdata[1]:,.0f}<br>"
#             "YTD Budget: LKR %{customdata[2]:,.0f}"
#             "<extra></extra>"
#         )
#     )

#     fig.add_vline(
#         x=100,
#         line_dash="dash",
#         line_color="red",
#         annotation_text="100% Annual Budget"
#     )

#     fig.update_layout(
#         height=550,
#         xaxis_title="Annual Budget Utilization (%)",
#         yaxis_title="Expense Category",
#         coloraxis_showscale=False,
#         margin=dict(
#             l=20,
#             r=70,
#             t=40,
#             b=40
#         )
#     )

#     st.plotly_chart(
#         fig,
#         use_container_width=True
#     )

# else:
#     st.info(
#         "No expense categories have a valid annual budget."
#     )


# # =====================================================
# # EXPENSE COMPOSITION
# # =====================================================

# st.divider()

# st.subheader("YTD Expense Composition")

# composition_df = expense_df[
#     expense_df["YTD Actual Amount"] > 0
# ].copy()


# if not composition_df.empty:

#     pie_fig = px.pie(
#         composition_df,
#         names="Category",
#         values="YTD Actual Amount",
#         hole=0.45,
#         color_discrete_sequence=px.colors.qualitative.Set2
#     )

#     pie_fig.update_traces(
#         textposition="inside",
#         textinfo="percent+label",
#         hovertemplate=(
#             "<b>%{label}</b><br>"
#             "YTD Actual: LKR %{value:,.0f}<br>"
#             "Expense Share: %{percent}"
#             "<extra></extra>"
#         )
#     )

#     pie_fig.update_layout(
#         title="Expense Contribution",
#         height=550,
#         showlegend=True,
#         legend_title="Expense Category"
#     )

#     st.plotly_chart(
#         pie_fig,
#         use_container_width=True
#     )

# else:
#     st.info(
#         "No expense data available for the composition chart."
#     )


# # =====================================================
# # EXPENSE RANKING
# # =====================================================

# st.divider()

# st.subheader("Largest Expense Categories")

# ranking_df = expense_df.sort_values(
#     "YTD Actual Amount",
#     ascending=True
# ).copy()


# ranking_fig = px.bar(
#     ranking_df,
#     x="YTD Actual Amount",
#     y="Category",
#     orientation="h",
#     text="YTD Actual Amount",
#     color_discrete_sequence=["#2563eb"]
# )

# ranking_fig.update_traces(
#     texttemplate="LKR %{text:,.0f}",
#     textposition="outside"
# )

# ranking_fig.update_layout(
#     height=550,
#     xaxis_title="YTD Actual Expense (LKR)",
#     yaxis_title="",
#     margin=dict(
#         l=20,
#         r=100,
#         t=40,
#         b=40
#     )
# )

# st.plotly_chart(
#     ranking_fig,
#     use_container_width=True
# )


# # =====================================================
# # PARETO ANALYSIS
# # =====================================================

# st.divider()

# st.subheader("Expense Pareto Analysis")

# pareto_df = expense_df.sort_values(
#     "YTD Actual Amount",
#     ascending=False
# ).copy()

# pareto_df["Cumulative Expense"] = (
#     pareto_df["YTD Actual Amount"].cumsum()
# )

# pareto_df["Cumulative %"] = (
#     pareto_df["Cumulative Expense"]
#     / total_ytd_actual * 100
#     if total_ytd_actual > 0
#     else 0
# )


# pareto_fig = go.Figure()

# pareto_fig.add_trace(
#     go.Bar(
#         x=pareto_df["Category"],
#         y=pareto_df["YTD Actual Amount"],
#         name="YTD Expense",
#         marker_color="#2563eb",
#         hovertemplate=(
#             "<b>%{x}</b><br>"
#             "Expense: LKR %{y:,.0f}"
#             "<extra></extra>"
#         )
#     )
# )

# pareto_fig.add_trace(
#     go.Scatter(
#         x=pareto_df["Category"],
#         y=pareto_df["Cumulative %"],
#         mode="lines+markers",
#         name="Cumulative %",
#         yaxis="y2",
#         line=dict(
#             color="#ef4444",
#             width=3
#         ),
#         hovertemplate=(
#             "<b>%{x}</b><br>"
#             "Cumulative Share: %{y:.2f}%"
#             "<extra></extra>"
#         )
#     )
# )

# pareto_fig.update_layout(
#     height=550,
#     yaxis=dict(
#         title="Expense Amount (LKR)"
#     ),
#     yaxis2=dict(
#         title="Cumulative %",
#         overlaying="y",
#         side="right",
#         range=[0, 100]
#     ),
#     legend=dict(
#         orientation="h",
#         y=1.12
#     )
# )

# st.plotly_chart(
#     pareto_fig,
#     use_container_width=True
# )


# # =====================================================
# # DETAILED EXPENSE BREAKDOWN
# # =====================================================

# st.divider()

# st.subheader("Detailed Expense Breakdown")

# # IMPORTANT:
# # Use expense_df, not the original df.
# # The calculated columns exist in expense_df.

# display_columns = [
#     "Category",
#     "Annual Budget Amount",
#     "YTD Budget Amount",
#     "YTD Actual Amount",
#     "YTD Variance",
#     "YTD Variance %",
#     "Annual Budget Utilization %",
#     "YTD Budget Utilization %",
#     "Annual Budget Remaining",
#     "Expense Contribution %"
# ]

# expense_view = expense_df[
#     display_columns
# ].copy()

# expense_view = expense_view.sort_values(
#     "YTD Actual Amount",
#     ascending=False
# )

# st.dataframe(
#     expense_view,
#     use_container_width=True,
#     hide_index=True,
#     column_config={
#         "Annual Budget Amount":
#             st.column_config.NumberColumn(
#                 "Annual Budget (LKR)",
#                 format="%.2f"
#             ),

#         "YTD Budget Amount":
#             st.column_config.NumberColumn(
#                 "YTD Budget (LKR)",
#                 format="%.2f"
#             ),

#         "YTD Actual Amount":
#             st.column_config.NumberColumn(
#                 "YTD Actual (LKR)",
#                 format="%.2f"
#             ),

#         "YTD Variance":
#             st.column_config.NumberColumn(
#                 "YTD Variance (LKR)",
#                 format="%.2f"
#             ),

#         "YTD Variance %":
#             st.column_config.NumberColumn(
#                 "YTD Variance %",
#                 format="%.2f%%"
#             ),

#         "Annual Budget Utilization %":
#             st.column_config.NumberColumn(
#                 "Annual Budget Used %",
#                 format="%.2f%%"
#             ),

#         "YTD Budget Utilization %":
#             st.column_config.NumberColumn(
#                 "YTD Budget Used %",
#                 format="%.2f%%"
#             ),

#         "Annual Budget Remaining":
#             st.column_config.NumberColumn(
#                 "Annual Budget Remaining (LKR)",
#                 format="%.2f"
#             ),

#         "Expense Contribution %":
#             st.column_config.NumberColumn(
#                 "Expense Contribution %",
#                 format="%.2f%%"
#             )
#     }
# )


# # =====================================================
# # MANAGEMENT INSIGHTS
# # =====================================================

# st.divider()

# st.subheader("Management Insights")

# largest = expense_df.loc[
#     expense_df["YTD Actual Amount"].idxmax()
# ]

# st.info(
#     f"""
# **Largest Expense Category: {largest['Category']}**

# YTD Actual: {format_money(largest['YTD Actual Amount'])}

# Annual Budget: {format_money(largest['Annual Budget Amount'])}

# Annual Budget Utilization:
# {format_pct(largest['Annual Budget Utilization %'])}

# Expense Contribution:
# {format_pct(largest['Expense Contribution %'])}
# """
# )


# # =====================================================
# # HIGHEST YTD OVERSPEND
# # =====================================================

# overspent = expense_df[
#     expense_df["YTD Variance"] > 0
# ].sort_values(
#     "YTD Variance",
#     ascending=False
# )


# if not overspent.empty:

#     worst = overspent.iloc[0]

#     st.warning(
#         f"""
# **Highest YTD Budget Overspend: {worst['Category']}**

# YTD Budget: {format_money(worst['YTD Budget Amount'])}

# YTD Actual: {format_money(worst['YTD Actual Amount'])}

# Overspend: {format_money(worst['YTD Variance'])}

# YTD Budget Utilization:
# {format_pct(worst['YTD Budget Utilization %'])}

# **Recommendation:**
# Investigate the reasons for this category exceeding
# its YTD budget and review relevant cost controls.
# """
#     )

# else:

#     st.success(
#         "No YTD budget overspend detected "
#         "in the selected expense categories."
#     )


# # =====================================================
# # TOP THREE EXPENSE CONTRIBUTORS
# # =====================================================

# top3 = expense_df.sort_values(
#     "YTD Actual Amount",
#     ascending=False
# ).head(3)

# top3_amount = (
#     top3["YTD Actual Amount"].sum()
# )

# top3_percentage = (
#     top3_amount / total_ytd_actual * 100
#     if total_ytd_actual > 0
#     else 0
# )

# st.info(
#     f"""
# **Top 3 Expense Concentration**

# The three largest expense categories account for
# **{top3_percentage:.2f}%** of the selected expenses.

# Combined YTD Expense:
# **{format_money(top3_amount)}**

# Management should prioritize reviewing these categories
# because they represent the largest share of spending.
# """
# )


# # =====================================================
# # SOURCE DATA
# # =====================================================

# with st.expander(
#     "View Original Excel Expense Values"
# ):

#     source_columns = [
#         "Category",
#         "Annual Budget",
#         "Budget",
#         "Actual"
#     ]

#     optional_columns = [
#         "Excel Row",
#         "Annual Budget Cell",
#         "YTD Budget Cell",
#         "YTD Actual Cell"
#     ]

#     source_columns += [
#         col for col in optional_columns
#         if col in expense_df.columns
#     ]

#     st.dataframe(
#         expense_df[source_columns],
#         use_container_width=True,
#         hide_index=True
#     )


import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

from utils.styles import load_styles


# =====================================================
# PAGE SETUP
# =====================================================

load_styles()

st.title("💸 Expense Drivers")

st.caption(
    "YTD Expense Performance and Annual Budget Utilization"
)


# =====================================================
# VALIDATION
# =====================================================

if (
    "kpi_df" not in st.session_state
    or st.session_state["kpi_df"] is None
):
    st.warning("Please upload a financial file first.")
    st.stop()

df = st.session_state["kpi_df"].copy()

required_columns = [
    "Category",
    "Annual Budget",
    "Budget",
    "Actual"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    st.error(
        "Missing columns: "
        + ", ".join(missing_columns)
        + ". Please update loader.py and re-upload the Excel file."
    )
    st.stop()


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
    "Opex",
    "Bank Charges"
]

expense_df = df[
    df["Category"].isin(expense_categories)
].copy()

if expense_df.empty:
    st.warning(
        "No expense categories were found in the uploaded file."
    )
    st.stop()


# =====================================================
# PREPARE FINANCIAL VALUES
# =====================================================

# Preserve original signed Excel values.
# Use positive magnitudes for expense visualization.

numeric_columns = [
    "Annual Budget",
    "Budget",
    "Actual"
]

for col in numeric_columns:
    expense_df[col] = pd.to_numeric(
        expense_df[col],
        errors="coerce"
    )

if expense_df[numeric_columns].isna().any().any():
    st.warning(
        "Some expense values are missing or non-numeric. "
        "Please check the uploaded workbook."
    )

expense_df["Annual Budget Amount"] = (
    expense_df["Annual Budget"].abs()
)

expense_df["YTD Budget Amount"] = (
    expense_df["Budget"].abs()
)

expense_df["YTD Actual Amount"] = (
    expense_df["Actual"].abs()
)


# =====================================================
# CALCULATED MEASURES
# =====================================================

# Positive variance means actual spending exceeds budget.

expense_df["YTD Variance"] = (
    expense_df["YTD Actual Amount"]
    - expense_df["YTD Budget Amount"]
)

expense_df["YTD Variance %"] = (
    expense_df["YTD Variance"]
    / expense_df["YTD Budget Amount"].replace(0, np.nan)
) * 100


# Annual Budget Utilization

expense_df["Annual Budget Utilization %"] = (
    expense_df["YTD Actual Amount"]
    / expense_df["Annual Budget Amount"].replace(0, np.nan)
) * 100


# YTD Budget Utilization

expense_df["YTD Budget Utilization %"] = (
    expense_df["YTD Actual Amount"]
    / expense_df["YTD Budget Amount"].replace(0, np.nan)
) * 100


# Annual Budget Remaining

expense_df["Annual Budget Remaining"] = (
    expense_df["Annual Budget Amount"]
    - expense_df["YTD Actual Amount"]
)


# =====================================================
# TOTAL VALUES
# =====================================================

total_annual_budget = (
    expense_df["Annual Budget Amount"].sum()
)

total_ytd_budget = (
    expense_df["YTD Budget Amount"].sum()
)

total_ytd_actual = (
    expense_df["YTD Actual Amount"].sum()
)

total_ytd_variance = (
    total_ytd_actual - total_ytd_budget
)

annual_utilization = (
    total_ytd_actual / total_annual_budget * 100
    if total_annual_budget > 0
    else np.nan
)

ytd_utilization = (
    total_ytd_actual / total_ytd_budget * 100
    if total_ytd_budget > 0
    else np.nan
)

annual_remaining = (
    total_annual_budget - total_ytd_actual
)


# =====================================================
# EXPENSE CONTRIBUTION
# =====================================================

expense_df["Expense Contribution %"] = (
    expense_df["YTD Actual Amount"]
    / total_ytd_actual * 100
    if total_ytd_actual > 0
    else 0
)


# =====================================================
# FORMATTING FUNCTIONS
# =====================================================

def format_money(value):

    if pd.isna(value):
        return "N/A"

    return f"LKR {value:,.0f}"


def format_pct(value):

    if pd.isna(value):
        return "N/A"

    return f"{value:.2f}%"


# =====================================================
# KPI CARDS
# =====================================================

st.subheader("Expense Performance Overview")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "Annual Expense Budget",
        format_money(total_annual_budget)
    )

with c2:
    st.metric(
        "YTD Expense Budget",
        format_money(total_ytd_budget)
    )

with c3:
    st.metric(
        "YTD Actual Expense",
        format_money(total_ytd_actual)
    )

with c4:
    st.metric(
        "YTD Budget Variance",
        format_money(total_ytd_variance),
        delta=format_money(total_ytd_variance),
        delta_color="inverse"
    )


# =====================================================
# BUDGET UTILIZATION KPIS
# =====================================================

st.divider()

st.subheader("Budget Utilization")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "Annual Budget Utilization",
        format_pct(annual_utilization)
    )

with c2:
    st.metric(
        "YTD Budget Utilization",
        format_pct(ytd_utilization)
    )

with c3:
    st.metric(
        "Annual Budget Remaining",
        format_money(annual_remaining)
    )


# =====================================================
# ANNUAL BUDGET UTILIZATION CHART
# =====================================================

st.divider()

st.subheader(
    "Annual Budget Utilization by Expense Category"
)

plot_df = expense_df.dropna(
    subset=["Annual Budget Utilization %"]
).sort_values(
    "Annual Budget Utilization %",
    ascending=True
).copy()

if not plot_df.empty:

    plot_df["Utilization Label"] = (
        plot_df["Annual Budget Utilization %"]
        .apply(format_pct)
    )

    fig = px.bar(
        plot_df,
        x="Annual Budget Utilization %",
        y="Category",
        orientation="h",
        text="Utilization Label",
        color="Annual Budget Utilization %",
        color_continuous_scale=[
            "#22c55e",
            "#f59e0b",
            "#ef4444"
        ],
        custom_data=[
            "Annual Budget Amount",
            "YTD Actual Amount",
            "YTD Budget Amount"
        ]
    )

    fig.update_traces(
        textposition="outside",
        hovertemplate=(
            "<b>%{y}</b><br>"
            "Annual Budget Used: %{x:.2f}%<br>"
            "Annual Budget: LKR %{customdata[0]:,.0f}<br>"
            "YTD Actual: LKR %{customdata[1]:,.0f}<br>"
            "YTD Budget: LKR %{customdata[2]:,.0f}"
            "<extra></extra>"
        )
    )

    fig.add_vline(
        x=100,
        line_dash="dash",
        line_color="red",
        annotation_text="100% Annual Budget"
    )

    fig.update_layout(
        height=550,
        xaxis_title="Annual Budget Utilization (%)",
        yaxis_title="Expense Category",
        coloraxis_showscale=False,
        margin=dict(
            l=20,
            r=100,
            t=50,
            b=40
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:
    st.info(
        "No expense categories have a valid annual budget."
    )


# =====================================================
# EXPENSE COMPOSITION - LABELS OUTSIDE
# =====================================================

st.divider()

st.subheader("YTD Expense Composition")

composition_df = expense_df[
    expense_df["YTD Actual Amount"] > 0
].copy()

if not composition_df.empty:

    # Aggregate expense categories
    composition_df = (
        composition_df.groupby(
            "Category",
            as_index=False
        )["YTD Actual Amount"].sum()
    )

    # Sort categories by expense amount
    composition_df = composition_df.sort_values(
        "YTD Actual Amount",
        ascending=False
    )

    # Create donut chart
    pie_fig = px.pie(
        composition_df,
        names="Category",
        values="YTD Actual Amount",
        hole=0.45,
        color_discrete_sequence=px.colors.qualitative.Set2
    )

    # =================================================
    # FORCE LABELS OUTSIDE DONUT
    # =================================================

    pie_fig.update_traces(
        textposition="outside",
        textinfo="label+percent",
        textfont=dict(
            size=13,
            color="#333333"
        ),
        automargin=True,
        sort=False,
        direction="clockwise",
        hovertemplate=(
            "<b>%{label}</b><br>"
            "YTD Actual: LKR %{value:,.0f}<br>"
            "Expense Share: %{percent}"
            "<extra></extra>"
        )
    )

    # =================================================
    # DONUT CHART LAYOUT
    # =================================================

    pie_fig.update_layout(
        title=dict(
            text="Expense Contribution",
            x=0.5,
            xanchor="center"
        ),
        height=650,
        showlegend=False,
        uniformtext_minsize=11,
        uniformtext_mode="show",
        margin=dict(
            l=150,
            r=150,
            t=90,
            b=90
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(
        pie_fig,
        use_container_width=True,
        key="expense_composition_chart"
    )

else:
    st.info(
        "No positive expense amounts to display."
    )


# =====================================================
# EXPENSE RANKING
# =====================================================

st.divider()

st.subheader("Largest Expense Categories")

ranking_df = expense_df.sort_values(
    "YTD Actual Amount",
    ascending=True
).copy()

ranking_fig = px.bar(
    ranking_df,
    x="YTD Actual Amount",
    y="Category",
    orientation="h",
    text="YTD Actual Amount",
    color_discrete_sequence=["#2563eb"]
)

ranking_fig.update_traces(
    texttemplate="LKR %{text:,.0f}",
    textposition="outside"
)

ranking_fig.update_layout(
    height=550,
    xaxis_title="YTD Actual Expense (LKR)",
    yaxis_title="",
    margin=dict(
        l=20,
        r=120,
        t=40,
        b=40
    )
)

st.plotly_chart(
    ranking_fig,
    use_container_width=True
)


# =====================================================
# PARETO ANALYSIS
# =====================================================

st.divider()

st.subheader("Expense Pareto Analysis")

pareto_df = expense_df.sort_values(
    "YTD Actual Amount",
    ascending=False
).copy()

pareto_df["Cumulative Expense"] = (
    pareto_df["YTD Actual Amount"].cumsum()
)

pareto_df["Cumulative %"] = (
    pareto_df["Cumulative Expense"]
    / total_ytd_actual * 100
    if total_ytd_actual > 0
    else 0
)

pareto_fig = go.Figure()

pareto_fig.add_trace(
    go.Bar(
        x=pareto_df["Category"],
        y=pareto_df["YTD Actual Amount"],
        name="YTD Expense",
        marker_color="#2563eb",
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Expense: LKR %{y:,.0f}"
            "<extra></extra>"
        )
    )
)

pareto_fig.add_trace(
    go.Scatter(
        x=pareto_df["Category"],
        y=pareto_df["Cumulative %"],
        mode="lines+markers",
        name="Cumulative %",
        yaxis="y2",
        line=dict(
            color="#ef4444",
            width=3
        ),
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Cumulative Share: %{y:.2f}%"
            "<extra></extra>"
        )
    )
)

pareto_fig.update_layout(
    height=550,
    yaxis=dict(
        title="Expense Amount (LKR)"
    ),
    yaxis2=dict(
        title="Cumulative %",
        overlaying="y",
        side="right",
        range=[0, 100]
    ),
    legend=dict(
        orientation="h",
        y=1.12
    )
)

st.plotly_chart(
    pareto_fig,
    use_container_width=True
)


# =====================================================
# DETAILED EXPENSE BREAKDOWN
# =====================================================

st.divider()

st.subheader("Detailed Expense Breakdown")

display_columns = [
    "Category",
    "Annual Budget Amount",
    "YTD Budget Amount",
    "YTD Actual Amount",
    "YTD Variance",
    "YTD Variance %",
    "Annual Budget Utilization %",
    "YTD Budget Utilization %",
    "Annual Budget Remaining",
    "Expense Contribution %"
]

# Use expense_df because calculated columns exist here.

expense_view = expense_df[
    display_columns
].copy()

expense_view = expense_view.sort_values(
    "YTD Actual Amount",
    ascending=False
)

st.dataframe(
    expense_view,
    use_container_width=True,
    hide_index=True,
    column_config={
        "Annual Budget Amount":
        st.column_config.NumberColumn(
            "Annual Budget (LKR)",
            format="%.2f"
        ),

        "YTD Budget Amount":
        st.column_config.NumberColumn(
            "YTD Budget (LKR)",
            format="%.2f"
        ),

        "YTD Actual Amount":
        st.column_config.NumberColumn(
            "YTD Actual (LKR)",
            format="%.2f"
        ),

        "YTD Variance":
        st.column_config.NumberColumn(
            "YTD Variance (LKR)",
            format="%.2f"
        ),

        "YTD Variance %":
        st.column_config.NumberColumn(
            "YTD Variance %",
            format="%.2f%%"
        ),

        "Annual Budget Utilization %":
        st.column_config.NumberColumn(
            "Annual Budget Used %",
            format="%.2f%%"
        ),

        "YTD Budget Utilization %":
        st.column_config.NumberColumn(
            "YTD Budget Used %",
            format="%.2f%%"
        ),

        "Annual Budget Remaining":
        st.column_config.NumberColumn(
            "Annual Budget Remaining (LKR)",
            format="%.2f"
        ),

        "Expense Contribution %":
        st.column_config.NumberColumn(
            "Expense Contribution %",
            format="%.2f%%"
        )
    }
)


# =====================================================
# MANAGEMENT INSIGHTS
# =====================================================

st.divider()

st.subheader("Management Insights")


# =====================================================
# LARGEST EXPENSE CATEGORY
# =====================================================

largest = expense_df.loc[
    expense_df["YTD Actual Amount"].idxmax()
]

st.info(
    f"""
**Largest Expense Category: {largest['Category']}**

YTD Actual:
{format_money(largest['YTD Actual Amount'])}

Annual Budget:
{format_money(largest['Annual Budget Amount'])}

Annual Budget Utilization:
{format_pct(largest['Annual Budget Utilization %'])}

Expense Contribution:
{format_pct(largest['Expense Contribution %'])}
"""
)


# =====================================================
# HIGHEST YTD OVERSPEND
# =====================================================

overspent = expense_df[
    expense_df["YTD Variance"] > 0
].sort_values(
    "YTD Variance",
    ascending=False
)

if not overspent.empty:

    worst = overspent.iloc[0]

    st.warning(
        f"""
**Highest YTD Budget Overspend: {worst['Category']}**

YTD Budget:
{format_money(worst['YTD Budget Amount'])}

YTD Actual:
{format_money(worst['YTD Actual Amount'])}

Overspend:
{format_money(worst['YTD Variance'])}

YTD Budget Utilization:
{format_pct(worst['YTD Budget Utilization %'])}

**Recommendation:**

Investigate the reasons for this category exceeding
its YTD budget and review relevant cost controls.
"""
    )

else:

    st.success(
        "No YTD budget overspend detected "
        "in the selected expense categories."
    )


# =====================================================
# TOP THREE EXPENSE CONTRIBUTORS
# =====================================================

top3 = expense_df.sort_values(
    "YTD Actual Amount",
    ascending=False
).head(3)

top3_amount = (
    top3["YTD Actual Amount"].sum()
)

top3_percentage = (
    top3_amount / total_ytd_actual * 100
    if total_ytd_actual > 0
    else 0
)

st.info(
    f"""
**Top 3 Expense Concentration**

The three largest expense categories account for
**{top3_percentage:.2f}%** of the selected expenses.

Combined YTD Expense:
**{format_money(top3_amount)}**

Management should prioritize reviewing these categories
because they represent the largest share of spending.
"""
)


# =====================================================
# SOURCE DATA
# =====================================================

with st.expander(
    "View Original Excel Expense Values"
):

    source_columns = [
        "Category",
        "Annual Budget",
        "Budget",
        "Actual"
    ]

    optional_columns = [
        "Excel Row",
        "Annual Budget Cell",
        "YTD Budget Cell",
        "YTD Actual Cell"
    ]

    source_columns += [
        col for col in optional_columns
        if col in expense_df.columns
    ]

    st.dataframe(
        expense_df[source_columns],
        use_container_width=True,
        hide_index=True
    )
