from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
#from package.module import class
#pip install uses hyphens , import uses underscores.
#from langchain_community.document_loaders import PyPDFLoader
load_dotenv()

#think about word level embeddings and sentence level embeddings. 
#if we just do word level embedding then when the user will search with a sligh word change, 
# the retrieval might not be able to do it. the model does sentence level embeddings, so that the sentences which means same things
# are kept close together. think about river bank and bank account. the bank has the same embeddings but the contexual embeddings are
# enhanced by using the context alongside bank, what bank, river bank, so its get a different sentence embeddings and bank account gets
# differnt embeddings. 

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.load_local(r"D:\GENAI Project\Activity\ragbot\faiss_index",embeddings,allow_dangerous_deserialization=True)
#user queries
#retriever has the vectorstore already at this stage and its initialized
#k tells how many searches you want 1 , 2 , 3 etc
#retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
#now we need to give retriever the input, 
#results = retriever.invoke(query)
#results= (page_content="Feature engineering is the process of...",  metadata={"page": 12, "source": "book.pdf"})





def ask_question(query):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    results = retriever.invoke(query)
    context = "\n\n".join(
       document.page_content
       for document in results)
    prompt = f"""SYSTEM_PROMPT:{SYSTEM_PROMPT} Context:{context} Question:{query}"""
    response = llm.invoke(prompt)
    return response.content, results

SYSTEM_PROMPT = """You are an AI assistant.Use the provided context to answer the user's question.
If the answer is not present in the context, state precisely "I cannot find information in the provided documents."""


llm = ChatGroq(
model="openai/gpt-oss-20b",
api_key=os.getenv("GROQ_API_KEY"),
temperature=0
)

query = input("Enter your query: ")
answer, sources = ask_question(query)


if "cannot find" not in answer.lower():
    print("\n" + "=" * 50)
    print(answer)
    for document in sources:
        print("Source Page:")
        print(document.metadata["page"])
else: 
    print(answer)