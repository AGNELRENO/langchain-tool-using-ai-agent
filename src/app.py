
import sys
from pathlib import Path

import streamlit as st

# Add the project root directory to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.agent import run_agent

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Tool-Using Agent",
    page_icon="🤖",
    layout="wide"
)

# ==========================================
# HEADER
# ==========================================

st.title("🤖 AI Tool-Using Agent")

st.markdown(
    "An intelligent assistant powered by Gemini and LangChain. "
    "It can independently select tools to solve your questions."
)

st.divider()

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:
    st.header("Available Tools")

    st.success("🧮 Calculator")
    st.caption("Performs mathematical calculations.")

    st.success("🌐 Web Search")
    st.caption("Searches for current information.")

    st.divider()

    st.markdown("### How it works")
    st.write("1. Enter your question.")
    st.write("2. AI decides whether tools are needed.")
    st.write("3. Selected tools execute.")
    st.write("4. AI generates the final answer.")

# ==========================================
# CHAT HISTORY
# ==========================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for chat in st.session_state.chat_history:
    with st.chat_message(chat["role"]):
        st.markdown(chat["content"])

        if chat["role"] == "assistant" and chat.get("logs"):
            with st.expander("View execution logs"):
                for log in chat["logs"]:
                    st.code(log)

# ==========================================
# USER INPUT
# ==========================================

question = st.chat_input("Ask me anything...")

if question:

    st.session_state.chat_history.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("AI agent is working..."):

            answer, logs = run_agent(question)

        st.markdown(answer)

        with st.expander("View execution logs"):
            for log in logs:
                st.code(log)

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": answer,
        "logs": logs
    })
