from ollama import chat

def get_match_score(job_title):

    response = chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": f"""
Rate this job from 0 to 100 for a candidate with:

Skills:
- Azure
- Python
- SQL
- Azure Data Factory
- Databricks
- Troubleshooting
- Cloud Computing

Job:
{job_title}

Return ONLY a number.
"""
            }
        ]
    )

    score = response["message"]["content"].strip()

    try:
        return int(score)
    except:
        return 0