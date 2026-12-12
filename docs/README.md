<!--
README.md
demo-airflow-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Documentation.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Documentation

Start with the [project overview], then choose the guide for your task.
Current procedures describe this checkout; [verification history] and
[release records] preserve evidence for specific revisions.

- [User Guides](#user-guides)
- [Contributor and Maintainer Guides](#contributor-and-maintainer-guides)
- [Documentation Ownership](#documentation-ownership)

## User Guides

| Task | Guide |
| --- | --- |
| Install and run a fixture | [Quick Start] |
| Understand component ownership | [Architecture] |
| Explain the airport-weather scenario | [Scenario walkthrough] |
| Interpret units and data limitations | [Source evaluation] |
| Install or update shared SQL | [Shared dbt package] |
| Capture inputs, replay or recover | [Replay and locking] |

## Contributor and Maintainer Guides

| Task | Guide |
| --- | --- |
| Set up hooks, style and environment selection | [Contributing] |
| Choose validation and record evidence | [Testing] |
| Review dependency origins and advisories | [Dependencies] |
| Review CI responsibilities | [Workflow map] |
| Prepare release and publication review | [Publication policy] |
| Check remaining public-readiness work | [Readiness] |
| Find help or report an issue | [Support] |
| Report a sensitive vulnerability | [Security] |

## Documentation Ownership

Keep one maintained explanation for each procedure and link to it from entry points.
The [synchronization matrix] identifies
executable sources to check when behavior changes. Historical records retain their original
scope and evidence limits; they are not an installation guide or a live hosted-settings audit.

[Architecture]: ../ARCHITECTURE.md
[Workflow map]: ../CI-CD-WORKFLOWS.md
[Contributing]: ../CONTRIBUTING.md
[synchronization matrix]: ../CONTRIBUTING.md#documentation-synchronization
[project overview]: ../README.md
[Quick Start]: ../README.md#quick-start
[Security]: ../SECURITY.md
[Support]: ../SUPPORT.md
[Scenario walkthrough]: ARCHITECTURE.md
[Dependencies]: DEPENDENCIES.md
[Publication policy]: PUBLICATION.md
[Readiness]: READINESS.md
[Replay and locking]: REPLAY.md
[Shared dbt package]: SHARED_DBT.md
[Source evaluation]: SOURCES.md
[Testing]: TESTING.md
[verification history]: VERIFICATION.md
[release records]: releases/README.md
