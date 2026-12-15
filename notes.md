You've reached the key insight of this exercise: tool-calling agents need conversation memory and looping.

📝 Flashback Notes: Multi-Tool Agent Debugging
Problem We Started With

Error:

Tool choice is none, but model called a tool


Example:

"failed_generation": {
  "name": "calculator_tool",
  "arguments": {
    "expression": "3+3"
  }
}


Meaning:

The model still wanted to use a tool.


but we had switched to:

llm.invoke(...)


which had no tools available.

Wrong Assumption

I assumed:

Tool Call
↓
Tool Result
↓
Final Answer


Reality:

Tool Call
↓
Tool Result
↓
Another Tool Call
↓
Tool Result
↓
Final Answer

Biggest Lesson

Don't stop after one tool execution.

Instead:

while response.tool_calls:


keep processing tool requests.

What is response?

Not a string.

It is an AIMessage object containing:

response.content
response.tool_calls


Example:

response.tool_calls
=
[
    {
        "name": "calculator_tool",
        "args": {"expression": "2+2"}
    }
]


This is not the answer.

It is the model asking the agent to do work.

What is conversation?

The conversation history sent back to the model.

Starts as:

conversation = [
    SystemMessage(...),
    HumanMessage(...)
]


Then grows.

Why conversation.append(response)?

Adds the AI tool request.

Example:

Human: What is 2+2 and 3-3?
AI: calculator_tool(2+2)


Now the model's tool request is remembered.

Why ToolMessage(...)?

Represents the tool's output.

Example:

ToolMessage(
    content="4",
    tool_call_id="abc"
)


Conceptually:

Tool: 4


Now conversation contains:

Human: What is 2+2 and 3-3?
AI: calculator_tool(2+2)
Tool: 4

Why Call the LLM Again?
response = llm_with_tools.invoke(conversation)


Purpose:

Show model the latest tool result.
Let model decide what to do next.

Possible outcomes:

More work needed
response.tool_calls != []


Example:

calculator_tool("3-3")

Finished
response.tool_calls == []


Example:

2+2 = 4
3-3 = 0

Final Mental Model
Human Question
       ↓
Model asks for tool
       ↓
Tool executes
       ↓
Tool result added to conversation
       ↓
Model sees updated conversation
       ↓
Need another tool?
      / \
    Yes  No
    ↓     ↓
Loop   Final Answer

One-Line Memory Trick

response.tool_calls tells the agent what work to do next; response.content is only trustworthy as the final answer when response.tool_calls is empty.

Perfect. Here's a Hamza-style flashback note. Short, crisp, and focused on the exact confusion we resolved.

📝 Agent Tool Calling - Flashback Notes
Problem

Error:

Tool choice is none, but model called a tool


Why?

Because I did:

response = llm_with_tools.invoke(...)


then later:

final_response = llm.invoke(...)


The second model had no tools attached.

Biggest Wrong Assumption

I assumed:

Tool Call
↓
Tool Result
↓
Final Answer


Reality:

Tool Call
↓
Tool Result
↓
Tool Call
↓
Tool Result
↓
Final Answer

What is response?

Not text.

response


is an AIMessage object.

Contains:

response.content
response.tool_calls


If:

response.tool_calls != []


then model is asking me to do work.

Not giving final answer.

Why ToolMessage?

This confused me.

ToolMessage(
    content="4",
    tool_call_id=...
)


means:

Tool returned 4


We are creating an object and adding it into conversation.

Equivalent idea:

msg = ToolMessage(...)
conversation.append(msg)

Why append response?
conversation.append(response)


adds:

AI asked for calculator_tool(2+2)


without this, model forgets what it requested.

Why append ToolMessage?
conversation.append(
    ToolMessage(...)
)


adds:

Tool returned 4


Now model can see:

AI asked for 2+2
Tool returned 4

Most Important Realization
conversation


is chat history.

Starts as:

[
 SystemMessage,
 HumanMessage
]


Then grows:

[
 SystemMessage,
 HumanMessage,
 AIMessage(tool call),
 ToolMessage(result)
]


Then grows again:

[
 SystemMessage,
 HumanMessage,
 AIMessage(tool call),
 ToolMessage(result),
 AIMessage(tool call),
 ToolMessage(result)
]


Nothing is replaced.

Everything is appended.

Why call model again?
response = llm_with_tools.invoke(conversation)


Purpose is NOT to get tool result.

We already have tool result.

Purpose is:

Show tool result to model
and ask:

Need another tool?
or
Ready for final answer?

How model decides?

Not Python.

The LLM reads:

Human Question
AI Tool Request
Tool Output


and thinks:

Have I answered everything?


If no:

response.tool_calls != []


If yes:

response.tool_calls == []

Loop Stopping Condition
while len(response.tool_calls) > 0:


Meaning:

Keep working while model is asking for tools.


Stop when:

response.tool_calls == []

Golden Memory Line ⭐
response.tool_calls tells the Agent what work to do.

response.content becomes trustworthy as the final answer only when response.tool_calls is empty.


This was the exact concept that unlocked the whole debugging session.