import streamlit as st

from utils.visuals import expense_pie_chart

st.title("Expense Drivers")

if "pl_df" not in st.session_state:

    st.warning("Upload file first")
    st.stop()

df = st.session_state["pl_df"]

expense_df = (

    df

    .groupby("Category")[
        "Actual"
    ]

    .sum()

    .reset_index()

)

fig = expense_pie_chart(
    expense_df.rename(
        columns={
            "Actual":"Actual"
        }
    )
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.dataframe(
    expense_df
)