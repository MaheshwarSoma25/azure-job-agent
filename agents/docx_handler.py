import shutil

def copy_template():

    source = "resumes/master_resume_azure.docx"

    destination = (
        "output/tailored/"
        "tailored_resume.docx"
    )

    shutil.copy(
        source,
        destination
    )

    return destination