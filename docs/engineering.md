<!--
engineering.md
demo-airflow-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Shared procedures and project-owned documentation boundaries.

Maintainer Notes
- Link shared sources directly; retain local commands, data contracts, and release evidence.
- Shared examples do not authorize repository or release operations.
-->

# Shared Engineering Guidance

Reusable procedures and blank templates live in the public Dagitali Engineering repository, as in
Popo.  Links target the shared `main` branch; contributors do not need a sibling clone.  The project
retains its executable contracts, commands and completed release records locally.

- [Shared Procedures](#shared-procedures)
- [Retained Local Authority](#retained-local-authority)
- [Updates and Recovery](#updates-and-recovery)
- [Validation](#validation)

## Shared Procedures

| Need | Shared Source | Local Contract |
| --- | --- | --- |
| Select tests and describe compatibility evidence | [Python testing] | [project testing guide] and [test layout] |
| Prepare and close out a release | [release playbook] | [release policy] and [release archive] |
| Draft a blank release record | [release notes template] | [release record requirements] and versioned records |

Use shared procedures as reusable guidance, then apply this project's actual environment, command,
interface and evidence boundaries.  Keep a single maintained procedure rather than copying general
instructions into every guide.  Shared references do not replace local source or tool metadata.

## Retained Local Authority

The [agent instructions] and [contributing] guide own repository behavior and explicit task
authorization.  Architecture, configuration, scheduler integration, source/data interpretation,
warehouse recovery and shared SQL selection remain beside their implementation.  Community-health
files, licensing, test discovery, Make commands and versioned evidence retain their local authority.

This project supports source-checkout execution.  Generic wheel/sdist examples do not add a package
artifact contract.  Shared release guidance does not choose GitFlow branches, require a PR, create
tags, publish a release, configure hosted rules or establish a support SLA.

The local release-record requirements preserve the existing section order and source-checkout
boundaries.  They complement the shared blank template; completed records stay in the
[release archive].  Do not rewrite historical outcomes when updating shared links.

## Updates and Recovery

Shared links follow a moving documentation branch.  Review changes against the owning project
contract before adopting them; an external guide cannot silently change application behavior or
integration authority.  Retain private operator evidence outside public documentation.

If a shared link is unavailable, report the missing source and retain the local contract.  Do not
invent upstream guidance or create competing copies merely to make a link check pass.

## Validation

The three shared sources above were read through GitHub on December 13, 2026, and repository
visibility was confirmed public.  This verifies the inspected content and access at that time, not
the future contents of `main`.

Run `make docs-check` for local destinations, anchors and heading conventions.  Separately review
external availability, reference labels and factual claims; local checks do not validate external
URLs or establish runtime, hosted CI or publication outcomes.

[agent instructions]: ../AGENTS.md
[contributing]: ../CONTRIBUTING.md
[release policy]: ../CONTRIBUTING.md#release-policy
[test layout]: ../tests/README.md
[project testing guide]: TESTING.md
[release playbook]: https://github.com/Dagitali/engineering/blob/main/playbooks/release.md
[release notes template]: https://github.com/Dagitali/engineering/blob/main/templates/releases/python-package.md
[Python testing]: https://github.com/Dagitali/engineering/blob/main/testing/python.md
[release archive]: releases/README.md
[release record requirements]: releases/TEMPLATE.md
