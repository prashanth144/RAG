from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

essay_prompt=ChatPromptTemplate.from_template(
    """
    Question:Give the essay of {topic} 
    """
)

question_prompt=ChatPromptTemplate.from_template(
    """
    Question :give the possible question on {topic} which can ask in interview
    
    """
)

topic="Machine_learning"

llm=ChatGroq(model="openai/gpt-oss-120b", api_key="")

parsers=StrOutputParser()



chain={
    "essay":essay_prompt | llm | parsers,
    "question":question_prompt |llm |parsers

}
parallel_runnbles=RunnableParallel(chain)

input_message=parallel_runnbles.invoke({"topic":"Machine_learning"})
print(input_message['essay'])
print(input_message['question'])



