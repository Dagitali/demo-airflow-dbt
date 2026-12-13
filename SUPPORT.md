<!--
SUPPORT.md
demo-airflow-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Support.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Support

This educational demo has no production support SLA.  Use repository issues for reproducible bugs,
feature requests and documentation corrections.  Use the [security policy] for sensitive
vulnerabilities; do not put credentials or private records in issues.

- [Before Reporting](#before-reporting)
- [Useful Reproduction Details](#useful-reproduction-details)

## Before Reporting

Read the [documentation index] and [release archive].  After pulling dependency changes, run
`make install` before validation: a Git pull does not install generated dbt packages.  Check the
[testing guide] for gate selection.

## Useful Reproduction Details

Include the revision, operating system, Python version, selected environment, exact command and
redacted error.  Prefer the committed synthetic fixtures and a temporary warehouse.  Distinguish
local results from hosted CI and live-source availability.  Attach no warehouse files, raw live
responses, credentials or employee/expense records.  The [issue template] provides a starting point;
public issues are visible to everyone. Use the [security policy] for sensitive reports.

[issue template]: .github/ISSUE_TEMPLATE/bug_report.md
[security policy]: SECURITY.md
[documentation index]: docs/README.md
[testing guide]: docs/TESTING.md
[release archive]: docs/releases/README.md
