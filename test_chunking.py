from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.document_loaders import PyPDFLoader
loader = PyPDFLoader("data/feature_engineering.pdf")
documents = loader.load()

chunk_size=1000
chunk_overlap=200

splitter = RecursiveCharacterTextSplitter(
chunk_size=chunk_size,
chunk_overlap=chunk_overlap
)

chunks = splitter.split_documents(documents)
print(len(chunks))

print(chunks[0].page_content)
print(chunks[0].metadata)


