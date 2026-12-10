# import pandas as pd
# import numpy as np


# MONTHS = [
#     "Apr", "May", "Jun", "Jul",
#     "Aug", "Sep", "Oct", "Nov",
#     "Dec", "Jan", "Feb", "Mar"
# ]

# # Monthly columns in the Excel template
# MONTH_COLS = {
#     "Apr": (26, 27),  # AA, AB
#     "May": (24, 25),  # Y, Z
#     "Jun": (22, 23),
#     "Jul": (20, 21),
#     "Aug": (18, 19),
#     "Sep": (16, 17),
#     "Oct": (14, 15),
#     "Nov": (12, 13),
#     "Dec": (10, 11),
#     "Jan": (8, 9),
#     "Feb": (6, 7),
#     "Mar": (4, 5)
# }

# # YTD KPI rows
# KPI_ROWS = {
#     "TOTAL REVENUE": "Revenue",
#     "TOTAL COST OF SALES": "Cost Of Sales",
#     "TOTAL GROSS PROFIT": "Gross Profit",
#     "TOTAL OTHER INCOME": "Other Income",
#     "TOTAL OVERHEAD EXPENSES": "Overhead",
#     "TOTAL TAXATION": "Tax",
#     "NET PROFIT FOR THE YEAR": "Net Profit"
# }

# # Monthly analysis categories
# EXPENSE_ROWS = {
#     "Total Personnel Expenses": "Personnel",
#     "Total Professional Charges": "Professional",
#     "Total Human Resources Expenses": "HR",
#     "Total Communication Expenses": "Communication",
#     "Total General Expenses": "General",
#     "Total Bad Debts Expense": "Bad Debt",
#     "Total Opex Expenses": "Opex"
# }


# def normalize(value):
#     if pd.isna(value):
#         return ""

#     return str(value).replace("\xa0", " ").strip()


# def parse_number(value):

#     if pd.isna(value):
#         return 0

#     if isinstance(value, str):

#         value = value.strip()

#         if value == "":
#             return 0

#         negative = (
#             value.startswith("(")
#             and value.endswith(")")
#         )

#         if negative:
#             value = value[1:-1]

#         value = value.replace(",", "")

#         if negative:
#             value = "-" + value

#     number = pd.to_numeric(
#         value,
#         errors="coerce"
#     )

#     if pd.isna(number):
#         return 0

#     return float(number)


# def get_sheet_names(uploaded_file):

#     uploaded_file.seek(0)

#     return pd.ExcelFile(
#         uploaded_file
#     ).sheet_names


# def process_pl_file(
#     uploaded_file,
#     sheet_name=None
# ):

#     uploaded_file.seek(0)

#     raw_df = pd.read_excel(
#         uploaded_file,
#         sheet_name=sheet_name,
#         header=None
#     )

#     kpi_rows = []
#     monthly_rows = []

#     for _, row in raw_df.iterrows():

#         label = normalize(
#             row.iloc[0]
#         )

#         # ==============================
#         # KPI DATA
#         # ==============================

#         if label in KPI_ROWS:

#             category = KPI_ROWS[label]

#             kpi_rows.append({

#                 "Category": category,

#                 "Budget": parse_number(
#                     row.iloc[2]
#                 ),  # Column C

#                 "Actual": parse_number(
#                     row.iloc[3]
#                 )   # Column D

#             })

#         # ==============================
#         # MONTHLY DATA
#         # ==============================

#         if (
#             label in KPI_ROWS
#             or
#             label in EXPENSE_ROWS
#         ):

#             category = (
#                 KPI_ROWS.get(label)
#                 or
#                 EXPENSE_ROWS.get(label)
#             )

#             for month in MONTHS:

#                 budget_col, actual_col = (
#                     MONTH_COLS[month]
#                 )

#                 monthly_rows.append({

#                     "Category": category,

#                     "Month": month,

#                     "Budget": parse_number(
#                         row.iloc[budget_col]
#                     ),

#                     "Actual": parse_number(
#                         row.iloc[actual_col]
#                     )

#                 })

#     # ==================================
#     # KPI DF
#     # ==================================

#     kpi_df = pd.DataFrame(
#         kpi_rows
#     )

#     if not kpi_df.empty:

#         kpi_df["Variance"] = (

#             kpi_df["Actual"]
#             -
#             kpi_df["Budget"]

#         )

#         kpi_df["Variance %"] = np.where(

#             kpi_df["Budget"] == 0,

#             0,

#             (
#                 kpi_df["Variance"]
#                 /
#                 kpi_df["Budget"]
#             ) * 100

#         )

#     # ==================================
#     # MONTHLY DF
#     # ==================================

#     monthly_df = pd.DataFrame(
#         monthly_rows
#     )

#     if not monthly_df.empty:

#         monthly_df["Variance"] = (

#             monthly_df["Actual"]
#             -
#             monthly_df["Budget"]

#         )

#         monthly_df["Variance %"] = np.where(

#             monthly_df["Budget"] == 0,

#             0,

#             (
#                 monthly_df["Variance"]
#                 /
#                 monthly_df["Budget"]
#             ) * 100

#         )

#     return {

#         "raw_df": raw_df,

#         "kpi_df": kpi_df,

#         "monthly_df": monthly_df,

#         "pl_df": monthly_df

#     }

import pandas as pd
import numpy as np
import re


# =====================================================
# MONTHS
# =====================================================

MONTHS = [
    "Apr", "May", "Jun", "Jul",
    "Aug", "Sep", "Oct", "Nov",
    "Dec", "Jan", "Feb", "Mar"
]


# =====================================================
# EXCEL COLUMN MAPPING
# =====================================================
#
# A = Item / Category
# B = Annual Budget (26/27)
# C = YTD Budget
# D = YTD Actual
#
# E:F   = March
# G:H   = February
# I:J   = January
# ...
# AA:AB = April
#
# Python uses zero-based column indexes.
# =====================================================

ANNUAL_BUDGET_COL = 1
YTD_BUDGET_COL = 2
YTD_ACTUAL_COL = 3


MONTH_COLS = {

    "Apr": (26, 27),

    "May": (24, 25),

    "Jun": (22, 23),

    "Jul": (20, 21),

    "Aug": (18, 19),

    "Sep": (16, 17),

    "Oct": (14, 15),

    "Nov": (12, 13),

    "Dec": (10, 11),

    "Jan": (8, 9),

    "Feb": (6, 7),

    "Mar": (4, 5)

}


# =====================================================
# MAIN FINANCIAL KPI ROWS
# =====================================================

KPI_ROWS = {

    "TOTAL REVENUE": "Revenue",

    "TOTAL COST OF SALES": "Cost Of Sales",

    "TOTAL GROSS PROFIT": "Gross Profit",

    "TOTAL OTHER INCOME": "Other Income",

    "TOTAL ADMINISTRATIVE EXPENSES": "Administrative Expenses",

    "TOTAL DISTRIBUTION EXPENSES": "Distribution Expenses",

    "TOTAL OTHER OPERATING EXPENSES": "Other Operating Expenses",

    "TOTAL OVERHEAD EXPENSES": "Overhead",

    "TOTAL BANK CHARGES": "Bank Charges",

    "TOTAL TAXATION": "Tax",

    "NET PROFIT FOR THE YEAR": "Net Profit"

}


# =====================================================
# EXPENSE CATEGORY ROWS
# =====================================================
#
# These are subtotal rows already calculated
# in the Excel workbook.
#
# Do not sum individual account rows again.
# =====================================================

EXPENSE_ROWS = {

    "TOTAL PERSONNEL EXPENSES": "Personnel",

    "TOTAL PROFESSIONAL CHARGES": "Professional",

    "TOTAL PRINTING & STATIONERY": "Printing & Stationery",

    "TOTAL CHARITY & DONATIONS / SADAQA": "Charity & Donations",

    "TOTAL COMMUNICATION EXPENSES": "Communication",

    "TOTAL HUMAN RESOURCES EXPENSES": "HR",

    "TOTAL GENERAL EXPENSES": "General",

    "TOTAL ENTERTAINMENT EXPENSES": "Entertainment",

    "TOTAL GIFTS & COMPLEMENTS": "Gifts & Complements",

    "TOTAL BAD DEBTS EXPENSE": "Bad Debt",

    "TOTAL ADVERTISING EXPENSES": "Advertising",

    "TOTAL OVERSEAS TRAVEL EXPENSES": "Overseas Travel",

    "TOTAL OPEX EXPENSES": "Opex",

    "TOTAL DEPRECIATION EXPENSES": "Depreciation"

}


# =====================================================
# NORMALIZE ROW LABELS
# =====================================================

def normalize(value):

    if pd.isna(value):
        return ""

    text = str(value)

    text = text.replace("\xa0", " ")
    text = text.replace("\n", " ")
    text = text.replace("\t", " ")

    text = re.sub(r"\s+", " ", text)

    return text.strip().upper()


# =====================================================
# NORMALIZED LOOKUP DICTIONARIES
# =====================================================

NORMALIZED_KPI_ROWS = {

    normalize(label): category

    for label, category in KPI_ROWS.items()

}


NORMALIZED_EXPENSE_ROWS = {

    normalize(label): category

    for label, category in EXPENSE_ROWS.items()

}


# =====================================================
# PARSE EXCEL NUMERIC VALUES
# =====================================================

def parse_number(value):

    if pd.isna(value):
        return 0.0

    if isinstance(value, str):

        value = value.strip()

        if value in ["", "-", "–", "—"]:
            return 0.0

        negative = (
            value.startswith("(")
            and value.endswith(")")
        )

        if negative:
            value = value[1:-1]

        value = re.sub(
            r"(?i)(LKR|RS\.?|USD)",
            "",
            value
        )

        value = value.replace(",", "")
        value = value.replace(" ", "")

        if negative:
            value = "-" + value

    number = pd.to_numeric(
        value,
        errors="coerce"
    )

    if pd.isna(number):
        return 0.0

    number = float(number)

    if not np.isfinite(number):
        return 0.0

    return number


# =====================================================
# GET WORKSHEET NAMES
# =====================================================

def get_sheet_names(uploaded_file):

    uploaded_file.seek(0)

    excel_file = pd.ExcelFile(
        uploaded_file
    )

    return excel_file.sheet_names


# =====================================================
# ADD VARIANCE COLUMNS
# =====================================================

def add_variance_columns(df):

    if df.empty:
        return df

    df = df.copy()

    df["Variance"] = (
        df["Actual"]
        -
        df["Budget"]
    )

    # Use absolute budget as denominator
    # to show variance relative to budget size.

    budget_abs = df["Budget"].abs()

    df["Variance %"] = np.where(
        budget_abs > 0,
        df["Variance"]
        / budget_abs.replace(0, np.nan)
        * 100,
        np.nan
    )

    return df


# =====================================================
# PROCESS P&L EXCEL FILE
# =====================================================

def process_pl_file(
    uploaded_file,
    sheet_name=None
):

    uploaded_file.seek(0)

    # -------------------------------------------------
    # READ EXCEL
    # -------------------------------------------------

    raw_df = pd.read_excel(
        uploaded_file,
        sheet_name=sheet_name,
        header=None
    )

    if raw_df.empty:

        raise ValueError(
            "The selected Excel worksheet is empty."
        )

    if raw_df.shape[1] < 28:

        raise ValueError(
            "Invalid Excel template. "
            "Expected columns A through AB."
        )

    # -------------------------------------------------
    # VALIDATE TEMPLATE HEADERS
    # -------------------------------------------------

    header_rows = raw_df.iloc[:10, :4]

    header_text = header_rows.astype(str).apply(
        lambda col: col.map(normalize)
    )

    if not header_text.iloc[:, 2].str.contains(
        "YTD", regex=False
    ).any():

        raise ValueError(
            "YTD Budget header not found in Column C."
        )

    if not header_text.iloc[:, 3].str.contains(
        "YTD", regex=False
    ).any():

        raise ValueError(
            "YTD Actual header not found in Column D."
        )

    # -------------------------------------------------
    # DATA STORAGE
    # -------------------------------------------------

    kpi_rows = []

    monthly_rows = []

    # -------------------------------------------------
    # LOOP THROUGH EXCEL ROWS
    # -------------------------------------------------

    for index, row in raw_df.iterrows():

        label = normalize(
            row.iloc[0]
        )

        # ---------------------------------------------
        # IDENTIFY CATEGORY
        # ---------------------------------------------

        if label in NORMALIZED_KPI_ROWS:

            category = NORMALIZED_KPI_ROWS[label]

        elif label in NORMALIZED_EXPENSE_ROWS:

            category = NORMALIZED_EXPENSE_ROWS[label]

        else:

            continue

        # ---------------------------------------------
        # EXTRACT EXACT EXCEL VALUES
        # ---------------------------------------------

        annual_budget = parse_number(
            row.iloc[ANNUAL_BUDGET_COL]
        )

        ytd_budget = parse_number(
            row.iloc[YTD_BUDGET_COL]
        )

        ytd_actual = parse_number(
            row.iloc[YTD_ACTUAL_COL]
        )

        # ---------------------------------------------
        # CREATE KPI DATA
        # ---------------------------------------------

        kpi_rows.append({

            "Category": category,

            "Annual Budget": annual_budget,

            "Budget": ytd_budget,

            "Actual": ytd_actual,

            "Excel Row": index + 1,

            "Annual Budget Cell": f"B{index + 1}",

            "YTD Budget Cell": f"C{index + 1}",

            "YTD Actual Cell": f"D{index + 1}"

        })

        # ---------------------------------------------
        # CREATE MONTHLY DATA
        # ---------------------------------------------

        for month in MONTHS:

            budget_col, actual_col = (
                MONTH_COLS[month]
            )

            monthly_budget = parse_number(
                row.iloc[budget_col]
            )

            monthly_actual = parse_number(
                row.iloc[actual_col]
            )

            monthly_rows.append({

                "Category": category,

                "Month": month,

                "Budget": monthly_budget,

                "Actual": monthly_actual,

                "Excel Row": index + 1

            })

    # =================================================
    # CREATE KPI DATAFRAME
    # =================================================

    kpi_columns = [
        "Category",
        "Annual Budget",
        "Budget",
        "Actual",
        "Excel Row",
        "Annual Budget Cell",
        "YTD Budget Cell",
        "YTD Actual Cell"
    ]

    kpi_df = pd.DataFrame(
        kpi_rows,
        columns=kpi_columns
    )

    if kpi_df.empty:

        raise ValueError(
            "No supported financial categories "
            "were found in the worksheet."
        )

    # -------------------------------------------------
    # CHECK DUPLICATE CATEGORIES
    # -------------------------------------------------

    duplicates = kpi_df[
        kpi_df["Category"].duplicated(
            keep=False
        )
    ]

    if not duplicates.empty:

        raise ValueError(
            "Duplicate financial categories found: "
            + ", ".join(
                duplicates["Category"].unique()
            )
        )

    # -------------------------------------------------
    # ADD YTD VARIANCE
    # -------------------------------------------------

    kpi_df = add_variance_columns(
        kpi_df
    )

    # -------------------------------------------------
    # ANNUAL BUDGET UTILIZATION
    # -------------------------------------------------

    annual_budget_abs = (
        kpi_df["Annual Budget"].abs()
    )

    actual_abs = (
        kpi_df["Actual"].abs()
    )

    kpi_df["Annual Budget Utilization %"] = (
        actual_abs
        /
        annual_budget_abs.replace(
            0,
            np.nan
        )
        * 100
    )

    # -------------------------------------------------
    # YTD BUDGET UTILIZATION
    # -------------------------------------------------

    ytd_budget_abs = (
        kpi_df["Budget"].abs()
    )

    kpi_df["YTD Budget Utilization %"] = (
        actual_abs
        /
        ytd_budget_abs.replace(
            0,
            np.nan
        )
        * 100
    )

    # -------------------------------------------------
    # ANNUAL BUDGET REMAINING
    # -------------------------------------------------

    kpi_df["Annual Budget Remaining"] = (
        annual_budget_abs
        -
        actual_abs
    )

    # =================================================
    # CREATE MONTHLY DATAFRAME
    # =================================================

    monthly_columns = [
        "Category",
        "Month",
        "Budget",
        "Actual",
        "Excel Row"
    ]

    monthly_df = pd.DataFrame(
        monthly_rows,
        columns=monthly_columns
    )

    monthly_df = add_variance_columns(
        monthly_df
    )

    # -------------------------------------------------
    # SORT MONTHS
    # -------------------------------------------------

    monthly_df["Month"] = pd.Categorical(
        monthly_df["Month"],
        categories=MONTHS,
        ordered=True
    )

    monthly_df = monthly_df.sort_values(
        ["Category", "Month"]
    ).reset_index(drop=True)

    # =================================================
    # RETURN DATAFRAMES
    # =================================================

    return {

        "raw_df": raw_df,

        "kpi_df": kpi_df,

        "monthly_df": monthly_df,

        # Backward compatibility with existing pages
        "pl_df": monthly_df

    }