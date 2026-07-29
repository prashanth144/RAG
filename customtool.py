from langchain.tools import tool

@tool
def greeting(name):
    """ generate a greetings for the name here """
    return f"hello good morning {name}, Welcome to customtool file"


result=greeting.invoke({"name":"prashanth"})

print(result)
print(greeting.name)
print(greeting.description)
print(greeting.InputType)
# It acts like a tools ,and tools are nothing but runnables ,therefore we should use .invoke
