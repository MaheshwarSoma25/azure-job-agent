import feedparser

SEARCH_TERMS = [
    "azure support engineer",
    "cloud support engineer",
    "azure administrator",
    "cloud engineer",
    "azure cloud engineer",
    "azure operations engineer",
    "technical support azure",
    "l1 support azure"
]

KEYWORDS = [
    "azure",
    "cloud",
    "support",
    "infrastructure",
    "devops",
    "technical support"
]


def find_jobs():

    return [
        {
            "company": "Microsoft",
            "title": "Azure Support Engineer",
            "link": "test"
        },
        {
            "company": "Accenture",
            "title": "Cloud Support Engineer",
            "link": "test"
        },
        {
            "company": "Infosys",
            "title": "Python Developer",
            "link": "test"
        }
    ]