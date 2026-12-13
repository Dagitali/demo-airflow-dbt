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
- [Reviewed Tooling Baseline](#reviewed-tooling-baseline)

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

See [release policy] for the maintainer checklist and [verification history] for execution evidence.
Historical branch names and test counts describe their dated snapshots, not current routing.

## Hosted Settings to Confirm

The repository is public. On 2026-12-12, private vulnerability reporting was enabled and the
committed protection proposal was applied and verified for main and develop. The policy requires
pull requests, up-to-date local-pipeline/bootstrap checks and resolved conversations, including
for administrators. It blocks force pushes and branch deletion. Zero formal approving reviews
are required under the current sole-maintainer policy; this does not authorize automatic merging.

See [verification history] for the dated API observations. Reconfirm hosted settings before a
release; committed JSON alone does not enforce them. Maintainers must review private advisory
reports and configure their own notification delivery as described in the [security policy].
The private-plan restrictions observed on 2026-12-02 remain historical evidence.

## Reviewed Tooling Baseline

Read [dependency policy] and the committed metadata for the current reviewed baseline.  The declared
Popo source may include an immutable review commit after a release; review that upstream change
before integration rather than assuming a version label proves compatibility.  Make-source
provenance is independently recorded in `.make/upstream.json`.

[release policy]: ../CONTRIBUTING.md#release-policy
[security policy]: ../SECURITY.md
[dependency policy]: DEPENDENCIES.md
[verification history]: VERIFICATION.md
