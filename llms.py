# The only file that talks to Groq. Everything else calls chat().
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.environ["GROQ_API_KEY"])
MODEL = "llama-3.3-70b-versatile"


def chat(messages, temperature=0.2):
    """messages: list of {"role": "system"|"user"|"assistant", "content": str}. Returns the reply text."""
    response = client.chat.completions.create(model=MODEL, messages=messages, temperature=temperature)
    return response.choices[0].message.content


def add(history, role, content):
    """Append one message to a history list (the 'memory' of an agent)."""
    history.append({"role": role, "content": content})
