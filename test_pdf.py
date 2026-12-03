#from package.module import class
#pip install uses hyphens , import uses underscores.
from langchain_community.document_loaders import PyPDFLoader

#task2

loader = PyPDFLoader("data/feature_engineering.pdf")
documents = loader.load()
print("Total pages:", len(documents))
print("\nExtracted Text Sample:")
print(documents[0].page_content[:500])
print("\nFirst Page Metadata:")
print(documents[0].metadata)
if documents and documents[0].page_content.strip():
    print("\nCheckpoint 2: PDF read successfully!")
else:
    print("\nCheckpoint 2: PDF extraction failed!")