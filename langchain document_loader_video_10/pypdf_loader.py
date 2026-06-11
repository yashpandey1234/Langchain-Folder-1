
from langchain_community.document_loaders import PyPDFLoader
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

# PDF Loader
loader = PyPDFLoader('dl-curriculum.pdf')

docs = loader.load()

# Check PDF data
print("Total Pages:", len(docs))

print("\nFirst Page Content:\n")
print(docs[0].page_content)

print("\nSecond Page Metadata:\n")
print(docs[1].metadata)

# Prompt
prompt = PromptTemplate(
    template='Summarize the following PDF content:\n{content}',
    input_variables=['content']
)

# Parser
parser = StrOutputParser()

# Chain
chain = prompt | model | parser

# Invoke
result = chain.invoke({
    'content': docs[0].page_content
})

print("\nSummary:\n")
print(result)

