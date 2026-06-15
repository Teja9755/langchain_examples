'''import os
import uuid
from dotenv import load_dotenv
from langchain.messages import HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

session_id = str(uuid.uuid4())

print("Chatbot started. Type 'exit' to quit.\n")

messages = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    messages.append(HumanMessage(content=user_input))

    response = llm.invoke(
        messages,
        config={
            "run_name": "terminal_chat",
            "tags": ["chatbot", "terminal", "v1.2"],
            "metadata": {
                "user_id": "user_001",
                "session_id": session_id,
                "interface": "cli"
            }
        }
    )

    messages.append(AIMessage(content=response.content))

    print(f"Bot: {response.content}\n")'''


import os
import uuid
from dotenv import load_dotenv
import streamlit as st
from langchain.messages import HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Initialize LLM
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# Session state initialization
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "messages" not in st.session_state:
    st.session_state.messages = []

st.set_page_config(page_title="Chatbot UI", page_icon="🤖", layout="wide")
st.title("🤖 Gemini Chatbot")
st.markdown("Type a message below and press Enter. Type 'exit' to quit.")

with st.sidebar:
    st.subheader("Session Info")
    st.write(f"Session ID: {st.session_state.session_id}")
    if st.button("Clear Chat"):
        st.session_state.messages = []

# Function to display chat messages
def display_chat(messages):
    for msg in messages:
        if isinstance(msg, HumanMessage):
            st.markdown(
                f"<div style='text-align:right; margin:5px 0;'>"
                f"<span style='background-color:#DCF8C6;padding:10px 15px;border-radius:15px;'>{msg.content}</span>"
                f"</div>",
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"<div style='text-align:left; margin:5px 0;'>"
                f"<span style='background-color:#E6E6E6;padding:10px 15px;border-radius:15px;'>{msg.content}</span>"
                f"</div>",
                unsafe_allow_html=True
            )

# Function to handle user input
def handle_input():
    user_text = st.session_state.user_input
    if not user_text:
        return

    if user_text.lower() == "exit":
        st.session_state.messages = []
        return

    # Append user message
    st.session_state.messages.append(HumanMessage(content=user_text))

    # Generate AI response
    response = llm.invoke(
        st.session_state.messages,
        config={
            "run_name": "streamlit_chat",
            "tags": ["chatbot", "streamlit", "v2.1"],
            "metadata": {
                "user_id": "user_001",
                "session_id": st.session_state.session_id,
                "interface": "web"
            }
        }
    )

    st.session_state.messages.append(AIMessage(content=response.content))
    # Clear input safely
    st.session_state.user_input = ""

# Text input widget with callback
st.text_input("You:", key="user_input", on_change=handle_input)

# Display chat
display_chat(st.session_state.messages)