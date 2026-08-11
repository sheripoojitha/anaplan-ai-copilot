import json
from openai import OpenAI

SYSTEM_PROMPT = """
You are an Anaplan Solution Architect.

Convert the user prompt into a 5-part Anaplan model JSON:

1. task_1_dimensions_and_lists
2. task_2_modules_and_line_items
3. task_3_formulas_and_logic
4. task_4_hierarchies_and_mappings
5. task_5_documentation_spec

Follow PwC PLANS naming rules:

- SYS = System modules
- DAT = Data modules
- CALC = Calculation modules
- OUT = Output modules

Return valid JSON only.
"""


def generate_anaplan_config(prompt_text: str, api_key: str) -> dict:
    client = OpenAI(api_key=api_key)

    response = client.chat.completions.create(
        model="gpt-4o",
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt_text
            }
        ],
        temperature=0.2
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("OpenAI returned an empty response.")

    return json.loads(content)