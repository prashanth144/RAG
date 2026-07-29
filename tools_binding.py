from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain.tools import tool
from rich import print

# 1 creating a tool

@tool
def get_length(statement:str)->int:
     """ calculating the length of a string here """
     return f" the length of the statement is {len(statement)}"


llm=ChatGroq(model="openai/gpt-oss-120b", api_key="")

# Tool binding

llm_with_tool=llm.bind_tools([get_length])

result=llm.invoke("hello")
result2=llm_with_tool.invoke("hello")

print(result)
print()
print()
print(result2)


# Input tokens increase in bindings
