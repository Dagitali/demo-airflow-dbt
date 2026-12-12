<!--
READINESS.md
demo-airflow-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Public-Readiness Workflow.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Public-Readiness Workflow

- [Current Validation Contract](#current-validation-contract)
- [Review and Publication](#review-and-publication)
- [Hosted Settings to Confirm](#hosted-settings-to-confirm)
- [Released Tooling Baseline](#released-tooling-baseline)

## Current Validation Contract

Use `make install` for explicit environment setup.  It validates uv.lock against project metadata
with `uv sync --locked`; stale locks fail instead of being silently updated.  Change dependencies
with an explicit `uv lock` and review its diff.  Ordinary Make checks and installed hooks do not
sync environments.

`make check-pre-push` completes `check` successfully before starting the real fixture smoke
pipeline, including when invoked with parallel Make.  Failed checks prevent smoke execution.  CI
runs the same quality components with an explicit policy step; bootstrap separately tests all-file
hooks and ordinary commits.

The Markdown checker parses CommonMark heading tokens, so link destinations, reference definitions
and code blocks are not mistaken for heading words.  Visible lowercase heading text still fails.
Bounded key-value YAML metadata is excluded while preserving source line numbers.

## Review and Publication

Create a verb-oriented feature branch and a PR targeting develop.  Broad readiness changes remain
feature work.  Integrate approved develop changes into main through a separately reviewed release
process.  No document authorizes automatic merging, visibility changes, repository-rule changes,
tags or package publishing.

See [publication policy] for the maintainer checklist and
[dated verification] for execution evidence.  Historical branch names and test
counts describe their dated snapshots, not current routing.

## Hosted Settings to Confirm

The 2026-12-02 audit recorded HTTP 403 for private branch protection and HTTP 404 for private
vulnerability reporting.  These historical results are not a live settings guarantee.  Before
publication, confirm plan support, required checks, review rules, reporting availability and a
monitored private reporting contact.  No such settings are changed by this validation-only feature
pass.

## Released Tooling Baseline

Read [dependency policy] and the committed metadata for the current reviewed
baseline. The declared Popo source may include an immutable review commit after a release;
review that upstream change before integration rather than assuming a version label proves
compatibility. Make-source provenance is independently recorded in `.make/upstream.json`.

[dependency policy]: DEPENDENCIES.md
[publication policy]: PUBLICATION.md
[dated verification]: VERIFICATION.md
