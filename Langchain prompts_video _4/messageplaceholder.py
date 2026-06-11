from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(
    model='llama-3.3-70b-versatile',
    temperature=0
)

chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human', '{query}')
])

chat_history = []

# chat history load karo
with open('chat_history.txt') as f:
    lines = f.readlines()
    for line in lines:
        if line.strip():
            chat_history.append(HumanMessage(content=line.strip()))

print(chat_history)

# Prompt banao
prompt = chat_template.invoke({'chat_history': chat_history, 'query': 'Where is my refund'})
print(prompt)

# Model se result lo
chain = chat_template | model
result = chain.invoke({'chat_history': chat_history, 'query': 'Where is my refund'})
print(result.content)