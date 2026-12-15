from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq
#from package.module import class
#pip install uses hyphens , import uses underscores.
#from langchain_community.document_loaders import PyPDFLoader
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
#defining the tool
tools = [calculator_tool,knowledge_search]
#making the tool available to LLM thorugh tool binding
llm_with_tools = llm.bind_tools(tools)
question=input("Enter your Question?")

#this is added , it was not the part , becausse when mutiple tool calls were requried, it was not able to seperate them,
#thus using a tool_system_prompt to help decide it. 
TOOL_SYSTEM_PROMPT = """
You are an assistant with access to tools.

Use calculator_tool for mathematical calculations.
Use knowledge_search for questions about the provided documents.

If a user asks multiple independent questions requiring different tools,
call all necessary tools.
"""

def agent(question):
#this resposne creation is wrong, because syntax wise. it only take one single argument. 
#response = llm_with_tools.invoke(question,TOOL_SYSTEM_PROMPT)
    #return doesnot prints.#this response tells the toold desicion only.
    #content=TOOL, content=question, its okay, there are just messages or prompts that we use also, there are two, system prompt and user.
    #langchain suggest using content= x
    response = llm_with_tools.invoke([
    SystemMessage(content=TOOL_SYSTEM_PROMPT),
    HumanMessage(content=question)
])
    return response

response=agent(question)
print(response.content)
print(response.tool_calls)

#the output of above is a text string, we need to convert it into an object, so when we are seeing if the tool is called, we want 
#it to convert to a runnabe or callable object like calculator_tool.invoke(argument)
tool_map = {
    "calculator_tool": calculator_tool,
    "knowledge_search": knowledge_search
}

#response.tool_calls is a list, not a dictionary
#for tool_call in response.tool_calls:
#    selected_tool = tool_map[tool_call["name"]]
#    tool_result = selected_tool.invoke(tool_call["args"])
#   #the tool_result contains the tool_execution_output.
#    tool_call_id = tool_call["id"]

tool_messages = []

for tool_call in response.tool_calls:
    selected_tool = tool_map[tool_call["name"]]

    tool_result = selected_tool.invoke(tool_call["args"])

    tool_messages.append(
        ToolMessage(
            content=str(tool_result),
            tool_call_id=tool_call["id"]
        )
    )


SYSTEM_PROMPT = """You are an AI assistant.Use the provided context to answer the user's question.
If the answer is not present in the context, state precisely "I cannot find information in the provided documents."""

#this way is wrong
# conversation=[HumanMessage=question, SystemMessage=SYSTEM_PROMPT,ToolMessage=(tool_result,tool_call_id)]
#2nd way is wrong also, because changes were made in ToolMessage()above code.
#conversation = [ 
#SystemMessage(SYSTEM_PROMPT),HumanMessage(content=question), response, ToolMessage(content=str(tool_result),tool_call_id=tool_call_id)]

conversation = [
    SystemMessage(content=SYSTEM_PROMPT),
    HumanMessage(content=question),
    response,
    *tool_messages
]
#llm_with_tools = llm.bind_tools(tools) recall this line, this is where you started this object is bound.
#remember above was to bind the llm with tools, but here we are not binding, we are just giving the final response, so llm alone is ok.
#X final_response= llm_with_tools.invoke(conversation)


final_response= llm.invoke(conversation)
print(final_response.content)
