from agents.jd_extractor import extract_jd
from agents.job_to_resume_pipeline import process_job

def process_job_url(
    company,
    job_title,
    url
):

    jd = extract_jd(url)

    return process_job(
        company,
        job_title,
        jd
    )