import sys
import uuid
import time
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE_DIR))

import streamlit as st
from apps.agents.banking_agent import get_banking_response

# ## PAGE CONFIG

st.set_page_config(
page_title="Banking AI Assistant",
page_icon="🏦",
layout="wide"
)



# ## CUSTOM CSS

st.markdown("""
<style>

    /* Main application background */
    .stApp {
        background-color: #0B1120;
        color: #FFFFFF;
    }

    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #111827;
    }

    /* Main title */
    h1 {
        color: #FFFFFF;
        font-weight: 700;
    }

    /* Chat message styling */
    [data-testid="stChatMessage"] {
        background-color: #172033;
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 12px;
    }

    /* Chat input styling */
    [data-testid="stChatInput"] {
        background-color: #172033;
        border-radius: 12px;
    }

</style>
""", unsafe_allow_html=True)


# ## APPLICATION TITLE 

st.title("Banking AI Assistant")
st.caption("Your smart banking customer support assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())


# ## SIDEBAR

with st.sidebar:

    with st.sidebar:

     st.title("🏦 Banking AI")
    st.caption("CUSTOMER SUPPORT PORTAL")

    st.divider()

    st.subheader("Navigation")

    st.markdown("💬 **AI Chat Assistant**")
    st.markdown("📚 Banking FAQs")
    st.markdown("💳 Account Support")
    st.markdown("💰 Loan Information")

    st.divider()

    st.subheader("Conversation")

    st.write("Start a fresh conversation whenever you need.")

    # NEW CHAT BUTTON

    # NEW CHAT BUTTON
    if st.button("➕ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.thread_id = str(uuid.uuid4())
        st.rerun()

    st.divider()

    st.info(
        "Ask questions about banking services, loans, accounts and transactions."
    )

    st.divider()

st.subheader("🔒 Security Notice")

st.warning(
    "This is an educational banking chatbot using sample data. "
    "Never share your PIN, OTP, CVV or password."
)

st.caption("© 2026 Banking AI Assistant")


# ##  PREVIOUS CHAT

# ## WELCOME SCREEN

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
        st.info("📚 Banking FAQs\n\nAsk about savings accounts and required documents.")

        st.info("💰 Loan Information\n\nLearn about banking loans and their requirements.")

    with col2:
        st.info("💳 Account Support\n\nAsk about your account details and balance.")

        st.info("📊 Transaction History\n\nCheck your transaction records.")


    st.subheader("Try asking")

    suggestions = [
        "What documents are required to open a savings account?",
        "What types of loans are available?",
        "What is my account balance?",
        "Show my transaction history."
    ]

    for question in suggestions:
        if st.button(question, use_container_width=True):
            st.session_state.suggested_question = question
            st.rerun()


# ## PREVIOUS CHAT

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ## CHAT INPUT

user_input = st.chat_input("Ask your question here... ")

if "suggested_question" in st.session_state:
    user_input = st.session_state.pop("suggested_question")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Banking assistant is working..."):

            response = get_banking_response(
                user_input,
                session_id=st.session_state.thread_id
            )


            start_time = time.perf_counter()
            response = get_banking_response(
             user_input,
             session_id=st.session_state.thread_id
)
            end_time = time.perf_counter()
            response_time = end_time - start_time


        st.markdown(response)


        st.caption(f"⏱️ Response generated in {response_time:.2f} seconds")


    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
