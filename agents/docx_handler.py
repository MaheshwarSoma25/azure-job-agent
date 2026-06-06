import shutil

def copy_template(
    company,
    job_title,
    template_type
):

    if template_type == "azure":
        source = "resumes/master_resume_azure.docx"
    else:
        source = "resumes/master_resume.docx"

    filename = (
        f"{company}_{job_title}"
        .replace(" ", "_")
        .replace("/", "_")
    )

    import os

    destination = (
        f"output/{filename}.docx"
    )

    if os.path.exists(destination):
        os.remove(destination)

    destination = (
        f"output/{filename}.docx"
    )

    shutil.copy(
        source,
        destination
    )

    return destination