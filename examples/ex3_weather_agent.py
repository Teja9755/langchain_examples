from langchain.agents import create_agent
from langchain_core.tools import tool
from dotenv import load_dotenv
import requests

load_dotenv()


@tool
def get_weather(latitude:str,longitude:str)->dict:
    """get the weather for a given city."""
    print("Given latitude is: ", latitude)
    print("Given longitude is: ", longitude)
    # let's make api call to open-meteo weather api and get the weather for the given city.
    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true")
    current_weather = response.json()
    return current_weather

weather_agent=create_agent(
    model="google_genai:gemini-3.1-pro-preview",
    tools=[get_weather],
    system_prompt="""you are an weather assistant
    you must provide accurate weather information for the given city
    If the city is invalid or fictional,inform the user accordingly
    And also at final step after giving the information just say thanks you......."""
)


response=weather_agent.invoke(
    {
        "messages":[
            {'role':'user','content':'what is the weather of Mydukur'}
        ]
    }
)
print(response["messages"][-1].text)

