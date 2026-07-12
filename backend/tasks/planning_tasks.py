from crewai import Task

def planning_task(agent, prompt):

    description = f"""
{prompt}

STRICT INSTRUCTIONS:

- Output MUST be valid JSON only.
- Do not return markdown tables or HTML.
- Do not add extra text before or after the JSON object.
- Follow the schema given in the prompt exactly.
"""

    return Task(
        description=description,
        agent=agent,
        expected_output="A structured JSON study plan with a days array"
    )
