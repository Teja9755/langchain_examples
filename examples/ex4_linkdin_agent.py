from langchain.agents import create_agent
from dotenv import load_dotenv


load_dotenv()
my_agent=create_agent(
    model="google_genai:gemini-3.1-pro-preview",
    system_prompt="""You are an linkdin content writer assistant
    Based on the question you should give content to post in the linkdin
    analyse and give best content only one"""
)

response=my_agent.invoke(
    {
        "messages":[
            {'role':'user','content':"create content for certificate post"}
        ]
    }
)
print(response["messages"][-1].text)