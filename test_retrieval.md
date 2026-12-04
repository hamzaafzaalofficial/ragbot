vectorstore.similarity_search("What is LangChain?")
User Query
    ↓
Embedding Model
    ↓
Query Vector
    ↓
FAISS Search
    ↓
Closest Stored Vectors
    ↓
Matching Chunks

chunks = text
 • embeddings = text → vectors
 • FAISS = vector index + search
 • vectorstore = searchable database of embedded chunks
 • similarity_search() = query → embedding → nearest chunks

 embeddings = HuggingFaceEmbeddings(...)
vectorstore = FAISS.from_documents(...)
results = vectorstore.similarity_search(...)

LangChain supports many vector databases:
 • FAISS
 • Chroma
 • Pinecone
 • Weaviate
 • Milvus
They don't all have the same search API.
So instead of writing:
faiss.search(...)
chroma.search(...)
LangChain gives you a common interface:
retriever.get_relevant_documents(...)
The retriever is an abstraction layer. Your application talks to the retriever, and the retriever talks to the underlying vector store.