"""from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate

chat_template=ChatPromptTemplate([
    SystemMessage(content="You are a helpful{domain} expert"),
    HumanMessage(content="explain {topic} to in a simple way")
])

prompt=chat_template.invoke({"domain":"deep learning", "topic":"LSTM"})

print(prompt)
"""



### Final version of chatprompt_templates.py

from langchain_core.prompts import ChatPromptTemplate

chat_template=ChatPromptTemplate([
    ('system', 'You are a helpful {domain} expert' ),
    ('human', 'explain {topic} to in a simaple way')
])
 
prompt=chat_template.invoke({"domain":"deep learning", "topic":"LSTM"})

print(prompt)
