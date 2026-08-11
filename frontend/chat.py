import streamlit as st

from api import ask_question


def render_chat():

    for message in st.session_state.messages:

        with st.chat_message(
            message["role"]
        ):

            st.markdown(
                message["content"]
            )

            if message["role"] == "assistant":

                sources = message.get(
                    "sources",
                    [],
                )

                if sources:

                    with st.expander(
                        "📄 Sources"
                    ):

                        for source in sources:

                            st.markdown(
                                f"**{source['source']}** "
                                f"(Page {source['page_number']})"
                            )

                            st.write(
                                source["text"]
                            )

    question = st.chat_input(
        "Ask something about your documents..."
    )

    if not question:
        return

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.chat_message("user"):

        st.markdown(question)

    selected_documents = st.session_state.get(
        "selected_documents",
        [],
    )

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                result = ask_question(
                    question=question,
                    history=st.session_state.messages,
                    sources=selected_documents,
                )

            except Exception as e:

                st.error(str(e))
                return

        st.markdown(
            result["answer"]
        )

        if result["sources"]:

            with st.expander(
                "📄 Sources"
            ):

                for source in result["sources"]:

                    st.markdown(
                        f"**{source['source']}** "
                        f"(Page {source['page_number']})"
                    )

                    st.write(
                        source["text"]
                    )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": result["answer"],
            "sources": result["sources"],
        }
    )