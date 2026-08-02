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

st.title("📚 RAG Document Assistant")

st.write(
    "Upload documents and ask questions based on their content."
)

render_sidebar()

render_upload()

st.divider()

render_chat()