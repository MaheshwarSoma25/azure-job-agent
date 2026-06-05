import json

def save_resume_data(
    job_title,
    skills,
    summary
):

    data = {
        "job_title": job_title,
        "skills": skills,
        "summary": summary
    }

    with open(
        "data/tailored_resume_data.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4
        )