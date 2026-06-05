from ollama import chat

def generate_summary(skills):

    response = chat(
        model="llama3",
        messages=[
            {
                "role": "system",
                "content": """
    You are a resume writer.

    Return ONLY the final resume summary.

    Do not explain.
    Do not introduce the answer.
    Do not use bullet points.
    Do not use phrases like:
    'Here is the summary'
    'Professional summary'
    'The candidate'
    """
            },
            {
                "role": "user",
                "content": f"""
    Candidate:
    2025 Engineering Graduate

    Skills:
    {skills}

    Generate an ATS-friendly professional summary.
    60-80 words.
    """
            }
        ]
    )

    return response["message"]["content"].strip()