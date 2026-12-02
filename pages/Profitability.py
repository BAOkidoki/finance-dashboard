import streamlit as st

from utils.visuals import profitability_waterfall

st.title("Profitability")

if "pl_df" not in st.session_state:

    st.warning("Upload file first")
    st.stop()

df = st.session_state["pl_df"]


def total(category):

    return df[
        df["Category"] == category
    ]["Actual"].sum()


revenue = total("Revenue")

cost = total("Cost Of Sales")

gp = total("Gross Profit")

expense = (

    total("Personnel")

    + total("Professional")

    + total("Communication")

    + total("HR")

    + total("General")

    + total("Bad Debt")

    + total("Opex")

)

np = gp - expense

fig = profitability_waterfall(
    revenue,
    cost,
    gp,
    expense,
    np
)

st.plotly_chart(
    fig,
    use_container_width=True
)