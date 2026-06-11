from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
load_dotenv()
embeddings = OpenAIEmbeddings(model="text-embedding-3-large", dimensions=300)
documents=[
    "The capital of India is New Delhi.",
    "The capital of France is Paris.",   
    "The capital of Germany is Berlin."
]
query = "What is the capital of france?"   
doc_embeddings = embeddings.embed_documents(documents)
query_embedding = embeddings.embed_query(query)
cosine_similarity([query_embedding], doc_embeddings)
score = cosine_similarity([query_embedding], doc_embeddings)[0]
# score = score[0]
index,score=sorted(list(enumerate(score)),key=lambda x:x[1])[-1]
print(query)
print(documents[index])
print("Similarity Score:",score)

