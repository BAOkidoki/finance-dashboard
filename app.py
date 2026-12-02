import streamlit as st
from utils.loader import get_sheet_names, process_pl_file

st.set_page_config(
    page_title="Financial Intelligence Dashboard",
    layout="wide"
)

st.title("💰 Financial Intelligence Dashboard")

uploaded_file = st.file_uploader(
    "Upload P&L File",
    type=["xls", "xlsx"]
)

if uploaded_file:

    try:

        sheet_names = get_sheet_names(uploaded_file)

        sheet = sheet_names[0]

        if len(sheet_names) > 1:
            sheet = st.selectbox(
                "Select Worksheet",
                sheet_names
            )

        pl_df = process_pl_file(
            uploaded_file,
            sheet
        )

        st.session_state["pl_df"] = pl_df

        st.success(
            f"Loaded {len(pl_df)} records"
        )

        st.dataframe(
            pl_df,
            use_container_width=True
        )

    except Exception as e:

        st.error(str(e))