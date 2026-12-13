<!--
SECURITY.md
demo-airflow-dbt

Copyright © 2026 Dagitali LLC. All rights reserved.

Security.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Security

This public educational source-checkout demo has no production security SLA. Use private reporting
for vulnerabilities; keep credentials, personal records and sensitive reproduction details out of
public issues, discussions and pull requests.

- [Reporting Vulnerabilities](#reporting-vulnerabilities)
- [Maintainer Responsibilities](#maintainer-responsibilities)
- [Support Boundary](#support-boundary)

## Reporting Vulnerabilities

Use [Report a vulnerability] to submit a private report through this repository's GitHub security
advisories. Private vulnerability reporting is enabled. Include the affected version or revision,
impact, reproduction with synthetic inputs and any known mitigation. Inspect attachments and logs
for secrets before sharing them.

If the form is unavailable, establish a private channel with a repository maintainer before
sharing sensitive details. A public profile is not a private inbox; no reporting email is implied.

## Maintainer Responsibilities

Repository administrators and security managers are responsible for reviewing private reports,
coordinating remediation and verifying their own notification delivery. Follow GitHub's
[reporting configuration] guidance for repository watching and account notification preferences.
Enabling reporting does not establish that a person has read a report or that email delivery works.

## Support Boundary

This policy does not promise a response deadline, backport window or supported-security-release
matrix. Pinned origins, hashes and advisory checks provide evidence rather than a security
certification. See the [release policy] for validation and separately authorized release actions.

[release policy]: docs/PUBLICATION.md
[reporting configuration]: https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository
[Report a vulnerability]: https://github.com/Dagitali/demo-airflow-dbt/security/advisories/new
