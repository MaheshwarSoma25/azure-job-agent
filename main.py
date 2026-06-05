from agents.job_finder import find_jobs
from agents.job_matcher import get_match_score
from agents.resume_generator import generate_resume
from agents.job_filter import is_relevant_job
from agents.application_tracker import (
    save_application,
    already_applied
)

jobs = find_jobs()

for job in jobs:

    company = job.get("company", "Unknown")
    title = job["title"]

    if already_applied(company, title):
        print(f"Skipping duplicate: {title}")
        continue

    if not is_relevant_job(title):
        print(f"Rejected (Not Azure/Cloud): {title}")
        continue

    score = get_match_score(title)

    print(f"\n{title}")
    print(f"Score: {score}")

    if score < 70:
        print("Rejected")
        continue

    resume_path = generate_resume(
        title,
        company
    )

    save_application(
        company,
        title,
        score,
        "Ready To Apply",
        resume_path,
        job["link"]
    )

    print("Resume Generated")