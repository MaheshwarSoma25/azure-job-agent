from agents.jd_extractor import extract_jd
from agents.job_to_resume_pipeline import process_job

def process_job_url(
    company,
    job_title,
    url
):

    jd = extract_jd(url)

    filename = (
        f"{company}_{job_title}"
        .replace(" ", "_")
        .replace("/", "_")
    )

    with open(
        f"data/jd_archive/{filename}.txt",
        "w",
        encoding="utf-8"
    ) as f:
        f.write(jd)

    return process_job(
        company,
        job_title,
        jd
    )