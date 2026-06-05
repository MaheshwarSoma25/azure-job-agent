from docx import Document
import shutil
import os

AZURE_KEYWORDS = [
    "azure",
    "cloud",
    "data engineer",
    "databricks",
    "adf",
    "adls",
    "synapse",
    "pyspark",
    "etl"
]

def is_azure_job(job_title):

    title = job_title.lower()

    return any(
        keyword in title
        for keyword in AZURE_KEYWORDS
    )

def generate_resume(job_title, company):

    os.makedirs("output", exist_ok=True)

    if is_azure_job(job_title):
        template = "resumes/master_resume_azure.docx"
    else:
        template = "resumes/master_resume.docx"

    file_name = (
        f"{company}_{job_title}"
        .replace(" ", "_")
        .replace("/", "_")
    )

    output_path = f"output/{file_name}.docx"

    shutil.copy(template, output_path)

    return output_path