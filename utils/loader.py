# import pandas as pd
# import numpy as np
# import re


# MONTHS = [
#     "Apr","May","Jun","Jul",
#     "Aug","Sep","Oct","Nov",
#     "Dec","Jan","Feb","Mar"
# ]


# KEY_ROWS = {

#     "TOTAL REVENUE":"Revenue",

#     "TOTAL COST OF SALES":"Cost Of Sales",

#     "TOTAL GROSS PROFIT":"Gross Profit",

#     "Total Personnel Expenses":"Personnel",

#     "Total Professional Charges":"Professional",

#     "Total Human Resources Expenses":"HR",

#     "Total Communication Expenses":"Communication",

#     "Total General Expenses":"General",

#     "Total Bad Debts Expense":"Bad Debt",

#     "Total Opex Expenses":"Opex",

#     "TOTAL BANK CHARGES":"Bank Charges",

#     "TOTAL TAXATION":"Tax"

# }


# def _normalize_label(value):
#     if pd.isna(value):
#         return ""

#     return " ".join(str(value).replace("\xa0", " ").split()).casefold()


# NORMALIZED_KEY_ROWS = {
#     _normalize_label(label): category
#     for label, category in KEY_ROWS.items()
# }


# def get_sheet_names(uploaded_file):
#     uploaded_file.seek(0)
#     return pd.ExcelFile(uploaded_file).sheet_names


# def _parse_amount(value, row_number, month, measure):
#     if pd.isna(value):
#         return 0

#     if isinstance(value, str):
#         value = value.strip()
#         if value in {"", "-", "–", "—"}:
#             return 0

#         is_negative = value.startswith("(") and value.endswith(")")
#         if is_negative:
#             value = value[1:-1]
#         value = re.sub(r"(?i)(?:USD|LKR|RS)|[$₹€£]", "", value)
#         value = value.replace(",", "").replace(" ", "")
#         if is_negative:
#             value = f"-{value}"

#     amount = pd.to_numeric(value, errors="coerce")
#     if pd.isna(amount) or not np.isfinite(amount):
#         raise ValueError(
#             f"Row {row_number}, {month} {measure} contains an invalid amount: "
#             f"{value!r}."
#         )

#     return amount


# def process_pl_file(uploaded_file, sheet_name=None):
#     uploaded_file.seek(0)

#     df = pd.read_excel(
#         uploaded_file,
#         header=None,
#         sheet_name=sheet_name
#     )

#     normalized_rows = []

#     for index, row in df.iterrows():
#         if row.empty:
#             continue

#         item = _normalize_label(row.iloc[0])
#         category = NORMALIZED_KEY_ROWS.get(item)
#         if category is None:
#             continue

#         if len(row) < 25:
#             raise ValueError(
#                 f"Row {index + 1} ({category}) does not contain all 12 "
#                 "Budget/Actual month pairs. Expected columns B:Y."
#             )

#         col = 1

#         for month in MONTHS:
#             budget = _parse_amount(row.iloc[col], index + 1, month, "Budget")
#             actual = _parse_amount(row.iloc[col + 1], index + 1, month, "Actual")

#             normalized_rows.append({
#                 "Category": category,
#                 "Month": month,
#                 "Budget": budget,
#                 "Actual": actual
#             })

#             col += 2

#     if not normalized_rows:
#         expected_labels = ", ".join(KEY_ROWS)
#         raise ValueError(
#             "No supported financial rows were found in this worksheet. "
#             "Expected category labels in column A, such as "
#             f"{expected_labels}."
#         )

#     pl_df = pd.DataFrame(
#         normalized_rows
#     )

#     pl_df["Variance"] = (
#         pl_df["Actual"]
#         -
#         pl_df["Budget"]
#     )

#     pl_df["Variance %"] = np.where(
#         pl_df["Budget"] == 0,
#         0,
#         (
#             pl_df["Variance"]
#             /
#             pl_df["Budget"]
#         ) * 100
#     )

#     return pl_df

import pandas as pd
import numpy as np
import re


MONTHS = [
    "Apr","May","Jun","Jul",
    "Aug","Sep","Oct","Nov",
    "Dec","Jan","Feb","Mar"
]


KEY_ROWS = {

    "TOTAL REVENUE":"Revenue",

    "TOTAL COST OF SALES":"Cost Of Sales",

    "TOTAL GROSS PROFIT":"Gross Profit",

    "Total Personnel Expenses":"Personnel",

    "Total Professional Charges":"Professional",

    "Total Human Resources Expenses":"HR",

    "Total Communication Expenses":"Communication",

    "Total General Expenses":"General",

    "Total Bad Debts Expense":"Bad Debt",

    "Total Opex Expenses":"Opex",

    "TOTAL BANK CHARGES":"Bank Charges",

    "TOTAL TAXATION":"Tax"

}


def _normalize_label(value):
    if pd.isna(value):
        return ""

    return " ".join(str(value).replace("\xa0", " ").split()).casefold()


NORMALIZED_KEY_ROWS = {
    _normalize_label(label): category
    for label, category in KEY_ROWS.items()
}


def get_sheet_names(uploaded_file):
    uploaded_file.seek(0)
    return pd.ExcelFile(uploaded_file).sheet_names


def _parse_amount(value, row_number, month, measure):
    if pd.isna(value):
        return 0

    if isinstance(value, str):
        value = value.strip()
        if value in {"", "-", "–", "—"}:
            return 0

        is_negative = value.startswith("(") and value.endswith(")")
        if is_negative:
            value = value[1:-1]
        value = re.sub(r"(?i)(?:USD|LKR|RS)|[$₹€£]", "", value)
        value = value.replace(",", "").replace(" ", "")
        if is_negative:
            value = f"-{value}"

    amount = pd.to_numeric(value, errors="coerce")
    if pd.isna(amount) or not np.isfinite(amount):
        raise ValueError(
            f"Row {row_number}, {month} {measure} contains an invalid amount: "
            f"{value!r}."
        )

    return amount


def process_pl_file(uploaded_file, sheet_name=None):
    uploaded_file.seek(0)

    df = pd.read_excel(
        uploaded_file,
        header=None,
        sheet_name=sheet_name
    )

    normalized_rows = []

    for index, row in df.iterrows():
        if row.empty:
            continue

        item = _normalize_label(row.iloc[0])
        category = NORMALIZED_KEY_ROWS.get(item)
        if category is None:
            continue

        if len(row) < 25:
            raise ValueError(
                f"Row {index + 1} ({category}) does not contain all 12 "
                "Budget/Actual month pairs. Expected columns B:Y."
            )

        col = 1

        for month in MONTHS:
            budget = _parse_amount(row.iloc[col], index + 1, month, "Budget")
            actual = _parse_amount(row.iloc[col + 1], index + 1, month, "Actual")

            normalized_rows.append({
                "Category": category,
                "Month": month,
                "Budget": budget,
                "Actual": actual
            })

            col += 2

    if not normalized_rows:
        expected_labels = ", ".join(KEY_ROWS)
        raise ValueError(
            "No supported financial rows were found in this worksheet. "
            "Expected category labels in column A, such as "
            f"{expected_labels}."
        )

    pl_df = pd.DataFrame(
        normalized_rows
    )

    pl_df["Variance"] = (
        pl_df["Actual"]
        -
        pl_df["Budget"]
    )

    pl_df["Variance %"] = np.where(
        pl_df["Budget"] == 0,
        0,
        (
            pl_df["Variance"]
            /
            pl_df["Budget"]
        ) * 100
    )

    return pl_df