"""from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
import os

load_dotenv()


llm = HuggingFaceEndpoint(
    repo_id = "meta-llama/Llama-3.1-8B-Instruct",
    task = "text-generation"
)

model = ChatHuggingFace(llm = llm) 

parser = JsonOutputParser()

template = PromptTemplate(
    template = "Generate a JSON object with keys 'title', 'author', and 'summary' about the topic \n {format_instruction}",
    input_variables=[],
    partial_variables={'format_instruction': parser.get_format_instructions()}

)

prompt = template.format()

#print(prompt)

result=model.invoke(prompt)
#print(result.content)

final_result = parser.parse(result.content)


#print(final_result)
print(final_result['author'])

print(type(final_result))"""




#### Example of chaining with JsonOutputParser



from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
import os

load_dotenv()


llm = HuggingFaceEndpoint(
    repo_id = "meta-llama/Llama-3.1-8B-Instruct",
    task = "text-generation"
)

model = ChatHuggingFace(llm = llm) 

parser = JsonOutputParser()

template = PromptTemplate(
    template = "Generate a JSON object with keys 'title', 'author', and 'summary' about the topic \n {format_instruction}",
    input_variables=[],
    partial_variables={'format_instruction': parser.get_format_instructions()}

)

chain = template | model | parser

result =chain.invoke({})

print(result)




