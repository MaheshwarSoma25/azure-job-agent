def calculate_ats_score(
    job_description,
    resume_text
):

    jd_words = set(
        job_description.lower().split()
    )

    resume_words = set(
        resume_text.lower().split()
    )

    matched = jd_words.intersection(
        resume_words
    )

    score = (
        len(matched)
        / max(len(jd_words), 1)
    ) * 100

    return round(score, 2)