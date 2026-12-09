from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

#think about word level embeddings and sentence level embeddings. 
#if we just do word level embedding then when the user will search with a sligh word change, 
# the retrieval might not be able to do it. the model does sentence level embeddings, so that the sentences which means same things
# are kept close together. think about river bank and bank account. the bank has the same embeddings but the contexual embeddings are
# enhanced by using the context alongside bank, what bank, river bank, so its get a different sentence embeddings and bank account gets
# differnt embeddings. 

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
#k tells how many searches you want 1 , 2 , 3 etc
retriever = vectorstore.as_retriever(search_kwargs={"k": 1})
#now we need to give retriever the input, 
results = retriever.invoke(query)
#results= (page_content="Feature engineering is the process of...",  metadata={"page": 12, "source": "book.pdf"})


for document in results:
    print("Retrieved Content:")
    print(document.page_content)

    print("Source Page:")
    print(document.metadata["page"])

