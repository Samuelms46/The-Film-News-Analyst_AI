"""
ClickHouse Partner Integration

Serves as the high-performance analytical engine for historical box office
metrics, opening weekend trends, cast history, budget comparisons, and
aggregated social sentiment scores.

TODO: Requires a running ClickHouse instance. For local dev without Cloud
access, run ClickHouse via Docker:
    docker run -d -p 8123:8123 -p 9000:9000 clickhouse/clickhouse-server
"""

from __future__ import annotations

import clickhouse_connect

from src.config import settings

# Suggested starter schema for box office data.
BOX_OFFICE_TABLE_DDL = """
CREATE TABLE IF NOT EXISTS box_office_records (
    film_title String,
    release_date Date,
    genre String,
    studio String,
    opening_weekend_domestic Float64,
    opening_weekend_worldwide Float64,
    total_domestic_gross Float64,
    total_worldwide_gross Float64,
    previews_revenue Float64,
    updated_at DateTime DEFAULT now()
) ENGINE = MergeTree()
ORDER BY (release_date, film_title);
"""


def get_client():
    """Return a ClickHouse client using configured settings."""
    return clickhouse_connect.get_client(
        host=settings.clickhouse_host,
        port=settings.clickhouse_port,
        username=settings.clickhouse_user,
        password=settings.clickhouse_password,
        database=settings.clickhouse_database,
    )


def init_schema() -> None:
    """Create the box_office_records table if it doesn't exist."""
    client = get_client()
    client.command(BOX_OFFICE_TABLE_DDL)
