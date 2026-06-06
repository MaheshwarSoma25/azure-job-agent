import pandas as pd

def job_exists(
    company,
    role
):

    try:

        df = pd.read_csv(
            "data/found_jobs.csv"
        )

    except:

        return False

    matches = df[
        (df["Company"] == company)
        &
        (df["Role"] == role)
    ]

    return len(matches) > 0