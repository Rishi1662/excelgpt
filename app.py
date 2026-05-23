import streamlit as st
import os

from agents.orchestrator_agent import OrchestratorAgent


# PAGE CONFIG
st.set_page_config(
    page_title="ExcelGPT AI Analyst",
    layout="wide",
    page_icon="📊"
)


# CUSTOM STYLING
st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

h1, h2, h3 {
    color: #00FFAA;
}

.stButton>button {
    background-color: #00FFAA;
    color: black;
    border-radius: 10px;
    font-weight: bold;
}

.css-1d391kg {
    background-color: #161B22;
}

</style>
""", unsafe_allow_html=True)


# TITLE
st.title("🚀 ExcelGPT – Agentic AI Data Analyst")


# DESCRIPTION
st.markdown("""
### 🤖 Autonomous Multi-Agent Data Analysis System

Upload any Excel file and let autonomous AI agents:

- Analyze datasets
- Detect patterns
- Generate visualizations
- Extract business insights
- Build automated reports
- Create enterprise analytics dashboards

""")


# SIDEBAR
st.sidebar.title("⚡ AI Agent Workflow")

st.sidebar.info("""
### Multi-Agent Pipeline

1️⃣ Upload Excel File

2️⃣ Data Cleaning Agent

3️⃣ Schema Detection Agent

4️⃣ Visualization Agent

5️⃣ Insight Generation Agent

6️⃣ Report Generation Agent

7️⃣ Dashboard Rendering
""")


# FILE UPLOAD
uploaded_file = st.file_uploader(
    "📂 Upload Excel File",
    type=["xlsx", "xls"]
)


if uploaded_file:

    # CREATE FOLDERS
    os.makedirs("uploads", exist_ok=True)

    file_path = f"uploads/{uploaded_file.name}"

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())


    st.success("✅ File Uploaded Successfully")


    # STATUS SECTION
    status = st.empty()

    status.info("📥 Initializing AI Agents...")


    # LOAD AGENT
    agent = OrchestratorAgent()


    # AGENT WORKFLOW STATUS
    status.info("🧹 Cleaner Agent Processing Dataset...")

    status.info("🧠 Schema Agent Understanding Structure...")

    status.info("📊 Visualization Agent Generating Charts...")

    status.info("🤖 Insight Agent Generating Business Insights...")

    status.info("📄 Report Agent Building Final Report...")


    # EXECUTE AGENT
    result = agent.execute(file_path)

    status.success("✅ AI Analysis Completed Successfully")


    # METRICS DASHBOARD
    st.subheader("📈 Dataset Metrics")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Rows",
        result["shape"][0]
    )

    col2.metric(
        "Columns",
        result["shape"][1]
    )

    col3.metric(
        "Charts Generated",
        len(result["charts"])
    )


    # SCHEMA
    st.subheader("📌 Dataset Schema")

    st.json(result["schema"])


    # VALIDATION ISSUES
    st.subheader("⚠ Validation Issues")

    if result["issues"]:

        for issue in result["issues"]:
            st.warning(issue)

    else:
        st.success("✅ No major validation issues detected")


    # AI INSIGHTS
    st.subheader("🧠 AI Insights")

    st.write(result["insights"])


    # CHARTS
    st.subheader("📊 Generated Visualizations")

    for chart in result["charts"]:

        with open(chart, "r", encoding="utf-8") as f:

            st.components.v1.html(
                f.read(),
                height=500
            )


    # FINAL REPORT
    st.subheader("📄 Final AI Report")

    st.text(result["report"])


    # DOWNLOAD BUTTON
    st.download_button(
        label="⬇ Download AI Report",
        data=result["report"],
        file_name="AI_Report.txt",
        mime="text/plain"
    )


    # CONVERSATIONAL AI SECTION
    st.subheader("💬 Ask Questions About Your Dataset")

    user_question = st.text_input(
        "Example: Which region has highest sales?"
    )

    if user_question:

        st.info(
            f"🤖 AI Response: "
            f"This feature can be extended using Gemini + DataFrame querying."
        )