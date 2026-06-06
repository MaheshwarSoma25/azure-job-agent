from docx import Document

doc = Document(
    "resumes/master_resume_azure.docx"
)

for i, para in enumerate(doc.paragraphs):

    text = para.text.strip()

    if text:
        print(f"{i}: {text}")