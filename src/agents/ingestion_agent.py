"""
Ingestion Agent

Captures breaking news, press releases, or raw reporter queries and
extracts key topics (film title, genre, entities involved) before handing
off to the Genre Guardrail and downstream research agents.

TODO: Wire up to google-genai SDK for entity extraction once Gemini API
access is available. For now this defines the expected interface.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ExtractedQuery:
    raw_query: str
    title: str | None = None
    genre: str | None = None
    entities: list[str] | None = None


def extract_topics(raw_query: str) -> ExtractedQuery:
    """
    Extract structured topic metadata from a raw reporter query.

    Currently a stub — replace with a Gemini Flash call once API access
    is configured (fast, cheap model appropriate for extraction tasks).
    """
    raise NotImplementedError(
        "Wire this up to google-genai once GEMINI_API_KEY is available. "
        "See src/config.py for settings."
    )
