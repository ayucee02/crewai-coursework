
import streamlit as st
from pathlib import Path
from debate.crew import Debate

st.set_page_config(
    page_title="AI Debate Arena",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ AI Debate Arena")
st.markdown("### Two AI perspectives. One final verdict.")
st.write("Enter a motion and let two AI debaters argue before an AI judge decides.")

motion = st.text_area(
    "Enter your debate motion",
    placeholder="Should artificial intelligence replace traditional education?",
    height=100
)

if st.button("Start Debate", type="primary"):
    if not motion.strip():
        st.warning("Please enter a debate motion.")
    else:
        try:
            with st.spinner("The AI debaters are preparing their arguments..."):
                Debate().crew().kickoff(inputs={"motion": motion})

            st.success("Debate completed successfully!")

            output_dir = Path("output")

            propose_file = output_dir / "propose.md"
            oppose_file = output_dir / "oppose.md"
            decide_file = output_dir / "decide.md"

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("🟢 Affirmative")
                if propose_file.exists():
                    st.markdown(propose_file.read_text())
                else:
                    st.info("Affirmative argument not found.")

            with col2:
                st.subheader("🔴 Opposition")
                if oppose_file.exists():
                    st.markdown(oppose_file.read_text())
                else:
                    st.info("Opposition argument not found.")

            st.divider()
            st.subheader("🏆 Judge's Final Verdict")

            if decide_file.exists():
                st.markdown(decide_file.read_text())
            else:
                st.info("The judge's verdict was not found.")

        except Exception as e:
            st.error(f"Something went wrong: {e}")
