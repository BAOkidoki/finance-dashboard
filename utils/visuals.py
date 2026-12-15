
import streamlit as st
import pandas as pd

import plotly.express as px
import plotly.graph_objects as go

from streamlit_plotly_events import plotly_events


# ==================================================
# FORMATTING
# ==================================================

def format_currency(value):
    try:
        return f"LKR {value:,.0f}"
    except:
        return "LKR 0"


def format_percent(value):
    try:
        return f"{value:.2f}%"
    except:
        return "0.00%"


# ==================================================
# KPI CARD
# ==================================================

def kpi_card(title, value, delta=None):

    if delta is None:
        st.metric(
            label=title,
            value=value
        )
    else:
        st.metric(
            label=title,
            value=value,
            delta=delta
        )


# ==================================================
# FINANCIAL HEALTH SCORE
# ==================================================

def financial_health_gauge(score):

    score = max(0, min(100, score))

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            title={"text": "Financial Health Score"},
            gauge={
                "axis": {"range": [0, 100]},
                "steps": [
                    {"range": [0, 60], "color": "#ef4444"},
                    {"range": [60, 80], "color": "#f59e0b"},
                    {"range": [80, 100], "color": "#1cca5c"}
                ],
                "bar": {"color": "#154dc7"}
            }
        )
    )

    fig.update_layout(height=350)

    return fig


# ==================================================
# WATERFALL
# ==================================================

# def profitability_waterfall(
#         revenue,
#         cost_of_sales,
#         gross_profit,
#         expenses,
#         net_profit):

#     fig = go.Figure(
#         go.Waterfall(
#             measure=[
#                 "absolute",
#                 "relative",
#                 "total",
#                 "relative",
#                 "total"
#             ],
#             x=[
#                 "Revenue",
#                 "Cost Of Sales",
#                 "Gross Profit",
#                 "Expenses",
#                 "Net Profit"
#             ],
#             y=[
#                 revenue,
#                 -cost_of_sales,
#                 gross_profit,
#                 -expenses,
#                 net_profit
#             ]
#         )
#     )

#     fig.update_layout(
#         title="Profitability Flow",
#         height=550
#     )

#     return fig

# ==================================================
# WATERFALL
# ==================================================

def profitability_waterfall(
    revenue,
    cost_of_sales,
    gross_profit,
    overhead,
    net_profit
):

    fig = go.Figure(

        go.Waterfall(

            measure=[

                "absolute",    # Revenue

                "relative",    # Cost Of Sales

                "total",       # Gross Profit

                "relative",    # Overhead

                "absolute"     # Net Profit from Excel

            ],

            x=[

                "Revenue",

                "Cost Of Sales",

                "Gross Profit",

                "Overhead",

                "Net Profit"

            ],

            y=[

                revenue,

                -abs(cost_of_sales),

                gross_profit,

                -abs(overhead),

                net_profit

            ],

            connector={
                "line": {
                    "color": "gray"
                }
            }

        )

    )

    fig.update_layout(

        title="Profitability Waterfall",

        height=650,

        showlegend=False,

        waterfallgap=0.25

    )

    return fig


# ==================================================
# VARIANCE CHART
# ==================================================

def variance_bar_chart(df):

    plot_df = df.copy()

    colors = [
        "#ef4444" if v > 0 else "#22c55e"
        for v in plot_df["Variance"]
    ]

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=plot_df["Variance"],
            y=plot_df["Category"],
            orientation="h",
            marker_color=colors,
            text=plot_df["Variance"].round(0)
        )
    )

    fig.update_layout(
        title="Budget vs Actual Variance",
        height=650,
        xaxis_title="Variance",
        yaxis_title="Category"
    )

    return fig


# ==================================================
# MONTHLY TREND
# ==================================================

def monthly_trend_chart(
        df,
        budget_col,
        actual_col,
        title="Monthly Trend"):

    month_order = [
        "Apr", "May", "Jun", "Jul",
        "Aug", "Sep", "Oct", "Nov",
        "Dec", "Jan", "Feb", "Mar"
    ]

    plot_df = df.copy()

    plot_df["Month"] = pd.Categorical(
        plot_df["Month"],
        categories=month_order,
        ordered=True
    )

    plot_df = plot_df.sort_values("Month")

    fig = px.line(
        plot_df,
        x="Month",
        y=[budget_col, actual_col],
        markers=True
    )

    fig.update_layout(
        title=title,
        height=550
    )

    return fig


# ==================================================
# EXPENSE PIE
# ==================================================

# def expense_pie_chart(df):

#     expense_categories = [
#         "Personnel",
#         "Professional",
#         "Communication",
#         "HR",
#         "General",
#         "Bad Debt",
#         "Opex"
#     ]

#     plot_df = df[
#         df["Category"].isin(expense_categories)
#     ].copy()

#     # Aggregate selected expense categories
#     plot_df = (
#         plot_df.groupby("Category", as_index=False)
#         ["Actual"].sum()
#     )

#     # Convert negative expense values to positive
#     # magnitudes for visualization only
#     plot_df["Expense Amount"] = plot_df["Actual"].abs()

#     # Remove zero-value categories
#     plot_df = plot_df[
#         plot_df["Expense Amount"] > 0
#     ]

#     if plot_df.empty:
#         return None

#     fig = px.pie(
#         plot_df,
#         names="Category",
#         values="Expense Amount",
#         hole=0.45,
#         color_discrete_sequence=px.colors.qualitative.Set2
#     )

#     fig.update_traces(
#         textposition="inside",
#         textinfo="percent+label",
#         hovertemplate=(
#             "<b>%{label}</b><br>"
#             "Expense: LKR %{value:,.0f}<br>"
#             "Contribution: %{percent}"
#             "<extra></extra>"
#         )
#     )

#     fig.update_layout(
#         title="Expense Composition",
#         height=550,
#         showlegend=True,
#         legend_title="Expense Categories",
#         margin=dict(
#             l=20,
#             r=20,
#             t=60,
#             b=20
#         )
#     )

#     return fig
def expense_pie_chart(df):
    expense_categories = [
        "Personnel",
        "Professional",
        "Communication",
        "HR",
        "General",
        "Bad Debt",
        "Opex"
    ]

    plot_df = df[
        df["Category"].isin(expense_categories)
    ].copy()

    # Aggregate selected expense categories
    plot_df = (
        plot_df.groupby("Category", as_index=False)["Actual"].sum()
    )

    # Convert negative expenses to positive
    plot_df["Expense Amount"] = plot_df["Actual"].abs()

    # Remove zero-value categories
    plot_df = plot_df[
        plot_df["Expense Amount"] > 0
    ]

    if plot_df.empty:
        return None

    fig = px.pie(
        plot_df,
        names="Category",
        values="Expense Amount",
        hole=0.45,
        color_discrete_sequence=px.colors.qualitative.Set2
    )

    fig.update_traces(
        textposition="outside",
        textinfo="percent+label",
        textfont_size=13,
        automargin=True,
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Expense: LKR %{value:,.0f}<br>"
            "Contribution: %{percent}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        title="Expense Composition",
        height=600,
        showlegend=True,
        legend_title="Expense Categories",
        margin=dict(
            l=100,
            r=100,
            t=80,
            b=60
        )
    )

    return fig
# ==================================================
# PARETO
# ==================================================

def pareto_chart(df):

    plot_df = df.copy()

    plot_df = plot_df.sort_values(
        "Actual",
        ascending=False
    )

    plot_df["CumSum"] = (
        plot_df["Actual"].cumsum()
    )

    plot_df["CumPerc"] = (
        plot_df["CumSum"]
        /
        plot_df["Actual"].sum()
        * 100
    )

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=plot_df["Category"],
            y=plot_df["Actual"],
            name="Expense"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=plot_df["Category"],
            y=plot_df["CumPerc"],
            yaxis="y2",
            mode="lines+markers",
            name="Cumulative %"
        )
    )

    fig.update_layout(
        title="Pareto Analysis",
        height=650,
        yaxis2=dict(
            overlaying="y",
            side="right",
            range=[0, 100]
        )
    )

    return fig


# ==================================================
# TOP UNFAVOURABLE VARIANCE
# ==================================================

def top_variance_table(df):

    return (
        df.sort_values(
            "Variance",
            ascending=False
        ).head(10)
    )


# ==================================================
# TOP FAVOURABLE VARIANCE
# ==================================================

def favorable_variance_table(df):

    return (
        df.sort_values(
            "Variance",
            ascending=True
        ).head(10)
    )


# ==================================================
# INTERACTIVE INSIGHT
# ==================================================

def interactive_insight_chart(fig, df):

    selected = plotly_events(
        fig,
        click_event=True,
        hover_event=False,
        select_event=False
    )

    if selected:

        idx = selected[0]["pointIndex"]

        if idx < len(df):

            row = df.iloc[idx]

            variance = row["Variance"]

            variance_pct = row["Variance %"]

            if variance > 0:

                recommendation = """
🔴 Unfavourable Variance

• Spending exceeds budget
• Investigate root causes
• Review controls immediately
"""

            else:

                recommendation = """
🟢 Favourable Variance

• Cost below budget
• Controls effective
• Continue monitoring
"""

            st.info(
                f"""
Category: {row['Category']}

Budget : {row['Budget']:,.0f}

Actual : {row['Actual']:,.0f}

Variance : {variance:,.0f}

Variance % : {variance_pct:.2f}%

{recommendation}
"""
            )


# ==================================================
# MANAGEMENT SUMMARY
# ==================================================

def management_summary(
        revenue_var,
        margin_var,
        top_expense):

    st.subheader(
        "Management Summary"
    )

    st.warning(
        f"""
Revenue Variance : {revenue_var:.2f}%

Margin Variance : {margin_var:.2f}%

Largest Expense Category:
{top_expense}

Management Focus Areas:

• Cost Control
• Margin Improvement
• Collection Efficiency
• Expense Optimization
"""
    )


# ==================================================
# RANKING CHART
# ==================================================

def ranking_chart(
        df,
        value_col,
        title):

    fig = px.bar(
        df.sort_values(
            value_col,
            ascending=False
        ),
        x=value_col,
        y="Category",
        orientation="h"
    )

    fig.update_layout(
        title=title,
        height=600
    )

    return fig


# ==================================================
# BUDGET VS ACTUAL
# ==================================================

def budget_actual_chart(df):

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            name="Budget",
            x=df["Category"],
            y=df["Budget"]
        )
    )

    fig.add_trace(
        go.Bar(
            name="Actual",
            x=df["Category"],
            y=df["Actual"]
        )
    )

    fig.update_layout(
        barmode="group",
        title="Budget vs Actual",
        height=650
    )

    return fig

