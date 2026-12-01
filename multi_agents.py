
import react
import reflections

from llms import chat


ANALYST = """
You are a compliance analyst.

Compare the employee's actual access against the supplied company policy.
Identify violations, permitted access and missing evidence.

Never invent policies, approvals or facts.
If approval information is missing, explicitly say so.
"""

AUDIT_LEAD = """
You are an audit lead reviewing an access review report.

Check the report against the reference evidence.

Reject the report with specific corrections if:
1. It states facts that are not supported by the evidence.
2. It invents a policy or approval.
3. It fails to mention the relevant policy.
4. It has no clear recommendation.

If the report is correct, sufficiently supported and complete,
output exactly: <OK>

Otherwise provide concise, specific corrections.
"""


def agent(role_prompt, task, context=""):
    content = task

    if context:
        content += "\n\n--- Context from previous agent ---\n" + context

    return chat([
        {"role": "system", "content": role_prompt},
        {"role": "user", "content": content}
    ])


def run_crew(question, verbose=True):

    # Agent 1: Investigator (ReAct + tools)
    facts = react.run(
        question
        + "\nGather the employee's details, their access, "
          "and the relevant company policy. "
          "List the retrieved facts and quote the policy.",
        verbose=verbose
    )

    if verbose:
        print("\n========== INVESTIGATION ==========")
        print(facts)

    # Agent 2: Analyst
    analysis = agent(
        ANALYST,
        "Analyse the employee's access against the policy.",
        facts
    )

    if verbose:
        print("\n========== ANALYSIS ==========")
        print(analysis)

    # Agent 3: Writer, reviewed by Agent 4: Audit lead
    report = reflections.run(
        user_msg=(
            "Write a concise access review report with a clear "
            "recommendation: KEEP, REVOKE or ESCALATE.\n\n"
            "FACTS:\n" + facts +
            "\n\nANALYSIS:\n" + analysis
        ),
        reflection_prompt=AUDIT_LEAD,
        reflection_context=facts + "\n\nANALYSIS:\n" + analysis,
        n_steps=3,
        verbose=verbose
    )

    if verbose:
        print("\n========== FINAL REPORT ==========")
        print(report)

    return report
