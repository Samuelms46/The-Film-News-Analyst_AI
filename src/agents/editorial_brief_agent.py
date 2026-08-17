"""
Editorial Brief Agent

Compiles verified findings into a structured, source-attributed research
brief for the reporter — never a full draft article. Output must always
include hyperlinked source citations per the project's IP risk mitigation
strategy (no verbatim reproduction of copyrighted article text).

TODO: Wire up to google-genai SDK (Gemini Pro) once API access is available.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class EditorialBrief:
    headline_suggestions: list[str]
    key_angles: list[str]
    summary: str
    sources: list[str]


def compile_brief(verified_claims: list, extracted_query) -> EditorialBrief:
    """
    Synthesize verified claims into a structured editorial brief.

    Stub — replace with a Gemini Pro synthesis call once wired up.
    """
    raise NotImplementedError(
        "Wire this up to google-genai once GEMINI_API_KEY is available."
    )
