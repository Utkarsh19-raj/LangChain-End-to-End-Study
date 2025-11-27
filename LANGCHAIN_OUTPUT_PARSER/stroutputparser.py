"""from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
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

prompt1 =template1.invoke({'topic' : 'Data science'})
result = model.invoke(prompt1)

prompt2 = template2.invoke({'text': result.content})

result1 = model.invoke(prompt2)

print(result1.content)


"""




