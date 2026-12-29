
from pathlib import Path
import json

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Cohort Retention Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# PATH CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"



# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main dashboard */
.stApp {
    background-color: #0B1020 !important;
    color: #F4F6FF !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #111A2E !important;
}

/* General headings and text */
h1, h2, h3, h4, h5, p, label {
    color: #F4F6FF !important;
}

/* Sidebar information box */
[data-testid="stSidebar"] [data-testid="stAlert"] {
    background-color: #17243B !important;
    border: 1px solid #6547C8 !important;
}

[data-testid="stSidebar"] [data-testid="stAlert"] p,
[data-testid="stSidebar"] [data-testid="stAlert"] div,
[data-testid="stSidebar"] [data-testid="stAlert"] span {
    color: #FFFFFF !important;
}

/* Dashboard tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
}

.stTabs button[role="tab"] {
    background-color: #17243B !important;
    color: #FFFFFF !important;
    border-radius: 8px;
    padding: 10px 18px;
}

.stTabs button[role="tab"] p,
.stTabs button[role="tab"] span {
    color: #FFFFFF !important;
}

.stTabs button[role="tab"][aria-selected="true"] {
    background-color: #6547C8 !important;
    color: #FFFFFF !important;
}

/* Text and headings inside dashboard tabs */
.stTabs h1,
.stTabs h2,
.stTabs h3,
.stTabs h4,
.stTabs p,
.stTabs label {
    color: #F4F6FF !important;
}

/* KPI cards */
[data-testid="stMetric"] {
    background-color: #17243B !important;
    border: 1px solid #293958 !important;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
}

/* Sidebar select boxes */
[data-testid="stSidebar"] [data-baseweb="select"] {
    color: #FFFFFF !important;
}

/* Download CSV button */
[data-testid="stDownloadButton"] button {
    background-color: #6547C8 !important;
    color: #FFFFFF !important;
    border: 1px solid #8066E8 !important;
    border-radius: 8px !important;
}

[data-testid="stDownloadButton"] button p,
[data-testid="stDownloadButton"] button span {
    color: #FFFFFF !important;
}

[data-testid="stDownloadButton"] button:hover {
    background-color: #8066E8 !important;
    border-color: #A18CFF !important;
}

/* General buttons */
.stButton button {
    background-color: #6547C8 !important;
    color: #FFFFFF !important;
}

/* Data tables */
[data-testid="stDataFrame"] {
    border: 1px solid #293958;
    border-radius: 10px;
}

/* Page header */
[data-testid="stHeader"] {
    background-color: #0B1020 !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# COMMON PLOTLY CHART STYLE
# --------------------------------------------------

def style_chart(fig):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1020",
        plot_bgcolor="#0B1020",
        font=dict(
            family="Arial",
            color="#FFFFFF",
            size=13
        ),
        title_font=dict(
            color="#FFFFFF",
            size=20
        ),
        legend=dict(
            font=dict(color="#FFFFFF")
        ),
        hoverlabel=dict(
            bgcolor="#17243B",
            font=dict(color="#FFFFFF")
        )
    )

    fig.update_xaxes(
        title_font=dict(color="#FFFFFF"),
        tickfont=dict(color="#FFFFFF"),
        gridcolor="#293958"
    )

    fig.update_yaxes(
        title_font=dict(color="#FFFFFF"),
        tickfont=dict(color="#FFFFFF"),
        gridcolor="#293958"
    )

    return fig



# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    retention_path = DATA_DIR / "cohort_retention_matrix.csv"
    summary_path = DATA_DIR / "cohort_summary.csv"
    insights_path = REPORT_DIR / "cohort_business_insights.json"

    if not retention_path.exists():
        raise FileNotFoundError(
            "Cohort retention matrix is missing. "
            "Run cohort_analysis.py first."
        )

    retention = pd.read_csv(
        retention_path,
        index_col=0
    )

    retention.index = retention.index.astype(str)

    retention.columns = [
        int(str(column).replace("Month ", ""))
        for column in retention.columns
    ]

    retention = retention.apply(
        pd.to_numeric,
        errors="coerce"
    )

    retention = retention.reindex(
        sorted(retention.columns),
        axis=1
    )

    summary = pd.DataFrame()

    if summary_path.exists():
        summary = pd.read_csv(summary_path)

    insights = {}

    if insights_path.exists():
        with open(insights_path, "r", encoding="utf-8") as file:
            insights = json.load(file)

    return retention, summary, insights


# --------------------------------------------------
# ERROR HANDLING
# --------------------------------------------------

try:
    retention, cohort_summary, insights = load_data()

except Exception as error:
    st.error(f"Unable to load project data: {error}")
    st.info(
        "Please run clean_data.py, cohort_analysis.py "
        "and business_insights.py before starting the dashboard."
    )
    st.stop()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("📊 Cohort Intelligence")

st.sidebar.caption(
    "Customer Purchase Retention Analytics"
)

st.sidebar.divider()

st.sidebar.subheader("Dashboard Filters")

cohort_options = retention.index.tolist()

selected_cohorts = st.sidebar.multiselect(
    "Select Cohorts",
    options=cohort_options,
    default=cohort_options
)

month_options = list(retention.columns)

selected_months = st.sidebar.multiselect(
    "Select Cohort Age",
    options=month_options,
    default=month_options,
    format_func=lambda value: f"Month {value}"
)

st.sidebar.divider()

st.sidebar.markdown("""
<div style="
    background-color: #17243B;
    color: #FFFFFF;
    border: 1px solid #6547C8;
    border-radius: 10px;
    padding: 16px;
    font-size: 15px;
    line-height: 1.6;
">
    Cohorts are grouped by each customer's
    first recorded purchase month.
</div>
""", unsafe_allow_html=True)


st.sidebar.caption(
    "Dataset: Online Retail II"
)


# --------------------------------------------------
# APPLY FILTERS
# --------------------------------------------------

filtered_retention = retention.loc[
    selected_cohorts,
    selected_months
] if selected_cohorts and selected_months else pd.DataFrame(
    index=selected_cohorts,
    columns=selected_months
)

filtered_retention = filtered_retention.apply(
    pd.to_numeric,
    errors="coerce"
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("Customer Cohort Retention Intelligence")

st.markdown(
    "Analyze customer purchasing behavior, "
    "retention patterns and cohort performance."
)

st.caption(
    "Purchase-based cohort analysis | Online Retail II dataset"
)

st.divider()


# --------------------------------------------------
# KPI CALCULATIONS
# --------------------------------------------------

month_1 = retention[1].dropna() if 1 in retention.columns else pd.Series(dtype=float)
month_3 = retention[3].dropna() if 3 in retention.columns else pd.Series(dtype=float)
month_6 = retention[6].dropna() if 6 in retention.columns else pd.Series(dtype=float)

avg_month_1 = month_1.mean()
avg_month_3 = month_3.mean()
avg_month_6 = month_6.mean()

total_cohorts = len(retention)

latest_month = max(retention.columns) if len(retention.columns) else 0

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

kpi1.metric(
    "Total Cohorts",
    f"{total_cohorts:,}"
)

kpi2.metric(
    "Avg Month 1 Retention",
    f"{avg_month_1:.2f}%" if pd.notna(avg_month_1) else "N/A"
)

kpi3.metric(
    "Avg Month 3 Retention",
    f"{avg_month_3:.2f}%" if pd.notna(avg_month_3) else "N/A"
)

kpi4.metric(
    "Latest Cohort Age",
    f"Month {latest_month}"
)


# --------------------------------------------------
# DASHBOARD TABS
# --------------------------------------------------

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📈 Retention Overview",
    "🔥 Cohort Heatmap",
    "📊 Retention Trends",
    "💡 Business Insights",
    "📁 Data Explorer"
])


# ==================================================
# TAB 1 - RETENTION OVERVIEW
# ==================================================

with tab1:

    st.subheader("Retention Performance Overview")

    left, right = st.columns(2)

    with left:

        st.markdown("#### Average Retention by Month")

        average_data = retention.mean(axis=0).reset_index()

        average_data.columns = [
            "Cohort Age",
            "Retention"
        ]

        average_data["Cohort Age"] = (
            "Month " + average_data["Cohort Age"].astype(str)
        )

        fig = px.bar(
            average_data,
            x="Cohort Age",
            y="Retention",
            text="Retention",
            title="Average Customer Retention"
        )

        fig.update_traces(
            texttemplate="%{text:.1f}%",
            textposition="outside"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0B1020",
            plot_bgcolor="#0B1020",
            font_color="#FFFFFF",
            title_font_color="#FFFFFF"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


    with right:

        st.markdown("#### Retention by Cohort Age")

        average_values = retention.mean(axis=0)

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=[f"Month {m}" for m in average_values.index],
                y=average_values.values,
                mode="lines+markers",
                name="Average Retention",
                line=dict(width=3),
                marker=dict(size=9)
            )
        )

        fig.update_layout(
            title="Customer Retention Trend",
            template="plotly_dark",
            paper_bgcolor="#0B1020",
            plot_bgcolor="#0B1020",
            font_color="#FFFFFF",
            yaxis_title="Retention (%)",
            xaxis_title="Cohort Age"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


    st.markdown("#### Retention Summary")

    summary_data = pd.DataFrame({
        "Cohort Age": [
            f"Month {month}"
            for month in average_values.index
        ],
        "Average Retention (%)": [
            round(value, 2)
            for value in average_values.values
        ]
    })

    st.dataframe(
        summary_data,
        use_container_width=True,
        hide_index=True
    )


# ==================================================
# TAB 2 - COHORT HEATMAP
# ==================================================

with tab2:

    st.subheader("Customer Cohort Retention Heatmap")

    if not filtered_retention.empty:

        heatmap_data = filtered_retention.copy()

        heatmap_data.columns = [
            f"Month {column}"
            for column in heatmap_data.columns
        ]

        fig = px.imshow(
            heatmap_data,
            text_auto=".1f",
            aspect="auto",
            color_continuous_scale="Purples",
            labels={
                "x": "Cohort Age",
                "y": "Acquisition Cohort",
                "color": "Retention (%)"
            },
            title="Cohort Retention Matrix"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0B1020",
            plot_bgcolor="#0B1020",
            font_color="#FFFFFF",
            title_font_color="#FFFFFF"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


        st.caption(
            "Blank cells indicate cohort ages that have not yet been observed."
        )

    else:

        st.warning(
            "Select at least one cohort and one cohort age "
            "from the sidebar."
        )


# ==================================================
# TAB 3 - RETENTION TRENDS
# ==================================================

with tab3:

    st.subheader("Cohort Retention Comparison")

    if not filtered_retention.empty:

        trend_data = (
            filtered_retention
            .reset_index(names="Cohort")
            .melt(
                id_vars="Cohort",
                var_name="Month",
                value_name="Retention"
            )
            .dropna()
        )

        trend_data["Month"] = (
            "Month " + trend_data["Month"].astype(str)
        )

        fig = px.line(
            trend_data,
            x="Month",
            y="Retention",
            color="Cohort",
            markers=True,
            title="Retention Trends Across Cohorts"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0B1020",
            plot_bgcolor="#0B1020",
            font_color="#FFFFFF",
            yaxis_title="Retention (%)",
            xaxis_title="Cohort Age",
            legend_title="Cohort"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


    else:

        st.warning(
            "Select cohorts and cohort ages using the sidebar."
        )


# ==================================================
# TAB 4 - BUSINESS INSIGHTS
# ==================================================

with tab4:

    st.subheader("Business Intelligence & Insights")

    average_retention = insights.get(
        "average_retention_by_month",
        {}
    )

    performance = insights.get(
        "cohort_performance",
        {}
    )

    observations = insights.get(
        "business_observations",
        []
    )

    st.markdown("#### Average Retention")

    if average_retention:

        avg_df = pd.DataFrame({
            "Cohort Age": list(average_retention.keys()),
            "Retention (%)": list(average_retention.values())
        })

        st.dataframe(
            avg_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No average retention insights available.")

    st.markdown("#### Best and Lowest Performing Cohorts")

    if performance:

        performance_rows = []

        for month, details in performance.items():

            performance_rows.append({
                "Cohort Age": month,
                "Best Cohort": details["best_cohort"],
                "Best Retention (%)": details["best_retention"],
                "Lowest Cohort": details["lowest_cohort"],
                "Lowest Retention (%)": details["lowest_retention"],
                "Cohorts Compared": details["cohorts_compared"]
            })

        st.dataframe(
            pd.DataFrame(performance_rows),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No cohort performance comparisons available.")

    st.markdown("#### Business Observations")

    if observations:

        for number, observation in enumerate(
            observations,
            start=1
        ):

            st.markdown(
                f"**{number}.** {observation}"
            )

    else:

        st.info(
            "Run business_insights.py to generate observations."
        )

    largest_drop = insights.get(
        "largest_retention_drop"
    )

    if largest_drop:

        st.markdown("#### Largest Average Retention Decline")

        st.metric(
            largest_drop["period"],
            f"{largest_drop['percentage_point_drop']:.2f} percentage points"
        )


# ==================================================
# TAB 5 - DATA EXPLORER
# ==================================================

with tab5:

    st.subheader("Cohort Data Explorer")

    st.markdown(
        "Explore and download the cohort retention matrix."
    )

    st.dataframe(
        retention,
        use_container_width=True
    )

    csv_data = retention.to_csv().encode("utf-8")

    st.download_button(
        label="⬇️ Download Retention Matrix CSV",
        data=csv_data,
        file_name="cohort_retention_matrix.csv",
        mime="text/csv"
    )

    if not cohort_summary.empty:

        st.markdown("#### Cohort Summary Dataset")

        st.dataframe(
            cohort_summary,
            use_container_width=True,
            hide_index=True
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Customer Cohort Retention Intelligence Dashboard | "
    "Data Analytics Internship Project"
)

st.caption(
    "Note: Cohorts are based on first purchase month, "
    "not customer registration date. "
    "Retention is descriptive and does not establish causation."
)

