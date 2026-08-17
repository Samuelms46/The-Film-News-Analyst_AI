# Architecture

## Agent Roles & Multi-Agent Routing

| Agent                                 | Responsibility                                                      | Module                                |
| ------------------------------------- | ------------------------------------------------------------------- | ------------------------------------- |
| Ingestion Agent                       | Captures raw queries/press releases, extracts key topics            | `src/agents/ingestion_agent.py`       |
| Genre Guardrail                       | Scope filter — blocks out-of-scope genres before routing            | `src/guardrails/genre_guardrail.py`   |
| Research & Fact-Checker Agent         | Cross-references studio statements, historical data, prior coverage | `src/agents/fact_checker_agent.py`    |
| Partner Processing Agent (ClickHouse) | Executes SQL analytics on box office / historical datasets          | `src/partners/clickhouse_client.py`   |
| Editorial Brief Agent                 | Compiles findings into a structured, source-attributed brief        | `src/agents/editorial_brief_agent.py` |

## End-to-End Workflow

1. **User Request Routing** — reporter submits a query (e.g. "Detail Spider-Man press
   tour timeline and 10-day box office breakdown").
2. **Scope Verification** — `validate_genre_scope()` checks the genre against
   `SUPPORTED_GENRES`. Horror/Romance queries exit early.
3. **Data Retrieval**
   - Trades/News: RSS payloads from PMC (THR, Variety, Deadline, IndieWire) and
     Valnet (Screen Rant, MovieWeb, Collider, CBR) — see `src/ingestion/rss_sources.py`.
   - Box Office & Data: ClickHouse queries for numeric metrics.
   - Social Sentiment: Reddit/YouTube API aggregation (future work).
4. **Data Synthesis & Citation** — Gemini Pro audits extracted information, tags
   dates/locations, verifies claims, and generates the structured brief with
   hyperlinked citations.

## IP & Copyright Risk Mitigation

- **No full-article scraping** — only titles, RSS summary snippets, publication
  dates, and source URLs are stored.
- **Transformative output only** — the system generates original syntheses,
  timelines, and comparisons; it never reproduces verbatim text from
  copyrighted articles.
- **Strict attribution** — every claim, quote, and metric includes a direct
  source link.

## Genre Scope

Supported: Sci-Fi, Action, Sport, Comedy, Adventure, Thriller.
Excluded (this version): Horror, Romance.

## Open Questions / Discussion Points

1. Partner track: ClickHouse (SQL analytics) vs. Parallel (multi-threaded search)?
2. Database seeding strategy for historical box office trends before demo.
3. API credentials needed: Reddit, YouTube, Google Cloud project quotas.
4. Target latency: keep query processing under 10 seconds via parallel vs.
   sequential agent execution.
