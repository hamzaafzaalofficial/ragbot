from rag import ask_question

query = input("Enter your question: ")

answer, source_docs = ask_question(query)

print("\nAnswer:")
print(answer)

print("\nSources:")
for doc in source_docs:
    print(f"Page: {doc.metadata.get('page', 'Unknown')}")