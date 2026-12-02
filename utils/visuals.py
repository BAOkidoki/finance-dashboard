# utils/visuals.py

import pandas as pd
import streamlit as st

import plotly.express as px
import plotly.graph_objects as go

from streamlit_plotly_events import plotly_events


# ==========================================================
# FORMATTING FUNCTIONS
# ==========================================================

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


# ==========================================================
# KPI CARD
# ==========================================================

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


# ==========================================================
# FINANCIAL HEALTH GAUGE
# ==========================================================

def financial_health_gauge(score):

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,

            title={
                'text': "Financial Health Score"
            },

            gauge={

                'axis': {
                    'range': [0, 100]
                },

                'steps': [

                    {
                        'range': [0, 60],
                        'color': "#ef4444"
                    },

                    {
                        'range': [60, 80],
                        'color': "#f59e0b"
                    },

                    {
                        'range': [80, 100],
                        'color': "#22c55e"
                    }

                ],

                'bar': {
                    'color': "#2563eb"
                }

            }
        )
    )

    fig.update_layout(height=350)

    return fig


# ==========================================================
# WATERFALL CHART
# ==========================================================

def profitability_waterfall(
        revenue,
        cost_of_sales,
        gross_profit,
        expenses,
        net_profit
):

    fig = go.Figure(
        go.Waterfall(

            measure=[
                "absolute",
                "relative",
                "total",
                "relative",
                "total"
            ],

            x=[

                "Revenue",
                "Cost of Sales",
                "Gross Profit",
                "Expenses",
                "Net Profit"

            ],

            y=[

                revenue,
                -cost_of_sales,
                gross_profit,
                -expenses,
                net_profit

            ]
        )
    )

    fig.update_layout(

        title="Profitability Flow",
        height=600

    )

    return fig


# ==========================================================
# VARIANCE CHART
# ==========================================================

def variance_bar_chart(df):

    color_list = [

        "#22c55e"
        if v < 0
        else "#ef4444"

        for v in df["Variance"]

    ]

    fig = go.Figure()

    fig.add_trace(
        go.Bar(

            x=df["Variance"],

            y=df["Category"],

            orientation="h",

            marker_color=color_list

        )
    )

    fig.update_layout(

        title="Budget vs Actual Variance",

        xaxis_title="Variance",

        yaxis_title="Category",

        height=700

    )

    return fig


# ==========================================================
# MONTHLY TREND
# ==========================================================

def monthly_trend_chart(
        df,
        budget_col,
        actual_col,
        title="Monthly Trend"
):

    fig = px.line(

        df,

        x="Month",

        y=[budget_col, actual_col],

        markers=True

    )

    fig.update_layout(

        title=title,

        height=550

    )

    return fig


# ==========================================================
# EXPENSE PIE CHART
# ==========================================================

def expense_pie_chart(df):

    fig = px.pie(

        df,

        names="Category",

        values="Actual",

        hole=0.45

    )

    fig.update_layout(

        title="Expense Composition",

        height=650

    )

    return fig


# ==========================================================
# EXPENSE PARETO
# ==========================================================

def pareto_chart(df):

    df = df.sort_values(
        "Actual",
        ascending=False
    )

    df["CumSum"] = df["Actual"].cumsum()

    df["CumPerc"] = (
        df["CumSum"]
        /
        df["Actual"].sum()
        * 100
    )

    fig = go.Figure()

    fig.add_trace(

        go.Bar(

            x=df["Category"],

            y=df["Actual"],

            name="Expense"

        )
    )

    fig.add_trace(

        go.Scatter(

            x=df["Category"],

            y=df["CumPerc"],

            name="Cumulative %",

            yaxis="y2"

        )
    )

    fig.update_layout(

        title="Pareto Analysis",

        yaxis2=dict(

            overlaying="y",

            side="right",

            range=[0, 100]

        ),

        height=650

    )

    return fig


# ==========================================================
# TOP VARIANCE TABLE
# ==========================================================

def top_variance_table(df):

    return (

        df

        .sort_values(
            "Variance",
            ascending=False
        )

        .head(10)

    )


# ==========================================================
# FAVORABLE VARIANCE
# ==========================================================

def favorable_variance_table(df):

    return (

        df

        .sort_values(
            "Variance"
        )

        .head(10)

    )


# ==========================================================
# INSIGHT POPUP
# ==========================================================

def interactive_insight_chart(fig, df):

    selected = plotly_events(
        fig,
        click_event=True
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    if selected:

        idx = selected[0]["pointIndex"]

        row = df.iloc[idx]

        variance = row["Variance"]

        variance_pct = row["Variance %"]

        if variance > 0:

            recommendation = """
            Expense is above budget.

            Investigate reason for overspend.

            Review cost controls.
            """

        else:

            recommendation = """
            Favorable variance.

            Maintain current controls.
            """

        st.info(
            f"""
### {row['Category']}

Budget :
{row['Budget']:,.0f}

Actual :
{row['Actual']:,.0f}

Variance :
{variance:,.0f}

Variance % :
{variance_pct:.2f}%

Recommendation:

{recommendation}
"""
        )


# ==========================================================
# MANAGEMENT SUMMARY BOX
# ==========================================================

def management_summary(
        revenue_var,
        margin_var,
        top_expense
):

    st.subheader(
        "Management Summary"
    )

    text = f"""
Revenue Variance : {revenue_var:.2f}%

Margin Variance : {margin_var:.2f}%

Largest Expense Category :
{top_expense}

Management Attention Areas:

1. Cost Control
2. Margin Improvement
3. Collection Efficiency
4. Expense Optimization
"""

    st.warning(text)


# ==========================================================
# RANKING BAR CHART
# ==========================================================

def ranking_chart(
        df,
        value_col,
        title
):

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

        height=650

    )

    return fig


# ==========================================================
# BUDGET VS ACTUAL CLUSTER CHART
# ==========================================================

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

        height=700

    )

    return fig