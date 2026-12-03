# =====================================================
# FINANCIAL INTELLIGENCE DASHBOARD
# CONSTANTS
# =====================================================

# -----------------------------------------------------
# MONTH ORDER
# -----------------------------------------------------

MONTHS = [
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
    "Jan",
    "Feb",
    "Mar"
]

# -----------------------------------------------------
# CATEGORY MAPPING
# -----------------------------------------------------

KEY_ROWS = {
    "TOTAL REVENUE": "Revenue",
    "TOTAL COST OF SALES": "Cost Of Sales",
    "TOTAL GROSS PROFIT": "Gross Profit",

    "Total Personnel Expenses": "Personnel",
    "Total Professional Charges": "Professional",
    "Total Human Resources Expenses": "HR",
    "Total Communication Expenses": "Communication",
    "Total General Expenses": "General",
    "Total Bad Debts Expense": "Bad Debt",

    "Total Opex Expenses": "Opex",

    "TOTAL BANK CHARGES": "Bank Charges",
    "TOTAL TAXATION": "Tax"
}

# -----------------------------------------------------
# KPI COLORS
# -----------------------------------------------------

SUCCESS_COLOR = "#22c55e"
WARNING_COLOR = "#f59e0b"
DANGER_COLOR = "#ef4444"
PRIMARY_COLOR = "#2563eb"

# -----------------------------------------------------
# FINANCIAL HEALTH SCORE
# -----------------------------------------------------

HEALTH_EXCELLENT = 80
HEALTH_GOOD = 60

# -----------------------------------------------------
# CHART COLORS
# -----------------------------------------------------

CHART_COLORS = [
    "#2563eb",
    "#22c55e",
    "#f59e0b",
    "#ef4444",
    "#8b5cf6",
    "#14b8a6",
    "#ec4899",
    "#64748b"
]

# -----------------------------------------------------
# EXCLUDED EXPENSE CATEGORIES
# -----------------------------------------------------

NON_EXPENSE_CATEGORIES = [
    "Revenue",
    "Cost Of Sales",
    "Gross Profit"
]

# -----------------------------------------------------
# DASHBOARD METRICS
# -----------------------------------------------------

KPI_LABELS = {
    "revenue": "Revenue",
    "gross_profit": "Gross Profit",
    "net_profit": "Net Profit",
    "gross_margin": "Gross Margin %",
    "expense_ratio": "Expense Ratio %",
    "health_score": "Financial Health Score",
    "achievement": "Budget Achievement %"
}

# -----------------------------------------------------
# MANAGEMENT FOCUS AREAS
# -----------------------------------------------------

MANAGEMENT_FOCUS = [
    "Revenue Growth",
    "Margin Improvement",
    "Expense Optimization",
    "Cash Flow Management",
    "Collection Efficiency",
    "Cost Control"
]

# -----------------------------------------------------
# PRIORITY THRESHOLDS
# -----------------------------------------------------

HIGH_VARIANCE_THRESHOLD = 20
MEDIUM_VARIANCE_THRESHOLD = 10

# -----------------------------------------------------
# STREAMLIT PAGE SETTINGS
# -----------------------------------------------------

PAGE_TITLE = "Financial Intelligence Dashboard"
PAGE_ICON = "💰"
LAYOUT = "wide"

# -----------------------------------------------------
# FILE SETTINGS
# -----------------------------------------------------

SUPPORTED_FILE_TYPES = [
    "xlsx",
    "xls"
]

# -----------------------------------------------------
# FINANCIAL CATEGORIES
# -----------------------------------------------------

REVENUE_CATEGORY = "Revenue"
COS_CATEGORY = "Cost Of Sales"
GROSS_PROFIT_CATEGORY = "Gross Profit"
OPEX_CATEGORY = "Opex"

# -----------------------------------------------------
# INSIGHT MESSAGES
# -----------------------------------------------------

INSIGHT_MESSAGES = {
    "positive": """
Favorable variance detected.

Performance is better than budget.

Maintain current controls and monitoring.
""",

    "negative": """
Unfavorable variance detected.

Actual exceeds budget.

Investigate root causes and corrective actions.
""",

    "neutral": """
Performance is on target.

No material variance detected.
"""
}

# -----------------------------------------------------
# GAUGE CONFIGURATION
# -----------------------------------------------------

GAUGE_RED = [0, 60]
GAUGE_AMBER = [60, 80]
GAUGE_GREEN = [80, 100]