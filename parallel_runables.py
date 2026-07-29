from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from langchain_core.runnables import RunnableLambda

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



llm=ChatGroq(model="openai/gpt-oss-120b", api_key="")

parsers=StrOutputParser()



chain={
    "essay":RunnableLambda(lambda X:X ['essay'])|essay_prompt | llm | parsers,
    "question":RunnableLambda(lambda x:x['question'] )| question_prompt |llm |parsers

}
parallel_runnbles=RunnableParallel(chain)

result=parallel_runnbles.invoke(
    {
        "essay":{"topic":"deep_learning"},
        "question":{"topic":"machine learning"}
    }
)

# for only one kind of input topic

""" input_message=parallel_runnbles.invoke({"topic":"Machine_learning"}) """
print(result['essay'])
print(result['question'])



