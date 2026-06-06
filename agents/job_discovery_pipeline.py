from agents.job_duplicate_checker import (
    job_exists
)

from agents.job_storage import (
    save_found_job
)

def process_found_job(
    company,
    role,
    source,
    link
):

    if job_exists(
        company,
        role
    ):

        print(
            f"Duplicate: {role}"
        )

        return

    save_found_job(
        company,
        role,
        source,
        link
    )

    print(
        f"Saved: {role}"
    )