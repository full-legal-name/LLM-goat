from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

model = ChatOllama(model = "miku")
prompt = ChatPromptTemplate.from_template("""{user_input}""")
parser = StrOutputParser()

chain = prompt | model | parser

user_input = input("Its me miku")
response = chain.invoke({"user_input" : user_input})
print(response)