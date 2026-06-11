
from langchain_community.document_loaders import DirectoryLoader
from langchain_community.document_loaders import PyPDFLoader
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

# Groq Model
model = ChatGroq(
    model='llama-3.3-70b-versatile',
    temperature=0
)

# Load all PDFs from folder
loader = DirectoryLoader(
    path='books',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

# Lazy Load Documents
docs = loader.lazy_load()

# Print metadata of each document
for document in docs:
    print(document.metadata)

