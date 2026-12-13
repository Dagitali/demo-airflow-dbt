<!--
ARCHITECTURE.md
demo-airflow-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Component ownership, execution flow, and operating boundaries.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Architecture

This source-checkout application separates acquisition, validated storage, shared transformations
and orchestration.  The [scenario walkthrough] explains the concrete weather contract and interview
demonstration; this guide describes component ownership.

- [Component Boundaries](#component-boundaries)
- [Execution and Recovery](#execution-and-recovery)
- [Design Boundaries](#design-boundaries)

## Component Boundaries

| Layer | Owner | Responsibility |
| --- | --- | --- |
| Acquisition and validation | `src/travel_demo/` | Fetch or stage observations, validate contracts and capture immutable inputs |
| Persistence | `src/travel_demo/` | Replace raw partitions, append successful-load audits and coordinate local writers |
| Transformations | Pinned external dbt package | Own reusable SQL models and SQL tests |
| Warehouse configuration | `dbt/` | Select the local profile and pin shared SQL source |
| Orchestration | `dags/` | Schedule acquisition and locked publication with retries |
| Contributor automation | `Makefile`, `.make/`, `scripts/` | Explicit setup and reproducible validation |

The consumer owns Python ingestion and Airflow integration.  Shared SQL comes from the
[shared dbt setup]; generated package files are not editable consumer sources.  Public APIs are
acquisition adapters, not warehouse dependencies.  Fixtures provide an explicit offline input mode.
Adding a different source requires implementation and contract review; this separation does not
imply a configurable plugin interface.

## Execution and Recovery

Stage immutable inputs before opening the warehouse.  Validate the selected partition before
mutation, then hold a warehouse-scoped lock across raw replacement and dbt execution.  Raw data and
its successful-load audit commit together.  dbt uses its own transaction, so a failed build requires
a retry for the same date.  [archive replay] documents portable manifests, raw-only recovery,
checksums and locking boundaries.

## Design Boundaries

DuckDB and advisory locks support cooperating local Linux/macOS writers.  Distributed execution,
network-filesystem guarantees and atomic reader publication across raw and dbt are outside the
contract.  This repository supports source-checkout execution rather than wheel resources or
production deployment.  Preserve these boundaries when reusing the architecture for another
analytics scenario; source-specific units, grain and metrics require their own validation.  The
[security policy] describes execution responsibilities, the [workflow map] owns automation
boundaries and the [release policy] owns delivery safeguards.

[workflow map]: CI-CD-WORKFLOWS.md
[security policy]: SECURITY.md
[scenario walkthrough]: docs/ARCHITECTURE.md
[release policy]: docs/PUBLICATION.md
[archive replay]: docs/REPLAY.md
[shared dbt setup]: docs/SHARED_DBT.md
