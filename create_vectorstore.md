FAISS receives chunks.
FAISS calls the embedding object on each chunk.
The embedding model converts each chunk into a vector.
FAISS stores those vectors in an index.
Later, queries can be converted to vectors and matched against the stored vectors.

embedding=embeddings
You are not passing vectors here.
You are passing the embedding object itself.
FAISS will use that object whenever it needs to create embeddings.

vectorstore
The finished searchable object