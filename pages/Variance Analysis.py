import streamlit as st

from utils.visuals import variance_bar_chart

st.title("Variance Analysis")

if "pl_df" not in st.session_state:

    st.warning("Upload file first")
    st.stop()

df = st.session_state["pl_df"]

variance_df = (

    df

    .groupby("Category")[

        ["Budget",
         "Actual",
         "Variance"]

    ]

    .sum()

    .reset_index()

)

fig = variance_bar_chart(
    variance_df
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.dataframe(
    variance_df
)