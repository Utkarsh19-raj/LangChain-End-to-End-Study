from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel
from dotenv import load_dotenv
import os

load_dotenv()


llm = HuggingFaceEndpoint(
    repo_id = "meta-llama/Llama-3.1-8B-Instruct",
    task = "text-generation"
)


prompt1 = ChatPromptTemplate.from_template(
    "generate a tweet about {topic}"
)

prompt2 = ChatPromptTemplate.from_template(
    "generate a Linkedin post about {topic}"
)

model = ChatHuggingFace(llm = llm)

parser= StrOutputParser()

parallel_chain = RunnableParallel({
    'tweet' : RunnableSequence(prompt1, model, parser),
    'linkedin' : RunnableSequence(prompt2, model, parser)
}
)

result=parallel_chain.invoke({'topic': 'machine learning'})

print(result['tweet'])
print(result['linkedin'])



