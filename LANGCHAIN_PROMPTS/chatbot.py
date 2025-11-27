### 1st version of chatbot.py

"""from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task = "text-generation"
)

model = ChatHuggingFace(llm=llm)


while True:
    user_input = input('you:')
    if user_input =='exit':
        break
    result = model.invoke(user_input)
    print('bot:', result.content)

"""

###2nd version of chatbot.py
"""from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task = "text-generation"
)

model = ChatHuggingFace(llm=llm)

chat_history = []

while True:
    user_input = input('you:')
    chat_history.append(user_input)
    if user_input =='exit':
        break
    result = model.invoke(chat_history)
    chat_history.append(result.content)
    print('bot:', result.content)


print(chat_history)"""




### Final version of chatbot.py

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task = "text-generation"
)

model = ChatHuggingFace(llm=llm)

chat_history = [
    SystemMessage(content="You are a helpful assistant"),
]

while True:
    user_input = input('you:')
    chat_history.append(HumanMessage(content=user_input))
    if user_input =='exit':
        break
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print('bot:', result.content)


print(chat_history)


