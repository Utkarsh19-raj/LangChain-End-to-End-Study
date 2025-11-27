from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
import os

load_dotenv()


llm = HuggingFaceEndpoint(
    repo_id = "meta-llama/Llama-3.1-8B-Instruct",
    task = "text-generation"
)

model = ChatHuggingFace(llm = llm)  

## template 1 first prompt -> details report
template1 = PromptTemplate(
    template = 'write the detailed report about the {topic}',
    input_variables = ['topic']
)

## template 2 second prompt -> summary of report

template2 =PromptTemplate(
    template = 'write the 5 line summary of the following report /n {text}',
    input_variables = ['text']
)

parser = StrOutputParser()

chain = template1 | model | parser | template2 | model | parser


result = chain.invoke({'topic': "data science"})

print(result)



