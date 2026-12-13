<!--
README.md
demo-airflow-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Project overview, local execution, and documentation entry points.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Demo Airflow dbt

Models and SQL tests come from public `demo-dbt-travel` through a commit-pinned Git package.
`make install` downloads it explicitly; no sibling clone or GitHub token is required.  See
[shared dbt setup].

Interview-ready local Northeast airport weather exposure analytics: Boston (KBOS), JFK (KJFK),
Newark (KEWR).  Python ingestion, DuckDB, dbt and Airflow.  Shared SQL and comparable data
contracts, fixtures and common tests across the orchestration demos.  No corporate travel records or
actual delay claims.  No cloud account or API key required.

- [Quick Start](#quick-start)
- [Orchestrator](#orchestrator)
- [Incremental Processing and Recovery](#incremental-processing-and-recovery)
- [Standards and Further Reading](#standards-and-further-reading)
- [Contributing and License](#contributing-and-license)
- [Quality and Shared Contracts](#quality-and-shared-contracts)
- [Example Data Flow](#example-data-flow)

## Quick Start

Prerequisite: [uv] and Python 3.13 (uv can provision it).  Run commands from this repository root.
Source checkout is the supported execution layout: dbt models and fixtures are repository assets,
not wheel package resources.

```sh
make install
make demo
make test
make lint
make backfill
# Live previous complete UTC day; requires internet:
make live
```

`make demo` uses clearly labeled synthetic weather dated 2026-11-29, including normal, elevated and
unknown observations.  `make live` always calls NWS and fails on an unavailable API; it never
silently substitutes fixtures.  `TRAVEL_WAREHOUSE` can set an absolute alternative DuckDB path.
Default: `data/travel.duckdb`.

Query results with Python:

```sh
uv run --no-sync python -c "import duckdb; print(duckdb.connect('data/travel.duckdb').sql('select * from analytics.mart_airport_day order by observation_date, station'))"
```

## Orchestrator

```sh
export AIRFLOW_HOME="$PWD/.airflow"
export AIRFLOW__CORE__DAGS_FOLDER="$PWD/dags"
export AIRFLOW__CORE__LOAD_EXAMPLES=False
uv run --no-sync airflow db migrate
uv run --no-sync python scripts/smoke_orchestrator.py
# Interactive service (Ctrl-C to stop):
uv run --no-sync airflow standalone
```

TaskFlow DAG `travel_weather`: extract -> transform, 06:00 UTC daily, previous scheduled data
interval's UTC calendar date, retries=2, max_active_runs=1, catchup=False to avoid accidental
requests beyond NWS retention.  For a live backfill use the common CLI with explicit dates.  Enable
catchup only inside available history.  `TRAVEL_FIXTURE=1` is an explicit smoke-only override.

## Incremental Processing and Recovery

```sh
uv run --no-sync travel-demo run --date 2026-11-29 --fixture
uv run --no-sync travel-demo run --date 2026-11-29 --fixture  # idempotent replay
uv run --no-sync travel-demo backfill --date 2026-11-28 --end 2026-11-29 --fixture
uv run --no-sync travel-demo build --date 2026-11-29         # recover failed dbt step
```

Cooperating CLI and scheduler writers use a warehouse-scoped lock.  Fixtures replace live data for
the same date: use separate `TRAVEL_WAREHOUSE` paths when comparing them.  Audits append on
successful replays; fact counts remain stable.  Tests use temporary warehouses and include actual
dbt builds, corrections, deletion reconciliation, failures and multi-day preservation.

## Standards and Further Reading

Use the [Documentation index] for maintained user and contributor guides.  [Architecture] explains
reusable component ownership; the [scenario walkthrough] and [source evaluation] explain weather
units and metric interpretation.  [shared dbt setup] and [archive replay] cover package ownership
and recovery.

See [release archive] for version-specific scope and upgrades.  After pulling changes, run
`make install` before `make check`: Git does not install ignored generated dependencies.  Current
package pins belong in committed metadata, not copied setup policy.

## Contributing and License

See the [contributing guide], [security policy], [support guide], [changelog] and [MIT License].
Use the [agent instructions] for automated contributions and the [Workflow map] for CI ownership.

## Quality and Shared Contracts

Run `make check-pre-push` for the complete offline gate.  See [release policy].

## Example Data Flow

```mermaid
flowchart LR
    A[NWS or Synthetic Fixture] --> B[Validated UTC Partition]
    B --> C[DuckDB Raw Weather]
    C --> D[dbt Observation Risk]
    D --> E[Airport-Day Mart]
```

The fixture produces 4 observations per airport/day: 2 elevated, 1 unknown and 1 normal.  The
elevated observation percentage is 50%; it is not a flight-delay rate.  `make demo` demonstrates one
day and `make backfill` demonstrates two.

[agent instructions]: AGENTS.md
[Architecture]: ARCHITECTURE.md
[changelog]: CHANGELOG.md
[Workflow map]: CI-CD-WORKFLOWS.md
[contributing guide]: CONTRIBUTING.md
[MIT License]: LICENSE
[security policy]: SECURITY.md
[support guide]: SUPPORT.md
[scenario walkthrough]: docs/ARCHITECTURE.md
[release policy]: docs/PUBLICATION.md
[Documentation index]: docs/README.md
[archive replay]: docs/REPLAY.md
[shared dbt setup]: docs/SHARED_DBT.md
[source evaluation]: docs/SOURCES.md
[release archive]: docs/releases/README.md
[uv]: https://docs.astral.sh/uv/
