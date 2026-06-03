# Soccer Data Pipeline — Roadmap

A career-arc data pipeline for Lionel Messi, built on StatsBomb Open Data.
Ingests event-level match data (~3,000+ events per match) across 17 La Liga seasons,
15 Champions League runs, and 2 World Cups; transforms into clean analytical marts;
deploys daily on AWS.

**v1 deliverable:** queryable marts of Messi's career — per-season stats, match events
with coordinates, club-vs-international comparison. Pipeline is player-agnostic
(scoped to Messi for v1; one config change to expand).

**v2 (separate project):** frontend that visualizes the marts.

---

## Principles
1. Done > impressive. Ship v1 before reaching for v2.
2. The autopilot is REAL — Lambda+EventBridge actually runs daily, CloudWatch logs are real.
3. Predictions / ML are OUT of v1.

---

## Phase 0 — Prove the data ✅
- [x] StatsBomb library installed
- [x] Pulled real match events, confirmed coordinates and event types
- [x] Confirmed Messi-specific filter works

## Phase 1 — Project skeleton (in progress)
- [x] Folder structure
- [x] .gitignore
- [ ] Git init + first commit
- [ ] README.md stub

## Phase 2 — Local ingestion
- [ ] Script that pulls all Messi-era La Liga seasons → local JSON
- [ ] Extend to Champions League + World Cup seasons
- [ ] Idempotent re-runs

## Phase 3 — AWS: S3 + RDS
- [ ] S3 bucket, encryption on, public access blocked
- [ ] RDS Postgres (db.t3.micro, Single-AZ)
- [ ] IAM role (least privilege) for Lambda
- [ ] Loader: JSON → raw JSONB tables

## Phase 4 — dbt: staging + marts + tests
- [ ] stg_events, stg_matches, stg_players, stg_lineups (views)
- [ ] mart_player_career_seasons (table)
- [ ] mart_player_match_events (table)
- [ ] mart_player_club_vs_international (table)
- [ ] dbt tests: unique/not_null on keys, accepted_values, relationships
- [ ] dbt docs generated

## Phase 5 — Lambda + EventBridge
- [ ] Package ingestion for Lambda
- [ ] Daily cron via EventBridge
- [ ] CloudWatch logs verified

## Phase 6 — Guardrails + README
- [ ] AWS Budgets billing alarms ($5/$10/$25)
- [ ] Static progress page (S3 hosting or GitHub Pages)
- [ ] README with architecture, data model, dbt tests, sample query

---

## Out of v1 (scope discipline)
Other players · ML predictions · frontend / web app · multi-source ingestion ·
Airflow/Dagster · Terraform · CI/CD · real-time anything.

## v2+ (future, separate)
1. Add Ronaldo, Xavi, Iniesta, Griezmann (one-line config change).
2. Frontend visualization layer.
3. Terraform for infra.
4. CI running `dbt build` on push.