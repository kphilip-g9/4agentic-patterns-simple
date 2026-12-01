# Tool calling core, shared by tool_agent.py and react.py.
# The LLM never runs code. It writes <tool_call>{json}</tool_call>; we parse it and run the function.
import json
import re

TOOLS = {}  # tool name -> plain Python function


def tool(fn):
    """Decorator: registers a normal function as a tool. The function itself is returned unchanged."""
    TOOLS[fn.__name__] = fn
    return fn


def tool_descriptions():
    """One line per tool, built from the function name, type hints and docstring. Goes into the system prompt."""
    lines = []
    for name, fn in TOOLS.items():
        params = ", ".join(f"{k}: {v.__name__}" for k, v in fn.__annotations__.items() if k != "return")
        lines.append(f"- {name}({params}): {fn.__doc__.strip()}")
    return "\n".join(lines)


def extract(text, tag):
    """Return the contents of every <tag>...</tag> block in text, as a list of strings."""
    return [s.strip() for s in re.findall(rf"<{tag}>(.*?)</{tag}>", text, re.DOTALL)]


def run_tool_calls(reply):
    """Find every <tool_call> in the LLM reply, run it, return all results as one string.
    Errors become text too, so the LLM can read them and correct itself."""
    lines = []
    for raw in extract(reply, "tool_call"):
        try:
            call = json.loads(raw)                       # string -> dict
            fn = TOOLS[call["name"]]                     # name -> function
            # LLMs often send "101" instead of 101, so convert using the type hints
            args = {k: fn.__annotations__[k](v) for k, v in call["arguments"].items()}
            result = fn(**args)                          # ** turns the dict into keyword arguments
            lines.append(f"{call['name']}({args}) -> {result}")
        except Exception as e:
            lines.append(f"ERROR for {raw!r}: {e}")
    return "\n".join(lines)
