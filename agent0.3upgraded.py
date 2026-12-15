from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
from langchain_core.messages import (
    HumanMessage,
    SystemMessage,
    ToolMessage
)
load_dotenv()

llm = ChatGroq(
model="openai/gpt-oss-20b",
api_key=os.getenv("GROQ_API_KEY"),
temperature=0
)


from tools import calculator_tool, knowledge_search
tools = [calculator_tool,knowledge_search]
llm_with_tools = llm.bind_tools(tools)
question=input("Enter your Question?")

TOOL_SYSTEM_PROMPT = """
You are an assistant with access to tools.

Use calculator_tool for mathematical calculations.
Use knowledge_search for questions about the provided documents.

If a user asks multiple independent questions requiring different tools,
call all necessary tools.
"""

def agent(question):
    response = llm_with_tools.invoke([
    SystemMessage(content=TOOL_SYSTEM_PROMPT),
    HumanMessage(content=question)
])
    return response

response = agent(question)

SYSTEM_PROMPT = """You are an AI assistant.Use the provided context to answer the user's question.
If the answer is not present in the context, state precisely "I cannot find information in the provided documents."""
tool_messages=[]
tool_map = {
    "calculator_tool": calculator_tool,
    "knowledge_search": knowledge_search
}
conversation = [
    SystemMessage(content=TOOL_SYSTEM_PROMPT),
    HumanMessage(content=question)
]

while len(response.tool_calls) > 0:
    print("Current tool calls:", response.tool_calls)

    conversation.append(response)

    for tool_call in response.tool_calls:
        selected_tool = tool_map[tool_call["name"]]
        tool_result = selected_tool.invoke(tool_call["args"])

        print("Tool result:", tool_result)

#ToolMessage is a class from langchain like SystemMessage, HumanMessage, the reason of doing it this way
#is LangChain needs a message like this where it knows the message is from tool etc. 
        conversation.append(
            ToolMessage(
                content=str(tool_result),
                tool_call_id=tool_call["id"]
            )
        )

    response = llm_with_tools.invoke(conversation)

print("Final Answer:")
print(response.content)
