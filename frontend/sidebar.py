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

            # ---------------------------------
            # Initialize document selection
            # ---------------------------------

            if "selected_documents" not in st.session_state:
                st.session_state.selected_documents = documents.copy()

            # Remove documents that no longer exist
            st.session_state.selected_documents = [
                doc
                for doc in st.session_state.selected_documents
                if doc in documents
            ]

            # ---------------------------------
            # Selection controls
            # ---------------------------------

            st.sidebar.caption(
                "Choose which documents the AI can search."
            )

            col1, col2 = st.sidebar.columns(2)

            if col1.button(
                "Select all",
                use_container_width=True,
            ):
                st.session_state.selected_documents = documents.copy()

                for doc in documents:
                    st.session_state[f"selected_{doc}"] = True

                st.rerun()

            if col2.button(
                "Clear",
                use_container_width=True,
            ):
                st.session_state.selected_documents = []

                for doc in documents:
                    st.session_state[f"selected_{doc}"] = False

                st.rerun()

            selected_count = len(
                st.session_state.selected_documents
            )

            st.sidebar.info(
                f"📚 {selected_count} of {len(documents)} "
                "documents selected"
            )

            st.sidebar.divider()

            # ---------------------------------
            # Document selection
            # ---------------------------------

            for doc in documents:

                checkbox_key = f"selected_{doc}"

                if checkbox_key not in st.session_state:
                    st.session_state[checkbox_key] = (
                        doc in st.session_state.selected_documents
                    )

                selected = st.sidebar.checkbox(
                    doc,
                    key=checkbox_key,
                )

                if selected:

                    if doc not in st.session_state.selected_documents:
                        st.session_state.selected_documents.append(doc)

                else:

                    if doc in st.session_state.selected_documents:
                        st.session_state.selected_documents.remove(doc)

            # ---------------------------------
            # Document deletion
            # ---------------------------------

            st.sidebar.divider()

            st.sidebar.subheader(
                "Manage documents"
            )

            for doc in documents:

                col1, col2 = st.sidebar.columns([5, 1])

                col1.caption(doc)

                if col2.button(
                    "🗑️",
                    key=f"delete_{doc}",
                ):

                    try:

                        delete_document(doc)

                        if doc in st.session_state.selected_documents:
                            st.session_state.selected_documents.remove(doc)

                        checkbox_key = f"selected_{doc}"

                        if checkbox_key in st.session_state:
                            del st.session_state[checkbox_key]

                        st.rerun()

                    except Exception as e:

                        st.sidebar.error(str(e))

        else:

            st.session_state.selected_documents = []

            st.sidebar.info(
                "No documents indexed yet."
            )

            st.sidebar.caption(
                "Upload a PDF or TXT file to get started."
            )

    except Exception:

        st.sidebar.error(
            "Cannot connect to the RAG API."
        )

    # ---------------------------------
    # Conversation
    # ---------------------------------

    st.sidebar.divider()

    st.sidebar.subheader(
        "Conversation"
    )

    if st.sidebar.button(
        "🗑️ Clear chat",
        use_container_width=True,
    ):

        st.session_state.messages = []

        st.rerun()