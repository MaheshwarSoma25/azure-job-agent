from agents.job_finder import find_jobs
from agents.job_filter import is_relevant_job
from agents.job_discovery_pipeline import (
    process_found_job
)

def discover_jobs():

    jobs = find_jobs()

    for job in jobs:

        company = job.get(
            "company",
            "Unknown"
        )

        role = job["title"]

        if not is_relevant_job(role):
            continue

        process_found_job(
            company,
            role,
            "Job Finder",
            job["link"]
        )