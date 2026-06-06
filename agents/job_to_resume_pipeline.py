from agents.skill_extractor import extract_skills
from agents.resume_tailor import generate_summary
from agents.docx_handler import copy_template
from agents.resume_editor import update_resume

def process_job(job_description):

    skills = extract_skills(
        job_description
    )

    summary = generate_summary(
        skills
    )

    resume_path = copy_template()

    update_resume(
        resume_path,
        summary,
        ""
    )

    return resume_path