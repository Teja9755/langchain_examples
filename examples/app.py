import os
import uuid
import streamlit as st
from dotenv import load_dotenv
from langchain.messages import HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI

# 1. Load environment variables (Make sure GOOGLE_API_KEY is in your .env file)
load_dotenv()

# 2. Set up the Streamlit Page configuration
st.set_page_config(page_title="Gemini AI Agent", page_icon="🤖", layout="centered")
st.title("🤖 Gemini AI Chat Agent")
st.caption("Powered by LangChain and Google Gemini 2.5 Flash")

# 3. Initialize Session State Variables
# Generate a unique session ID once per session
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

# Initialize the LLM only once
if "llm" not in st.session_state:
    st.session_state.llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# Initialize chat history with a welcoming message
if "messages" not in st.session_state:
    st.session_state.messages = [
        AIMessage(content="Hello! I am your AI assistant. How can I help you today?")
    ]

# 4. Display the chat history
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.markdown(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(msg.content)

# 5. Handle User Input
if prompt := st.chat_input("Type your message here..."):

    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    # Add user message to chat history
    st.session_state.messages.append(HumanMessage(content=prompt))

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        # Use a spinner to show the bot is "thinking"
        with st.spinner("Thinking..."):

            # Call the LLM with your specific configuration/metadata
            response = st.session_state.llm.invoke(
                st.session_state.messages,
                config={
                    "run_name": "streamlit_chat",
                    "tags": ["chatbot", "streamlit", "v1.2"],
                    "metadata": {
                        "user_id": "user_001",
                        "session_id": st.session_state.session_id,
                        "interface": "streamlit_ui"
                    }
                }
            )

            # Display the response
            st.markdown(response.content)

    # Add assistant response to chat history
    st.session_state.messages.append(AIMessage(content=response.content))
```