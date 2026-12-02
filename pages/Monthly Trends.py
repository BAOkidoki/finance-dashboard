import streamlit as st

from utils.visuals import monthly_trend_chart

st.title("Monthly Trends")

if "pl_df" not in st.session_state:

    st.warning("Upload file first")
    st.stop()

df = st.session_state["pl_df"]

revenue_df = df[
    df["Category"] == "Revenue"
]

fig = monthly_trend_chart(
    revenue_df,
    "Budget",
    "Actual",
    "Revenue Trend"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.dataframe(
    revenue_df
)