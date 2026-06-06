import pandas as pd
from datetime import datetime

def save_found_job(
    company,
    role,
    source,
    link
):

    file_path = "data/found_jobs.csv"

    new_row = {
        "Date": datetime.now().strftime("%Y-%m-%d"),
        "Company": company,
        "Role": role,
        "Source": source,
        "JobLink": link
    }

    try:
        df = pd.read_csv(file_path)

    except:

        df = pd.DataFrame(
            columns=[
                "Date",
                "Company",
                "Role",
                "Source",
                "JobLink"
            ]
        )

    df = pd.concat(
        [
            df,
            pd.DataFrame([new_row])
        ],
        ignore_index=True
    )

    df.to_csv(
        file_path,
        index=False
    )