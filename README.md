# ragbot
#there is difference in class names and pip package names/library and modules names.
# RAGBot: Agentic Knowledge Assistant

<img width="1600" height="790" alt="image" src="https://gist.github.com/user-attachments/assets/a5b3a872-8439-410e-9fb2-3d5ce4a64d6c" />


## 1\. Project Description


In this project, you will build and deploy an **Agentic Knowledge Assistant (RAGBot)** using Python, LangChain, GPT-OSS, FAISS, and Streamlit.

The application will initially work with a PDF document and later be extended to support a structured JSONL knowledge base.

Unlike a traditional RAG chatbot, your application must also behave as an AI agent capable of deciding when to use available tools.

The final application must support:

- Document-based question answering.
- Semantic search using a vector database.
- GPT-OSS integration through Groq.
- Conversational memory.
- Calculator functionality.
- Knowledge-base search as an agent tool.
- Autonomous tool selection and execution.
- Interactive Streamlit interface.
- Cloud deployment.



# PART 1: PROJECT SETUP

<details>
<summary><strong> Project Setup </strong></summary>

 
## Step 1: Create the Repository

Create a GitHub repo named: `ragbot`
- Make it public, add python .gitignore, and a README.md file
- Clone this repo on your system
- Open this folder in VS Code.

## Step 2: Create a Virtual Environment

Create and activate a Python virtual environment.

Requirements:

- Recommended Python version: 3.11 or a compatible version supported by your dependencies.
- All project dependencies must be installed inside the virtual environment.
- Verify that your terminal is using the correct Python environment.

## Step 3: Create the Initial Project Files

Create the following files:

- `requirements.txt`
- `.gitignore`
- `.env`

Your `requirements.txt` must include the libraries required for:

- Streamlit
- LangChain
- LangChain Community integrations
- LangChain Core
- Groq integration
- Text splitting
- FAISS
- Sentence Transformers
- PyTorch dependencies as required by your environment
- PDF processing
- Environment variable management

Install all dependencies.

### Security Requirements

Your `.gitignore` must exclude:

- Virtual environment directories.
- `.env` files.
- Python cache files.
- Compiled Python files.
- Local Streamlit secrets.
- Operating-system-generated files.

Do not expose API credentials in GitHub.

**Important:** The FAISS database must be included in your repository for the deployment approach used in this assignment.

 </details>

# PART 2: GROQ AND GPT-OSS INTEGRATION

<details>
<summary><strong> Setting up API </strong></summary>

  
## Step 4: Obtain Groq API Access

Create a Groq account and generate an API key.

Store the API key in your local environment configuration.

Use the following model:

`openai/gpt-oss-20b`

## Step 5: Create `test_groq.py`

Create a separate testing file named:

`test_groq.py`

Your task:

- Load the environment variables.
- Initialize the Groq chat model.
- Send a simple test question.
- Display the model's response.
- Verify that the API connection works.

### Checkpoint 1

You should successfully communicate with GPT-OSS before proceeding.

</details>

# PART 3: PDF PROCESSING

<details>
<summary><strong> Processing Data </strong></summary>

## Step 6: Create the Data Directory

Create a folder named:

`data/`

Place the provided PDF document inside this directory. [Download the data from this repo](https://github.com/SagarChhabriya/atomcamp/tree/main/data/rag-data)

Use the following filename:

`feature_engineering.pdf`

Your directory should look like:

text

```text
ragbot/
│
├── data/
│   └── feature_engineering.pdf
│
├── requirements.txt
├── .gitignore
└── .env
```

## Step 7: Create `test_pdf.py`

Create a testing file named:

`test_pdf.py`

Your task:

- Load the supplied PDF.
- Extract its textual content.
- Identify the number of pages.
- Display a sample of the extracted text.
- Verify that the document is being read correctly.

### Checkpoint 2

You should be able to extract readable text from the PDF.

</details>
  
# PART 4: DOCUMENT CHUNKING

<details>
<summary><strong> Chunking </strong></summary>

## Step 8: Create `test_chunking.py`

Create:

`test_chunking.py`

Your task:

- Load the PDF.
- Apply an appropriate text-splitting strategy.
- Experiment with chunk size and overlap.
- Generate document chunks.
- Display the total number of chunks.
- Inspect sample chunks.
- Examine the metadata associated with each chunk.

Understand the relationship between document pages, chunks, and metadata.

### Checkpoint 3

You should have successfully converted the PDF into smaller, searchable document segments.

</details>
  
  
# PART 5: EMBEDDINGS AND FAISS VECTOR DATABASE

<details>
<summary><strong> building and storing text vectors </strong></summary>

  
## Step 9: Create `create_vectorstore.py`

Create:

`create_vectorstore.py`

This file will be responsible for preparing the knowledge base.

Your task:

1. Load the PDF.
2. Split its content into chunks.
3. Initialize a sentence-transformer embedding model.
4. Generate embeddings for all chunks.
5. Create a FAISS vector database.
6. Save the vector database locally.

Use the embedding model:

`sentence-transformers/all-MiniLM-L6-v2`

The resulting directory should contain:

text

```text
faiss_index/
├── index.faiss
└── index.pkl
```

The vector database should be generated locally and reused by the application instead of processing the PDF every time a user asks a question.

## Step 10: Verify the Vector Database

Confirm that:

- The FAISS database has been created.
- Both index files are present.
- The database can be saved and loaded.
- The embedding model used during retrieval is compatible with the model used during indexing.

### Checkpoint 4

You should now have a persistent vector database containing your PDF knowledge.

</details> 

# PART 6: TEST SEMANTIC RETRIEVAL

<details>
<summary><strong> test the retriever </strong></summary>

  
## Step 11: Create `test_retrieval.py`

Create:

`test_retrieval.py`

Your task:

- Load the saved FAISS database.
- Initialize the corresponding embedding model.
- Configure a retriever.
- Accept a question from the terminal.
- Retrieve the most relevant document chunks.
- Display the retrieved content.
- Display the source page information.

Test with questions such as:

- What is feature engineering?
- Why is feature engineering important?
- What are the different types of feature engineering?

Experiment with the number of retrieved chunks.

### Checkpoint 5

The retriever should return information relevant to the questions asked.

</details>
  
# PART 7: IMPLEMENT BASIC RAG

<details>
<summary><strong> The RAG </strong></summary>

  
## Step 12: Create `rag.py`

Create:

`rag.py`

This file will contain your reusable RAG functionality.

Implement the following responsibilities:

- Load the existing FAISS vector database.
- Initialize the embedding model.
- Create a retriever.
- Initialize GPT-OSS through Groq.
- Design an appropriate system prompt.
- Retrieve relevant context for incoming questions.
- Pass the retrieved context and question to the LLM.
- Return the generated answer.
- Preserve the retrieved source documents for reference.

Your RAG system must use the supplied document as its knowledge source.

It should also handle questions whose answers cannot be found in the retrieved context.

## Step 13: Create `test_rag.py`

Create:

`test_rag.py`

Your task:

- Import the RAG functionality.
- Accept a question from the terminal.
- Generate an answer using the RAG pipeline.
- Display the answer.
- Display the source documents and their page numbers.

### Checkpoint 6

Your basic RAG application should work independently of Streamlit.

You should understand the complete pipeline:

text

```text
PDF
  ↓
Document Loading
  ↓
Chunking
  ↓
Embeddings
  ↓
FAISS
  ↓
Retrieval
  ↓
Context
  ↓
GPT-OSS
  ↓
Answer
```

</details>

# PART 8: BUILD A STREAMLIT RAG APPLICATION

<details>
<summary><strong> Giving it a face: UI </strong></summary>

  
## Step 14: Create `app.py`

Create:

`app.py`

Build a basic Streamlit chat interface.

Your application must include:

- Application title: RAGBot.
- A short application description.
- Chat input.
- User message display.
- Assistant response display.
- Loading indicator while generating responses.
- Expandable source-document section.

Connect the application to the RAG functionality developed in `rag.py`.

Avoid recreating the RAG pipeline inside the Streamlit interface.

## Step 15: Test the Application

Run the application locally.

Test different questions about the PDF.

Verify that:

- Questions are processed correctly.
- Relevant answers are displayed.
- Source documents are accessible.
- The application does not repeatedly rebuild the FAISS database.

### Checkpoint 7

You should now have a working PDF-based RAG chatbot.

</details>

# PART 9: ADD CONVERSATIONAL MEMORY

<details>
<summary><strong> adding memory component </strong></summary>


## Step 16: Upgrade `rag.py`

Extend your RAG implementation to support conversation history.

Your updated RAG functionality must accept both:

- The current user question.
- Previous conversation history.

Modify the prompt design to incorporate the conversation history along with retrieved document context.

Consider how follow-up questions should be interpreted using previous messages.

## Step 17: Upgrade `app.py`

Implement conversation management using:

`st.session_state`

Your application must:

- Initialize a message history.
- Store user messages.
- Store assistant responses.
- Display previous messages when the application reruns.
- Construct relevant conversation history for subsequent questions.
- Pass conversation history to your RAG functionality.

Test a multi-turn conversation.

Example:

text

```text
User: What is feature engineering?

Assistant: ...

User: Why is it important?

Assistant: ...
```

The second question should be interpreted using the previous conversation.

### Checkpoint 8

You should now have a conversational RAG application.

 </details>

# PART 10: UNDERSTAND AGENTIC AI

<details>
<summary><strong> Let's go: Agentic 🕶️ </strong></summary>


## Step 18: Understand RAG vs. AI Agents

Before implementing the agent, understand the difference between a traditional RAG application and an AI agent.

A basic RAG workflow retrieves knowledge for incoming questions.

An agent can decide whether a tool is required, execute that tool, observe its result, and use the result to formulate a response.

Study the following concepts:

- Tool calling.
- Tool descriptions.
- Tool arguments.
- Model-generated tool calls.
- Tool execution.
- Tool responses.
- Agent execution cycles.

You should understand why tool calling is different from simply asking an LLM to answer a question.

</details>


# PART 11: CREATE THE CALCULATOR TOOL

<details>
<summary><strong> Adding a tool: calculator </strong></summary>


## Step 19: Create `tools.py`

Create:

`tools.py`

This file will contain the tools available to your agent.

For the first implementation, develop a calculator tool.

Requirements:

- Register the calculator as a LangChain tool.
- Provide an appropriate tool name and description.
- Accept a mathematical expression.
- Evaluate valid mathematical expressions safely.
- Return the calculation result.
- Handle invalid expressions.

Do not use unrestricted Python execution or unsafe evaluation methods for user-provided expressions.

## Step 20: Create `test_tools.py`

Create:

`test_tools.py`

Your task:

- Import the calculator tool.
- Invoke it independently of the agent.
- Provide mathematical expressions.
- Display the returned results.
- Test invalid input.

Example test cases:

text

```text
125 * 48
250 + 750
144 / 12
```

### Checkpoint 9

The calculator must work as an independent tool.


</details>
  

# PART 12: CONNECT GPT-OSS TO THE CALCULATOR

<details>
<summary><strong> Binding the tool(s) </strong></summary>

  
## Step 21: Create `agent.py`

Create:

`agent.py`

This file will contain your agent implementation.

For the initial implementation:

- Initialize GPT-OSS.
- Import the calculator tool.
- Make the tool available to the LLM through tool binding.
- Create an agent function that accepts a user question.
- Return the model response, including any generated tool calls.

At this stage, focus on understanding how the model decides to request a tool.

## Step 22: Create `test_agent.py`

Create:

`test_agent.py`

Your task:

- Import the agent function.
- Accept questions from the terminal.
- Invoke the agent.
- Display the model's response.
- Inspect any tool calls generated by the model.
- Display tool names and arguments.

Test:

text

```text
What is 125 * 48?
```

Also test a general question that does not require calculation.

### Checkpoint 10

GPT-OSS should be able to identify when the calculator tool is appropriate.

Note that selecting a tool and executing a tool are two different operations. Both must eventually be implemented.


</details>

# PART 13: CONVERT RAG INTO AN AGENT TOOL

<details>
<summary><strong>Thora thora agentic ki feel aa rahi hai </strong></summary>


## Step 23: Upgrade `tools.py`

Add a second tool named:

`knowledge_search`

This tool will provide access to your existing FAISS knowledge base.

Requirements:

- Accept a natural-language query.
- Search the existing vector database.
- Retrieve relevant document chunks.
- Return the retrieved information.
- Handle cases where relevant information cannot be found.

The calculator and knowledge-search tools should now be available from the same module.

**Important:** Reuse your existing vector database. Do not rebuild the database every time the knowledge-search tool is invoked.

## Step 24: Upgrade `agent.py`

Update your agent so that GPT-OSS has access to both tools:

1. `calculator`
2. `knowledge_search`

Your task:

- Register both tools.
- Bind them to GPT-OSS.
- Provide suitable tool descriptions.
- Ensure that the model can distinguish between mathematical and knowledge-based questions.

## Step 25: Test Agent Tool Selection

Run:

`python test_agent.py`

Test the following questions:

| User Question | Expected Tool |
| --- | --- |
| What is feature engineering? | knowledge\_search |
| What is 125 × 48? | calculator |
| Why is feature engineering important? | knowledge\_search |
| What is 250 + 750? | calculator |

Also test questions that do not require either tool.

### Checkpoint 11

GPT-OSS should correctly identify which tool is appropriate for different questions.

 </details>

# PART 14: IMPLEMENT THE COMPLETE AGENT EXECUTION LOOP

<details>
<summary><strong> THE LOOP </strong></summary>


## Step 26: Upgrade `agent.py`

This is one of the most important parts of the project.

So far, you have implemented tool selection. Now you must implement actual tool execution and result handling.

Your agent must support the following sequence:

1. Receive the user question.
2. Send the question to GPT-OSS.
3. Inspect the model response for tool calls.
4. Identify the requested tool.
5. Extract the tool arguments.
6. Execute the selected tool.
7. Collect the tool result.
8. Associate the result with the original tool call.
9. Send the tool result back to GPT-OSS.
10. Generate the final response.

Your implementation must support the LangChain message types required for tool execution, including:

- HumanMessage
- SystemMessage
- ToolMessage

Study how tool-call IDs are used to associate tool results with their corresponding requests.

Also consider:

- What happens when the model does not request a tool?
- What happens when the model requests multiple tools?
- What happens when a tool fails?
- How do you ensure that the model generates a final answer after receiving the tool result?

Do not stop after displaying the tool call. The application must execute it.

### Checkpoint 12

Test the following:

**Test 1: Calculator**

text

```text
What is 125 * 48?
```

**Test 2: Knowledge Search**

text

```text
What is feature engineering?
```

**Test 3: General Question**

text

```text
What can you help me with?
```

The agent should return meaningful final answers for all three categories.

</details>

# PART 15: CONNECT THE AGENT TO STREAMLIT

<details>
<summary><strong> streamlit for UI </strong></summary>


## Step 27: Upgrade `app.py`

Replace the direct RAG integration with your agent implementation.

The Streamlit application should now communicate with the agent instead of directly calling the RAG pipeline.

Requirements:

- Import the agent functionality.
- Accept questions through the chat interface.
- Display user messages.
- Display final assistant responses.
- Show a loading indicator during execution.
- Preserve conversation history.
- Maintain the existing user-friendly interface.

## Step 28: Verify the Complete Application

Run:

`streamlit run app.py`

Test the following categories:

- Questions about the PDF.
- Mathematical calculations.
- General questions.
- Questions requiring follow-up context.
- Questions that are not covered in the knowledge base.

Verify that tool calls are actually executed and that users receive final responses rather than raw tool-call information.

### Checkpoint 13

You should now have a fully functional local Agentic Knowledge Assistant.

</details>

# PART 16: PROJECT CLEANUP

<details>
<summary><strong> Make it ready for deployment </strong></summary>

  
## Step 29: Organize the Project

Ensure that your project follows a modular structure.

Your initial PDF-based project should look like this:

text

```text
ragbot/
│
├── app.py
├── agent.py
├── tools.py
├── rag.py
├── create_vectorstore.py
│
├── test_groq.py
├── test_pdf.py
├── test_chunking.py
├── test_retrieval.py
├── test_rag.py
├── test_tools.py
├── test_agent.py
│
├── requirements.txt
├── .gitignore
├── .env
├── runtime.txt
├── README.md
│
├── data/
│   └── feature_engineering.pdf
│
└── faiss_index/
    ├── index.faiss
    └── index.pkl
```

You may create additional modules if required.

Keep testing files separate from the core application modules.

</details>

# PART 17: DEPLOYMENT PREPARATION

<details>
<summary><strong> Let's pack it for deployment </strong></summary>


## Step 30: Prepare the Deployment Configuration

Ensure that the following files are available:

- `requirements.txt`
- `runtime.txt`
- `.gitignore`
- `README.md`

Your deployment configuration must specify a compatible Python runtime.

Verify that all dependencies required by the application are included.

## Step 31: Prepare the GitHub Repository

Create a GitHub repository for your project.

Before pushing, verify:

- `.env` is excluded.
- API keys are not committed.
- Virtual environment files are excluded.
- Required application files are included.
- The FAISS index is included.
- The required data files are available.

Push your project to GitHub.

</details>

# PART 18: DEPLOY USING STREAMLIT COMMUNITY CLOUD

<details>
<summary><strong> Finally: deploy it </strong></summary>

  
## Step 32: Create a Streamlit Cloud Application

Open Streamlit Community Cloud.

Create a new application using your GitHub repository.

Configure:

- GitHub repository.
- Main application file: `app.py`.
- Compatible Python version.

## Step 33: Configure Secrets

Add your Groq API key through the Streamlit Cloud Secrets configuration.

Do not place the API key directly in the source code or public repository.

Ensure that your application can access the configured secret.

## Step 34: Deploy and Test

Deploy your application.

Verify:

- Dependencies install successfully.
- The FAISS database loads correctly.
- The embedding model initializes successfully.
- GPT-OSS can communicate with Groq.
- Both tools work correctly.
- Conversation history functions properly.
- The application responds correctly to different questions.

### Checkpoint 14

Your application must be accessible through a working Streamlit Cloud URL.

</details>

# PART 19: EXTEND THE KNOWLEDGE SOURCE FROM PDF TO JSONL

<details>
<summary><strong> BTW, we can now change the data </strong></summary>


After completing and deploying the PDF-based application, extend it to support a structured JSONL knowledge base. [Access Data](https://github.com/SagarChhabriya/atomcamp/tree/main/data/rag-data)

You will be provided with a file named:

`train.jsonl`

Each record contains structured information, including:

- `instruction`
- `input`
- `output`

Example record:

json

```json
{"instruction": "What does the bootcamp cover?", "input": "", "output": "The bootcamp covers..."}
```

## Step 35: Update the Data Directory

Add the provided dataset:

text

```text
data/
└── train.jsonl
```

The JSONL file will become your new knowledge source.

## Step 36: Upgrade `create_vectorstore.py`

Modify the existing vector database creation pipeline.

Your task:

- Read the JSONL file.
- Parse individual JSON records.
- Handle empty or invalid records appropriately.
- Convert each record into a searchable document.
- Preserve useful metadata.
- Generate embeddings.
- Build a new FAISS vector database.
- Save the updated index.

You do not need to use PDF loading or text splitting for this structured dataset.

## Step 37: Rebuild the FAISS Database

The existing FAISS database contains information from the PDF.

You must replace it with an index generated from the new JSONL dataset.

Delete or move the previous index before generating the new one.

Run your updated vector database creation script.

Verify that the new index contains the JSONL knowledge.

## Step 38: Update `test_retrieval.py`

Modify your retrieval testing file to work with the new knowledge base.

Test questions such as:

text

```text
What courses are offered?
```

text

```text
What is the Agentic AI Bootcamp?
```

text

```text
Is attendance mandatory?
```

text

```text
What are the prerequisites?
```

Verify that the correct records are retrieved.

## Step 39: Test the Existing Agent

You should not need to redesign your agent architecture.

Test whether:

- `knowledge_search` retrieves information from the new database.
- The calculator continues to work.
- GPT-OSS selects the correct tool.
- The agent produces meaningful final responses.

## Step 40: Test the Streamlit Application

Run the application again.

Test multiple questions related to the new dataset.

Ensure that the application now answers questions using the JSONL knowledge base rather than the original PDF.

### Checkpoint 15

The same Agentic Knowledge Assistant should now work with a different knowledge source.

 </details>

# PART 20: FINAL PROJECT STRUCTURE


Your final repository should follow a structure similar to the following:

text

```text
ragbot/
│
├── app.py
├── agent.py
├── tools.py
├── create_vectorstore.py
│
├── test_groq.py
├── test_retrieval.py
├── test_tools.py
├── test_agent.py
│
├── requirements.txt
├── runtime.txt
├── .gitignore
├── .env
├── README.md
│
├── data/
│   └── train.jsonl
│
└── faiss_index/
    ├── index.faiss
    └── index.pkl
```

You may retain additional testing files or create more modules as needed.



# PART 21: OPTIONAL ADVANCED TASK: LANGGRAPH

After successfully completing the LangChain-based agent, explore converting your agent workflow into LangGraph.

Your task is to:

- Understand graph-based agent architecture.
- Identify the different stages of agent execution.
- Represent agent and tool execution as separate nodes.
- Implement conditional routing.
- Manage application state.
- Handle tool execution and tool results.
- Generate a final response through the graph workflow.

The objective is to understand how a manually managed agent execution cycle can be represented using a graph-based architecture.

This is an advanced extension and should be attempted after completing the main project.


# PART 22: FINAL SUBMISSION REQUIREMENTS

Submit the following:

| Deliverable | Description |
| --- | --- |
| GitHub Repository | Complete project source code |
| Streamlit URL | Publicly accessible deployed application |
| README.md | Project overview, installation, configuration, and usage |
| Demo Video | Short demonstration of the application |
| Testing Evidence | A pdf containing screenshots or examples of different functionalities  |
| LinkedIn Post Link | I highly encourage you to share your experience on linkedIn (Don't forget to mention atomcamp, or [me](https://www.linkedin.com/in/sagar-chhabriya/) 😁)  |

Your demonstration must cover:

1. PDF-based knowledge retrieval.
2. Conversational memory.
3. Calculator tool execution.
4. Knowledge-search tool execution.
5. Agent tool selection.
6. Final answer generation.
7. Streamlit interface.
8. Cloud deployment.
9. JSONL knowledge-source integration.

## Final Evaluation Checklist

Your project will be evaluated on the following:

| No. | Evaluation Criteria | Status |
|---:|---|---|
| 1 | Correct project setup and organization | ☐ |
| 2 | Successful Groq and GPT-OSS integration | ☐ |
| 3 | Correct PDF processing | ☐ |
| 4 | Appropriate chunking strategy | ☐ |
| 5 | Embedding generation and FAISS indexing | ☐ |
| 6 | Accurate semantic retrieval | ☐ |
| 7 | Functional RAG pipeline | ☐ |
| 8 | Conversational memory | ☐ |
| 9 | Working calculator tool | ☐ |
| 10 | Working knowledge-search tool | ☐ |
| 11 | Correct agent tool selection | ☐ |
| 12 | Actual tool execution and result handling | ☐ |
| 13 | Functional Streamlit interface | ☐ |
| 14 | Successful cloud deployment | ☐ |
| 15 | Successful PDF-to-JSONL knowledge-source migration | ☐ |
| 16 | Clean GitHub repository and documentation | ☐ |


## Important Notes

- Follow the implementation steps in the given order.
- Do not skip checkpoints.
- Test individual components before integrating them.
- Do not hardcode answers to example questions.
- Do not simulate tool execution.
- Do not expose API keys or credentials.
- Do not rebuild the FAISS index during every user interaction.
- Make sure the application works after deployment, not just on your local machine.
- Be prepared to explain your implementation and design decisions.

**Remember:** The objective is to build an actual agentic application, not simply a chatbot that generates responses. You should understand how knowledge retrieval, LLM reasoning, tool selection, tool execution, conversational memory, and final response generation work together.

### Milestones

| Milestone | Expected completion |
| --- | --- |
| 1. RAG application | PDF ingestion, FAISS, retrieval, conversational RAG |
| 2. Agentic application | Calculator, knowledge-search tool, agent loop, Streamlit |
| 3. Final deployment | JSONL migration, GitHub, Streamlit Cloud |

End of Document.