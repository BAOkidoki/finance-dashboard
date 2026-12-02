import streamlit as st

st.title("Executive Summary")

if "pl_df" not in st.session_state:

    st.warning("Upload file first")
    st.stop()

df = st.session_state["pl_df"]


def total(category):

    data = df[
        df["Category"] == category
    ]

    if len(data) == 0:
        return 0

    return data["Actual"].sum()


revenue = total("Revenue")

gp = total("Gross Profit")

cost_sales = total("Cost Of Sales")

tax = total("Tax")

gross_margin = 0

if revenue != 0:

    gross_margin = (
        gp/revenue
    ) * 100

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.metric(
        "Revenue",
        f"{revenue:,.0f}"
    )

with c2:
    st.metric(
        "Gross Profit",
        f"{gp:,.0f}"
    )

with c3:
    st.metric(
        "Gross Margin %",
        f"{gross_margin:.2f}%"
    )

with c4:
    st.metric(
        "Tax",
        f"{tax:,.0f}"
    )

st.divider()

st.dataframe(df)