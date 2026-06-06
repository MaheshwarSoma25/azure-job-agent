import requests

def find_jobs():

    jobs = []

    urls = [
        "https://jobs.careers.microsoft.com/global/en/search?q=azure",
        "https://www.accenture.com/in-en/careers/jobsearch",
        "https://www.tcs.com/careers"
    ]

    for url in urls:

        jobs.append({
            "company": url.split("//")[1].split(".")[0],
            "title": "Azure Support Engineer",
            "link": url
        })

    return jobs