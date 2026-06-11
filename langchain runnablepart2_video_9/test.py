from langchain_groq import ChatGroq



from dotenv import load_dotenv
load_dotenv()

model = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
model.invoke("who is the director of calsoft?")

print (model.invoke("who is the director of calsoft pune office located in mumbai?"))
