import streamlit as st

from api import (
    delete_document,
    get_documents,
)


def render_sidebar():

    st.sidebar.title("📄 Indexed Documents")

    try:

        documents = get_documents()

        if documents:

            for doc in documents:

                col1, col2 = st.sidebar.columns(
                    [4, 1]
                )

                col1.write(f"📄 {doc}")

                if col2.button(
                    "🗑️",
                    key=f"delete_{doc}",
                ):

                    delete_document(doc)

                    st.sidebar.success(
                        f"Deleted {doc}"
                    )

                    st.rerun()

        else:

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