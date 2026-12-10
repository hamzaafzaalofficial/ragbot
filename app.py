# app.py
# in this we are building a conversational state, this code will be used for storage purpose, 
# which will be passed to the llm while generating a response. we can set the limiting chat history
# to pass to the model, so otherwise it would be token more and expesnive, and more tokens often get hallucinated.
# most AI applications uses summary of the conversation history like chat gpt. # other use most relevant. we have 2 more options, not
# good, keep all history, # keep only recent history

# note this one is AI Generated session history.
# we can use our own way to build it. 
import streamlit as st
from rag import ask_question

st.set_page_config(
    page_title="RAGBot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 RAGBot")

st.write(
    """
    Ask questions about your uploaded documents.
    The assistant retrieves relevant information from the document
    knowledge base before generating a response.
    """
)

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_query = st.chat_input("Ask a question about your documents...")

if user_query:

    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_query}
    )

    with st.chat_message("user"):
        st.markdown(user_query)

    # Generate response
    with st.chat_message("assistant"):

        with st.spinner("Searching documents and generating response..."):

            answer, source_docs = ask_question(user_query)

            st.markdown(answer)

            # Expandable source section
            with st.expander("Source Documents"):

                if source_docs:
                    for i, doc in enumerate(source_docs, start=1):

                        st.markdown(f"### Document Chunk {i}")

                        st.write(doc.page_content)

                        if doc.metadata:
                            st.json(doc.metadata)

                        st.divider()
                else:
                    st.write("No source documents found.")

    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )