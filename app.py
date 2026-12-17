
import streamlit as st
import asyncio
from SearchAgent import Search_agent_result


st.set_page_config(
    page_title="AI Search Agent",
    page_icon="🔍",
    layout="wide"
)

if "history" not in st.session_state:
    st.session_state.history = []

if "conversation" not in st.session_state:
    st.session_state.conversation = []


with st.sidebar:

    st.title("🔍 AI Search Agent")

    st.write("Search History")

    st.divider()

    if st.session_state.history:

        for i, item in enumerate(
            reversed(st.session_state.history)
        ):

            if st.button(
                item["query"][:30],
                key=f"history_{i}",
                use_container_width=True
            ):

                st.session_state.conversation = [
                    {
                        "query": item["query"],
                        "answer": item["answer"],
                        "error": item.get("error", False)
                    }
                ]

                st.rerun()

    else:
        st.info("No search history yet.")

    st.divider()

    if st.button(
        "🗑️ Clear History",
        use_container_width=True
    ):

        st.session_state.history = []
        st.session_state.conversation = []

        st.rerun()


st.title("🔍 AI Search Agent")
st.caption("Ask anything and get an AI-generated answer.")


for chat in st.session_state.conversation:

    st.markdown("### 👤 You")
    st.write(chat["query"])

    if chat.get("error", False):

        st.error(chat["answer"])

    else:

        if chat["answer"] != "Searching...":

            st.markdown("### 🤖 AI")

            if isinstance(chat["answer"], str):
                st.markdown(chat["answer"])
            else:
                st.write(chat["answer"])

    st.divider()


query = st.chat_input(
    "Type your question here..."
)


if query:

    try:

        st.session_state.conversation.append({
            "query": query,
            "answer": "Searching...",
            "error": False
        })

        st.rerun()

    except Exception:

        # Never show technical exception details
        st.error("Unable to process your request. Please try again.")


if (
    st.session_state.conversation
    and st.session_state.conversation[-1]["answer"] == "Searching..."
):

    last_query = st.session_state.conversation[-1]["query"]

    try:


        with st.spinner("🔍 Searching..."):

            result = asyncio.run(
                Search_agent_result(last_query)
            )



        if result is None:

            raise ValueError("empty_response")


        if isinstance(result, str) and not result.strip():

            raise ValueError("empty_response")



        st.session_state.conversation[-1]["answer"] = result
        st.session_state.conversation[-1]["error"] = False

        # Save successful search
        st.session_state.history.append({
            "query": last_query,
            "answer": result,
            "error": False
        })

        st.rerun()



    except Exception as e:

        error_text = str(e).lower()


        if any(word in error_text for word in [
            "rate limit",
            "ratelimit",
            "too many requests",
            "429",
            "quota",
            "limit reached",
            "exceeded"
        ]):

            user_message = (
                "Request limit reached. "
                "Please try again later."
            )



        elif any(word in error_text for word in [
            "timeout",
            "timed out",
            "time out"
        ]):

            user_message = (
                "The request took too long to complete. "
                "Please try again."
            )



        elif any(word in error_text for word in [
            "connection",
            "connect",
            "network",
            "dns",
            "connectionerror"
        ]):

            user_message = (
                "Unable to connect to the search service. "
                "Please check your connection and try again."
            )



        elif any(word in error_text for word in [
            "service unavailable",
            "503",
            "502",
            "500",
            "server error"
        ]):

            user_message = (
                "The service is temporarily unavailable. "
                "Please try again later."
            )



        elif "empty_response" in error_text:

            user_message = (
                "No response was received. "
                "Please try again."
            )



        else:

            user_message = (
                "Unable to get a response. "
                "Please try again."
            )



        st.session_state.conversation[-1]["answer"] = user_message
        st.session_state.conversation[-1]["error"] = True



        st.session_state.history.append({
            "query": last_query,
            "answer": user_message,
            "error": True
        })


        st.rerun()
