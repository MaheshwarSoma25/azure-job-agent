from agents.job_finder import find_jobs
from agents.job_filter import is_relevant_job

jobs = find_jobs()

count = 0

for job in jobs:

    if is_relevant_job(job["title"]):

        count += 1

        print()
        print(job["title"])

print()
print(f"Relevant jobs found: {count}")