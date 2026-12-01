# Pattern 3: Planning / ReAct. Tool use inside a loop: Thought -> Action -> Observation -> repeat -> final answer.
from llms import chat, add
from tools import tool_descriptions, run_tool_calls, extract

REACT_PROMPT = """You solve problems by looping through Thought, Action, Observation.
Available tools:
{tools}

Each turn, write a short <thought>...</thought> and then EITHER:
1) ONE tool call: <tool_call>{{"name": "tool_name", "arguments": {{"arg_name": value}}}}</tool_call>
   then STOP and wait. The observation will arrive in the next message. Never invent observations.
2) the final answer: <response>...</response>"""


def run(user_msg, max_rounds=6, verbose=True):
    history = [{"role": "system", "content": REACT_PROMPT.format(tools=tool_descriptions())},
               {"role": "user", "content": user_msg}]
    for _ in range(max_rounds):
        reply = chat(history)
        add(history, "assistant", reply)
        if verbose:
            print(reply, "\n")

        if "<tool_call>" in reply:                     # act first; ignore any answer written in the same turn
            add(history, "user", "<observation>\n" + run_tool_calls(reply) + "\n</observation>")
        elif extract(reply, "response"):
            return extract(reply, "response")[0]
        else:
            add(history, "user", "Use a tool or give your final <response>.")
    return "Stopped: max_rounds reached without a final answer."
