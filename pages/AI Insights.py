import streamlit as st

st.title("AI Insights")

if "pl_df" not in st.session_state:

    st.warning("Upload file first")
    st.stop()

df = st.session_state["pl_df"]

summary = (

    df

    .groupby("Category")[
        "Variance"
    ]

    .sum()

    .reset_index()

)

worst = summary.sort_values(
    "Variance",
    ascending=False
).head(5)

best = summary.sort_values(
    "Variance"
).head(5)

st.subheader(
    "Top Unfavourable Variances"
)

st.dataframe(worst)

st.subheader(
    "Top Favourable Variances"
)

st.dataframe(best)