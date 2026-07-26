import json

from ai import ai


def extract_json(response: str):
    """
    Extract the first complete JSON object from the AI response.
    """

    response = response.replace("```json", "")
    response = response.replace("```", "")
    response = response.strip()

    start = response.find("{")

    if start == -1:
        raise ValueError(
            f"No JSON object found.\n\nAI Response:\n{response}"
        )

    depth = 0
    end = None

    for i in range(start, len(response)):
        if response[i] == "{":
            depth += 1

        elif response[i] == "}":
            depth -= 1

            if depth == 0:
                end = i + 1
                break

    if end is None:
        raise ValueError(
            f"Incomplete JSON.\n\nAI Response:\n{response}"
        )

    json_text = response[start:end]

    print("\n========== EXTRACTED JSON ==========")
    print(json_text)
    print("===================================\n")

    return json.loads(json_text)


def get_chart_instruction(question: str, columns: list[str]):

    prompt = f"""
You are a data visualization planner.

Return ONLY one JSON object.

Never explain.
Never use markdown.
Never use code fences.

Available Columns:
{columns}

Supported chart types:

- histogram
- scatter
- line
- bar
- pie
- box
- heatmap

Examples

Histogram
{{
    "chart":"histogram",
    "x":"Salary"
}}

Scatter
{{
    "chart":"scatter",
    "x":"Age",
    "y":"Salary"
}}

Bar
{{
    "chart":"bar",
    "x":"Department"
}}

Pie
{{
    "chart":"pie",
    "x":"Department"
}}

Box
{{
    "chart":"box",
    "x":"Department",
    "y":"Salary"
}}

Heatmap
{{
    "chart":"heatmap"
}}

User Request

{question}

Return ONLY JSON.
"""

    response = ai.generate(prompt)

    print("\n========== RAW AI RESPONSE ==========")
    print(response)
    print("=====================================\n")

    return extract_json(response)