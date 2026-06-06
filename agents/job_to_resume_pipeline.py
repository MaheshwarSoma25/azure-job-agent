from agents.skill_extractor import extract_skills
from agents.resume_tailor import generate_summary
from agents.docx_handler import copy_template
from agents.resume_editor import update_resume

def process_job(company, job_title, job_description):

    skills = extract_skills(
        job_description
    )

    summary = generate_summary(
        skills
    )

    title = job_title.lower()

    if any(
        word in title
        for word in [
            "azure",
            "cloud",
            "data engineer",
            "databricks"
        ]
    ):
        template_type = "azure"
    else:
        template_type = "general"

    resume_path = copy_template(
        company,
        job_title,
        template_type
    )

    update_resume(
        resume_path,
        summary,
        skills
    )

    return resume_path