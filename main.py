from agents.url_job_pipeline import process_job_url

url = "https://apply.careers.microsoft.com/careers/job/1970393556622018"

resume = process_job_url(
    "Accenture",
    "Application Support Engineer",
    url
)

print(resume)