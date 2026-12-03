from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
#from package.module import class
#pip install uses hyphens , import uses underscores.
from langchain_community.document_loaders import PyPDFLoader
load_dotenv()

llm = ChatGroq(
model="openai/gpt-oss-20b",
api_key=os.getenv("GROQ_API_KEY"),
temperature=0
)

###task1
response = llm.invoke("What is DevOps? Explain in one sentence.")
print(response.content)


