import pandas as pd
import numpy as np


MONTHS = [
    "Apr", "May", "Jun", "Jul",
    "Aug", "Sep", "Oct", "Nov",
    "Dec", "Jan", "Feb", "Mar"
]

# Monthly columns in the Excel template
MONTH_COLS = {
    "Apr": (26, 27),  # AA, AB
    "May": (24, 25),  # Y, Z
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

# YTD KPI rows
KPI_ROWS = {
    "TOTAL REVENUE": "Revenue",
    "TOTAL COST OF SALES": "Cost Of Sales",
    "TOTAL GROSS PROFIT": "Gross Profit",
    "TOTAL OTHER INCOME": "Other Income",
    "TOTAL OVERHEAD EXPENSES": "Overhead",
    "TOTAL TAXATION": "Tax",
    "NET PROFIT FOR THE YEAR": "Net Profit"
}

# Monthly analysis categories
EXPENSE_ROWS = {
    "Total Personnel Expenses": "Personnel",
    "Total Professional Charges": "Professional",
    "Total Human Resources Expenses": "HR",
    "Total Communication Expenses": "Communication",
    "Total General Expenses": "General",
    "Total Bad Debts Expense": "Bad Debt",
    "Total Opex Expenses": "Opex"
}


def normalize(value):
    if pd.isna(value):
        return ""

    return str(value).replace("\xa0", " ").strip()


def parse_number(value):

    if pd.isna(value):
        return 0

    if isinstance(value, str):

        value = value.strip()

        if value == "":
            return 0

        negative = (
            value.startswith("(")
            and value.endswith(")")
        )

        if negative:
            value = value[1:-1]

        value = value.replace(",", "")

        if negative:
            value = "-" + value

    number = pd.to_numeric(
        value,
        errors="coerce"
    )

    if pd.isna(number):
        return 0

    return float(number)


def get_sheet_names(uploaded_file):

    uploaded_file.seek(0)

    return pd.ExcelFile(
        uploaded_file
    ).sheet_names


def process_pl_file(
    uploaded_file,
    sheet_name=None
):

    uploaded_file.seek(0)

    raw_df = pd.read_excel(
        uploaded_file,
        sheet_name=sheet_name,
        header=None
    )

    kpi_rows = []
    monthly_rows = []

    for _, row in raw_df.iterrows():

        label = normalize(
            row.iloc[0]
        )

        # ==============================
        # KPI DATA
        # ==============================

        if label in KPI_ROWS:

            category = KPI_ROWS[label]

            kpi_rows.append({

                "Category": category,

                "Budget": parse_number(
                    row.iloc[2]
                ),  # Column C

                "Actual": parse_number(
                    row.iloc[3]
                )   # Column D

            })

        # ==============================
        # MONTHLY DATA
        # ==============================

        if (
            label in KPI_ROWS
            or
            label in EXPENSE_ROWS
        ):

            category = (
                KPI_ROWS.get(label)
                or
                EXPENSE_ROWS.get(label)
            )

            for month in MONTHS:

                budget_col, actual_col = (
                    MONTH_COLS[month]
                )

                monthly_rows.append({

                    "Category": category,

                    "Month": month,

                    "Budget": parse_number(
                        row.iloc[budget_col]
                    ),

                    "Actual": parse_number(
                        row.iloc[actual_col]
                    )

                })

    # ==================================
    # KPI DF
    # ==================================

    kpi_df = pd.DataFrame(
        kpi_rows
    )

    if not kpi_df.empty:

        kpi_df["Variance"] = (

            kpi_df["Actual"]
            -
            kpi_df["Budget"]

        )

        kpi_df["Variance %"] = np.where(

            kpi_df["Budget"] == 0,

            0,

            (
                kpi_df["Variance"]
                /
                kpi_df["Budget"]
            ) * 100

        )

    # ==================================
    # MONTHLY DF
    # ==================================

    monthly_df = pd.DataFrame(
        monthly_rows
    )

    if not monthly_df.empty:

        monthly_df["Variance"] = (

            monthly_df["Actual"]
            -
            monthly_df["Budget"]

        )

        monthly_df["Variance %"] = np.where(

            monthly_df["Budget"] == 0,

            0,

            (
                monthly_df["Variance"]
                /
                monthly_df["Budget"]
            ) * 100

        )

    return {

        "raw_df": raw_df,

        "kpi_df": kpi_df,

        "monthly_df": monthly_df,

        "pl_df": monthly_df

    }