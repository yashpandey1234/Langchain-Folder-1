
from langchain_community.document_loaders import WebBaseLoader
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

# Groq Model
model = ChatGroq(
    model='llama-3.3-70b-versatile',
    temperature=0
)

# Prompt Template
prompt = PromptTemplate(
    template='''
Answer the following question:

Question:
{question}

From the following text:
{text}
''',
    input_variables=['question', 'text']
)

# Output Parser
parser = StrOutputParser()

# URL
url = 'https://www.flipkart.com/apple-macbook-air-m2-16-gb-256-gb-ssd-macos-sequoia-mc7x4hn-a/p/itmdc5308fa78421'

# Load Webpage
loader = WebBaseLoader(url)

docs = loader.load()

# Chain
chain = prompt | model | parser

# Invoke
result = chain.invoke({
    'question': 'What is the product that we are talking about?',
    'text': docs[0].page_content
})

print(result)

