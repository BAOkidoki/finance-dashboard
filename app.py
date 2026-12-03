# import streamlit as st
# from utils.loader import get_sheet_names, process_pl_file

# st.set_page_config(
#     page_title="Financial Intelligence Dashboard",
#     layout="wide"
# )

# st.title("💰 Financial Intelligence Dashboard")

# uploaded_file = st.file_uploader(
#     "Upload P&L File",
#     type=["xls", "xlsx"]
# )

# if uploaded_file:

#     try:

#         sheet_names = get_sheet_names(uploaded_file)

#         sheet = sheet_names[0]

#         if len(sheet_names) > 1:
#             sheet = st.selectbox(
#                 "Select Worksheet",
#                 sheet_names
#             )

#         pl_df = process_pl_file(
#             uploaded_file,
#             sheet
#         )

#         st.session_state["pl_df"] = pl_df

#         st.success(
#             f"Loaded {len(pl_df)} records"
#         )

#         st.dataframe(
#             pl_df,
#             use_container_width=True
#         )

#     except Exception as e:

#         st.error(str(e))

import streamlit as st

from utils.loader import (
    get_sheet_names,
    process_pl_file
)

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Financial Intelligence Dashboard",
    page_icon="💰",
    layout="wide"
)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "pl_df" not in st.session_state:
    st.session_state["pl_df"] = None

if "selected_sheet" not in st.session_state:
    st.session_state["selected_sheet"] = None

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("💰 Financial Intelligence Dashboard")
st.markdown(
    "Upload a Profit & Loss Excel file to generate KPIs, insights and visualizations."
)

# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload P&L File",
    type=["xls", "xlsx"]
)

# --------------------------------------------------
# PROCESS FILE
# --------------------------------------------------

if uploaded_file is not None:

    try:

        sheet_names = get_sheet_names(uploaded_file)

        if len(sheet_names) > 1:

            selected_sheet = st.selectbox(
                "Select Worksheet",
                sheet_names
            )

        else:
            selected_sheet = sheet_names[0]

        st.session_state["selected_sheet"] = selected_sheet

        pl_df = process_pl_file(
            uploaded_file,
            selected_sheet
        )

        st.session_state["pl_df"] = pl_df

        st.success(
            f"✅ Successfully loaded {len(pl_df):,} records"
        )

        # --------------------------------------------
        # DATA PREVIEW
        # --------------------------------------------

        with st.expander("Preview Data", expanded=False):

            st.dataframe(
                pl_df,
                use_container_width=True,
                height=400
            )

            st.write("Shape:", pl_df.shape)

            st.write("Columns:")
            st.write(list(pl_df.columns))

    except Exception as e:

        st.error(
            f"Error loading file: {str(e)}"
        )

# --------------------------------------------------
# DASHBOARD SECTION
# --------------------------------------------------

if st.session_state["pl_df"] is not None:

    df = st.session_state["pl_df"]

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "📊 Overview",
            "📈 Analysis",
            "💡 Insights",
            "📋 Raw Data"
        ]
    )

    # --------------------------------------------
    # OVERVIEW
    # --------------------------------------------

    with tab1:

        st.subheader("Financial Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Records",
                f"{len(df):,}"
            )

        with col2:
            st.metric(
                "Columns",
                len(df.columns)
            )

        with col3:
            st.metric(
                "Data Completeness",
                f"{round((1-df.isna().sum().sum()/(df.shape[0]*df.shape[1]))*100,2)}%"
            )

    # --------------------------------------------
    # ANALYSIS
    # --------------------------------------------

    with tab2:

        st.subheader("Financial Analysis")

        st.info(
            "Charts will appear here from visuals.py"
        )

    # --------------------------------------------
    # INSIGHTS
    # --------------------------------------------

    with tab3:

        st.subheader("AI Insights")

        st.info(
            "Business insights and variance analysis will appear here."
        )

    # --------------------------------------------
    # RAW DATA
    # --------------------------------------------

    with tab4:

        st.subheader("Raw Dataset")

        st.dataframe(
            df,
            use_container_width=True
        )

else:

    st.info(
        "⬆️ Upload a P&L Excel file to begin."
    )