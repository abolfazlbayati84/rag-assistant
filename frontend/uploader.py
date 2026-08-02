import streamlit as st

from api import upload_document


def render_upload():

    st.header("Upload Document")

    uploaded_file = st.file_uploader(
        "Choose a PDF or TXT file",
        type=["pdf", "txt"],
    )

    if uploaded_file is None:
        return

    if st.button("Upload"):

        with st.spinner(
            "Indexing document..."
        ):

            try:

                result = upload_document(
                    uploaded_file
                )

                st.success(
                    result["message"]
                )

                st.info(
                    f"Indexed {result['chunks']} chunks."
                )

                st.rerun()

            except Exception as e:

                st.error(str(e))