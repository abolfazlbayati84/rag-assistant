import streamlit as st

from api import (
    delete_document,
    get_documents,
)


def render_sidebar():

    st.sidebar.title("📄 Documents")

    try:

        documents = get_documents()

        if documents:

            selected_documents = []

            st.sidebar.caption(
                "Select documents to use for retrieval."
            )

            for doc in documents:

                selected = st.sidebar.checkbox(
                    doc,
                    value=True,
                    key=f"select_{doc}",
                )

                if selected:
                    selected_documents.append(doc)

            st.session_state.selected_documents = (
                selected_documents
            )

            st.sidebar.divider()

            for doc in documents:

                col1, col2 = st.sidebar.columns(
                    [4, 1]
                )

                col1.write(
                    f"📄 {doc}"
                )

                if col2.button(
                    "🗑️",
                    key=f"delete_{doc}",
                ):

                    delete_document(doc)

                    st.sidebar.success(
                        f"Deleted {doc}"
                    )

                    if doc in st.session_state.selected_documents:

                        st.session_state.selected_documents.remove(
                            doc
                        )

                    st.rerun()

        else:

            st.session_state.selected_documents = []

            st.sidebar.info(
                "No indexed documents."
            )

    except Exception:

        st.sidebar.error(
            "Cannot connect to API."
        )

    st.sidebar.divider()

    if st.sidebar.button(
        "🗑️ Clear Chat"
    ):

        st.session_state.messages = []

        st.rerun()