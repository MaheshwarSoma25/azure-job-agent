from docx import Document

def update_resume(
    resume_path,
    new_summary,
    new_skills
):

    doc = Document(resume_path)

    # Update summary only
    doc.paragraphs[3].text = new_summary

    # Leave skills unchanged for now

    doc.save(resume_path)

    return resume_path