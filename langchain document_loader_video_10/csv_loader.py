
from langchain_community.document_loaders import CSVLoader
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

# Groq Model
model = ChatGroq(
    model='llama-3.3-70b-versatile',
    temperature=0
)

# Load CSV File
loader = CSVLoader(
    file_path='Social_Network_Ads.csv'
)

docs = loader.load()

# Check Loaded Data
print("Total Rows:", len(docs))

print("\nSecond Row:\n")
print(docs[1])

# Prompt
prompt = PromptTemplate(
    template='''
Analyze the following CSV row data:

{data}

Provide a short summary.
''',
    input_variables=['data']
)

# Parser
parser = StrOutputParser()

# Chain
chain = prompt | model | parser

# Invoke
result = chain.invoke({
    'data': docs[1].page_content
})

print("\nAI Response:\n")
print(result)
