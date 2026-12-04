
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
#HuggingFaceEmbeddings is the LangChain class designed to work with embedding models hosted by Hugging Face.
#The class name tells you where the model is coming from.
#langchain_huggingface is a Python package/module that LangChain provides for integrating with Hugging Face models.
#It contains classes like HuggingFaceEmbeddings.
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Load PDF
loader = PyPDFLoader("data/feature_engineering.pdf")
documents = loader.load()

# Split into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(documents)

# Create embedding model
#creating an object from a class, and use the specific instructions. 
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Create FAISS vector store
#Create a FAISS vector store from these documents, using this embedding model.
#creates a searchable vector database.
vectorstore = FAISS.from_documents(
    documents=chunks,
    embedding=embeddings
)

# Save locally
vectorstore.save_local("faiss_index")

