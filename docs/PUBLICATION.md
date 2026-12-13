<!--
PUBLICATION.md
demo-airflow-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Quality gates, GitFlow authorization, and publication safeguards.

Maintainer Notes
- Verify behavior against executable sources before updating this guide.
- Link canonical procedures; retain explicit support and authorization boundaries.
-->

# Publication and CI Policy

- [Quality Gates](#quality-gates)
- [Shared Contracts](#shared-contracts)
- [Environments and Hooks](#environments-and-hooks)
- [Maintainer Checklist](#maintainer-checklist)
- [GitFlow Release Preparation](#gitflow-release-preparation)

## Quality Gates

`make check` runs lint/format validation, strict core typing, repository policy, Markdown
heading/link checks, shared-contract parity and unit/integration tests.  `make check-pre-push` then
runs the actual fixture pipeline.  Its recipe serializes smoke after successful checks under both
ordinary and parallel Make.

CI validates the lockfile with `uv sync --locked` during explicit setup.  Later quality commands use
installed tools directly.  Its dedicated Popo step is followed by the remaining quality components;
it does not repeat the full policy profile.  Bootstrap CI installs fresh default and alternate
environments, verifies all-file hooks and ordinary Git commits, and asserts metadata/lock bytes stay
unchanged.  Dependency downloads and public Git access belong to setup/bootstrap; application tests
and fixture smoke require no live travel/weather API.

## Shared Contracts

Each clone verifies SQL, fixtures, shared validation tooling and Make includes against its committed
manifest.  Independent manifests alone cannot prove synchronization across repositories.  Compare
actual sibling clones before integrating shared changes:

```sh
REFERENCE_PROJECT=/absolute/path/to/reviewed-reference
.venv/bin/python -m travel_demo.parity --reference "$REFERENCE_PROJECT"
```

Intentional shared changes must update the affected implementations and manifests through the
maintainer-authorized review process.  Do not regenerate hashes to suppress unexplained drift.

## Environments and Hooks

Use the canonical [environment and hook instructions].  Select the same environment during setup and
hook installation; validation must use installed tools without implicit synchronization.
[testing guide] explains gate selection.

## Maintainer Checklist

- Review feature and bugfix changes into `develop` before authorizing release integration.
- Confirm license, current default-branch docs and relevant hosted CI results.
- Verify supported branch protections, required checks and review rules.
- Verify private vulnerability reporting and maintainer notification delivery.
- Review tracked content and history for unintended private material.
- Change visibility only after explicit approval; no Make target publishes.

Treat `config/branch-protection.json` as a policy declaration, not proof of live enforcement.
Before integration, inspect the actual branch rules, required checks, review requirements and
administrator bypass behavior.  Confirm that the authorized GitFlow workflow is supported rather
than inferring it from a configuration file or an earlier settings snapshot.

Use the [security policy] for private reporting and notification responsibilities, and
[verification history] for dated observations.  Past results describe their revision and time; they
do not establish the current hosted configuration.

This is a source-checkout demo.  Distribution publishing and automated deployment are intentionally
outside its quality/release contract.

## GitFlow Release Preparation

Create `release/MAJOR.MINOR.PATCH` from the reviewed `develop` baseline only after the maintainer
explicitly authorizes a release candidate.  Preparing documentation or fixing a bug does not imply
that authorization.  Keep release-branch changes limited to approved fixes, version consistency,
final changelog/release notes and evidence.  Features and routine fixes belong on their own branches
into `develop`.  Use the [release archive] and [release notes template] for candidate-specific
scope.

Prepare versioned notes in final release form, with an explicit date, upgrade instructions and
operating boundaries.  This editorial convention does not create a Git tag, GitHub release or
deployed artifact.  Run the full gate, fixture smoke, fresh-clone bootstrap and current dependency
audit against the release revision.

Review and successful CI do not authorize integration, tagging, publication or a visibility change.
Follow the maintainer-authorized GitFlow path: use release PRs when requested, or the configured
local GitFlow finish workflow when explicitly authorized.  Local finishing integrates the reviewed
release into `main` and `develop` and creates its annotated tag; inspect those results before
pushing.  GitHub publication remains a separate action.  Never run finish commands while candidate
review or release authorization is pending.

[environment and hook instructions]: ../CONTRIBUTING.md#locked-validation-and-alternate-environments
[security policy]: ../SECURITY.md
[testing guide]: TESTING.md
[verification history]: VERIFICATION.md
[release archive]: releases/README.md
[release notes template]: releases/TEMPLATE.md
