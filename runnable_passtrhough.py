from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough,RunnableParallel
    



code_prompt=ChatPromptTemplate.from_messages(
    [
        ("system","you are a code generator"),
        ("human","{topic}")
    ]
)

explain_prompt=ChatPromptTemplate.from_messages(
    [
        ("system","you are a helpful ai assitant who explain code in simple way")
        ,
        ("human","Explain the following code in simple way{code}")
        ]
)


llm=ChatGroq(
    model="openai/gpt-oss-120b", api_key=""
)

parser=StrOutputParser()

# code_prompt-->LLM --->Sturcutred output -->explain_prompt -->LLM -->structured_output



code_sequence=code_prompt | llm | parser 

parallel_sequence=RunnableParallel(
    {
        "code":RunnablePassthrough(),
        "explaination":explain_prompt | llm |parser 

    }
)

chain=code_sequence | parallel_sequence

output=chain.invoke({"topic":"give the code of pallindrome sequence"})

print(output['code'])
print(output['explaination'])

