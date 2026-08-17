"""
Genre Guardrail — Scope Filter

Enforces the project's supported-genre boundary at the router level.
Horror and Romance are explicitly excluded for this version of the system
(see Idea Notes in project docs); all other in-scope genres are checked
against SUPPORTED_GENRES before a query is routed to downstream agents.
"""

from __future__ import annotations

SUPPORTED_GENRES = {"sci-fi", "action", "sport", "comedy", "adventure", "thriller"}
EXCLUDED_GENRES = {"horror", "romance"}


class OutOfScopeError(ValueError):
    """Raised when a query's genre falls outside the supported scope."""


def validate_genre_scope(query_metadata: dict) -> bool:
    """
    Validate that a query's genre is within the system's supported scope.

    Args:
        query_metadata: dict expected to contain a "genre" key, e.g.
            {"genre": "Sci-Fi", "title": "Odyssey", ...}

    Returns:
        True if the genre is supported.

    Raises:
        OutOfScopeError: if the genre is explicitly excluded or unrecognized.
    """
    genre = query_metadata.get("genre", "").strip().lower()

    if not genre:
        raise OutOfScopeError("No genre provided in query metadata.")

    if genre in EXCLUDED_GENRES:
        raise OutOfScopeError(
            f"Query out of current index scope. '{genre.title()}' is excluded "
            f"(Horror and Romance are not supported in this version)."
        )

    if genre not in SUPPORTED_GENRES:
        raise OutOfScopeError(
            f"Unrecognized genre '{genre}'. Supported genres: "
            f"{', '.join(sorted(SUPPORTED_GENRES))}."
        )

    return True


if __name__ == "__main__":
    # Quick manual smoke test
    test_cases = [
        {"genre": "Sci-Fi", "title": "Odyssey"},
        {"genre": "Horror", "title": "Some Horror Movie"},
        {"genre": "Jazz", "title": "Unknown Genre Movie"},
    ]
    for case in test_cases:
        try:
            validate_genre_scope(case)
            print(f"PASS: {case['title']} ({case['genre']}) is in scope.")
        except OutOfScopeError as e:
            print(f"BLOCKED: {case['title']} — {e}")
