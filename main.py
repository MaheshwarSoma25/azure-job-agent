from agents.job_to_resume_pipeline import (
    process_job
)

with open(
    "data/sample_jd.txt",
    "r",
    encoding="utf-8"
) as f:

    jd = f.read()

resume_path = process_job(jd)

print(resume_path)