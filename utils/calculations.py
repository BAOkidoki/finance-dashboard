import pandas as pd


# =====================================================
# SAFE DIVISION
# =====================================================

def safe_divide(numerator, denominator):

    if denominator is None:
        return 0

    if denominator == 0:
        return 0

    if pd.isna(denominator):
        return 0

    return numerator / denominator


# =====================================================
# BASIC RATIOS
# =====================================================

def variance(actual, budget):

    return (
        safe_divide(
            actual - budget,
            budget
        )
        * 100
    )


def gross_margin(
    gross_profit,
    revenue
):

    return (
        safe_divide(
            gross_profit,
            revenue
        )
        * 100
    )


def net_margin(
    net_profit,
    revenue
):

    return (
        safe_divide(
            net_profit,
            revenue
        )
        * 100
    )


def expense_ratio(
    expense,
    revenue
):

    return (
        safe_divide(
            expense,
            revenue
        )
        * 100
    )


def achievement(
    actual,
    budget
):

    return (
        safe_divide(
            actual,
            budget
        )
        * 100
    )


# =====================================================
# FINANCIAL HEALTH SCORE
# =====================================================

def financial_health_score(

    revenue_achievement,

    gross_margin_pct,

    net_margin_pct,

    expense_ratio_pct

):

    score = (

        revenue_achievement * 0.40

        +

        gross_margin_pct * 0.30

        +

        net_margin_pct * 0.20

        +

        max(
            0,
            100 - expense_ratio_pct
        ) * 0.10

    )

    return round(
        min(score, 100),
        2
    )


# =====================================================
# KPI LOOKUP
# =====================================================

def get_actual(
    kpi_df,
    category
):

    row = kpi_df[
        kpi_df["Category"] == category
    ]

    if row.empty:
        return 0

    return float(
        row.iloc[0]["Actual"]
    )


def get_budget(
    kpi_df,
    category
):

    row = kpi_df[
        kpi_df["Category"] == category
    ]

    if row.empty:
        return 0

    return float(
        row.iloc[0]["Budget"]
    )


# =====================================================
# KPI PACKAGE
# =====================================================

def calculate_financial_kpis(
    kpi_df
):

    revenue = get_actual(
        kpi_df,
        "Revenue"
    )

    revenue_budget = get_budget(
        kpi_df,
        "Revenue"
    )

    gross_profit = get_actual(
        kpi_df,
        "Gross Profit"
    )

    cost_of_sales = get_actual(
        kpi_df,
        "Cost Of Sales"
    )

    overhead = get_actual(
        kpi_df,
        "Overhead"
    )

    tax = get_actual(
        kpi_df,
        "Tax"
    )

    net_profit = get_actual(
        kpi_df,
        "Net Profit"
    )

    revenue_achievement = achievement(

        revenue,

        revenue_budget

    )

    gross_margin_pct = gross_margin(

        gross_profit,

        revenue

    )

    net_margin_pct = net_margin(

        net_profit,

        revenue

    )

    expense_ratio_pct = expense_ratio(

        abs(overhead),

        revenue

    )

    health_score = financial_health_score(

        revenue_achievement,

        gross_margin_pct,

        net_margin_pct,

        expense_ratio_pct

    )

    return {

        "revenue": revenue,

        "revenue_budget": revenue_budget,

        "gross_profit": gross_profit,

        "cost_of_sales": cost_of_sales,

        "overhead": overhead,

        "tax": tax,

        "net_profit": net_profit,

        "revenue_achievement":
            revenue_achievement,

        "gross_margin":
            gross_margin_pct,

        "net_margin":
            net_margin_pct,

        "expense_ratio":
            expense_ratio_pct,

        "health_score":
            health_score

    }