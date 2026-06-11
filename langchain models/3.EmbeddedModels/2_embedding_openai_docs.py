from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()
embeddings = OpenAIEmbeddings(model="text-embedding-3-large", dimensions=32)
documents=[
    "The capital of India is New Delhi.",
    "The capital of France is Paris."
]



result = embeddings.embed_query("documents")
print(str(result))