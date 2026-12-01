# Pattern 4: Multi-agent. An "agent" is just a role prompt + a task + context from earlier agents.
import react
import reflection
from llm import chat


def agent(role_prompt, task, context=""):
    content = task if not context else f"{task}\n\n--- Context from previous agent ---\n{context}"
    return chat([{"role": "system", "content": role_prompt}, {"role": "user", "content": content}])


ANALYST = "You are a compliance analyst. Judge facts strictly against the policies quoted in them. Never invent policies."
AUDIT_LEAD = """You are an audit lead reviewing a report. Recommend rejection (with specific fixes) if the report
(a) does not cite a specific policy, (b) contradicts the facts given, or (c) has no clear recommendation.
Otherwise output exactly: <OK>"""


def run_crew(question):
    # Agent 1: investigator. A ReAct agent that gathers facts with tools.
    facts = react.run(question + "\nGather the employee's details, their access, and any relevant company policy. "
                                 "In your final response, list the facts and quote the policy text.")
    # Agent 2: analyst. Reads the facts and spots violations.
    analysis = agent(ANALYST, "Which of these facts violate policy, and why?", facts)
    # Agent 3: writer, improved by a Reflection loop with an audit lead as critic.
    return reflection.run(
        user_msg="Write a 5-line access review report with a clear recommendation (keep / revoke / escalate).\n\n"
                 f"FACTS:\n{facts}\n\nANALYSIS:\n{analysis}",
        reflection_prompt=AUDIT_LEAD, n_steps=2)
