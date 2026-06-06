def load_manual_jobs():

    jobs = []

    with open(
        "data/manual_jobs.txt",
        "r",
        encoding="utf-8"
    ) as f:

        for line in f:

            parts = line.strip().split("|")

            if len(parts) != 3:
                continue

            jobs.append({
                "company": parts[0],
                "title": parts[1],
                "link": parts[2]
            })

    return jobs