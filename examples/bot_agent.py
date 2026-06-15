from langchain.agents import create_agent
from dotenv import load_dotenv


load_dotenv()
my_agent=create_agent(
    model="google_genai:gemini-3.1-pro-preview",
    system_prompt="""you are an advanced AI agent
    I will give a code that is chat bot code for that i want UI using streamlit library 
    Generate a code with all connections that should be like an chat bot agent"""
)

response=my_agent.invoke(
    {
        "messages":[
            {'role':'user',
            'content':'''import os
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

    print(f"Bot: {response.content}\n")'''}
        ]
    }
)
print(response["messages"][-1].text)