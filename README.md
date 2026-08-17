# Film News Analyst

An autonomous multi-agent system that automates the end-to-end entertainment
news pipeline — from signal detection and fact verification to report
generation — for entertainment reporters, film journalists, and editorial
teams.

Built for **Agentic Cinema: The Blockbuster Hackathon** (Google Cloud / Gemini).

## The Problem

Film and TV journalists face a fragmented news landscape. Covering major
releases, box office milestones, press tours, and industry announcements
requires manually cross-referencing trade outlets, box office tracking sites,
social sentiment, and review aggregators. Verifying context for a single
article can take hours.

## The Solution

Film News Analyst is a multi-agent research pipeline powered by **Gemini**
(Pro/Flash) and Google Cloud Agent Builder, with **ClickHouse** as the
analytical engine for historical box office data. It ingests trade press
feeds, cross-references claims, and produces a structured, source-attributed
intelligence brief for reporters — never a full draft article.

## Architecture

```text
Reporter Query
      │
      ▼
Agent Router (Gemini)
      │
      ├──> Trade & Social Ingestion Agent (RSS / public APIs)
      ├──> Genre Guardrail (scope filter — see src/guardrails)
      └──> ClickHouse Data Engine (box office analytics)
      │
      ▼
Fact-Checking & Editorial Synthesis Agent (Gemini Pro)
      │
      ▼
Structured Journalist Brief (with citations)
```

See [`docs/architecture.md`](docs/architecture.md) for the full breakdown of
agent roles and data flow.

## Project Structure

```text
film-news-analyst/
├── src/
│   ├── agents/          # Ingestion, Fact-Checker, Editorial Brief agents
│   ├── guardrails/       # Genre Guardrail scope-enforcement logic
│   ├── ingestion/        # RSS/media network source configs and parsers
│   ├── partners/         # ClickHouse / Parallel SDK integration layer
│   └── config.py         # Environment & app configuration
├── tests/
├── docs/
├── requirements.txt
├── .env.example
└── LICENSE
```

## Supported Scope

Genres in scope: Sci-Fi, Action, Sport, Comedy, Adventure, Thriller.
Horror and Romance are explicitly out of scope for this version (see
`src/guardrails/genre_guardrail.py`).

## Setup

```bash
git clone <this-repo>
cd film-news-analyst
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in your API keys
```

## Status

🚧 Early development — hackathon submission in progress.

## License

MIT — see [LICENSE](LICENSE).
