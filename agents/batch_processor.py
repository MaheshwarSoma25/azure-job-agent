import pandas as pd

from agents.url_job_pipeline import (
    process_job_url
)

def process_all_jobs():

    df = pd.read_csv(
        "data/job_urls.csv"
    )

    for _, row in df.iterrows():

        try:

            resume = process_job_url(
                row["Company"],
                row["Role"],
                row["URL"]
            )

            print(
                f"Generated: {resume}"
            )

        except Exception as e:

            print(
                f"Failed: {row['Role']}"
            )

            print(e)