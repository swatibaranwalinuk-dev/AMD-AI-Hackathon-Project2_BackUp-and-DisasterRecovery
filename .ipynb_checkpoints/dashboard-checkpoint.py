import streamlit as st
import pandas as pd
from run_demo import run_agent

# Page setup
st.set_page_config(
    page_title="BDR AI Dashboard",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Intelligent Backup & Disaster Recovery Dashboard")
st.markdown("AI-powered analysis with real-time insights")

# Run button
if st.button("✅ Run Agent Analysis"):
    with st.spinner("Running analysis..."):
        output = run_agent(use_llm=True)

    st.success("✅ Analysis Complete")

    # Convert to DataFrames
    schedule_df = pd.DataFrame(output["schedule_recommendations"])
    integrity_df = pd.DataFrame(output["integrity_summary"])
    anomalies_df = pd.DataFrame(output["anomalies"])
    recovery_df = pd.DataFrame(output["recovery_plan"])

    # ✅ Top Metrics
    st.subheader("📊 Key Metrics")
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Assets", len(schedule_df))
    col2.metric("Failures", int((integrity_df["status"] == "FAIL").sum()))
    col3.metric("High Risk", int((anomalies_df["risk_level"] == "HIGH").sum()))
    col4.metric("Recovery Actions", len(recovery_df))

    # ✅ Tabs for structured UI
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📅 Schedule",
        "✅ Integrity",
        "🚨 Anomalies",
        "🔧 Recovery",
        "🧠 Summary"
    ])

    # ------------------------
    # TAB 1: Schedule
    # ------------------------
    with tab1:
        st.subheader("Backup Schedule Optimization")
        st.dataframe(schedule_df, use_container_width=True)

        st.bar_chart(
            schedule_df.set_index("asset_id")["recommended_frequency_hours"]
        )

    # ------------------------
    # TAB 2: Integrity
    # ------------------------
    with tab2:
        st.subheader("Integrity Status")

        # Color coding
        def color_status(val):
            if val == "FAIL":
                return "background-color: red"
            elif val == "WARN":
                return "background-color: orange"
            elif val == "PASS":
                return "background-color: green"
            return ""

        st.dataframe(
            integrity_df.style.applymap(color_status, subset=["status"]),
            use_container_width=True
        )

        st.bar_chart(integrity_df["status"].value_counts())

    # ------------------------
    # TAB 3: Anomalies
    # ------------------------
    with tab3:
        st.subheader("Anomaly Detection")

        st.dataframe(anomalies_df, use_container_width=True)

        st.bar_chart(
            anomalies_df.set_index("asset_id")["anomaly_score"]
        )

        st.subheader("⚠️ High Risk Alerts")

        for row in output["anomalies"]:
            if row["risk_level"] == "HIGH":
                st.error(
                    f"🔥 {row['asset_id']} → Score={row['anomaly_score']} | "
                    f"Ransomware={row['details']['suspected_ransomware']}"
                )
            elif row["risk_level"] == "MEDIUM":
                st.warning(f"⚠️ {row['asset_id']} → Medium Risk")

    # ------------------------
    # TAB 4: Recovery Plan
    # ------------------------
    with tab4:
        st.subheader("Recovery Plan")

        st.dataframe(recovery_df, use_container_width=True)

        st.bar_chart(
            recovery_df.set_index("asset_id")["estimated_rto_hours"]
        )

    # ------------------------
    # TAB 5: Executive Summary
    # ------------------------
    with tab5:
        st.subheader("AI Executive Summary")

        summary = output.get("executive_summary", "")

        if summary:
            st.markdown(summary)
        else:
            st.warning("No summary generated")