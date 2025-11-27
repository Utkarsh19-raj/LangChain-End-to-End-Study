from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
from dotenv import load_dotenv
import os

load_dotenv()


llm = HuggingFaceEndpoint(
    repo_id = "meta-llama/Llama-3.1-8B-Instruct",
    task = "text-generation"
)

model = ChatHuggingFace(llm = llm)

prompt1 = ChatPromptTemplate.from_template(
    "write a joke about {topic}"
)

parser = StrOutputParser()

prompt2 = ChatPromptTemplate.from_template(
    "explain the following joke {topic}"
)

chain = RunnableSequence(prompt1, model, parser, prompt2, model, parser)

result =chain.invoke({'topic': 'machine learning'})

print(result)

