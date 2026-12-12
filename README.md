# Demo Airflow dbt

Models and SQL tests come from public `demo-dbt-travel` v0.1.5 through a commit-pinned Git package.
`make install` downloads it explicitly; no sibling clone or GitHub token is required.  See
[shared dbt setup](docs/SHARED_DBT.md).

Interview-ready local Northeast airport weather exposure analytics: Boston (KBOS), JFK (KJFK),
Newark (KEWR).  Python ingestion, DuckDB, dbt and Airflow.  Same data contract, SQL, fixtures and
common tests as the sibling demo.  No corporate travel records or actual delay claims.  No cloud
account or API key required.

- [Quick Start](#quick-start)
- [Orchestrator](#orchestrator)
- [Incremental Processing and Recovery](#incremental-processing-and-recovery)
- [Standards and Further Reading](#standards-and-further-reading)
- [Contributing and License](#contributing-and-license)
- [Quality and Shared Contracts](#quality-and-shared-contracts)
- [Example Data Flow](#example-data-flow)

## Quick Start

Prerequisite: [uv](https://docs.astral.sh/uv/) and Python 3.13 (uv can provision it).  Run commands
from this repository root.  Source checkout is the supported execution layout: dbt models and
fixtures are repository assets, not wheel package resources.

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

- [Architecture, tradeoffs and interview walkthrough](docs/ARCHITECTURE.md)
- [Source evaluation, units and risk interpretation](docs/SOURCES.md)
- [Local verification evidence](docs/VERIFICATION.md)
- `uv.lock` records each project's resolved environment; CI installs with `uv sync --locked`.
- Popo consumer policy is in `pyproject.toml`. Optional local check:
  `make self-check`.

This Dagitali repository is hosted at https://github.com/Dagitali/demo-airflow-dbt.  GitHub Actions
provides CI; local verification evidence is recorded separately.  No production deployment is
implied.

## Contributing and License

See [contributing](CONTRIBUTING.md), [security](SECURITY.md), [changelog](CHANGELOG.md) and the
[MIT license](LICENSE).

## Quality and Shared Contracts

Run `make check-pre-push` for the complete offline gate.  See
[publication and parity policy](docs/PUBLICATION.md).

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

See [dependency policy and advisory checks](docs/DEPENDENCIES.md).

See the [v0.2.0 release notes](docs/releases/v0.2.0.md) for delivered features, upgrade instructions
and operating boundaries, and [release records](docs/releases/README.md) for historical preparation
notes.  After upgrading, run `make install` before `make check`: pulling Git changes does not
download the shared dbt package.

See [shared dbt ownership and setup](docs/SHARED_DBT.md).

See [offline archive replay and writer locking](docs/REPLAY.md).
