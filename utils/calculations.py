# import pandas as pd

# def variance(actual,budget):

#     if budget == 0:
#         return 0

#     return ((actual-budget)/budget)*100


# def gross_margin(gp,revenue):

#     if revenue == 0:
#         return 0

#     return gp/revenue*100


# def net_margin(np,revenue):

#     if revenue == 0:
#         return 0

#     return np/revenue*100


# def expense_ratio(expense,revenue):

#     if revenue == 0:
#         return 0

#     return expense/revenue*100


# def achievement(actual,budget):

#     if budget == 0:
#         return 0

#     return actual/budget*100

import numpy as np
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
# BUDGET VARIANCE %
# =====================================================

def variance(actual, budget):

    return (
        safe_divide(
            actual - budget,
            budget
        )
        * 100
    )


# =====================================================
# GROSS MARGIN %
# =====================================================

def gross_margin(
        gross_profit,
        revenue):

    return (
        safe_divide(
            gross_profit,
            revenue
        )
        * 100
    )


# =====================================================
# NET MARGIN %
# =====================================================

def net_margin(
        net_profit,
        revenue):

    return (
        safe_divide(
            net_profit,
            revenue
        )
        * 100
    )


# =====================================================
# EXPENSE RATIO %
# =====================================================

def expense_ratio(
        expense,
        revenue):

    return (
        safe_divide(
            expense,
            revenue
        )
        * 100
    )


# =====================================================
# BUDGET ACHIEVEMENT %
# =====================================================

def achievement(
        actual,
        budget):

    return (
        safe_divide(
            actual,
            budget
        )
        * 100
    )


# =====================================================
# COST OF SALES %
# =====================================================

def cost_ratio(
        cost_of_sales,
        revenue):

    return (
        safe_divide(
            cost_of_sales,
            revenue
        )
        * 100
    )


# =====================================================
# OPERATING MARGIN %
# =====================================================

def operating_margin(
        operating_profit,
        revenue):

    return (
        safe_divide(
            operating_profit,
            revenue
        )
        * 100
    )


# =====================================================
# HEALTH SCORE
# =====================================================

def financial_health_score(
        revenue_achievement,
        gross_margin_pct,
        expense_ratio_pct):

    score = (
        revenue_achievement * 0.40
        +
        gross_margin_pct * 0.40
        +
        max(
            0,
            100 - expense_ratio_pct
        ) * 0.20
    )

    return round(
        min(score, 100),
        2
    )


# =====================================================
# GET CATEGORY VALUE
# =====================================================

def category_actual(
        df,
        category):

    data = df.loc[
        df["Category"] == category,
        "Actual"
    ]

    if len(data) == 0:
        return 0

    return data.sum()


def category_budget(
        df,
        category):

    data = df.loc[
        df["Category"] == category,
        "Budget"
    ]

    if len(data) == 0:
        return 0

    return data.sum()


# =====================================================
# KPI PACKAGE
# =====================================================

def calculate_financial_kpis(df):

    revenue = category_actual(
        df,
        "Revenue"
    )

    revenue_budget = category_budget(
        df,
        "Revenue"
    )

    gross_profit = category_actual(
        df,
        "Gross Profit"
    )

    cost_of_sales = category_actual(
        df,
        "Cost Of Sales"
    )

    opex = category_actual(
        df,
        "Opex"
    )

    net_profit = (
        gross_profit
        - opex
    )

    revenue_achievement = achievement(
        revenue,
        revenue_budget
    )

    gross_margin_pct = gross_margin(
        gross_profit,
        revenue
    )

    expense_ratio_pct = expense_ratio(
        opex,
        revenue
    )

    health_score = financial_health_score(
        revenue_achievement,
        gross_margin_pct,
        expense_ratio_pct
    )

    return {
        "revenue": revenue,
        "revenue_budget": revenue_budget,
        "gross_profit": gross_profit,
        "cost_of_sales": cost_of_sales,
        "opex": opex,
        "net_profit": net_profit,
        "revenue_achievement": revenue_achievement,
        "gross_margin": gross_margin_pct,
        "expense_ratio": expense_ratio_pct,
        "health_score": health_score
    }