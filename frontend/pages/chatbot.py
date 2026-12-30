
import streamlit as st

from services.api_client import APIClientError, api_client


# -------------------------------------------------------------------
# Page configuration
# -------------------------------------------------------------------

st.set_page_config(
    page_title="AI Chatbot | IntelliDesk",
    page_icon="💬",
    layout="wide",
)


# -------------------------------------------------------------------
# Styling
# -------------------------------------------------------------------

st.markdown(
    """
    <style>

    /* SIDEBAR BACKGROUND */

    section[data-testid="stSidebar"] {
        background: #100A1B !important;
        border-right: 1px solid #30213F !important;
    }

    section[data-testid="stSidebar"] > div {
        background: #100A1B !important;
    }

    section[data-testid="stSidebar"] * {
        color: #F8FAFC;
    }

    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label {
        color: #D8CCEB !important;
    }

    /* SIDEBAR BUTTONS */

    section[data-testid="stSidebar"] .stButton > button {
        background: #281442 !important;
        border: 1px solid #6D28D9 !important;
        color: #FFFFFF !important;
        min-height: 43px;
    }

    section[data-testid="stSidebar"] .stButton > button:hover {
        background: #512580 !important;
        border-color: #C084FC !important;
    }

    /* CHAT HEADER */

    .chat-header {
        padding: 1rem 0 1.5rem 0;
    }

    .chat-title {
        font-size: 2.2rem;
        font-weight: 750;
        color: #C084FC;
        margin-bottom: 0.3rem;
    }

    .chat-subtitle {
        color: #C4B5FD;
        font-size: 1rem;
    }

    /* CHAT MESSAGES */

    .stChatMessage {
        background: #171025 !important;
        border: 1px solid #35204F !important;
        border-radius: 14px;
        padding: 1rem;
    }

    /* CHAT INPUT OUTER AREA */

    [data-testid="stBottom"] {
        background: #090611 !important;
    }

    [data-testid="stBottom"] > div {
        background: #090611 !important;
    }

    [data-testid="stChatInput"] {
        background: #171025 !important;
        border: 1px solid #6D28D9 !important;
        border-radius: 12px !important;
    }

    [data-testid="stChatInput"] textarea {
        background: #FFFFFF !important;
        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;
        caret-color: #6D28D9 !important;
    }

    [data-testid="stChatInput"] textarea::placeholder {
        color: #6B7280 !important;
        -webkit-text-fill-color: #6B7280 !important;
        opacity: 1 !important;
    }

    [data-testid="stChatInput"] button {
        color: #FFFFFF !important;
        background: #512580 !important;
    }

    /* EVIDENCE CARDS */

    .evidence-card {
        background: #171025;
        border: 1px solid #6336A3;
        border-radius: 10px;
        padding: 12px;
        margin-bottom: 10px;
    }

    .evidence-label {
        color: #C084FC;
        font-weight: 700;
    }

    /* EXPANDERS */

    [data-testid="stExpander"] {
        background: #171025 !important;
        border: 1px solid #6336A3 !important;
        border-radius: 10px !important;
    }

    [data-testid="stExpander"] summary {
        color: #FFFFFF !important;
    }

    /* DIVIDERS */

    section[data-testid="stSidebar"] hr {
        border-color: #49305F !important;
    }

    /* SIDEBAR HEADINGS */

    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
        color: #C084FC !important;
    }

    /* SPINNER */

    .stSpinner > div {
        border-top-color: #A855F7 !important;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# -------------------------------------------------------------------
# Session state
# -------------------------------------------------------------------

if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []


# -------------------------------------------------------------------
# Header
# -------------------------------------------------------------------

st.markdown(
    """
    <div class="chat-header">
        <div class="chat-title">IntelliDesk AI Assistant</div>
        <div class="chat-subtitle">
            Ask questions about customer feedback and discover
            evidence-backed insights from your knowledge base.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# -------------------------------------------------------------------
# Evidence display
# -------------------------------------------------------------------

def display_evidence(evidence: list[dict]) -> None:

    if not evidence:
        st.info("No supporting feedback evidence was retrieved.")
        return

    with st.expander(
        f"📚 Retrieved evidence ({len(evidence)})",
        expanded=False,
    ):

        for index, item in enumerate(evidence, start=1):

            st.markdown(f"**Evidence {index}**")

            st.markdown(
                f"""
                **Feedback ID:** `{item.get("feedback_id", "Unknown")}`

                **Category:** {item.get("category", "Unknown")}

                **Source:** {item.get("filename", "Unknown")}
                """
            )

            st.write(item.get("feedback", ""))

            if index < len(evidence):
                st.divider()


# -------------------------------------------------------------------
# Sidebar
# -------------------------------------------------------------------

with st.sidebar:

    st.markdown("## 💬 Chat Controls")

    st.caption(
        "Your conversation is maintained during this browser session."
    )

    if st.button(
        "Clear conversation",
        use_container_width=True,
    ):
        st.session_state.chat_messages = []
        st.rerun()

    st.divider()

    st.markdown("### Suggested questions")

    suggestions = [
        "What are the common customer complaints?",
        "What do customers say about employee service?",
        "What improvements should the business make?",
        "Why are some customers dissatisfied?",
    ]

    for index, suggestion in enumerate(suggestions):

        if st.button(
            suggestion,
            key=f"suggestion_{index}",
            use_container_width=True,
        ):
            st.session_state.pending_chat_question = suggestion
            st.rerun()


# -------------------------------------------------------------------
# Display previous conversation
# -------------------------------------------------------------------

for message in st.session_state.chat_messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":
            display_evidence(message.get("evidence", []))


# -------------------------------------------------------------------
# Chat input
# -------------------------------------------------------------------

pending_question = st.session_state.pop(
    "pending_chat_question",
    None,
)

question = st.chat_input(
    "Ask IntelliDesk about customer feedback..."
)

if pending_question:
    question = pending_question


# -------------------------------------------------------------------
# Process question
# -------------------------------------------------------------------

if question and question.strip():

    question = question.strip()

    previous_history = [
        {
            "role": message["role"],
            "content": message["content"],
        }
        for message in st.session_state.chat_messages
    ]

    st.session_state.chat_messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner(
            "Searching customer feedback and generating an answer..."
        ):

            try:

                result = api_client.ask_chatbot(
                    question=question,
                    history=previous_history,
                )

                answer = result.get(
                    "answer",
                    "I couldn't generate an answer.",
                )

                evidence = result.get("evidence", [])

                st.markdown(answer)

                display_evidence(evidence)

                st.session_state.chat_messages.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "evidence": evidence,
                    }
                )

            except APIClientError as exc:

                st.error(
                    f"Unable to get a chatbot response: {exc}"
                )

                st.session_state.chat_messages.append(
                    {
                        "role": "assistant",
                        "content": (
                            "I couldn't process that request. "
                            "Please check the backend and try again."
                        ),
                        "evidence": [],
                    }
                )

            except Exception as exc:

                st.error(
                    f"An unexpected error occurred: {exc}"
                )

                st.session_state.chat_messages.append(
                    {
                        "role": "assistant",
                        "content": (
                            "Something went wrong while processing "
                            "your question."
                        ),
                        "evidence": [],
                    }
                )
