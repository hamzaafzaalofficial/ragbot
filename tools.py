from langchain.tools import tool
from sympy.parsing.sympy_parser import parse_expr
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq

#register as a LangChain tool" requirement
#Tool registration is the important parts that make this a LangChain tool.
# SymPy function is responsible for converting a string such as
@tool
def calculator_tool(expression: str) -> str:
    """
    Use this tool for arithmetic and mathematical calculations.
    Supports operations such as +, -, *, /, **, sqrt(), log(), sin(), cos(), etc.
    Use this tool whenever the user asks for mathematical computation.
    """

    try:
        # Parse safely with SymPy
        operation=parse_expr(expression)
        ans=operation.evalf()
        #as above we contracted expression will be string and what will be returned will also be string.
        return str(ans)

    except Exception:
        return "Invalid mathematical expression."

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vectorstore = FAISS.load_local(r"D:\GENAI Project\Activity\ragbot\faiss_index",embeddings,allow_dangerous_deserialization=True)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

@tool
def knowledge_search(question: str) ->str: 
    """Use this tool FIRST for questions about the uploaded documents, notes, PDFs,course material, feature engineering content, EDA topics, or any information
      that may exist in the FAISS knowledge base. Retrieve relevant document content before answering."""
    
#also weak """Use this tool to search the FAISS knowledge base and retrieve information from the indexed documents. 
##         Use it whenever the user asks questions that require information contained in the uploaded documents."""
# when ran with above , it was not slecting the tool.
#weak one:  """use this tool for rag based problems"""
#to define the three next statments in the tool, its not good, u will call them and thse will be loaded everytme you call them
#so instead define them outside the function tool. but you are only calling knowledge_search tool, how wil the above functionality
#of loading work define them in modular level, above the function, the file you are calling, in agent.py file you will write 
# from tools import knowledge_search() this will only load its functionality but what about the modular level that is required to run it?
# in python when we do from tool import _ it first run the tools.py file and then made the fucntioanly available so these 
# will be avaialble also. 

#embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
#vectorstore = FAISS.load_local(r"D:\GENAI Project\Activity\ragbot\faiss_index",embeddings,allow_dangerous_deserialization=True)
#retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    results = retriever.invoke(question)
    if not results:
        return "no relevant info found"
    context = "\n\n".join(document.page_content
                          for document in results)
    return context
    
