from docx import Document

def update_resume(
    resume_path,
    new_summary,
    new_skills
):

    doc = Document(resume_path)

    # Summary
    doc.paragraphs[3].text = new_summary

    # Skills
    doc.paragraphs[5].text = new_skills

    doc.save(resume_path)

    return resume_path