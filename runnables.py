from dotenv import load_dotenv

load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

prompt =ChatPromptTemplate.from_template(
    """Explain {topic} in simple words"""
)

llm=ChatGroq(model="openai/gpt-oss-120b", api_key="")

parser=StrOutputParser()

chain=prompt | llm | parser
result=chain.invoke("Machine_learning")
print(result)




""" formatted_prompt=prompt.format_messages(topic="Machine learning")

response=llm.invoke(formatted_prompt)

final_response=parser.parse(response.content) """