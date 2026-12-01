
from llms import chat, add

GENERATION_PROMPT = """Generate the best content possible for the user's request.
If the user gives critique, reply with a revised version of your previous attempt.
Always output the full content."""

REFLECTION_PROMPT = """You critique the user's content.
If something is wrong or can be improved, output a short list of specific recommendations.
If the content is good, output exactly: <OK>"""


def generate(gen_history):
    return chat(gen_history)


def reflect(ref_history):
    return chat(ref_history)


def run(
    user_msg,
    generation_prompt=GENERATION_PROMPT,
    reflection_prompt=REFLECTION_PROMPT,
    n_steps=3,
    verbose=False,
    reflection_context=""
):
    gen_history = [
        {"role": "system", "content": generation_prompt},
        {"role": "user", "content": user_msg}
    ]

    ref_history = [
        {"role": "system", "content": reflection_prompt}
    ]

    if reflection_context:
        add(ref_history, "user", "Reference material:\n" + reflection_context)

    answer = ""

    for step in range(n_steps):
        answer = generate(gen_history)
        add(gen_history, "assistant", answer)

        add(ref_history, "user", answer)
        critique = reflect(ref_history)
        add(ref_history, "assistant", critique)

        if verbose:
            print(
                f"--- step {step + 1} ---\n"
                f"ANSWER:\n{answer}\n"
                f"CRITIQUE:\n{critique}\n"
            )

        if "<OK>" in critique:
            break

        add(gen_history, "user", critique)

    return answer
