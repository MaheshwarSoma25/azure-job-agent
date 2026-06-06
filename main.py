from agents.manual_jobs_loader import (
    load_manual_jobs
)

jobs = load_manual_jobs()

for job in jobs:

    print(job)