
import sys
import io
import zipfile
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent
SRC_DIR = PROJECT_DIR / "src"

# Load environment variables
load_dotenv(PROJECT_DIR / ".env")

# Make the CrewAI package importable
sys.path.insert(0, str(SRC_DIR))

# Import the existing Engineering Team workflow
import engineering_team.patch  # noqa: F401
from engineering_team.crew import EngineeringTeam
from engineering_team.tools.sandbox_tools import (
    reset_sandbox,
    SANDBOX_DIR,
)

# Page configuration
st.set_page_config(
    page_title="Engineering Team AI",
    page_icon="⚙️",
    layout="wide",
)

# Styling
st.markdown("""
<style>
    .main-title {
        font-size: 2.7rem;
        font-weight: 750;
        margin-bottom: 0;
    }
    .subtitle {
        color: #9CA3AF;
        font-size: 1.05rem;
        margin-top: 5px;
    }
    .agent-card {
        padding: 15px;
        border: 1px solid rgba(128,128,128,0.25);
        border-radius: 12px;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<p class="main-title">⚙️ Engineering Team AI</p>',
    unsafe_allow_html=True,
)
st.markdown(
    '<p class="subtitle">A multi-agent AI engineering team that turns '
    'your requirements into working software.</p>',
    unsafe_allow_html=True,
)

st.divider()

# Agent overview
st.subheader("Meet your AI engineering team")

col1, col2, col3, col4 = st.columns(4)

agents = [
    ("👨‍💼", "Engineering Lead", "Plans the system architecture"),
    ("💻", "Backend Engineer", "Builds the backend"),
    ("🎨", "Frontend Engineer", "Creates the Gradio interface"),
    ("🧪", "Test Engineer", "Tests and validates the code"),
]

for col, (emoji, name, description) in zip(
    [col1, col2, col3, col4], agents
):
    with col:
        st.markdown(
            f"""
            <div class="agent-card">
                <h3>{emoji} {name}</h3>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.divider()

# Requirements input
st.subheader("Build something with AI")

requirements = st.text_area(
    "Describe the software you want to build",
    placeholder=(
        "Example: Build a task management application with user "
        "accounts, task creation, deadlines, and progress tracking."
    ),
    height=180,
)

run_button = st.button(
    "🚀 Build my project",
    type="primary",
    use_container_width=True,
)

# Run the actual CrewAI workflow
if run_button:
    if not requirements.strip():
        st.warning("Please enter your project requirements first.")
    else:
        try:
            with st.spinner(
                "Your Engineering Team is working. "
                "The agents may take several minutes..."
            ):
                # Start with a clean sandbox
                reset_sandbox()

                # Run the existing four-agent crew
                result = EngineeringTeam().crew().kickoff(
                    inputs={"requirements": requirements}
                )

                st.session_state["crew_result"] = str(result)
                st.session_state["run_complete"] = True

            st.success("Engineering Team execution completed!")

        except Exception as error:
            st.session_state["run_complete"] = False
            st.error(f"Execution failed: {error}")

# Display results
if st.session_state.get("run_complete", False):

    st.divider()
    st.subheader("🎉 Project execution results")

    with st.expander("View crew output", expanded=True):
        st.write(st.session_state.get("crew_result", ""))

    # Collect generated files
    generated_files = []

    excluded = {".venv", "__pycache__", ".git"}

    if SANDBOX_DIR.exists():
        for path in SANDBOX_DIR.rglob("*"):
            if (
                path.is_file()
                and not any(part in excluded for part in path.parts)
            ):
                generated_files.append(path)

    st.subheader("📁 Generated project files")

    if generated_files:
        for file_path in sorted(generated_files):
            relative_path = file_path.relative_to(SANDBOX_DIR)

            with st.expander(str(relative_path)):
                try:
                    content = file_path.read_text()
                    st.code(content, language="python")
                except UnicodeDecodeError:
                    st.info("This file is not a text file.")

        # Create ZIP download
        zip_buffer = io.BytesIO()

        with zipfile.ZipFile(
            zip_buffer, "w", zipfile.ZIP_DEFLATED
        ) as zip_file:
            for file_path in generated_files:
                relative_path = file_path.relative_to(SANDBOX_DIR)
                zip_file.write(file_path, arcname=str(relative_path))

        st.download_button(
            label="⬇️ Download complete project",
            data=zip_buffer.getvalue(),
            file_name="engineering_team_project.zip",
            mime="application/zip",
            use_container_width=True,
        )
    else:
        st.info("No generated files were found in the sandbox.")

st.divider()

st.caption(
    "Built with CrewAI and Streamlit | Engineering Team AI"
)
