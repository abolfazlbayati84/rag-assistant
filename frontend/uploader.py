import streamlit as st

from api import upload_document


def render_upload():

    st.header("📤 Upload Documents")

    st.caption(
        "Add PDF or TXT documents to your knowledge base."
    )

    uploaded_file = st.file_uploader(
        "Choose a document",
        type=["pdf", "txt"],
        label_visibility="collapsed",
    )

    if uploaded_file is None:
        return

    st.write(
        f"Selected: **{uploaded_file.name}**"
    )

    if st.button(
        "📥 Upload and index",
        use_container_width=True,
    ):

        with st.spinner(
            "Uploading and indexing document..."
        ):

            try:

                result = upload_document(
                    uploaded_file
                )

                st.success(
                    result["message"]
                )

                st.info(
                    f"Successfully indexed "
                    f"**{result['chunks']} chunks**."
                )

                st.rerun()

            except Exception as e:

                st.error(
                    f"Upload failed: {str(e)}"
                )