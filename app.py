"""Streamlit web page for the AI research agent."""

import streamlit as st

from research_agent import run_research

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("🔎 AI Research Agent")
st.write("Enter a topic. The agent will search the web and write a report.")


def get_api_key() -> str:
    """Read the Groq key from Streamlit secrets."""
    try:
        return st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        st.error('GROQ_API_KEY is missing. Add it in your app\'s Settings → Secrets.')
        st.stop()


api_key = get_api_key()

with st.form("research_form"):
    topic = st.text_input(
        "Research topic",
        placeholder="e.g. Solar energy in Pakistan",
        max_chars=200,
    )
    submitted = st.form_submit_button("Generate report")

if submitted:
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        # Remove the old report so it is not mistaken for the new one
        st.session_state.pop("report", None)
        try:
            with st.spinner("Researching... this can take 1-3 minutes."):
                report, sources = run_research(topic.strip(), api_key)
            # session_state keeps the report when the page reruns
            st.session_state["report"] = report
            st.session_state["sources"] = sources
        except Exception as error:
            st.error(f"Something went wrong: {error}")

if "report" in st.session_state:
    st.markdown(st.session_state["report"])

    with st.expander("Web pages the agent found"):
        for url, title in st.session_state["sources"].items():
            st.markdown(f"- [{title}]({url})")

    st.download_button(
        "Download report",
        data=st.session_state["report"],
        file_name="research_report.md",
        mime="text/markdown",
    )
