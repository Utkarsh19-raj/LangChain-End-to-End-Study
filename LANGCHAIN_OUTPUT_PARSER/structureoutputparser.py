from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
import os

load_dotenv()


llm = HuggingFaceEndpoint(
    repo_id = "meta-llama/Llama-3.1-8B-Instruct",
    task = "text-generation"
)

model = ChatHuggingFace(llm = llm) 

schema = [
    ResponseSchema('fact1', discription = "fact 1 about this topic"),
    ResponseSchema('fact2', discription = "fact 2 about this topic"),
    ResponseSchema('fact3', discription = "fact 3 about this topic")
]

parser = StructuredOutputParser.from_response_schemas(schema)

template = PromptTemplate(
    template= 'give me 3 interesting fact about {topic} \n {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

prompt = template.invoke({'topic': 'deep sea creations'})

result =model.invoke(prompt)
final_result = parser.parse(result.content)

print(final_result)


