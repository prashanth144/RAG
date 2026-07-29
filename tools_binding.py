from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain.tools import tool
from rich import print
from langchain_core.messages import HumanMessage

# TOOL

@tool
def get_length(statement:str)->int:
     """ return the number fo character in a given text """
     return len(statement)

# LLM

llm=ChatGroq(model="openai/gpt-oss-120b", api_key="")

# LLM + TOOL

llm_with_tool=llm.bind_tools([get_length])

# STEP 1: LLM DECIDES TOOL

result=llm_with_tool.invoke(
     "return the number fo character in a given text :'hello how are you"
     )

# STEP 2-4: EXECUTE THE TOOL

if result.tool_calls:
     tool_call=result.tool_calls[0]
     tool_result=get_length.invoke(tool_call["args"])

# STEP 5 | Send back to LLM

final_response=llm.invoke(
     f"the length of the text is {tool_result}"
)

print(final_response.content)

# Input tokens increase in bindings

# Tool Calling : LLM finds which tools should use

# Tool Exectution : Execute Tool Calling
