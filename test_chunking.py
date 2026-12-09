from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.document_loaders import PyPDFLoader
loader = PyPDFLoader("data/feature_engineering.pdf")
documents = loader.load()

#chunking strategy, fixed (may cut a idea in half) , structured aware chunking ( think about it when your document has a 
# structure proper), semantic (think about it when we have a topic switch in our document, and then we want it to make chunks
# relatable to that), we are concerned about it because when the output will return, it will be returned in form of chunks, if chunks 
# are not created or the context in them is lost in any way, then the returned ans will be incomplete. so that is why we want chunking
# to be properly done. think about using a structured aware chunking where document is leave policy, there may be 
# sick leaves, casual leaves , etc. if we chunk it all, there are two issues, one that it is too long for a response, the other 
# the answer is too long and may get bored to the user, if he only wants to get sick leave, it will give all the annaul leaves chunk 
# back, so ideally we would use semantic chunking within the structured aware chunking. 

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


