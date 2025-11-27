from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
#import langchain_core.messages
#from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen3-VL-2B-Instruct",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)

result = model.invoke("What is CNN in deep learning?")
print(result.content)




"""
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
import langchain_core.messages
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()

# Create the Hugging Face endpoint for text generation
llm = HuggingFaceEndpoint(
    repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
    temperature=0.7,
    max_new_tokens=200,
)

# Wrap the endpoint in a chat model interface
model = ChatHuggingFace(llm=llm)

# ✅ Pass a proper message object, not a plain string
result = model.invoke([HumanMessage(content="What is CNN in deep learning?")])

# Print the model's response
print(result.content)

"""



"""
from langchain_huggingface import HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

model = HuggingFaceEndpoint(
    repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
    temperature=0.7,
    max_new_tokens=200,
)

result = model.invoke("What is CNN in deep learning?")
print(result)"""
