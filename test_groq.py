from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

print("Connecting to Groq...")

llm = ChatGroq(
    model="llama-3.1-8b-instant"
)

response = llm.invoke("What is LangChain? Explain in 2 sentences.")

print("\nResponse:")
print(response.content)