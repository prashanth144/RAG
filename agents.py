# STEP 1 : IMPORTING ALL THE LIBRARIES AND FRAMEWORK

from dotenv import load_dotenv
load_dotenv()

import os
import requests
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage,AIMessage,SystemMessage
from tavily import TavilyClient
from langchain_core.output_parsers import StrOutputParser

# STEP 2: CREATION OF TOOLS

# Weather tool

@tool
def get_weather(city:str)->str:
    """Get the current weather for the given city"""
    API_KEY=os.getenv("OPENWEATHER_API_KEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response=requests.get(url)
    data=response.json()
    """ pasrer=StrOutputParser()
    print("DEBUG:",data) """

    if str(data.get("cod"))!="200":
        return f"Error : {data.get('message','Could not fetch weather')}"

    temp=data["main"]["temp"]
    desc=data["weather"][0]["description"]

    return f"weather in {city}: {desc}, {temp} degreee celsius" 

output=get_weather.invoke("Bangalore")
print(output)

# Tavily new tool

tavily_client=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def get_news(news:str)->str:
    """Get the current news of the given query"""
    city="bengaluru"
    query=f"latest news in {city}"
    response=tavily_client.search(
        query=query,
        search_depth="basic",
        max_results=3
    )

    result=response.get("results",[])
    if not result:
            return f"No recent news found for {city}"
            
    news_list=[]
    for r in result:
            url=r.get("url","")
            snippet=r.get("content","")
    
            news_list.append(
                f" {url} {snippet[:100]}"
            )
    
    return f"latest news in {city}:" + "".join(news_list)

output=get_news.invoke("Bengaluru")
print(output)
    
llm=ChatGroq(model="openai/gpt-oss-120b", api_key="")

tools={
      "get_weather":get_weather,
      "get_news":get_news
}

llm.bind_tools([get_weather,get_news])

# AGENT LOOP

message=[]

print("CITY INTELLIGENCE SYSTEM")
print("Type exit to quit the system")


    
        
       
        
