# def generate_insight(category,
#                      actual,
#                      budget):

#     variance = actual-budget

#     if variance > 0:

#         return f"""
#         Actual exceeds budget by
#         {variance:,.0f}

#         Review this category.
#         """

#     elif variance < 0:

#         return f"""
#         Favorable variance observed.

#         Saving:
#         {abs(variance):,.0f}
#         """

#     else:

#         return "No variance detected."

# =====================================================
# SINGLE CATEGORY INSIGHT
# =====================================================

def generate_insight(
        category,
        actual,
        budget):

    variance = actual - budget

    if budget == 0:
        variance_pct = 0
    else:
        variance_pct = (variance / budget) * 100

    # Unfavourable
    if variance > 0:

        if variance_pct > 20:
            priority = "🔴 HIGH PRIORITY"
        elif variance_pct > 10:
            priority = "🟡 MEDIUM PRIORITY"
        else:
            priority = "🟢 LOW PRIORITY"

        return f"""
### {category}

{priority}

Actual : {actual:,.0f}

Budget : {budget:,.0f}

Variance : {variance:,.0f}

Variance % : {variance_pct:.2f}%

**Business Interpretation**

Actual spending exceeds budget.

**Recommended Actions**

• Investigate root cause

• Review approvals

• Strengthen cost controls

• Identify recurring overspend drivers
"""

    # Favourable
    elif variance < 0:

        return f"""
### {category}

🟢 FAVORABLE VARIANCE

Actual : {actual:,.0f}

Budget : {budget:,.0f}

Savings : {abs(variance):,.0f}

Variance % : {abs(variance_pct):.2f}%

**Business Interpretation**

Spending remains below budget.

**Recommended Actions**

• Maintain current controls

• Document good practices

• Monitor sustainability of savings
"""

    else:

        return f"""
### {category}

✅ ON TARGET

Actual equals Budget.

No material variance detected.
"""


# =====================================================
# TOP VARIANCE SUMMARY
# =====================================================

def top_variance_summary(df):

    worst = df.loc[
        df["Variance"].idxmax()
    ]

    return (
        f"Largest unfavorable variance is "
        f"{worst['Category']} "
        f"with LKR {worst['Variance']:,.0f} "
        f"({worst['Variance %']:.2f}%)."
    )


# =====================================================
# TOP SAVING SUMMARY
# =====================================================

def top_saving_summary(df):

    best = df.loc[
        df["Variance"].idxmin()
    ]

    return (
        f"Largest saving achieved in "
        f"{best['Category']} "
        f"with LKR {abs(best['Variance']):,.0f} "
        f"({abs(best['Variance %']):.2f}%)."
    )


# =====================================================
# MANAGEMENT COMMENTARY
# =====================================================

def management_commentary(df):

    revenue_df = df[
        df["Category"] == "Revenue"
    ]

    revenue_budget = revenue_df["Budget"].sum()
    revenue_actual = revenue_df["Actual"].sum()

    if revenue_budget == 0:
        revenue_variance = 0
    else:
        revenue_variance = (
            (revenue_actual - revenue_budget)
            / revenue_budget
        ) * 100

    if revenue_variance > 5:

        status = (
            "Revenue performance is above plan "
            "and supporting profitability."
        )

    elif revenue_variance < -5:

        status = (
            "Revenue is performing below plan "
            "and requires management attention."
        )

    else:

        status = (
            "Revenue performance remains "
            "close to budget."
        )

    return f"""
## Executive Summary

Revenue Variance : {revenue_variance:.2f}%

{status}

Management should focus on:

• Revenue growth

• Margin protection

• Expense optimization

• Cash flow discipline
"""


# =====================================================
# FINANCIAL HEALTH INTERPRETATION
# =====================================================

def health_score_comment(score):

    if score >= 80:

        return """
🟢 Excellent Financial Health

Strong operating performance with good
budget control and profitability.
"""

    elif score >= 60:

        return """
🟡 Moderate Financial Health

Generally stable performance but
certain categories require attention.
"""

    else:

        return """
🔴 Weak Financial Health

Significant risk indicators observed.
Management intervention recommended.
"""

