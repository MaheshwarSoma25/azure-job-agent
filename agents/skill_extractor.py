from ollama import chat

def extract_skills(job_description):

    response = chat(
        model="llama3",
        messages=[
            {
                "role": "system",
                "content": """
    Extract technical skills only.

    Return ONLY comma-separated skills.

    No explanations.
    No headings.
    No sentences.
    No bullet points.
    """
            },
            {
                "role": "user",
                "content": job_description
            }
        ]
    )

    return response["message"]["content"].strip()