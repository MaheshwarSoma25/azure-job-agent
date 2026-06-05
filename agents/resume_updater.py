import json

def load_resume_data():

    with open(
        "data/tailored_resume_data.json",
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)