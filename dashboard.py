import streamlit as st
import pandas as pd
from run_demo import run_agent, chat_with_agent

# ✅ Page configuration
st.set_page_config(page_title="BDR AI Dashboard", layout="wide")

st.title("🚀 Intelligent BDR Dashboard")

# ✅ Create Tabs
tab1, tab2 = st.tabs(["📊 Analysis Dashboard", "💬 Chat Assistant"])

# =====================================================
# ✅ TAB 1 — ANALYSIS DASHBOARD
# =====================================================
with tab1:

    st.header("Run BDR Analysis")

    if st.button("Run Agent Analysis"):

        with st.spinner("Running analysis..."):
            output = run_agent(use_llm=True)

        st.success("✅ Analysis Complete")

        # ✅ Show raw output
        st.subheader("📦 Raw Output")
        st.json(output)

        # ✅ Executive Summary
        if output.get("executive_summary"):
            st.subheader("🧠 Executive Summary")
            st.markdown(output["executive_summary"])

        # ✅ Convert to DataFrame safely
        schedule_df = pd.DataFrame(output.get("schedule_recommendations", []))
        anomalies_df = pd.DataFrame(output.get("anomalies", []))

        if not schedule_df.empty:
            st.subheader("📅 Schedule")
            st.dataframe(schedule_df)

        if not anomalies_df.empty:
            st.subheader("🚨 Anomalies")
            st.dataframe(anomalies_df)

            # ✅ Chart
            st.bar_chart(
                anomalies_df.set_index("asset_id")["anomaly_score"]
            )

# =====================================================
# ✅ TAB 2 — CHAT ASSISTANT
# =====================================================
with tab2:

    st.header("💬 AI Chat Assistant")

    st.write("Ask questions about risks, backups, recovery plans, etc.")

    # ✅ Initialize chat memory
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # ✅ Input box
    user_question = st.text_input("Enter your question:")

    # ✅ Send button
    if st.button("Send Query"):

        if user_question.strip():

            # Save user message
            st.session_state.chat_history.append(("user", user_question))

            # Get AI response
            response = chat_with_agent(user_question)

            # Save AI response
            st.session_state.chat_history.append(("ai", response))

    # ✅ Display conversation
    st.subheader("Conversation")

    for role, message in st.session_state.chat_history:
        if role == "user":
            st.markdown(f"🧑 **You:** {message}")
        else:
            st.markdown(f"🤖 **AI:** {message}")