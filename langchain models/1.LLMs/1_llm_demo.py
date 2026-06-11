from langchain_openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
llm=OpenAI(model='gpt-4o-mini')
result=llm.invoke("who is captain of team india ")
print (result)