from io import BytesIO
from pathlib import Path
import unittest

import pandas as pd
from streamlit.testing.v1 import AppTest

from utils.loader import process_pl_file


def make_workbook(rows, sheet_name="P&L"):
    workbook = BytesIO()
    with pd.ExcelWriter(workbook, engine="openpyxl") as writer:
        pd.DataFrame(rows).to_excel(
            writer,
            sheet_name=sheet_name,
            header=False,
            index=False
        )
    workbook.seek(0)
    return workbook


class ProcessPLFileTests(unittest.TestCase):
    def test_normalizes_labels_and_parses_formatted_amounts(self):
        row = ["  total  revenue  ", "LKR 1,200", "(250)"] + [None] * 21 + [0]
        workbook = make_workbook([row])

        result = process_pl_file(workbook, "P&L")

        self.assertEqual(len(result), 12)
        self.assertEqual(result.iloc[0]["Category"], "Revenue")
        self.assertEqual(result.iloc[0]["Budget"], 1200)
        self.assertEqual(result.iloc[0]["Actual"], -250)
        self.assertEqual(result.iloc[0]["Variance"], -1450)

    def test_rejects_non_numeric_amounts_instead_of_silently_zeroing(self):
        row = ["TOTAL REVENUE", "not a number", 10] + [None] * 21 + [0]
        workbook = make_workbook([row])

        with self.assertRaisesRegex(ValueError, "invalid amount"):
            process_pl_file(workbook, "P&L")

    def test_reports_worksheets_without_supported_rows(self):
        workbook = make_workbook([["Unrecognized row"] + [None] * 24])

        with self.assertRaisesRegex(ValueError, "No supported financial rows"):
            process_pl_file(workbook, "P&L")

    def test_uploaded_workbook_shows_processed_preview(self):
        row = ["TOTAL REVENUE", 1200, 1000] + [None] * 21 + [0]
        workbook = make_workbook([row])
        app_path = Path(__file__).resolve().parents[1] / "app.py"

        app = AppTest.from_file(str(app_path)).run()
        app.file_uploader[0].upload(
            "financials.xlsx",
            workbook.getvalue()
        ).run()

        self.assertFalse(app.exception)
        self.assertIn("Processed 12 monthly rows", app.success[0].value)
        self.assertEqual(len(app.dataframe[0].value), 12)

    def test_uploaded_workbook_can_select_the_data_worksheet(self):
        workbook = BytesIO()
        row = ["TOTAL REVENUE", 1200, 1000] + [None] * 21 + [0]
        with pd.ExcelWriter(workbook, engine="openpyxl") as writer:
            pd.DataFrame([["Summary"]]).to_excel(
                writer,
                sheet_name="Summary",
                header=False,
                index=False
            )
            pd.DataFrame([row]).to_excel(
                writer,
                sheet_name="P&L",
                header=False,
                index=False
            )
        workbook.seek(0)
        app_path = Path(__file__).resolve().parents[1] / "app.py"

        app = AppTest.from_file(str(app_path)).run()
        app.file_uploader[0].upload(
            "financials.xlsx",
            workbook.getvalue()
        ).run()
        self.assertTrue(app.error)

        app.selectbox[0].select("P&L").run()

        self.assertFalse(app.exception)
        self.assertIn("Processed 12 monthly rows", app.success[0].value)
        self.assertEqual(len(app.dataframe[0].value), 12)


if __name__ == "__main__":
    unittest.main()
