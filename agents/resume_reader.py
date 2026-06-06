from docx import Document

def read_resume(path):

    doc = Document(path)

    text = "\n".join(
        p.text
        for p in doc.paragraphs
    )

    return text