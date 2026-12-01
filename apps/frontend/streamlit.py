
import sys
import uuid
import time
from pathlib import Path

# PROJECT ROOT
BASE_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE_DIR))

import streamlit as st

# PAGE CONFIG
st.set_page_config(
    page_title="Banking AI Assistant",
    page_icon="🏦",
    layout="wide"
)

from apps.agents.banking_agent import get_banking_response


# CUSTOM CSS
st.markdown("""
<style>

    /* MAIN APPLICATION */
    .stApp {
        background-color: #0B1120 !important;
        color: #F8FAFC !important;
    }

    [data-testid="stHeader"] {
        background-color: #0B1120 !important;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    h1, h2, h3 {
        color: #F8FAFC !important;
        font-weight: 700;
    }

    p, label {
        color: #D1D5DB;
    }

    /* SIDEBAR */
    [data-testid="stSidebar"] {
        background-color: #111827 !important;
    }

    [data-testid="stSidebar"] * {
        color: #E5E7EB;
    }

    [data-testid="stSidebar"] [data-testid="stButton"] button {
        background-color: #2563EB !important;
        color: #FFFFFF !important;
        border: none;
        border-radius: 10px;
    }

    [data-testid="stSidebar"] [data-testid="stButton"] button:hover {
        background-color: #1D4ED8 !important;
    }

    /* SUGGESTION BUTTONS */
    div[data-testid="stButton"] > button {
        background-color: #172033 !important;
        color: #E5E7EB !important;
        border: 1px solid #334155 !important;
        border-radius: 10px;
        padding: 12px;
        min-height: 48px;
        transition: 0.2s;
    }

    div[data-testid="stButton"] > button:hover {
        background-color: #24334D !important;
        color: #FFFFFF !important;
        border-color: #3B82F6 !important;
    }

    /* INFORMATION CARDS */
    [data-testid="stAlert"] {
        background: #172033 !important;
        border: 1px solid #334155 !important;
        border-radius: 12px !important;
        color: #F1F5F9 !important;
    }

    [data-testid="stAlert"] > div {
        background: transparent !important;
    }

    [data-testid="stAlert"] p,
    [data-testid="stAlert"] span,
    [data-testid="stAlert"] strong {
        color: #F1F5F9 !important;
        -webkit-text-fill-color: #F1F5F9 !important;
    }

    /* CHAT MESSAGES */
    [data-testid="stChatMessage"] {
        background-color: #172033 !important;
        border: 1px solid #263449 !important;
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 12px;
    }

    /* CHAT INPUT OUTER CONTAINER */
    [data-testid="stChatInput"] {
        background-color: #172033 !important;
        border: 1px solid #475569 !important;
        border-radius: 12px !important;
        overflow: hidden !important;
    }

    /* CHAT INPUT INNER CONTAINERS */
    [data-testid="stChatInput"] form,
    [data-testid="stChatInput"] > div,
    [data-testid="stChatInput"] > div > div,
    [data-testid="stChatInput"] [data-baseweb="textarea"],
    [data-testid="stChatInput"] [data-baseweb="textarea"] > div {
        background-color: #172033 !important;
        border-color: #475569 !important;
    }

    /* CHAT INPUT TYPING TEXT */
    [data-testid="stChatInput"] textarea {
        background-color: #172033 !important;
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
        caret-color: #FFFFFF !important;
        border: none !important;
    }

    /* CHAT INPUT PLACEHOLDER */
    [data-testid="stChatInput"] textarea::placeholder {
        color: #94A3B8 !important;
        -webkit-text-fill-color: #94A3B8 !important;
        opacity: 1 !important;
    }

    /* CHAT SEND BUTTON */
    [data-testid="stChatInput"] button {
        background-color: transparent !important;
        color: #FFFFFF !important;
        border: none !important;
    }

    /* BOTTOM CHAT AREA */
    [data-testid="stBottom"] {
        background-color: #0B1120 !important;
    }

    [data-testid="stBottom"] > div {
        background-color: #0B1120 !important;
    }

    /* DIVIDERS */
    hr {
        border-color: #334155 !important;
    }

    /* CAPTIONS */
    .stCaption {
        color: #94A3B8 !important;
    }

    /* Improve retrieved PDF text readability */
[data-testid="stChatMessage"] {
    color: #F8FAFC !important;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] div {
    color: #F8FAFC !important;
}

/* Improve headings and bold text */
[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] strong {
    color: #FFFFFF !important;
}

/* Improve bullet points and paragraphs */
[data-testid="stChatMessage"] ul,
[data-testid="stChatMessage"] ol {
    color: #F8FAFC !important;
}

</style>
""", unsafe_allow_html=True)


# SESSION STATE
if "messages" not in st.session_state:
    st.session_state.messages = []

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())


# SIDEBAR
with st.sidebar:

    st.title("🏦 Banking AI")
    st.caption("CUSTOMER SUPPORT PORTAL")

    st.divider()

    st.subheader("Navigation")

    st.markdown("💬 **AI Chat Assistant**")
    st.markdown("📚 Banking FAQs")
    st.markdown("💳 Account Support")
    st.markdown("💰 Loan Information")
    st.markdown("📊 Transaction History")

    st.divider()

    st.subheader("Conversation")

    st.write("Start a fresh conversation whenever you need.")

    if st.button("➕ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.thread_id = str(uuid.uuid4())
        st.rerun()

    st.divider()

    st.info(
        "Ask questions about banking services, "
        "loans, accounts and transactions."
    )

    st.divider()

    st.caption("🔒 Never share your PIN, OTP, CVV or password.")
    st.caption("© 2026 Banking AI Assistant")


# MAIN TITLE
st.title("🏦 Banking AI Assistant")
st.caption("Your intelligent banking customer support assistant")


# WELCOME SCREEN
if not st.session_state.messages:

    st.markdown("## 👋 Welcome to Banking AI Assistant")

    st.write(
        "I'm your virtual banking assistant. "
        "I can help you with banking FAQs, account information, "
        "transactions and loan-related questions."
    )

    st.divider()

    st.subheader("What can I help you with today?")

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            "📚 Banking FAQs\n\n"
            "Ask about savings accounts and required documents."
        )

        st.info(
            "💰 Loan Information\n\n"
            "Learn about banking loans and their requirements."
        )

    with col2:
        st.info(
            "💳 Account Support\n\n"
            "Ask about your account details and balance."
        )

        st.info(
            "📊 Transaction History\n\n"
            "Check your transaction records."
        )

    st.subheader("Try asking")

    suggestions = [
        "What documents are required to open a savings account?",
        "What types of loans are available?",
        "What is my account balance?",
        "Show my transaction history."
    ]

    for index, question in enumerate(suggestions):

        if st.button(
            question,
            key=f"suggestion_{index}",
            use_container_width=True
        ):
            st.session_state.suggested_question = question
            st.rerun()


# DISPLAY PREVIOUS MESSAGES
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if "response_time" in message:
            st.caption(
                f"⏱️ Response generated in "
                f"{message['response_time']:.2f} seconds"
            )


# CHAT INPUT
user_input = st.chat_input("Ask your banking question here...")

if "suggested_question" in st.session_state:
    user_input = st.session_state.pop("suggested_question")


# GENERATE RESPONSE
if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Banking assistant is working..."):

            start_time = time.perf_counter()

            try:
                response = get_banking_response(
                    user_input,
                    session_id=st.session_state.thread_id
                )

           # except Exception:
               # response = (
                #    "Sorry, something went wrong while processing "
                 #   "your request. Please try again."
                #)
            except Exception as e:
             st.error(f"Error: {str(e)}")
            st.exception(e)

            response = "Sorry, something went wrong while processing your request."

            response_time = time.perf_counter() - start_time

        st.markdown(response)

        st.caption(
            f"⏱️ Response generated in {response_time:.2f} seconds"
        )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response,
            "response_time": response_time
        }
    )
