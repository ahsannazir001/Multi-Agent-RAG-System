def format_study_plan(raw_output):
    """
    CrewAI / Gemini se aane wale raw text ko
    clean readable format mein convert karta hai
    """

    if not raw_output:
        return "No study plan generated."

    text = str(raw_output)

    # Basic cleanup
    text = text.replace("**", "")
    text = text.replace("###", "")
    text = text.strip()

    lines = text.split("\n")

    formatted_plan = []
    for line in lines:
        if line.strip():
            formatted_plan.append(line.strip())

    return "\n".join(formatted_plan)
