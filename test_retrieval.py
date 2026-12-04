from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


#loads the database
#was getting a serialization error, to remove used allow dangerous deserialization=true, 
#also passed embeddings, 
vectorstore = FAISS.load_local(r"D:\GENAI Project\Activity\ragbot\faiss_index",embeddings,allow_dangerous_deserialization=True)
#user queries
query= input()
#retriever has the vectorstore already at this stage and its initialized
retriever = vectorstore.as_retriever()
#now we need to give retriever the input, 
results = retriever.invoke(query)

for document in results:
    print("Retrieved Content:")
    print(document.page_content)

    print("Source Page:")
    print(document.metadata["page"])

    print("----------------------")

