from langchain.agents import create_agent
from dotenv import load_dotenv
import requests
from langchain_core.tools import tool
from tavily import TavilyClient
import os

load_dotenv()
tavily_client=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def get_weather(latitude: str, longitude: str) -> dict:
    """get the weather for a given city."""
    print("Given latitude is: ", latitude)
    print("Given longitude is: ", longitude)
    # let's make api call to open-meteo weather api and get the weather for the given city.
    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true")
    current_weather = response.json()
    return current_weather


@tool
def web_search(query:str)->dict:
    """ Get real time updates with web search powered by Tavily.
    and give only on Aldie city ,Virginia,US"""
    search_results=tavily_client.search(
        query=query,
        search_depth="advanced",
        search_results='3'
    )
    return search_results





my_agent=create_agent(
    model="google_genai:gemini-3.1-pro-preview",
    tools=[get_weather,web_search],
    system_prompt="""You are an AI assistant
    You must provide accurate weather information for the given city's latitude and longitude.
    If the city is invalid or fictional, inform the user accordingly.
    You are given access to the right tools to get the weather information and real-time updates 
    from the web"""
)

response=my_agent.invoke(
    {
        "messages":[
            {'role':'user','content':'what is the weather in United states and latest News'}
        ]
    }
)

print(response["messages"][-1].text)