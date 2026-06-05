from docx import Document
from ollama import chat
import os

def tailor_resume(job_title):

    prompt = f"""
Create a professional resume summary for a fresher applying for:

{job_title}

Candidate skills:
- Azure
- SQL
- Python
- Azure Data Factory
- Databricks
- Troubleshooting
- Windows
- Cloud Computing

Keep it under 80 words.
"""

    response = chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


def save_resume_summary(job_title, summary):

    os.makedirs("output", exist_ok=True)

    safe_name = (
        job_title
        .replace("/", "_")
        .replace("\\", "_")
        .replace(" ", "_")
    )

    file_path = f"output/{safe_name}.txt"

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(summary)

    return file_path


def create_resume_doc(job_title, summary):

    doc = Document()

    doc.add_heading("Maheshwar Soma", 0)

    doc.add_paragraph(
        "Email: maheshwarsoma25@gmail.com"
    )

    doc.add_paragraph(
        "Phone: 6302161833"
    )

    doc.add_paragraph(
        "LinkedIn: https://www.linkedin.com/in/maheshwarsoma/"
    )

    doc.add_heading("Professional Summary", level=1)

    doc.add_paragraph(summary)

    doc.add_heading("Skills", level=1)

    skills = [
        "Azure",
        "SQL",
        "Python",
        "Azure Data Factory",
        "Databricks",
        "Troubleshooting",
        "Windows",
        "Cloud Computing"
    ]

    for skill in skills:
        doc.add_paragraph(skill)

    file_name = (
        job_title
        .replace(" ", "_")
        .replace("/", "_")
    )

    path = f"output/{file_name}.docx"

    doc.save(path)

    return path