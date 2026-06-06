import shutil

def copy_template(
    company,
    job_title
):

    source = "resumes/master_resume_azure.docx"

    filename = (
        f"{company}_{job_title}"
        .replace(" ", "_")
        .replace("/", "_")
    )

    destination = (
        f"output/{filename}.docx"
    )

    shutil.copy(
        source,
        destination
    )

    return destination