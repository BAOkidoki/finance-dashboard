import streamlit as st

from utils.styles import load_styles

from utils.visuals import (
    variance_bar_chart,
    budget_actual_chart,
    interactive_insight_chart
)

from utils.insights import (
    top_variance_summary,
    top_saving_summary
)

load_styles()

# =====================================================
# PAGE TITLE
# =====================================================

st.title("📊 Variance Analysis")

# =====================================================
# VALIDATION
# =====================================================

if (
    "kpi_df" not in st.session_state
    or st.session_state["kpi_df"] is None
):

    st.warning(
        "Please upload a file first."
    )

    st.stop()

variance_df = st.session_state["kpi_df"].copy()

# =====================================================
# KPI CARDS
# =====================================================

total_budget = variance_df["Budget"].sum()

total_actual = variance_df["Actual"].sum()

total_variance = variance_df["Variance"].sum()

variance_pct = 0

if total_budget != 0:

    variance_pct = (
        total_variance /
        total_budget
    ) * 100

c1, c2, c3, c4 = st.columns(4)

with c1:

    st.metric(
        "Total Budget",
        f"LKR {total_budget:,.0f}"
    )

with c2:

    st.metric(
        "Total Actual",
        f"LKR {total_actual:,.0f}"
    )

with c3:

    st.metric(
        "Total Variance",
        f"LKR {total_variance:,.0f}"
    )

with c4:

    st.metric(
        "Variance %",
        f"{variance_pct:.2f}%"
    )

st.divider()

# =====================================================
# VARIANCE CHART
# =====================================================

# st.subheader(
#     "YTD Variance Analysis"
# )

# fig = variance_bar_chart(
#     variance_df
# )

# interactive_insight_chart(
#     fig,
#     variance_df
# )

# =====================================================
# BUDGET VS ACTUAL
# =====================================================

st.subheader(
    "YTD Budget vs Actual"
)

budget_fig = budget_actual_chart(
    variance_df
)

st.plotly_chart(
    budget_fig,
    use_container_width=True
)

# =====================================================
# EXECUTIVE COMMENTARY
# =====================================================

st.subheader(
    "Executive Insights"
)

try:

    st.info(
        top_variance_summary(
            variance_df
        )
    )

except:

    pass

try:

    st.success(
        top_saving_summary(
            variance_df
        )
    )

except:

    pass

# =====================================================
# TOP UNFAVOURABLE
# =====================================================

st.subheader(
    "Top 10 Unfavourable Variances"
)

top_unfavourable = (

    variance_df

    .sort_values(
        "Variance",
        ascending=False
    )

    .head(10)

)

st.dataframe(
    top_unfavourable,
    use_container_width=True,
    hide_index=True
)

# =====================================================
# TOP FAVOURABLE
# =====================================================

st.subheader(
    "Top 10 Favourable Variances"
)

top_favourable = (

    variance_df

    .sort_values(
        "Variance",
        ascending=True
    )

    .head(10)

)

st.dataframe(
    top_favourable,
    use_container_width=True,
    hide_index=True
)

# =====================================================
# KPI SOURCE VALUES
# =====================================================

with st.expander(
    "View KPI Source Values"
):

    st.dataframe(
        variance_df,
        use_container_width=True,
        hide_index=True
    )
