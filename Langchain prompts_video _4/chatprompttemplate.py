from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(
    model='llama-3.3-70b-versatile',
    temperature=0
)

chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful {domain} expert'),
    ('human', 'Explain in simple terms, what is {topic}')
])

prompt = chat_template.invoke({'domain': 'cricket', 'topic': 'Dusra'})
print(prompt)

# Model se result bhi lo
chain = chat_template | model
result = chain.invoke({'domain': 'cricket', 'topic': 'Dusra'})
print(result.content)