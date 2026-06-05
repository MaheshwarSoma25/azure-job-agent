import feedparser

KEYWORDS = [
    "azure",
    "cloud",
    "support",
    "infrastructure",
    "devops",
    "technical support"
]

def find_jobs():

    url = "https://remoteok.com/remote-dev-jobs.rss"

    feed = feedparser.parse(url)

    jobs = []

    for entry in feed.entries:

        title = entry.title.lower()

        if any(keyword in title for keyword in KEYWORDS):

            jobs.append({
                "company": getattr(entry, "author", "Unknown"),
                "title": entry.title,
                "link": entry.link
            })

    return jobs