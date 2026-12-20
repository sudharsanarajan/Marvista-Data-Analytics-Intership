
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Marketing Funnel Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = (
    BASE_DIR / "data" / "processed"
    / "cleaned_marketing_events.csv"
)

# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------



st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0b1020;
    color: #f4f6ff;
}

[data-testid="stSidebar"] {
    background: #111a30;
    border-right: 1px solid #293958;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

.hero {
    background: linear-gradient(115deg, #182747, #30245d);
    padding: 28px;
    border-radius: 18px;
    border: 1px solid #46547e;
    margin-bottom: 25px;
}

.hero h1 {
    color: #ffffff !important;
    font-size: 32px;
    font-weight: 800;
}

.hero p {
    color: #d5def5 !important;
}

h1, h2, h3, h4, h5, h6,
p, label, span, .stMarkdown {
    color: #f1f5ff;
}

.section-title {
    font-size: 20px;
    font-weight: 700;
    color: #ffffff !important;
    margin: 18px 0 14px;
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span {
    color: #e8edff !important;
}

[data-baseweb="select"] > div {
    background-color: #1b2943 !important;
    border-color: #455779 !important;
    color: #ffffff !important;
}

[data-baseweb="select"] input,
[data-baseweb="select"] span {
    color: #ffffff !important;
}

[data-baseweb="select"] svg {
    fill: #ffffff !important;
}

[data-baseweb="popover"],
[data-baseweb="menu"],
[role="listbox"] {
    background: #17243c !important;
}

[role="option"] {
    background: #17243c !important;
    color: #ffffff !important;
}

[role="option"]:hover {
    background: #34476d !important;
    color: #ffffff !important;
}

[data-baseweb="tag"] {
    background: #51429b !important;
    border: 1px solid #8b7bea !important;
}

[data-baseweb="tag"] span {
    color: #ffffff !important;
}

div[data-testid="stMetric"] {
    background: #151f35;
    border: 1px solid #354565;
    padding: 17px;
    border-radius: 13px;
}

div[data-testid="stMetricLabel"] {
    color: #c2cce3 !important;
}

div[data-testid="stMetricValue"] {
    color: #ffffff !important;
}

.stTabs [data-baseweb="tab"] {
    color: #e0e7f7 !important;
    font-weight: 600;
}

.stTabs [data-baseweb="tab"][aria-selected="true"] {
    color: #b7a5ff !important;
}

[data-testid="stExpander"] {
    background: #151f35;
    border: 1px solid #354565;
    border-radius: 12px;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #ffffff !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid #354565;
    border-radius: 10px;
}

.stDownloadButton button {
    background: #6654c7 !important;
    color: #ffffff !important;
    border: 1px solid #9584ff !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
}

.stDownloadButton button:hover {
    background: #806de8 !important;
    color: #ffffff !important;
}

.stCaption, small {
    color: #aebbd6 !important;
}


/* ANALYSIS PERIOD - FULL DARK THEME */

/* Main date input container */
[data-testid="stDateInput"] {
    background-color: transparent !important;
}

/* Outer white box */
[data-testid="stDateInput"] > div,
[data-testid="stDateInput"] [data-baseweb="input"],
[data-testid="stDateInput"] [data-baseweb="base-input"] {
    background-color: #111827 !important;
    border: 1px solid #6476a0 !important;
    border-radius: 9px !important;
}

/* Actual date text field */
[data-testid="stDateInput"] input {
    background-color: #111827 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    caret-color: #ffffff !important;
}

/* Inner elements */
[data-testid="stDateInput"] div {
    background-color: #111827 !important;
}

/* Calendar icon */
[data-testid="stDateInput"] svg {
    color: #ffffff !important;
    fill: #ffffff !important;
}

/* Analysis Period label */
[data-testid="stDateInput"] label {
    color: #ffffff !important;
}

/* Focus effect */
[data-testid="stDateInput"] [data-baseweb="input"]:focus-within {
    border: 1px solid #9475F5 !important;
    box-shadow: 0 0 0 1px #9475F5 !important;
}


/* 2. DATA EXPLORER - EXPANDER HEADER */
[data-testid="stExpander"] {
    background-color: #17243c !important;
    border: 1px solid #6476a0 !important;
    border-radius: 12px !important;
}

[data-testid="stExpander"] details summary {
    background-color: #17243c !important;
    color: #ffffff !important;
}

[data-testid="stExpander"] details summary p,
[data-testid="stExpander"] details summary span {
    color: #ffffff !important;
}

[data-testid="stExpander"] details summary svg {
    color: #ffffff !important;
    fill: #ffffff !important;
}

/* 3. STREAMLIT TOP HEADER AND TOOLBAR */
[data-testid="stHeader"] {
    background-color: #0b1020 !important;
}

[data-testid="stToolbar"] {
    background-color: #0b1020 !important;
}

[data-testid="stToolbar"] button {
    color: #ffffff !important;
}

[data-testid="stToolbar"] svg {
    fill: #ffffff !important;
    color: #ffffff !important;
}



</style>
""", unsafe_allow_html=True)




# --------------------------------------------------
# DATA LOADING
# --------------------------------------------------

@st.cache_data
def load_data(file_path, modified_time):
    df = pd.read_csv(file_path)

    required = [
        "user_id", "event", "event_timestamp",
        "channel", "campaign", "device", "country"
    ]

    missing = [col for col in required if col not in df.columns]

    if missing:
        raise ValueError(
            "Missing required columns: " + ", ".join(missing)
        )

    df["event"] = df["event"].astype(str).str.lower().str.strip()

    for col in ["channel", "campaign", "device", "country"]:
        df[col] = df[col].fillna("Unknown").astype(str)

    df["event_timestamp"] = pd.to_datetime(
        df["event_timestamp"], errors="coerce"
    )

    df = df.dropna(
        subset=["user_id", "event", "event_timestamp"]
    )

    df = df.drop_duplicates(
        subset=["user_id", "event"]
    )

    return df


if not DATA_FILE.exists():
    st.error(
        "Cleaned dataset not found. Run src/clean_data.py first."
    )
    st.code("python src/clean_data.py")
    st.stop()

try:
    df = load_data(str(DATA_FILE), DATA_FILE.stat().st_mtime)
except Exception as error:
    st.error(f"Unable to load dataset: {error}")
    st.stop()


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.markdown("## 🎯 Control Center")
st.sidebar.caption("Marketing performance filters")

st.sidebar.markdown("---")

def filter_options(column):
    return sorted(df[column].dropna().unique().tolist())


selected_channels = st.sidebar.multiselect(
    "Marketing Channel",
    filter_options("channel"),
    default=filter_options("channel")
)

selected_devices = st.sidebar.multiselect(
    "Device Type",
    filter_options("device"),
    default=filter_options("device")
)

selected_campaigns = st.sidebar.multiselect(
    "Campaign",
    filter_options("campaign"),
    default=filter_options("campaign")
)

selected_countries = st.sidebar.multiselect(
    "Country",
    filter_options("country"),
    default=filter_options("country")
)

date_min = df["event_timestamp"].min().date()
date_max = df["event_timestamp"].max().date()

date_range = st.sidebar.date_input(
    "Analysis Period",
    value=(date_min, date_max),
    min_value=date_min,
    max_value=date_max
)

filtered = df[
    df["channel"].isin(selected_channels)
    & df["device"].isin(selected_devices)
    & df["campaign"].isin(selected_campaigns)
    & df["country"].isin(selected_countries)
].copy()

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range

    filtered = filtered[
        filtered["event_timestamp"].dt.date.between(
            start_date, end_date
        )
    ]

st.sidebar.markdown("---")
st.sidebar.caption("Marketing Funnel Intelligence | Analytics")



def style_chart(fig):
    fig.update_layout(
        font=dict(
            family="Inter",
            color="#F4F6FF",
            size=13
        ),
        title_font=dict(
            color="#FFFFFF",
            size=19
        ),
        legend=dict(
            font=dict(color="#F4F6FF")
        ),
        hoverlabel=dict(
            bgcolor="#1B2943",
            font=dict(color="#FFFFFF")
        ),
        paper_bgcolor="#0b1020",
        plot_bgcolor="#0b1020"
    )

    fig.update_xaxes(
        title_font=dict(color="#FFFFFF"),
        tickfont=dict(color="#E5EAF7"),
        gridcolor="#293958",
        zerolinecolor="#455779"
    )

    fig.update_yaxes(
        title_font=dict(color="#FFFFFF"),
        tickfont=dict(color="#E5EAF7"),
        gridcolor="#293958",
        zerolinecolor="#455779"
    )

    return fig




# --------------------------------------------------
# FUNNEL CALCULATIONS
# --------------------------------------------------

STAGES = [
    "ad_click",
    "landing_page",
    "signup",
    "purchase"
]

STAGE_LABELS = [
    "Ad Click",
    "Landing Page",
    "Signup",
    "Purchase"
]


def funnel_data(data):
    counts = []

    for stage in STAGES:
        users = data.loc[
            data["event"] == stage, "user_id"
        ].nunique()

        counts.append(users)

    result = pd.DataFrame({
        "Stage": STAGE_LABELS,
        "Users": counts
    })

    result["Previous Stage Users"] = (
        result["Users"].shift(1)
    )

    result["Stage Conversion (%)"] = (
        result["Users"]
        / result["Previous Stage Users"].replace(0, pd.NA)
        * 100
    )

    result["Overall Conversion (%)"] = (
        result["Users"]
        / counts[0] * 100 if counts[0] else 0
    )

    result["Drop-off Users"] = (
        result["Previous Stage Users"] - result["Users"]
    )

    result["Drop-off (%)"] = (
        result["Drop-off Users"]
        / result["Previous Stage Users"].replace(0, pd.NA)
        * 100
    )

    return result.fillna(0)


def segment_analysis(data, column):
    rows = []

    for name, group in data.groupby(column):
        users = {
            stage: group.loc[
                group["event"] == stage, "user_id"
            ].nunique()
            for stage in STAGES
        }

        clicks = users["ad_click"]
        purchases = users["purchase"]

        rows.append({
            "Segment": name,
            "Ad Clicks": clicks,
            "Landing Page": users["landing_page"],
            "Signups": users["signup"],
            "Purchases": purchases,
            "Conversion Rate (%)": (
                purchases / clicks * 100 if clicks else 0
            )
        })

    return pd.DataFrame(rows)


funnel = funnel_data(filtered)
channel_data = segment_analysis(filtered, "channel")
device_data = segment_analysis(filtered, "device")
campaign_data = segment_analysis(filtered, "campaign")

total_users = filtered.loc[
    filtered["event"] == "ad_click", "user_id"
].nunique()

total_purchases = filtered.loc[
    filtered["event"] == "purchase", "user_id"
].nunique()

conversion = (
    total_purchases / total_users * 100
    if total_users else 0
)

largest_drop = funnel.loc[
    funnel["Drop-off (%)"].idxmax()
] if total_users else None


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>📊 Marketing Funnel Intelligence</h1>
    <p>
        Advanced analytics platform for customer journey,
        conversion optimization and marketing performance.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

st.markdown('<div class="section-title">Executive Overview</div>',
            unsafe_allow_html=True)

k1, k2, k3, k4 = st.columns(4)

with k1:
    st.metric("Total Visitors", f"{total_users:,}")

with k2:
    st.metric("Total Purchases", f"{total_purchases:,}")

with k3:
    st.metric("Overall Conversion", f"{conversion:.2f}%")

with k4:
    drop_label = (
        largest_drop["Stage"]
        if largest_drop is not None else "N/A"
    )
    st.metric("Largest Drop-off", drop_label)

st.caption(
    f"Showing {len(filtered):,} filtered events "
    f"from {filtered['user_id'].nunique():,} unique users."
)


# --------------------------------------------------
# TABS
# --------------------------------------------------

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📈 Funnel Analysis",
    "🎯 Channel Intelligence",
    "💻 Device Analytics",
    "📣 Campaign Performance",
    "💡 Business Insights"
])


# --------------------------------------------------
# TAB 1 - FUNNEL
# --------------------------------------------------

with tab1:

    st.markdown("### Customer Journey Analysis")

    left, right = st.columns([1.5, 1])

    with left:
        fig = go.Figure(go.Funnel(
            y=funnel["Stage"],
            x=funnel["Users"],
            textinfo="value+percent initial",
            marker={
                "color": ["#7867F5", "#9475F5",
                          "#B184F2", "#D09BF4"]
            },
            connector={"line": {"color": "#66718e"}}
        ))

        fig.update_layout(
            title="Customer Conversion Funnel",
            template="plotly_dark",
            paper_bgcolor="#0b1020",
            plot_bgcolor="#0b1020",
            height=420,
            margin=dict(l=15, r=15, t=60, b=15)
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


    with right:
        st.markdown("#### Funnel Performance")

        st.dataframe(
            funnel.round(2),
            use_container_width=True,
            hide_index=True
        )

        st.markdown("""
        <div style="
            background-color: #17243c;
            color: #ffffff;
            padding: 15px;
            border-radius: 10px;
            border: 1px solid #455779;
            font-size: 14px;
        ">
            <b style="color: #b7a5ff;">Stage Conversion:</b>
            This measures the percentage of users progressing
            from the previous stage to the next stage.
        </div>
        """, unsafe_allow_html=True)


    st.markdown("### Stage Drop-off Analysis")

    drop_chart = px.bar(
        funnel.iloc[1:],
        x="Stage",
        y="Drop-off (%)",
        color="Drop-off (%)",
        color_continuous_scale="Purples",
        text_auto=".1f",
        title="Percentage of Users Lost at Each Transition"
    )

    drop_chart.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1020",
        plot_bgcolor="#0b1020",
        #coloraxis_showscale=False
    )

    st.plotly_chart(
        style_chart(drop_chart),
        use_container_width=True
    )



# --------------------------------------------------
# TAB 2 - CHANNEL
# --------------------------------------------------

with tab2:

    st.markdown("### Marketing Channel Intelligence")

    if not channel_data.empty:

        left, right = st.columns(2)

        with left:
            fig = px.bar(
                channel_data.sort_values("Conversion Rate (%)"),
                x="Conversion Rate (%)",
                y="Segment",
                orientation="h",
                color="Conversion Rate (%)",
                color_continuous_scale="Purples",
                text_auto=".2f",
                title="Purchase Conversion by Channel"
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="#0b1020",
                plot_bgcolor="#0b1020",
                coloraxis_showscale=False
            )

            st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


        with right:
            fig = px.bar(
                channel_data,
                x="Segment",
                y=["Ad Clicks", "Purchases"],
                barmode="group",
                title="Visitors vs Purchases by Channel"
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="#0b1020",
                plot_bgcolor="#0b1020"
            )

            st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


        st.markdown("#### Channel Performance Table")

        st.dataframe(
            channel_data.round(2),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No channel data available for these filters.")


# --------------------------------------------------
# TAB 3 - DEVICE
# --------------------------------------------------

with tab3:

    st.markdown("### Device Behaviour Analysis")

    if not device_data.empty:

        left, right = st.columns(2)

        with left:
            fig = px.bar(
                device_data,
                x="Segment",
                y="Conversion Rate (%)",
                color="Segment",
                text_auto=".2f",
                title="Conversion Rate by Device"
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="#0b1020",
                plot_bgcolor="#0b1020",
                showlegend=False
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )


        with right:
            fig = px.bar(
                device_data,
                x="Segment",
                y=["Ad Clicks", "Signups", "Purchases"],
                barmode="group",
                title="Device Funnel Comparison"
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="#0b1020",
                plot_bgcolor="#0b1020"
            )

            st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


        st.dataframe(
            device_data.round(2),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No device data available for these filters.")


# --------------------------------------------------
# TAB 4 - CAMPAIGN
# --------------------------------------------------

with tab4:

    st.markdown("### Campaign Performance")

    if not campaign_data.empty:

        fig = px.bar(
            campaign_data.sort_values("Conversion Rate (%)"),
            x="Conversion Rate (%)",
            y="Segment",
            orientation="h",
            color="Conversion Rate (%)",
            color_continuous_scale="Viridis",
            text_auto=".2f",
            title="Campaign Purchase Conversion"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0b1020",
            plot_bgcolor="#0b1020",
            coloraxis_showscale=False
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )


        st.dataframe(
            campaign_data.round(2),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No campaign data available for these filters.")


# --------------------------------------------------
# TAB 5 - BUSINESS INSIGHTS
# --------------------------------------------------

with tab5:

    st.markdown("### Automated Business Intelligence")

    if total_users == 0:

        st.warning(
            "No ad-click users found. Adjust the sidebar filters."
        )

    else:

        st.markdown(
            f"""
            <div class="insight-card">
                <h4>📉 Funnel Leakage</h4>
                <p>
                    The largest percentage drop-off occurs at
                    <b>{largest_drop['Stage']}</b>,
                    with a drop-off rate of
                    <b>{largest_drop['Drop-off (%)']:.2f}%</b>.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if not channel_data.empty:

            best_channel = channel_data.loc[
                channel_data["Conversion Rate (%)"].idxmax()
            ]

            worst_channel = channel_data.loc[
                channel_data["Conversion Rate (%)"].idxmin()
            ]

            st.markdown(
                f"""
                <div class="insight-card">
                    <h4>🏆 Best Marketing Channel</h4>
                    <p>
                        {best_channel['Segment']} has the highest
                        purchase conversion rate at
                        {best_channel['Conversion Rate (%)']:.2f}%.
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.markdown(
                f"""
                <div class="insight-card">
                    <h4>⚠️ Improvement Opportunity</h4>
                    <p>
                        {worst_channel['Segment']} has the lowest
                        purchase conversion rate at
                        {worst_channel['Conversion Rate (%)']:.2f}%.
                        Review its campaign targeting and landing-page
                        experience.
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

        if not device_data.empty:

            best_device = device_data.loc[
                device_data["Conversion Rate (%)"].idxmax()
            ]

            st.markdown(
                f"""
                <div class="insight-card">
                    <h4>💻 Device Opportunity</h4>
                    <p>
                        {best_device['Segment']} has the highest
                        purchase conversion rate at
                        {best_device['Conversion Rate (%)']:.2f}%.
                        Compare the user experience across devices.
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("### Recommended Business Actions")

        recommendations = [
            "Investigate the largest funnel drop-off before making marketing changes.",
            "Review landing-page content and signup experience to identify friction.",
            "Compare campaign targeting and conversion performance across channels.",
            "Check mobile and desktop usability using device-level results.",
            "Run controlled experiments before applying major changes."
        ]

        for index, recommendation in enumerate(recommendations, 1):
            st.markdown(
                f"**{index}.** {recommendation}"
            )

        st.caption(
            "These insights are generated from the currently filtered "
            "dataset. The dataset is synthetic, so findings are "
            "demonstrations, not real market performance."
        )


# --------------------------------------------------
# DATA EXPLORER & DOWNLOAD
# --------------------------------------------------

st.markdown("---")
st.markdown("### 🔍 Data Explorer")

with st.expander("View filtered event records"):

    st.dataframe(
        filtered.sort_values("event_timestamp", ascending=False),
        use_container_width=True,
        hide_index=True
    )

    csv_data = filtered.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇ Download Filtered Dataset",
        data=csv_data,
        file_name="filtered_marketing_events.csv",
        mime="text/csv"
    )

st.markdown("---")

st.caption(
    "Marketing Funnel Intelligence | Mavrista Technologies "
    "| Data Analytics Internship | 2026"
)

