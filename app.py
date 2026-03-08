import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

st.set_page_config(
    page_title="📊 Telco Churn Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, #1e3a5f, #2d6a9f);
        padding: 20px; border-radius: 12px;
        color: white; text-align: center;
    }
    .metric-value { font-size: 2.2rem; font-weight: bold; }
    .metric-label { font-size: 0.9rem; opacity: 0.85; }
    .churn-high { color: #ff4b4b; font-weight: bold; }
    .churn-low  { color: #21c55d; font-weight: bold; }
    footer {visibility: hidden;}
    .block-container {padding-top: 1rem;}
</style>
""", unsafe_allow_html=True)

# ── HEADER ──────────────────────────────────────────────────────
st.markdown("## 📊 Telco Customer Churn Analysis Dashboard")
st.markdown("*Interactive analysis of 7,043 telecom customers — IBM Sample Dataset*")
st.divider()

# ── LOAD DATA ───────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df = df.dropna(subset=["TotalCharges"])
    df["tenure_band"] = pd.cut(
        df["tenure"],
        bins=[0, 12, 24, 36, 48, 60, 72],
        labels=["0-12m", "13-24m", "25-36m", "37-48m", "49-60m", "61-72m"]
    )
    df["ChurnBinary"] = (df["Churn"] == "Yes").astype(int)
    return df

try:
    df = load_data()
    data_loaded = True
except FileNotFoundError:
    data_loaded = False
    st.warning("⚠️ Place `WA_Fn-UseC_-Telco-Customer-Churn.csv` in the same folder and rerun.")
    uploaded = st.file_uploader("Or upload the CSV here:", type="csv")
    if uploaded:
        df = pd.read_csv(uploaded)
        df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
        df = df.dropna(subset=["TotalCharges"])
        df["tenure_band"] = pd.cut(df["tenure"], bins=[0,12,24,36,48,60,72],
            labels=["0-12m","13-24m","25-36m","37-48m","49-60m","61-72m"])
        df["ChurnBinary"] = (df["Churn"] == "Yes").astype(int)
        data_loaded = True

if not data_loaded:
    st.stop()

# ── SIDEBAR FILTERS ─────────────────────────────────────────────
st.sidebar.image("https://img.icons8.com/color/96/customer-insight.png", width=60)
st.sidebar.title("🔍 Filters")

gender_filter = st.sidebar.multiselect(
    "Gender", df["gender"].unique().tolist(),
    default=df["gender"].unique().tolist()
)
contract_filter = st.sidebar.multiselect(
    "Contract Type", df["Contract"].unique().tolist(),
    default=df["Contract"].unique().tolist()
)
internet_filter = st.sidebar.multiselect(
    "Internet Service", df["InternetService"].unique().tolist(),
    default=df["InternetService"].unique().tolist()
)
senior_filter = st.sidebar.multiselect(
    "Senior Citizen", [0, 1], default=[0, 1],
    format_func=lambda x: "Senior" if x == 1 else "Non-Senior"
)
payment_filter = st.sidebar.multiselect(
    "Payment Method", df["PaymentMethod"].unique().tolist(),
    default=df["PaymentMethod"].unique().tolist()
)

# Apply filters
filtered = df[
    df["gender"].isin(gender_filter) &
    df["Contract"].isin(contract_filter) &
    df["InternetService"].isin(internet_filter) &
    df["SeniorCitizen"].isin(senior_filter) &
    df["PaymentMethod"].isin(payment_filter)
]

st.sidebar.markdown(f"**Showing:** {len(filtered):,} of {len(df):,} customers")

# ── KPI CARDS ───────────────────────────────────────────────────
total = len(filtered)
churned = filtered[filtered["Churn"] == "Yes"].shape[0]
churn_pct = churned / total * 100 if total > 0 else 0
avg_monthly = filtered["MonthlyCharges"].mean()
monthly_revenue_lost = filtered[filtered["Churn"] == "Yes"]["MonthlyCharges"].sum()
avg_tenure_churned = filtered[filtered["Churn"] == "Yes"]["tenure"].mean()

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("👥 Total Customers", f"{total:,}")
k2.metric("⚠️ Churned", f"{churned:,}", delta=f"{churn_pct:.1f}%", delta_color="inverse")
k3.metric("📉 Churn Rate", f"{churn_pct:.1f}%")
k4.metric("💰 Avg Monthly Charge", f"${avg_monthly:.2f}")
k5.metric("💸 Revenue at Risk/mo", f"${monthly_revenue_lost:,.0f}")

st.divider()

# ── TABS ────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Overview",
    "🔍 Churn Drivers",
    "💰 Revenue Impact",
    "📋 Data Explorer"
])

# ══════════════════════════════════════════════
# TAB 1 — OVERVIEW
# ══════════════════════════════════════════════
with tab1:
    col1, col2 = st.columns(2)

    # Churn donut
    with col1:
        st.subheader("Overall Churn Distribution")
        churn_counts = filtered["Churn"].value_counts()
        fig = go.Figure(go.Pie(
            labels=churn_counts.index,
            values=churn_counts.values,
            hole=0.5,
            marker_colors=["#21c55d", "#ff4b4b"],
            textinfo="label+percent+value"
        ))
        fig.update_layout(height=350, margin=dict(t=20, b=20))
        st.plotly_chart(fig, use_container_width=True)

    # Churn by Contract
    with col2:
        st.subheader("Churned Customers by Contract Type")
        contract_churn = filtered[filtered["Churn"] == "Yes"]["Contract"].value_counts().reset_index()
        contract_churn.columns = ["Contract", "Churned"]
        fig2 = px.bar(
            contract_churn, x="Churned", y="Contract",
            orientation="h", color="Contract",
            color_discrete_sequence=["#ff4b4b", "#ff9900", "#21c55d"],
            text="Churned"
        )
        fig2.update_layout(height=350, showlegend=False, margin=dict(t=20, b=20))
        st.plotly_chart(fig2, use_container_width=True)

    # Churn % by Tenure
    st.subheader("📈 Churn Rate by Tenure Band")
    tenure_churn = filtered.groupby("tenure_band")["ChurnBinary"].mean().mul(100).reset_index()
    tenure_churn.columns = ["Tenure Band", "Churn Rate (%)"]
    fig3 = px.bar(
        tenure_churn, x="Tenure Band", y="Churn Rate (%)",
        color="Churn Rate (%)",
        color_continuous_scale=["#21c55d", "#ff9900", "#ff4b4b"],
        text=tenure_churn["Churn Rate (%)"].apply(lambda x: f"{x:.1f}%")
    )
    fig3.update_layout(height=320, margin=dict(t=20, b=20))
    st.plotly_chart(fig3, use_container_width=True)

# ══════════════════════════════════════════════
# TAB 2 — CHURN DRIVERS
# ══════════════════════════════════════════════
with tab2:
    col1, col2 = st.columns(2)

    # Payment Method donut
    with col1:
        st.subheader("Churned by Payment Method")
        pm_churn = filtered[filtered["Churn"] == "Yes"]["PaymentMethod"].value_counts().reset_index()
        pm_churn.columns = ["Payment Method", "Count"]
        fig4 = px.pie(
            pm_churn, names="Payment Method", values="Count",
            hole=0.4,
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        fig4.update_layout(height=350, margin=dict(t=20, b=20))
        st.plotly_chart(fig4, use_container_width=True)

    # Internet Service
    with col2:
        st.subheader("Churn Rate by Internet Service")
        internet_rate = filtered.groupby("InternetService")["ChurnBinary"].mean().mul(100).reset_index()
        internet_rate.columns = ["Internet Service", "Churn Rate (%)"]
        fig5 = px.bar(
            internet_rate, x="Internet Service", y="Churn Rate (%)",
            color="Churn Rate (%)",
            color_continuous_scale=["#21c55d", "#ff4b4b"],
            text=internet_rate["Churn Rate (%)"].apply(lambda x: f"{x:.1f}%")
        )
        fig5.update_layout(height=350, margin=dict(t=20, b=20))
        st.plotly_chart(fig5, use_container_width=True)

    # Service features heatmap
    st.subheader("🔥 Churn Rate Across All Service Features")
    service_features = ["OnlineSecurity", "OnlineBackup", "DeviceProtection",
                        "TechSupport", "StreamingTV", "StreamingMovies"]
    heatmap_data = []
    for feat in service_features:
        for val in filtered[feat].unique():
            rate = filtered[filtered[feat] == val]["ChurnBinary"].mean() * 100
            heatmap_data.append({"Feature": feat, "Value": val, "Churn Rate (%)": rate})
    hm_df = pd.DataFrame(heatmap_data)
    pivot = hm_df.pivot(index="Feature", columns="Value", values="Churn Rate (%)")
    fig6 = px.imshow(
        pivot, text_auto=".1f",
        color_continuous_scale=["#21c55d", "#ffcc00", "#ff4b4b"],
        aspect="auto"
    )
    fig6.update_layout(height=350, margin=dict(t=20, b=20))
    st.plotly_chart(fig6, use_container_width=True)

# ══════════════════════════════════════════════
# TAB 3 — REVENUE IMPACT
# ══════════════════════════════════════════════
with tab3:
    col1, col2 = st.columns(2)

    # Monthly charges distribution
    with col1:
        st.subheader("Monthly Charges: Churn vs Retained")
        fig7 = px.histogram(
            filtered, x="MonthlyCharges", color="Churn",
            nbins=40, barmode="overlay",
            color_discrete_map={"Yes": "#ff4b4b", "No": "#21c55d"},
            opacity=0.7
        )
        fig7.update_layout(height=350, margin=dict(t=20, b=20))
        st.plotly_chart(fig7, use_container_width=True)

    # Box plot
    with col2:
        st.subheader("Monthly Charges Boxplot by Churn")
        fig8 = px.box(
            filtered, x="Churn", y="MonthlyCharges",
            color="Churn",
            color_discrete_map={"Yes": "#ff4b4b", "No": "#21c55d"},
            points="outliers"
        )
        fig8.update_layout(height=350, margin=dict(t=20, b=20), showlegend=False)
        st.plotly_chart(fig8, use_container_width=True)

    # Revenue at risk by contract
    st.subheader("💸 Monthly Revenue Lost by Contract Type")
    rev_contract = filtered[filtered["Churn"] == "Yes"].groupby("Contract")["MonthlyCharges"].sum().reset_index()
    rev_contract.columns = ["Contract", "Revenue Lost ($)"]
    fig9 = px.bar(
        rev_contract, x="Contract", y="Revenue Lost ($)",
        color="Contract",
        color_discrete_sequence=["#ff4b4b", "#ff9900", "#21c55d"],
        text=rev_contract["Revenue Lost ($)"].apply(lambda x: f"${x:,.0f}")
    )
    fig9.update_layout(height=320, margin=dict(t=20, b=20), showlegend=False)
    st.plotly_chart(fig9, use_container_width=True)

# ══════════════════════════════════════════════
# TAB 4 — DATA EXPLORER
# ══════════════════════════════════════════════
with tab4:
    st.subheader("📋 Filtered Dataset")
    st.markdown(f"Showing **{len(filtered):,}** customers matching your filters")

    # Summary stats
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Numeric Summary**")
        st.dataframe(filtered[["tenure", "MonthlyCharges", "TotalCharges"]].describe().round(2))
    with col2:
        st.markdown("**Churn by Gender**")
        gender_churn = filtered.groupby(["gender", "Churn"]).size().unstack(fill_value=0)
        st.dataframe(gender_churn)

    st.markdown("**Full Data**")
    st.dataframe(filtered, use_container_width=True, height=400)

    # Download button
    csv = filtered.to_csv(index=False)
    st.download_button(
        "⬇️ Download Filtered Data as CSV",
        csv, "filtered_churn_data.csv", "text/csv"
    )

# ── FOOTER ──────────────────────────────────────────────────────
st.divider()
st.markdown(
    "*Dashboard built with Streamlit & Plotly | Dataset: IBM Telco Customer Churn | "
    "GitHub: [G-Rajeshwari](https://github.com/G-Rajeshwari)*"
)
