# Soccer Data Pipeline — Messi Career Analytics

A data engineering portfolio project: an end-to-end pipeline ingesting event-level
football data (StatsBomb Open Data), transforming it into clean analytical tables,
and serving career-arc analytics for Lionel Messi across 17+ La Liga seasons, 15
Champions League runs, and 2 World Cups.

## Status: in development

See [`docs/ROADMAP.md`](docs/ROADMAP.md) for the phase-by-phase plan and progress.

## Stack (planned)

- **Ingest:** Python + statsbombpy
- **Store:** AWS S3 (raw JSON) + RDS Postgres (warehouse)
- **Transform:** dbt (staging views + mart tables) with data-quality tests
- **Schedule:** AWS Lambda + EventBridge (daily)
- **Observability:** CloudWatch logs, static progress page

## Data source

[StatsBomb Open Data](https://github.com/statsbomb/open-data) — free, event-level
football data. Used in accordance with the StatsBomb Public Data User Agreement;
this project is non-commercial and credits StatsBomb as the data source.