# BUILT-IN TOOLS

from dotenv import load_dotenv
load_dotenv()

from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

search_tools=TavilySearchResults(max_result=5)

llm=ChatGroq(model="openai/gpt-oss-120b", api_key="")

prompt=ChatPromptTemplate.from_template(
    """
    You are a helpful assistant which summarise the following news in proper bullet points 
    {news}
    
    """
)

parser=StrOutputParser()

chain=prompt | llm |parser

news_result=search_tools.run("latest AI news of 2026")

result=chain.invoke({"news":news_result})

print(result)



