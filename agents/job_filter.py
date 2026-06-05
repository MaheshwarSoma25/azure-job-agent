from config import AZURE_KEYWORDS

def is_relevant_job(job_title):

    title = job_title.lower()

    return any(
        keyword in title
        for keyword in AZURE_KEYWORDS
    )