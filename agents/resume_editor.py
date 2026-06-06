from docx import Document

def update_resume(
    resume_path,
    new_summary,
    new_skills
):

    doc = Document(resume_path)

    # Update summary
    doc.paragraphs[3].text = new_summary

    # Update Cloud & Other Skills only
    current_skills = doc.paragraphs[5].text

    parts = current_skills.split(
        "Cloud & Other Skills:"
    )

    if len(parts) == 2:

        doc.paragraphs[5].text = (
            parts[0]
            + "Cloud & Other Skills: "
            + new_skills
        )

    doc.save(resume_path)

    return resume_path