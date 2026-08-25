import os
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="NL2SQL Conversational Analytics",
    page_icon="🔍",
    layout="wide"
)

# API Key Validation
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("🔴 GEMINI_API_KEY not detected in environment variables!")
    st.info("Please create a `.env` file based on `.env.example` containing `GEMINI_API_KEY=your_key`.")
    st.stop()

from langchain_utils import invoke_chain

# UI Header
st.title("🔍 NL2SQL Conversational Engine")
st.markdown("Query relational SQL databases using natural language powered by LangChain & Google Gemini.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User prompt input
if prompt := st.chat_input("Ask a question about your database (e.g. 'Show top 5 customers by revenue')..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.spinner("Analyzing schema and executing query..."):
        with st.chat_message("assistant"):
            response = invoke_chain(prompt, st.session_state.messages)
            st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})
