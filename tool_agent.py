# Pattern 2: Tool use. One round: LLM asks for a tool -> we run it -> LLM answers using the result.
from llms import chat, add
from tools import tool_descriptions, run_tool_calls, extract

TOOL_PROMPT = """You are an assistant with tools. Available tools:
{tools}

To use a tool, reply with one or more blocks like this and nothing else:
<tool_call>{{"name": "tool_name", "arguments": {{"arg_name": value}}}}</tool_call>
If no tool is needed, just answer."""


def run(user_msg):
    history = [{"role": "system", "content": TOOL_PROMPT.format(tools=tool_descriptions())},
               {"role": "user", "content": user_msg}]
    reply = chat(history)
    if "<tool_call>" not in reply:
        return reply                                   # the LLM decided no tool was needed

    add(history, "assistant", reply)
    add(history, "user", "Tool results:\n" + run_tool_calls(reply) + "\nNow answer the original question using these results.")
    return chat(history)
