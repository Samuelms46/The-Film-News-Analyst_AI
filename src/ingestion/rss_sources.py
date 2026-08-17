"""
Trade & Media Outlets — Ingestion Targets

Source configuration for the Ingestion Agent. Only titles, RSS summary
snippets, publication dates, and source URLs are stored — never full
article text — per the project's IP / copyright risk mitigation strategy.
"""

MEDIA_NETWORKS = {
    "PMC": {
        "company_url": "https://www.pmc.com/",
        "outlets": ["The Hollywood Reporter", "Variety", "Deadline", "IndieWire"],
        "ingestion_method": "RSS Feeds / Metadata Extraction",
    },
    "Valnet": {
        "company_url": "https://www.valnetinc.com/en/",
        "outlets": ["Screen Rant", "MovieWeb", "Collider", "CBR"],
        "ingestion_method": "RSS Feeds / Article Summarization",
    },
}

# NOTE: Populate with each outlet's actual RSS feed URL before wiring up
# feedparser. Left as TODOs since exact feed paths should be verified
# directly against each outlet's site (they occasionally change).
RSS_FEED_URLS: dict[str, str] = {
    "The Hollywood Reporter": "",  # TODO
    "Variety": "",  # TODO
    "Deadline": "",  # TODO
    "IndieWire": "",  # TODO
    "Screen Rant": "",  # TODO
    "MovieWeb": "",  # TODO
    "Collider": "",  # TODO
    "CBR": "",  # TODO
}


def get_outlets_for_network(network: str) -> list[str]:
    """Return the list of outlets belonging to a given media network."""
    return MEDIA_NETWORKS.get(network, {}).get("outlets", [])
