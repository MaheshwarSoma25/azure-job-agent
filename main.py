from agents.url_job_pipeline import process_job_url

resume = process_job_url(
    "Microsoft",
    "Research Intern - Azure Research - Systems",
    "https://apply.careers.microsoft.com/careers/job/1970393556622018"
)

print(resume)