<!--
CI-CD-WORKFLOWS.md
demo-airflow-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

CI and Release Workflows.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# CI and Release Workflows

The workflow YAML and Make recipes are authoritative for automation. This map explains their
roles; it does not establish hosted branch protections or authorize publication.

- [Workflow Map](#workflow-map)
- [Local and Hosted Parity](#local-and-hosted-parity)
- [Release Boundary](#release-boundary)

## Workflow Map

| Workflow | Trigger | Responsibility |
| --- | --- | --- |
| [CI] | Push and pull request | Locked setup, policy/quality checks, real fixture pipeline and fresh-clone hook bootstrap |
| [Dependency Audit] | Dependency-related PRs, integration pushes, weekly schedule and manual dispatch | Audit locked registry versions in an isolated tool environment and retain reports |

Bootstrap exercises default and alternate environments, all-file hooks and ordinary Git commits,
and checks that metadata and lockfiles remain unchanged. Setup requires dependency network access;
fixture tests and smoke do not require a live travel/weather API. The advisory service is a
separate network dependency. See [dependency policy] for exclusions and
failure behavior, and inspect workflow YAML for exact filters, permissions and retention.

## Local and Hosted Parity

[Contributor commands] provide the common entry points. `make check-pre-push`
orders the complete offline gate before the fixture DAG, including with parallel Make.
CI separates policy from the remaining checks to avoid repeating the full profile. Consult the
[testing guide] when selecting a focused local check or recording evidence.
A successful workflow is evidence for its revision; review the candidate's current results.

## Release Boundary

These workflows validate source checkouts. They do not publish distributions, deploy services,
create tags or change repository visibility. [Publication policy] owns
GitFlow routing and the maintainer checklist. Hosted required checks and security-reporting
settings must be verified separately before public visibility.

[CI]: .github/workflows/ci.yml
[Dependency Audit]: .github/workflows/dependencies.yml
[Contributor commands]: CONTRIBUTING.md
[dependency policy]: docs/DEPENDENCIES.md
[Publication policy]: docs/PUBLICATION.md
[testing guide]: docs/TESTING.md
