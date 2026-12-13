<!--
CHANGELOG.md
demo-airflow-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Changelog.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Changelog

- [Unreleased](#unreleased)
- [\[0.2.2\] - 2026-12-13](#022---2026-12-13)
- [\[0.2.1\] - 2026-12-13](#021---2026-12-13)
- [\[0.2.0\] - 2026-12-12](#020---2026-12-12)
- [\[0.1.6\] - 2026-12-09](#016---2026-12-09)
- [\[0.1.5\] - 2026-12-09](#015---2026-12-09)
  - [Fixed](#fixed)
  - [Dependency and CI Hardening](#dependency-and-ci-hardening)
  - [Release Preparation](#release-preparation)
- [0.1.4 and Earlier](#014-and-earlier)

## Unreleased

No additional changes recorded.

## [0.2.2] - 2026-12-13

Prepared patch candidate; no tag or publication is created by this entry.  See the
[v0.2.2 release record].

- Standardize release-record navigation to current safeguards and version-specific changelog
  entries using Popo-equivalent reference names and exact destination ordering.
- Keep dependency policy independent of mutable pins; preserve the prior tooling snapshot in dated
  verification history and align the remaining supported README navigation with Popo.
- Document reusable design constraints and connect verified shared onboarding, task, interface,
  evidence and CI-incident guidance using Popo-equivalent reference names.
- Link shared Engineering release/testing procedures and the blank release template as in Popo;
  retain project-owned record requirements and remove stale routing/settings claims from readiness.
- Add a source-verified configuration reference and Popo-compatible configuration, routing and
  release-checklist navigation without changing application settings.
- Centralize release policy and contributor procedures at Popo-compatible anchors; retain the
  publication guide's entry points and document test layout without changing test discovery.
- Standardize overview, agent, architecture and historical release-record organization with Popo;
  retain old heading anchors and historical evidence while linking canonical procedures.
- Align reusable support, security, documentation and release guidance with Popo; preserve scenario
  contracts, historical evidence and explicit GitFlow authorization boundaries.
- Reuse equivalent reference-link labels and destination ordering, with shared release-evidence
  guidance linked from versioned records.
- Capture the discovered `uv` directory in generated Git hooks so GUI commits can run lock checks;
  verify minimal-PATH commits, quoted paths and missing-tool setup errors.
- Restore the missing v0.2.1 release record and changelog/archive entries using verified tag
  history.
- Align Python, editable-lock and consumer dbt version metadata at 0.2.2; preserve dependency pins.

## [0.2.1] - 2026-12-13

- Update the pinned GitHub Actions `astral-sh/setup-uv` revision from 10.4.0 to 10.4.2 and refresh
  the reviewed workflow hash.
- Historical tag retains Python/dbt metadata 0.2.0; this retrospective entry does not alter the tag
  or assert historical validation.  See the [v0.2.1 release record].

## [0.2.0] - 2026-12-12

- Align Markdown overviews, reference-link names/order and documentation ownership with Popo.
- Link agent and contribution templates to canonical contributor, support and testing guides.
- Add reusable architecture, workflow, support, validation and release-record guides.
- Correct stale replay, shared SQL ownership and readiness dependency guidance.
- Document verified public reporting/protections, the tooling snapshot and rollback procedures.
- Correct GitHub TOC anchor validation with an immutable Popo fix while retaining missing-anchor
  rejection, read-only checks and reviewed documentation hashes.
- Add checksum-verified, source-preserving offline replay and legacy audit export.
- Expose stage/replay CLI commands, raw-only recovery and portable manifests.
- Serialize warehouse operations across CLI and schedulers with bounded waits.
- Stage immutable snapshots and publish raw/dbt under one reentrant writer lock.
- Consume the shared dbt package at a reviewed commit with verified source bytes.
- Source public demo-dbt-travel v0.1.5 through a commit-pinned Git dependency.
- Verify dependency locks and installed SQL hashes offline without mutation.
- Keep setup explicit and CI independent of sibling credentials/clones.
- Keep Airflow orchestration separate from the shared SQL package.

## [0.1.6] - 2026-12-09

- Correct stale Make adoption and Popo invocation guidance.
- Distinguish historical integration inspections from current dependency pins.
- Keep all data models, CLI behavior and source semantics unchanged.

## [0.1.5] - 2026-12-09

### Fixed

- Restore DuckDB 2.0.1 compatibility in replay, correction and recovery tests using connection
  execute/fetch instead of the removed relation fetchone API.

### Dependency and CI Hardening

- Adopt the verified Popo v0.24.6 commit and require markdown-it-py >=4.3.0,<5.
- Pin the pre-commit hook revision and CI uv version explicitly.
- Validate dependency origins and artifact hashes before installation and in ordinary quality gates,
  with negative and legitimate-control regressions.
- Audit every locked registry version in an isolated, locked tool environment; retain advisory
  reports and fail on findings or lookup errors.
- Keep shared policy, tests and dependency documentation aligned across demos.

### Release Preparation

- Align Python distribution metadata, the local project lock entry and dbt project metadata at
  0.1.5; previous tagged metadata still reported 0.1.0/1.0.0.
- Add a review-only release record and the GitFlow release integration procedure.
- Preserve CLI commands, warehouse/data contracts, models and risk interpretation.

This entry describes a prepared candidate, not an existing tag or publication.  See
[release preparation].

## 0.1.4 and Earlier

These notes were already present in the v0.1.4 tag.  They are retained as the historical baseline
and are not newly introduced by 0.1.5.  See the [historical tag records][reading guide] for
version-specific scope and original tag/metadata evidence in the [release notes archive].

- Reject stale locks and keep validation commands free of environment syncing.
- Serialize checks before smoke, honor alternate hook environments, and parse Markdown headings
  without interpreting link destinations as title text.
- Align Make architecture, target help and per-target PHONY declarations with Popo.
- Validate source shapes, CLI failures, ordinary Git hooks and heading case.
- Separate unit/integration tests and record public-release blockers.
- Standardize Markdown headings on Title Case across repository documentation.
- Add an MIT license and public contributor/security documentation.
- Document GitFlow review routing and source-checkout support boundaries.
- Refresh hosted CI evidence without changing historical local test records.
- Add pinned local guardrails and typed NumPy ingestion contracts.
- Enforce offline CI, dependency updates and shared contract drift checks.

[release notes archive]: docs/releases/README.md
[reading guide]: docs/releases/README.md#reading-the-records
[release preparation]: docs/releases/v0.1.5.md
[v0.2.1 release record]: docs/releases/v0.2.1.md
[v0.2.2 release record]: docs/releases/v0.2.2.md
