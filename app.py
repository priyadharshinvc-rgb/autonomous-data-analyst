import streamlit as st
import pandas as pd
import plotly.express as px
import tempfile

from core.query_engine import QueryEngine
from core.hypothesis_engine import HypothesisEngine
from core.analysis_engine import AnalysisEngine

# ---------------- CONFIG ----------------
st.set_page_config(page_title="Autonomous Analyst", layout="wide")

st.title("🤖 Autonomous Data Analyst")
st.markdown("### AI-powered insights from your data in seconds")
st.markdown("---")

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Controls")
uploaded_file = st.sidebar.file_uploader("Upload CSV", type=["csv"])
run_button = st.sidebar.button("🚀 Run Analysis")

# ---------------- MAIN ----------------
if uploaded_file:

    with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as tmp_file:
        tmp_file.write(uploaded_file.read())
        file_path = tmp_file.name

    df = pd.read_csv(file_path)

    # ---------------- KPI ----------------
    st.subheader("📊 Dataset Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Revenue", int(df["revenue"].sum()))
    col2.metric("Total Users", int(df["users"].sum()))
    col3.metric("Avg Churn", round(df["churn"].mean(), 2))

    # ---------------- CHARTS ----------------
    st.subheader("📈 Analytics Dashboard")

    col1, col2 = st.columns(2)

    with col1:
        rev_data = df.groupby("region")["revenue"].sum().reset_index()
        fig = px.bar(rev_data, x="region", y="revenue", color="region")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        churn_data = df.groupby("region")["churn"].mean().reset_index()
        fig2 = px.bar(churn_data, x="region", y="churn", color="region")
        st.plotly_chart(fig2, use_container_width=True)

    # ---------------- RUN ANALYSIS ----------------
    if run_button:

        engine = QueryEngine(file_path)
        hypo_engine = HypothesisEngine(engine)
        analysis_engine = AnalysisEngine(engine)

        st.subheader("🧠 AI Hypotheses")
        hypotheses = hypo_engine.generate_hypotheses()

        for h in hypotheses:
            st.write(f"• {h}")

        # ---------------- INSIGHTS ----------------
        st.subheader("📊 Key Insights")

        results = []

        for h in hypotheses:
            if "highest revenue" in h.lower():
                res = analysis_engine.validate_revenue_hypothesis()
                results.append(res["conclusion"])

            elif "highest churn" in h.lower():
                res = analysis_engine.validate_churn_hypothesis()
                results.append(res["conclusion"])

        results = list(set(results))

        for r in results:
            if "High" in r:
                st.success(r)
            elif "Medium" in r:
                st.warning(r)
            else:
                st.info(r)

        # ---------------- BUSINESS INSIGHT ----------------
        st.subheader("📌 Business Insight")

        insight_text = " ".join(results)

        if "revenue" in insight_text and "churn" in insight_text:
            st.error("⚠️ High revenue + high churn → retention problem")

        # ---------------- PRIORITY ----------------
        st.subheader("🚨 Priority Actions")

        if "revenue" in insight_text and "churn" in insight_text:
            st.error("🚨 Fix retention in high-revenue region")

        # ---------------- DEEP ANALYSIS ----------------
        st.subheader("🔍 Deep Analysis")

        for h in hypotheses:
            if "highest revenue" in h.lower():
                region = h.split()[0]
                details = analysis_engine.analyze_region_details(region)

                colA, colB, colC = st.columns(3)
                colA.metric("Revenue", int(details["total_revenue"]))
                colB.metric("Users", round(details["avg_users"], 2))
                colC.metric("Churn", round(details["avg_churn"], 2))

        # ---------------- ML ----------------
    st.subheader("🤖 ML Insights")

    ml = analysis_engine.predict_churn_model()

    users_impact = round(ml['users_impact'], 3)
    revenue_impact = round(ml['revenue_impact'], 3)

    st.write(f"Users impact on churn: {users_impact}")
    st.write(f"Revenue impact on churn: {revenue_impact}")

# 🔥 INTERPRETATION LAYER
    st.subheader("🧠 ML Interpretation")

    if users_impact > 0:
        st.warning(
            "⚠️ As user count increases, churn also increases. "
            "This suggests possible scaling issues such as poor user experience, "
            "slow service, or inability to handle high traffic."
    )

    if revenue_impact < 0:
        st.success(
            "✅ Higher revenue is associated with lower churn, "
            "indicating that high-value customers tend to stay longer."
    )

    if users_impact > 0 and revenue_impact >= 0:
        st.error(
            "🚨 Growth Risk Detected: Increasing users without improving retention "
            "could harm long-term business stability."
    )
        

