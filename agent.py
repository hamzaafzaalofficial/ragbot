from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
#from package.module import class
#pip install uses hyphens , import uses underscores.
#from langchain_community.document_loaders import PyPDFLoader
load_dotenv()

llm = ChatGroq(
model="openai/gpt-oss-20b",
api_key=os.getenv("GROQ_API_KEY"),
temperature=0
)


from tools import calculator_tool, knowledge_search
#defining the tool
tools = [calculator_tool,knowledge_search]
#making the tool available to LLM thorugh tool binding
llm_with_tools = llm.bind_tools(tools)
question=input("Enter your Question?")

def agent(question):
    response = llm_with_tools.invoke(question)
    #return doesnot prints.
    return response

response=agent(question)
print(response.content)
print(response.tool_calls)