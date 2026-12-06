
import streamlit as st
from datetime import date
from pathlib import Path

from financial_researcher.crew import FinancialResearcher
from financial_researcher.event_tracker import ResearchEventListener

@st.cache_resource
def get_event_listener():
    return ResearchEventListener()


event_listener = get_event_listener()


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Financial Intelligence",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM STYLING ----------------

st.markdown("""
<style>
    .stApp {
        background-color: #0E1117;
    }
    h1, h2, h3 {
        color: #E8EDF5;
    }
    .subtitle {
        color: #9CA3AF;
        font-size: 16px;
    }
    div.stButton > button {
        background-color: #16A085;
        color: white;
        border-radius: 8px;
        border: none;
        font-weight: 600;
        padding: 10px 20px;
    }
    div.stButton > button:hover {
        background-color: #117A65;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("📊 FinResearch AI")
    st.caption("Multi-Agent Financial Intelligence")
    st.divider()

    st.subheader("Navigation")
    st.write("🏠 Research Dashboard")
    st.write("📑 Research Reports")

    st.divider()
    st.subheader("About")
    st.caption(
        "An AI-powered financial research system "
        "built using CrewAI and Streamlit."
    )

    st.divider()
    st.caption("Powered by CrewAI")

# ---------------- MAIN DASHBOARD ----------------

st.title("Financial Research Dashboard")

st.markdown(
    '<p class="subtitle">Your AI-powered financial research workspace.</p>',
    unsafe_allow_html=True
)

st.divider()

# Dashboard metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("AI Agents", "2")

with col2:
    st.metric("Workflow", "Sequential")

with col3:
    st.metric("Report Format", "Markdown")

st.divider()

# ---------------- COMPANY INPUT ----------------

st.subheader("🔍 Start New Research")

with st.form("research_form"):
    company = st.text_input(
        "Company Name",
        placeholder="e.g. NVIDIA, Apple, Microsoft"
    )

    submitted = st.form_submit_button(
        "🚀 Generate Research Report",
        use_container_width=True
    )

if submitted:

    if not company.strip():
        st.warning("Please enter a company name.")

    else:
        report_path = Path("output/report.md")
        report_path.parent.mkdir(parents=True, exist_ok=True)

        # Prevent displaying an old report if execution fails
        report_path.unlink(missing_ok=True)
        event_listener.clear()

        try:
            with st.spinner(
                f"🤖 AI agents are researching {company}..."
            ):
                result = FinancialResearcher().crew().kickoff(
                    inputs={
                        "company": company.strip(),
                        "current_date": str(date.today())
                    }
                )

            if report_path.exists() and report_path.stat().st_size > 0:
                report = report_path.read_text(encoding="utf-8")
            else:
                report = str(result)

            st.session_state["report"] = report
            st.session_state["company"] = company.strip()

            st.success("Research completed successfully!")
            st.subheader("🤖 Agent Activity Timeline")
            events = event_listener.get_events()
            if events:
                for event in events:
                    st.markdown(
                        f"**{event['timestamp']}** | "
                        f"**{event['event']}** — {event['details']}"
                    )
            else:
                st.info("No agent events recorded yet.")

        except Exception as e:
            st.error(f"Research failed: {e}")

# ---------------- DISPLAY REPORT ----------------

if st.session_state.get("report"):

    st.divider()

    company_name = st.session_state["company"]

    st.header(f"📑 {company_name} Research Report")

    tab1, tab2 = st.tabs(["📄 Full Report", "📝 Raw Markdown"])

    with tab1:
        st.markdown(st.session_state["report"])

    with tab2:
        st.code(
            st.session_state["report"],
            language="markdown"
        )

    st.download_button(
        "⬇️ Download Research Report",
        data=st.session_state["report"],
        file_name=f"{company_name.replace(' ', '_')}_report.md",
        mime="text/markdown"
    )
