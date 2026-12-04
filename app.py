
# import streamlit as st
# from pathlib import Path

# from utils.loader import (
#     get_sheet_names,
#     process_pl_file
# )
# from utils.styles import load_styles

# # ==========================================
# # PAGE CONFIG
# # ==========================================

# st.set_page_config(
#     page_title="Budget Analysis Dashboard",
#      page_icon="📊",
#     layout="wide"
# )

# # ==========================================
# # LOAD CSS
# # ==========================================

# load_styles()

# # ==========================================
# # SESSION STATE
# # ==========================================

# if "pl_df" not in st.session_state:

#     st.session_state["pl_df"] = None

# if "selected_sheet" not in st.session_state:

#     st.session_state["selected_sheet"] = None

# # ==========================================
# # HEADER
# # ==========================================

# col1, col2 = st.columns([1, 5])

# with col1:

#     logo_file = Path(__file__).resolve().parent / "assets" / "lgo.png"

#     if logo_file.exists():

#         st.image(
#             str(logo_file),
#             width=120,
#             alt="Financial Intelligence Dashboard logo"
#         )

# with col2:

#     st.title(
#         "Budget Analysis Dashboard"
#     )

#     st.caption(
#         """
#         Upload monthly Budget vs Actual P&L files
#         to automatically generate KPIs, trends,
#         variance analysis and management insights.
#         """
#     )

# st.divider()

# # ==========================================
# # FILE UPLOAD
# # ==========================================

# uploaded_file = st.file_uploader(
#     "Upload P&L Excel File",
#     type=["xls", "xlsx"]
# )

# # ==========================================
# # PROCESS FILE
# # ==========================================

# if uploaded_file is not None:

#     try:

#         sheet_names = get_sheet_names(
#             uploaded_file
#         )

#         if len(sheet_names) > 1:

#             selected_sheet = st.selectbox(
#                 "Worksheet",
#                 sheet_names
#             )

#         else:

#             selected_sheet = sheet_names[0]

#         st.session_state[
#             "selected_sheet"
#         ] = selected_sheet

#         pl_df = process_pl_file(
#             uploaded_file,
#             selected_sheet
#         )

#         st.session_state[
#             "pl_df"
#         ] = pl_df

#         st.success(
#             f"✅ Successfully loaded {len(pl_df):,} records"
#         )

#     except Exception as e:

#         st.error(
#             f"Error loading file:\n{str(e)}"
#         )

# # ==========================================
# # DASHBOARD HOME
# # ==========================================

# if st.session_state["pl_df"] is not None:

#     df = st.session_state["pl_df"]

#     tab1, tab2, tab3 = st.tabs(
#         [
#             "📊 Overview",
#             "💡 Insights",
#             "📋 Preview"
#         ]
#     )

#     # ======================================
#     # OVERVIEW
#     # ======================================

#     with tab1:

#         st.subheader(
#             "Dataset Overview"
#         )

#         c1, c2, c3 = st.columns(3)

#         with c1:

#             st.metric(
#                 "Records",
#                 f"{len(df):,}"
#             )

#         with c2:

#             st.metric(
#                 "Columns",
#                 len(df.columns)
#             )

#         with c3:

#             completeness = round(

#                 (
#                     1
#                     -
#                     (
#                         df.isna().sum().sum()
#                         /
#                         (
#                             df.shape[0]
#                             * df.shape[1]
#                         )
#                     )
#                 )
#                 * 100,
#                 2

#             )

#             st.metric(
#                 "Data Completeness",
#                 f"{completeness}%"
#             )

#     # ======================================
#     # INSIGHTS
#     # ======================================

#     with tab2:

#         st.subheader(
#             "Quick Insights"
#         )

#         if len(df) > 0:

#             st.success(
#                 "Data successfully loaded."
#             )

#             st.info(
#                 """
#                 Use the menu on the left
#                 to access:

#                 • Executive Summary

#                 • Profitability

#                 • Variance Analysis

#                 • Expense Drivers

#                 • Monthly Trends

#                 • AI Insights
#                 """
#             )

#     # ======================================
#     # DATA PREVIEW
#     # ======================================

#     with tab3:

#         st.subheader(
#             "Processed Dataset"
#         )

#         st.dataframe(
#             df,
#             use_container_width=True,
#             height=500
#         )

# else:

#     st.info(
#         """
#         ⬆️ Upload a Budget vs Actual P&L file
#         to begin analysis.
#         """
#     )

import streamlit as st
from pathlib import Path

from utils.loader import (
    get_sheet_names,
    process_pl_file
)

from utils.styles import load_styles


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Budget Analysis Dashboard",
    page_icon="📊",
    layout="wide"
)

# =====================================================
# LOAD CSS
# =====================================================

load_styles()

# =====================================================
# SESSION STATE
# =====================================================

if "raw_df" not in st.session_state:
    st.session_state["raw_df"] = None

if "kpi_df" not in st.session_state:
    st.session_state["kpi_df"] = None

if "monthly_df" not in st.session_state:
    st.session_state["monthly_df"] = None

if "pl_df" not in st.session_state:
    st.session_state["pl_df"] = None

if "selected_sheet" not in st.session_state:
    st.session_state["selected_sheet"] = None


# =====================================================
# HEADER
# =====================================================

col1, col2 = st.columns([1, 5])

with col1:

    logo_file = (
        Path(__file__)
        .resolve()
        .parent
        / "assets"
        / "logo.png"
    )

    if logo_file.exists():

        st.image(
            str(logo_file),
            width=120
        )

with col2:

    st.title("📊 Budget Analysis Dashboard")

    st.caption(
        """
        Upload Budget vs Actual P&L files
        to automatically generate KPIs,
        trends, variance analysis and
        management insights.
        """
    )

st.divider()

# =====================================================
# FILE UPLOAD
# =====================================================

uploaded_file = st.file_uploader(
    "Upload P&L Excel File",
    type=["xls", "xlsx"]
)

# =====================================================
# PROCESS FILE
# =====================================================

if uploaded_file is not None:

    try:

        sheet_names = get_sheet_names(
            uploaded_file
        )

        if len(sheet_names) > 1:

            selected_sheet = st.selectbox(
                "Worksheet",
                sheet_names
            )

        else:

            selected_sheet = sheet_names[0]

        st.session_state[
            "selected_sheet"
        ] = selected_sheet

        result = process_pl_file(
            uploaded_file,
            selected_sheet
        )

        st.session_state[
            "raw_df"
        ] = result["raw_df"]

        st.session_state[
            "kpi_df"
        ] = result["kpi_df"]

        st.session_state[
            "monthly_df"
        ] = result["monthly_df"]

        st.session_state[
            "pl_df"
        ] = result["pl_df"]

        st.success(
            f"✅ Successfully loaded "
            f"{len(result['monthly_df']):,} records"
        )

    except Exception as e:

        st.error(
            f"Error loading file:\n{str(e)}"
        )

# =====================================================
# DASHBOARD HOME
# =====================================================

if st.session_state["monthly_df"] is not None:

    kpi_df = st.session_state["kpi_df"]

    monthly_df = st.session_state[
        "monthly_df"
    ]

    tab1, tab2, tab3 = st.tabs(
        [
            "📊 Overview",
            "💡 Insights",
            "📋 Preview"
        ]
    )

    # =================================================
    # OVERVIEW
    # =================================================

    with tab1:

        st.subheader(
            "Dataset Overview"
        )

        c1, c2, c3 = st.columns(3)

        with c1:

            st.metric(
                "Monthly Records",
                f"{len(monthly_df):,}"
            )

        with c2:

            st.metric(
                "KPI Rows",
                f"{len(kpi_df):,}"
            )

        with c3:

            completeness = round(

                (
                    1
                    -
                    (
                        monthly_df
                        .isna()
                        .sum()
                        .sum()
                        /
                        (
                            monthly_df.shape[0]
                            * monthly_df.shape[1]
                        )
                    )
                )
                * 100,
                2

            )

            st.metric(
                "Data Completeness",
                f"{completeness}%"
            )

        st.divider()

        st.subheader(
            "KPI Categories Found"
        )

        st.dataframe(
            kpi_df,
            use_container_width=True,
            hide_index=True
        )

    # =================================================
    # INSIGHTS
    # =================================================

    with tab2:

        st.subheader(
            "Quick Insights"
        )

        if len(kpi_df) > 0:

            st.success(
                "Data successfully loaded."
            )

            st.info(
                """
                Navigate using the sidebar:

                • Executive Summary

                • Profitability

                • Variance Analysis

                • Expense Drivers

                • Monthly Trends

                • AI Insights
                """
            )

    # =================================================
    # PREVIEW
    # =================================================

    with tab3:

        st.subheader(
            "Monthly Data"
        )

        st.dataframe(
            monthly_df,
            use_container_width=True,
            height=500
        )

        st.divider()

        st.subheader(
            "KPI Source Data"
        )

        st.dataframe(
            kpi_df,
            use_container_width=True,
            hide_index=True
        )

else:

    st.info(
        """
        ⬆️ Upload a Budget vs Actual
        P&L Excel file to begin.
        """
    )