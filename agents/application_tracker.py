import pandas as pd
from datetime import datetime

USER_SKILLS = [
    "Azure",
    "Azure Portal",
    "Azure Storage",
    "SQL",
    "Python",
    "Windows Server",
    "Troubleshooting"
]

def calculate_match(required_skills):

    matches = 0

    for skill in required_skills:
        for user_skill in USER_SKILLS:

            if (
                skill.lower() in user_skill.lower()
                or user_skill.lower() in skill.lower()
            ):
                matches += 1
                break

    score = round(
        (matches / len(required_skills)) * 100
    )

    return score


def save_application(
    company,
    role,
    score,
    ats_score,
    status,
    resume_path,
    job_link
):

    file_path = "data/applied_jobs.csv"

    df = pd.read_csv(file_path)

    print("Resume Path:", resume_path)

    new_row = {
        "Date": datetime.now().strftime("%Y-%m-%d"),
        "Company": company,
        "Role": role,
        "MatchScore": score,
        "ATSScore": ats_score,
        "Status": status,
        "ResumePath": resume_path,
        "JobLink": job_link
    }

    df.loc[len(df)] = new_row

    df.to_csv(file_path, index=False)

    print("Application saved.")


def already_applied(company, role):

    file_path = "data/applied_jobs.csv"

    df = pd.read_csv(file_path)

    result = df[
        (df["Company"] == company)
        & (df["Role"] == role)
    ]

    return len(result) > 0