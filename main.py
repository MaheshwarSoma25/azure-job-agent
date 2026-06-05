from agents.skill_extractor import extract_skills
from agents.resume_tailor import generate_summary
from agents.docx_handler import copy_template
from agents.resume_editor import update_resume

with open(
    "data/sample_jd.txt",
    "r",
    encoding="utf-8"
) as f:

    jd = f.read()

skills = extract_skills(jd)

summary = generate_summary(skills)

resume_path = copy_template()

update_resume(
    resume_path,
    summary,
    skills
)

print("Tailored resume created")
print(resume_path)