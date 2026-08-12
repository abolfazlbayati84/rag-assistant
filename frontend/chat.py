import streamlit as st

from api import ask_question


def render_sources(sources: list[dict]):

    if not sources:
        return

    with st.expander(
        f"📄 Sources ({len(sources)})"
    ):

        for index, source in enumerate(sources, start=1):

            st.markdown(
                f"**{index}. {source['source']}** "
                f"— Page {source['page_number']}"
            )

            st.write(
                source["text"]
            )

            if index < len(sources):
                st.divider()


def render_chat():

    # ---------------------------------
    # Empty chat state
    # ---------------------------------

    if not st.session_state.messages:

        st.info(
            "👋 Ask a question about your uploaded documents "
            "to get started."
        )

    # ---------------------------------
    # Display conversation
    # ---------------------------------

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

                render_sources(sources)

    # ---------------------------------
    # Chat input
    # ---------------------------------

    question = st.chat_input(
        "Ask something about your documents..."
    )

    if not question:
        return

    # ---------------------------------
    # Selected documents
    # ---------------------------------

    selected_documents = st.session_state.get(
        "selected_documents",
        [],
    )

    # ---------------------------------
    # Prevent question without documents
    # ---------------------------------

    if not selected_documents:

        st.warning(
            "Please select at least one document "
            "from the sidebar before asking a question."
        )

        return

    # ---------------------------------
    # Add user message
    # ---------------------------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.chat_message("user"):

        st.markdown(
            question
        )

    # ---------------------------------
    # Show search scope
    # ---------------------------------

    st.caption(
        "🔎 Searching in: "
        + ", ".join(selected_documents)
    )

    # ---------------------------------
    # Generate answer
    # ---------------------------------

    with st.chat_message("assistant"):

        with st.spinner(
            "Searching documents and generating answer..."
        ):

            try:

                result = ask_question(
                    question=question,
                    history=st.session_state.messages,
                    sources=selected_documents,
                )

            except Exception as e:

                st.error(
                    f"Unable to get an answer: {str(e)}"
                )

                # Remove the user message because
                # no assistant response was generated.
                st.session_state.messages.pop()

                return

        # ---------------------------------
        # Answer
        # ---------------------------------

        st.markdown(
            result["answer"]
        )

        # ---------------------------------
        # Sources
        # ---------------------------------

        render_sources(
            result.get(
                "sources",
                [],
            )
        )

    # ---------------------------------
    # Save assistant message
    # ---------------------------------

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": result["answer"],
            "sources": result.get(
                "sources",
                [],
            ),
        }
    )