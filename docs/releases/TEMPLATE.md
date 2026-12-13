<!--
TEMPLATE.md
demo-airflow-dbt/docs/releases

Copyright © 2026 Dagitali LLC. All rights reserved.

Release Record Template.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Release Record Template

Copy this structure to `vMAJOR.MINOR.PATCH.md` after agreeing the candidate scope.  Replace all
placeholders and record only verified facts.  Use an explicit preparation date/status for an
untagged candidate; final-form prose does not create a tag or publication.  Follow the
[release policy] for review and authorization.

- [Highlights](#highlights)
- [Change Scope](#change-scope)
- [Compatibility and Configuration](#compatibility-and-configuration)
  - [Breaking Changes](#breaking-changes)
  - [Deprecations](#deprecations)
- [Support Boundary](#support-boundary)
- [Validation](#validation)
- [Deployment and Rollback](#deployment-and-rollback)
- [Known Limitations and Follow-Up](#known-limitations-and-follow-up)

## Highlights

Describe the user-visible outcome and candidate version, date and status.

## Change Scope

Summarize reviewed changes; link the changelog and relevant design/operating guides.

## Compatibility and Configuration

Describe dependency, shared SQL, schema, configuration and upgrade effects.

### Breaking Changes

Identify confirmed breaks and migration steps; distinguish no recorded change from tested
compatibility.

### Deprecations

Record deprecations and replacements, or explicitly state none were introduced after scope review.

## Support Boundary

State supported execution layout and platform boundaries without inheriting upstream promises.

## Validation

Record revision, date, commands and completed local/hosted outcomes.  Identify pending checks and
link evidence.  Follow the [evidence boundaries]; do not reuse results from another revision or
imply advisory results are permanent.

## Deployment and Rollback

Explain explicit setup and recovery effects.  Preserve raw archives and warehouses; assess schema
compatibility before reverting code.  Note that raw and dbt transactions are separate.  Merging,
tagging and publication remain separately authorized operations.

## Known Limitations and Follow-Up

Record material limits and reviewed follow-up work without promising unimplemented features.

[release policy]: ../../CONTRIBUTING.md#release-policy
[evidence boundaries]: README.md#evidence-boundaries
