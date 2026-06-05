from ollama import chat

def analyze_jd(job_description):

    response = chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": f"""
Extract only the important skills from this job description.

Return them as a comma-separated list.

Job Description:
{job_description}
"""
            }
        ]
    )

    return response["message"]["content"]