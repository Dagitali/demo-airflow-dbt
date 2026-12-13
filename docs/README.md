<!--
README.md
demo-airflow-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Navigation for maintained user, contributor, and release documentation.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Documentation

Start with the [Project overview], then choose the guide for your task.  Current procedures describe
this checkout; [verification history] and [release archive] preserve evidence for specific
revisions.

- [Document Scope](#document-scope)
- [Start Here](#start-here)
- [Validate Documentation](#validate-documentation)
- [User Guides](#user-guides)
- [Contributor and Maintainer Guides](#contributor-and-maintainer-guides)
- [Documentation Ownership](#documentation-ownership)

## Document Scope

Root Markdown provides project-wide entry points; this directory contains operating guides and
versioned evidence.  Keep reusable procedures separate from scenario-specific units, fixtures and
metrics.  The [Agent instructions] and [Contributing] describe contributor obligations.

## Start Here

Use the [Project overview] for installation and execution, the [architecture] for component
ownership and the [release archive] with the [Changelog] for version-specific changes.  Choose the
guide for your task below.

## Validate Documentation

Run `make docs-check` after editing Markdown.  It checks local destinations, anchors and heading
capitalization; review prose accuracy, external references and confidential content separately.
Follow [Documentation synchronization] when commands or contracts change.

## User Guides

| Task | Guide |
| --- | --- |
| Install and run a fixture | [Quick Start] |
| Understand component ownership | [architecture] |
| Explain the airport-weather scenario | [scenario walkthrough] |
| Interpret units and data limitations | [source evaluation] |
| Install or update shared SQL | [shared dbt setup] |
| Capture inputs, replay or recover | [archive replay] |

## Contributor and Maintainer Guides

| Task | Guide |
| --- | --- |
| Set up hooks, style and environment selection | [Contributing] |
| Choose validation and record evidence | [testing guide] |
| Review dependency origins and advisories | [dependency policy] |
| Review CI responsibilities | [workflow map] |
| Prepare release and publication review | [release policy] |
| Check remaining public-readiness work | [readiness guide] |
| Find help or report an issue | [support guide] |
| Report a sensitive vulnerability | [security policy] |

## Documentation Ownership

Keep one maintained explanation for each procedure and link to it from entry points.  The
[Documentation synchronization] section identifies the executable sources to check when behavior
changes.  Historical records retain their original scope and evidence limits; they are not an
installation guide or a live hosted-settings audit.

[Agent instructions]: ../AGENTS.md
[architecture]: ../ARCHITECTURE.md
[Changelog]: ../CHANGELOG.md
[workflow map]: ../CI-CD-WORKFLOWS.md
[Contributing]: ../CONTRIBUTING.md
[Documentation synchronization]: ../CONTRIBUTING.md#documentation-synchronization
[Project overview]: ../README.md
[Quick Start]: ../README.md#quick-start
[security policy]: ../SECURITY.md
[support guide]: ../SUPPORT.md
[scenario walkthrough]: ARCHITECTURE.md
[dependency policy]: DEPENDENCIES.md
[release policy]: PUBLICATION.md
[readiness guide]: READINESS.md
[archive replay]: REPLAY.md
[shared dbt setup]: SHARED_DBT.md
[source evaluation]: SOURCES.md
[testing guide]: TESTING.md
[verification history]: VERIFICATION.md
[release archive]: releases/README.md
