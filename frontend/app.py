import streamlit as st

from chat import render_chat
from sidebar import render_sidebar
from uploader import render_upload


st.set_page_config(
    page_title="RAG Assistant",
    page_icon="🤖",
    layout="wide",
)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_documents" not in st.session_state:
    st.session_state.selected_documents = []

st.title("📚 RAG Document Assistant")

st.caption(
    "Upload your documents and ask questions using "
    "AI-powered semantic search."
)

render_sidebar()

render_upload()

st.divider()

render_chat()