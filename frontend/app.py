import requests
import streamlit as st


API_URL = "http://127.0.0.1:8000"


st.set_page_config(
    page_title="RAG Assistant",
    page_icon="🤖",
    layout="wide",
)


st.title("📚 RAG Document Assistant")

st.write(
    "Upload documents and ask questions based on their content."
)

st.sidebar.title("📄 Indexed Documents")


try:

    response = requests.get(
        f"{API_URL}/documents"
    )

    if response.ok:

        documents = response.json()["documents"]

        if documents:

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

                    response = requests.delete(
                        f"{API_URL}/documents/{doc}"
                    )

                    if response.ok:

                        st.sidebar.success(
                            "Deleted"
                        )

                        st.rerun()

                    else:

                        st.sidebar.error(
                            "Delete failed"
                        )

        else:

            st.sidebar.info(
                "No documents indexed yet."
            )

except Exception:

    st.sidebar.error(
        "Cannot connect to API."
    )

st.header("Upload Document")


uploaded_file = st.file_uploader(
    "Choose a PDF or TXT file",
    type=["pdf", "txt"],
)

if uploaded_file:

    if st.button("Upload"):

        with st.spinner(
            "Processing document..."
        ):

            response = requests.post(
                f"{API_URL}/upload",
                files={
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                    )
                },
            )


        if response.ok:

            result = response.json()

            st.success(
                result["message"]
            )

            st.info(
                f"Created {result['chunks']} chunks."
            )

        else:

            st.error(
                response.text
            )