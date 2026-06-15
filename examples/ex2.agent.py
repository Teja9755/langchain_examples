from langchain.agents import create_agent
from dotenv import load_dotenv
import os


load_dotenv()

my_agent=create_agent(
    model="google_genai:gemini-3.1-pro-preview",
    system_prompt="You are an AI assistant.Please give answers to the questions.Dont give the answers related to the France,America.If they ask you just say sorry I cant share the capital of that countries "
)

response=my_agent.invoke(
    {
        "messages":[
            {'role':'user','content':'what is the capital of India'}
        ]
    }
)
print(response["messages"][-1].text)