
# Import this first to register all demo tools.
import demo_tools

import reflections
import tool_agent
import react
import multi_agents

from tools import tool_descriptions, run_tool_calls


def test_reflection():
    print("\n========== REFLECTION: MERGE SORT ==========")

    prompt = """
    Write a complete Python implementation of merge sort.

    Requirements:
    1. Use a recursive merge_sort(arr) function.
    2. Implement the merging process yourself.
    3. Do not use Python's sorted() or list.sort().
    4. Handle an empty list and a one-element list.
    5. Explain the time complexity.

    Return the complete code and explanation.
    """

    answer = reflections.run(
        prompt,
        reflection_prompt="""
        You are a Python algorithm reviewer.

        Check the generated merge sort implementation for:
        1. Correct recursive splitting.
        2. Correct merging of the two sorted halves.
        3. Handling of empty and single-element lists.
        4. Correct termination of recursion.
        5. Correct time complexity.

        If something is wrong, explain exactly what to fix.
        If it is correct, output exactly: <OK>
        """,
        n_steps=3,
        verbose=True
    )

    print("\nFINAL MERGE SORT ANSWER:\n")
    print(answer)


def test_tool_use():
    print("\n========== TOOL USE: WEATHER ==========")

    answer = tool_agent.run(
        "What is the weather in Bengaluru right now? "
        "Use the weather tool and report the temperature, "
        "condition and humidity. Remember this is demo data."
    )

    print("\nFINAL ANSWER:\n")
    print(answer)


def test_react():
    print("\n========== REACT: COMPARE WEATHER ==========")

    answer = react.run(
        "Compare the weather in Bengaluru and Chennai. "
        "Use the available weather tool to retrieve both cities. "
        "Then explain which city is warmer and which is more humid.",
        max_rounds=6,
        verbose=True
    )

    print("\nFINAL ANSWER:\n")
    print(answer)


def test_multi_agent():
    print("\n========== MULTI-AGENT: ACCESS REVIEW ==========")

    report = multi_agents.run_crew(
        "Review employee 101. Determine whether their Finance "
        "Database access is permitted under company policy.",
        verbose=True
    )

    print("\nFINAL REPORT:\n")
    print(report)


def test_tool_registry():
    print("\n========== TOOL REGISTRY TEST ==========")

    print(tool_descriptions())

    reply = """
    <tool_call>
    {"name": "get_weather", "arguments": {"city": "Bengaluru"}}
    </tool_call>
    """

    print("\nDirect tool execution:")
    print(run_tool_calls(reply))


if __name__ == "__main__":

    print("Choose a pattern to test:")
    print("1. Reflection - Merge Sort")
    print("2. Tool Use - Weather")
    print("3. ReAct - Compare Weather")
    print("4. Multi-agent - Employee Access Review")
    print("5. Tool Registry - No LLM call")

    choice = input("\nEnter choice (1-5): ")

    if choice == "1":
        test_reflection()

    elif choice == "2":
        test_tool_use()

    elif choice == "3":
        test_react()

    elif choice == "4":
        test_multi_agent()

    elif choice == "5":
        test_tool_registry()

    else:
        print("Invalid choice.")
