<!--
README.md
demo-airflow-dbt/docs/releases

Copyright © 2026 Dagitali LLC. All rights reserved.

Release navigation, historical evidence, and archive maintenance.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Release Notes Archive

Release-aligned records preserve scope, compatibility and evidence for specific revisions.  Use the
[changelog] for concise history, [release policy] for release routing and the
[release notes template] for new records.

- [0.2 Series](#02-series)
- [0.1 Series](#01-series)
- [Initial Scaffold](#initial-scaffold)
- [Reading the Records](#reading-the-records)
  - [Evidence Boundaries](#evidence-boundaries)
  - [Release Operations](#release-operations)
- [Maintaining the Archive](#maintaining-the-archive)

## 0.2 Series

- [v0.2.2] — planned, prepared 2026-12-13: Documentation alignment, restored release history and
  consistent patch-version metadata; untagged candidate on the existing feature branch.
- [v0.2.1] — 2026-12-13: Pinned CI setup action update; retrospective record preserves the original
  metadata discrepancy and historical evidence limits.

- [v0.2.0] — 2026-12-12: Shared dbt ownership, writer locking and verified offline replay;
  final-form release record with upgrade instructions and operating boundaries.  Tagging and GitHub
  publication are separate operations.

## 0.1 Series

- [v0.1.6] — prepared 2026-12-09: Tooling documentation corrections; preparation record.
- [v0.1.5] — prepared 2026-12-09: Compatibility and dependency hardening; preparation record.
- [v0.1.4] — 2026-12-09: Immutable validation, selected hook environments and Markdown repair.
- [v0.1.3] — 2026-12-09: Pinned CI checkout action update.
- [v0.1.2] — 2026-12-09: Pinned CI setup action update.
- [v0.1.1] — 2026-12-09: Public readiness, Make architecture and DuckDB 2 adoption.
- [v0.1.0] — 2026-12-02: Licensing, contributor documentation and shared guardrails.

## Initial Scaffold

- [v0.0.0] — 2026-12-02: Initial tagged travel-weather analytics baseline.

## Reading the Records

### Evidence Boundaries

Records v0.0.0 through v0.1.4 were reconstructed from existing annotated tags and commit diffs.
Each retains the tag timestamp, immutable target, original metadata and evidence limits.  Index
dates use the verified America/New_York tag dates stated in those records; tag timestamps are not
publication dates.  The v0.1.5 and v0.1.6 records retain preparation wording and do not establish
later tag or publication status.  Final-form release prose likewise creates no artifact.
Current-checkout validation is never evidence that an old tag passed the same checks.

### Release Operations

The [release policy] owns validation, integration and publication safeguards.  The shared
[release playbook] provides reusable preparation and closeout steps.  Documentation changes do not
authorize creating a release branch, finishing GitFlow, tagging, publication or hosted settings
changes.  Preserve existing tags; versioned recovery sections describe only the release-specific
effects and rollback considerations.  Current workflow declarations describe intended automation
rather than evidence that a release operation occurred.

## Maintaining the Archive

1. Draft an agreed candidate using the shared [release notes template] and local
   [release record requirements]; reconcile scope with metadata and the changelog.
2. Use the project's main sections in order: Highlights, Change Scope, Compatibility and
   Configuration, Support Boundary, Validation, Deployment and Rollback, and Known Limitations and
   Follow-Up.  Include Breaking Changes and Deprecations under Compatibility and Configuration;
   retain useful version-specific subsections and keep the contents list aligned.  Record actual
   upgrade/recovery boundaries, completed checks and pending work.
3. Add the record here newest first with a verified date and explicit status; do not invent
   evidence.
4. Preserve historical facts.  Correct factual errors with provenance rather than silently importing
   current behavior into old records.
5. Run `make docs-check` and complete the separate gates in the [release policy].

No workflow automatically publishes these records.  Keep any separately authorized published notes
consistent with the reviewed record.  Changes after a prepared candidate belong in `Unreleased`
until the next candidate scope is agreed.

[changelog]: ../../CHANGELOG.md
[release policy]: ../../CONTRIBUTING.md#release-policy
[release record requirements]: TEMPLATE.md
[release playbook]: https://github.com/Dagitali/engineering/blob/main/playbooks/release.md
[release notes template]: https://github.com/Dagitali/engineering/blob/main/templates/releases/python-package.md
[v0.0.0]: v0.0.0.md
[v0.1.0]: v0.1.0.md
[v0.1.1]: v0.1.1.md
[v0.1.2]: v0.1.2.md
[v0.1.3]: v0.1.3.md
[v0.1.4]: v0.1.4.md
[v0.1.5]: v0.1.5.md
[v0.1.6]: v0.1.6.md
[v0.2.0]: v0.2.0.md
[v0.2.1]: v0.2.1.md
[v0.2.2]: v0.2.2.md
