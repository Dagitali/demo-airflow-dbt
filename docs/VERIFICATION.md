<!--
VERIFICATION.md
demo-airflow-dbt/docs

Copyright © 2026 Dagitali LLC. All rights reserved.

Verification History.

Maintainer Notes
- Keep every result tied to its dated revision and execution environment.
- Put maintained validation procedures in TESTING.md rather than historical snapshots.
-->

# Verification History

These dated snapshots preserve evidence for particular revisions.  They do not establish the current
checkout’s test counts, dependency baseline or hosted settings.  Use the [testing guide] for
maintained validation procedures.

- [Release 0.2.2 Validation — 2026-12-13](#release-022-validation--2026-12-13)
- [Dependency Policy Snapshot — 2026-12-13](#dependency-policy-snapshot--2026-12-13)
  - [Recorded Tooling Baseline](#recorded-tooling-baseline)
  - [Recorded Release Decision](#recorded-release-decision)
  - [Recorded Compatibility Context](#recorded-compatibility-context)
  - [Recorded Shared SQL Baseline](#recorded-shared-sql-baseline)
- [Release Readiness Finalization — 2026-12-12](#release-readiness-finalization--2026-12-12)
- [Release 0.2.0 Verification](#release-020-verification)
- [Shared dbt Git Package Verification](#shared-dbt-git-package-verification)
- [Historical Execution Snapshots](#historical-execution-snapshots)
- [Resolved Versions](#resolved-versions)
- [Limits of This Verification](#limits-of-this-verification)
- [Subsequent Hosted Verification](#subsequent-hosted-verification)
- [Public-Readiness PR Validation — 2026-12-02](#public-readiness-pr-validation--2026-12-02)
- [Popo Make Architecture Validation — 2026-12-02](#popo-make-architecture-validation--2026-12-02)
- [Validation Consistency Pass — 2026-12-03](#validation-consistency-pass--2026-12-03)
- [CI and Dependency Repair — 2026-12-09](#ci-and-dependency-repair--2026-12-09)
- [Shared dbt, Locking and Replay — 2026-12-09](#shared-dbt-locking-and-replay--2026-12-09)

## Release 0.2.2 Validation — 2026-12-13

Recorded December 13, 2026 (America/New_York); process logs use UTC.  Validation used
`release/0.2.2` baseline `db40520b0b220cc7e9a4181f92350de553fe474c` plus the final
release-documentation edits.  The disposable bootstrap snapshot was
`febc31c8e45e0bf0fa17959235810c11cf3c56bb`; its local test commits did not change this repository's
branch, HEAD or index.

Environment: Darwin 27.2.0 (arm64), Python 3.13.15, Airflow 3.4.0, dbt-core 1.12.7, dbt-duckdb
1.11.1, DuckDB 2.0.1.

- `make install`: locked setup, approved origins/hashes, external dbt package verification and
  installed dependency compatibility passed.
- `make check-pre-push`: complete offline quality gate and all 107 tests passed.  The actual Airflow
  fixture DAG completed extraction and transformation successfully.
- `scripts/check_bootstrap.py` against the prepared snapshot: anonymous immutable Popo source
  verification, 107 tests in each default/alternate environment, all-file hooks and actual Git
  commits with minimal GUI-style PATH passed.  Validation preserved metadata and lockfile bytes.
- The strict isolated advisory audit checked all 195 locked registry entries and found zero known
  vulnerabilities at execution time; no advisories were ignored.  Local/Git source verification
  remains separate from registry lookup.
- Installed/Python/editable-lock/consumer-dbt metadata agree on 0.2.2.  Third-party pins and shared
  SQL selection are unchanged.  Release-record coverage and release-changelog checks passed.
- After recording outcomes, local Markdown links/anchors, Title Case headings, configured Popo
  guardrails, contract hashes and offline lock verification passed; `git diff --check` passed.

Local Make commands placed the selected `.venv/bin` on the caller's PATH.  Final edits after the
snapshot record these outcomes and were checked as documentation.  Source code and dependency
selections did not change.  No live API run, new hosted CI result, remote tag verification or GitHub
publication is asserted by these results.

## Dependency Policy Snapshot — 2026-12-13

Retrospective documentation snapshot recorded on December 13, 2026.  The dependency policy at
revision `6010abe9bf54b03e0ae08899555c04d9b612082a` contained the text below.  It preserves the
earlier v0.2.0 and December 12 review context; this entry is not a new upstream-status lookup, test
run, advisory audit or release approval.  Use the [dependency policy] and committed metadata for
current procedures and selected versions.

### Recorded Tooling Baseline

Popo uses the immutable Markdown-anchor fix from [Popo PR #18] at commit
`5c6af66b0c02bba310f004cae5016c9478702037`, based on v0.24.6.  This review commit preserves GitHub
heading separators; review the upstream fix before release integration.  The adopted Make includes
retain their original released provenance in `.make/upstream.json`. markdown-it-py requires
>=4.3.0,<5.  Runtime and development packages, including the isolated pip-audit 2.10.1 tool group,
resolve through uv.lock.  Registry artifacts carry SHA-256 hashes.  The pre-commit-hooks v6.0.0
revision is pinned to its full commit; CI pins remote actions and uv 0.13.13 explicitly.

### Recorded Release Decision

Version 0.2.0 retains the declared immutable Popo commit rather than downgrading to a tag without
the anchor correction.  As checked on 2026-12-12, upstream PR #18 remains open and v0.24.6 is the
latest tag.  This is a tested development-tool snapshot, not a released Popo version or an upstream
approval.  Its use is part of this candidate's release review; no upstream merge or publication is
performed by this repository.

Registry auditing excludes the Git snapshot as described below.  Consumer tests, upstream test
evidence and immutable origin checks support the decision but do not establish a security
certification.  Prefer a released version containing the fix for a subsequent reviewed update;
change Python metadata and uv.lock explicitly and rerun the complete gate and bootstrap then.

### Recorded Compatibility Context

DuckDB 2 removed fetchone from relations.  Tests and smoke queries now use the connection
execute/fetch API, preserving the same row-count, replay, correction and recovery assertions.  Do
not downgrade the lock or weaken tests to hide an incompatible upgrade.  Run `make check-pre-push`
and fresh-clone bootstrap after dependency changes; review lock diffs and current audit results
before release.

### Recorded Shared SQL Baseline

The shared SQL package is a separate immutable Git dependency on public demo-dbt-travel v0.1.5.  The
committed dbt lockfile and reviewed per-file SHA-256 hashes are verified offline.  Explicit setup
resolves the Git package; ordinary checks reject metadata or installed-source drift without fetching
or writing.  See [shared dbt setup] for the intentional update procedure.

## Release Readiness Finalization — 2026-12-12

The starting release revision `2afa57bc4aadb95441710a4678b092023300039b` is clean and synchronized
with GitHub. Python metadata, the local lock entry and the dbt wrapper agree on 0.2.0, and every
committed shared-contract hash matches its recorded bytes. The five hosted checks for that exact
revision passed: [release branch CI], [release PR CI] and [release dependency audit]. The local
pre-push gate, including 106 tests and the actual Airflow fixture DAG, also passed for that revision.

GitHub reports this repository as public. With explicit maintainer authorization, private
vulnerability reporting was enabled and the committed branch-protection proposal was applied to
main and develop. Subsequent API reads verified reporting enabled and both branches protected,
with strict local-pipeline/bootstrap checks, PRs, conversation resolution and admin enforcement;
force pushes and deletion are disabled. The proposal requires zero formal approvals under the
sole-maintainer policy. This is not an automatic-merge authorization or an independent PR approval.
No test advisory was submitted; notification delivery and human monitoring were not measured.

The final documentation pass moves the shipped documentation changes into the 0.2.0 changelog,
corrects obsolete private-repository assumptions, adds compatibility and rollback guidance, and
records the intentional immutable Popo tooling snapshot. Upstream PR #18 remains open and no newer
released tag containing its fix was available at this observation. Python/SQL behavior, dependency
pins, Make includes and runtime hashes remain unchanged. Unlike the initial preparation snapshot
below, the accumulated Airflow-only documentation and related hashes now differ from sibling
consumers; full cross-consumer parity still reports those intentional differences.

These observations precede the final documentation commit. Validation for its eventual head is
tracked in [release review]; do not assign the baseline results above to an untested later commit.
PR review, an authorized main integration, successful main checks and separately authorized tagging
or publication remain release operations. No PR was merged and no tag, release or visibility change
was made in this finalization. Earlier dated snapshots below retain their original evidence limits.

## Release 0.2.0 Verification

On 2026-12-12, release/0.2.0 was prepared from reviewed develop commit
`82c4c087a70c93c0c23b91b59f262be7e9a3b81a` with final release wording.  Python, local lock metadata
and the consumer dbt project already report 0.2.0; no dependency versions, runtime code or shared
SQL pins changed in this pass.

`make install` and `make check-pre-push` passed in an isolated Python 3.13.15 environment: 106
tests, Ruff lint/format, strict core types, Popo/NumPy contracts, Markdown headings/links,
lock/source checks, local parity and the real Airflow fixture DAG.  The standalone locked audit
checked all 195 registry pins and found no known vulnerabilities.  Fresh-clone/default/alternate
hook results and hosted release checks are recorded in the associated release PR.

The temporary validation environment was selected with VENV_DIR; a macOS hidden flag on the first
environment's editable-path file was an environment issue, not a source change.  The successful
environment used copied package files outside Documents.  Reproduction uses the documented explicit
setup before validation.

Shared package pins, models, fixtures and runtime/tooling contracts match the two sibling demos.
Only the Airflow release index and its reviewed manifest hash now differ because this pass finalizes
Airflow alone.  Full sibling-manifest comparison will report that intentional documentation
difference until their release indexes are finalized; no guardrail or runtime contract was relaxed.

This execution record and final-form release notes do not create a Git tag, GitHub release or
deployed artifact.  Earlier snapshots below remain historical.

## Shared dbt Git Package Verification

On 2026-12-11, all three consumers passed their offline quality gates and actual fixture smoke
pipelines against public demo-dbt-travel v0.1.5 at commit
`e8aaaa1b13e1b6f54c65e890a96c2577401cd3a2`.

| Feature Stage | Airflow Tests | Dagster Tests | ETLPlus Tests |
| --- | --- | --- | --- |
| Shared Package Integration | 84 | 84 | 90 |
| Writer Locking | 88 | 88 | 94 |
| Archive Replay | 106 | 106 | 112 |

Anonymous Git installation succeeded with credentials disabled.  The extraction stage also passed
default and alternate clean-clone environments, full gates, all-file hooks, ordinary commits and
metadata/lock immutability checks.  All consumers use identical package declarations, locks and
reviewed source hashes.  Regressions cover pin/lock drift, altered source, symlinks, unexpected
macros, ignore files, incremental corrections/deletions, writer locking and replay.

These are local execution results.  Hosted CI and dependency audit results belong to each feature PR
and must be reviewed separately before integration or release.  Earlier snapshots below describe
their execution date, including the old bundle transport; current setup and ownership are in
[shared dbt setup].


## Historical Execution Snapshots

This file contains dated execution snapshots.  Earlier test counts and branch references are
historical; use [publication policy][release policy] for current commands and review routing.


Executed on macOS Apple Silicon with Python 3.13.15.  Each project has its own virtual environment
and `uv.lock`; `uv sync --frozen` passed.

| Check | Result |
| --- | --- |
| Ruff | All checks passed |
| pytest | 5 passed, including real dbt builds |
| dbt live build | 3 models + 13 data tests passed (16 total nodes) |
| Real orchestrator fixture smoke | Passed |
| Documented `make backfill` | Both 2026-11-28 and 2026-11-29 passed, 16 nodes each |
| Popo Python policy | PASS using sibling Popo in Python 3.13 |
| Common source and dbt parity | Identical ingestion, tests and SQL in both repos |
| Live and fixture output parity | Both warehouse results match across projects |

Live NWS partition 2026-11-30: **268 observations**, three airport-day mart rows.  Two-day synthetic
weather fixture: **24 observations**, six airport-day rows.  Fixtures include null measurements,
high wind and low visibility.  No employee or expense data is fabricated.  `source_mode`
distinguishes synthetic from live data.  Integration tests prove repeated processing, preservation
of another date, late corrections and deleted-observation reconciliation.  Failed station data
preserves the previous raw partition and does not append a successful audit.

Raw JSON snapshots and audit hashes are in `data/raw/` and `raw.ingestion_runs`.  Live warehouse:
`data/live.duckdb`.  Fixture warehouse: `data/travel.duckdb`.  Ignored local logs: `data-test.log`,
`lint-check.log`, `popo-check.log`, `orchestrator-smoke.log`, `live-smoke.log`,
`backfill-smoke.log`.

## Resolved Versions

- dbt-core: 1.12.7
- dbt-duckdb: 1.11.1
- duckdb: 1.5.6
- apache-airflow: 3.4.0
- SQLAlchemy: 2.0.55

Airflow 3.4 changed the legacy DagBag API and dag.test arguments.  The smoke runner loads the
TaskFlow DAG and uses the supported dag.test path, which serializes the configured DAG bundle.  DAG
tasks both reached success.  Explicit CronDataIntervalTimetable avoids reliance on the
installation's cron interval default.  The previous 06:00 interval start determines the UTC day;
ingestion then fetches its complete midnight-to-midnight calendar partition.  SQLAlchemy 2.0.55
matches the official Airflow 3.4 Python 3.13 constraint; the integrated environment is locked and
smoke-tested rather than claiming full conformance to the entire upstream constraints set.  Async
ORM cleanup is awaited so no shutdown connection error remains in the final smoke log.

## Limits of This Verification

The original verification preceded hosted CI; subsequent results are below.  Interactive web servers
and persistent scheduler daemons were not exercised.  Live HTTP access can change; NWS retention
limits historical replay and missing values remain explicit.  No BTS actual-delay ingestion or
FAA/OpenSky integration is implemented.  The model is a weather exposure screening proxy, not a
measured flight delay, prediction, or corporate cost metric.  Single-machine, serialized writers
only.  See SOURCES.md and ARCHITECTURE.md for access probes, source semantics and recovery.

## Subsequent Hosted Verification

The initial GitHub Actions run passed after private repository publication.  Historical local test
evidence above describes the original implementation.  See the repository Actions tab for current
branch results.

## Public-Readiness PR Validation — 2026-12-02

The three stacked review passes add MIT/public docs, local guardrails/contracts, and CI/parity
enforcement.  Final local `uv run make check-pre-push` passed: 8 pytest tests, strict typing of
ingestion and parity modules, Ruff lint and format checks, the configured Popo profile and actual
fixture pipeline smoke.  The smoke passed three dbt models and 13 data tests.  All-file pre-commit
hooks and explicit comparisons against both sibling checkouts passed before push.  These results do
not claim that hosted branch-protection rules were configured.  Review the PR Actions checks for
hosted results; repositories remain private.

## Popo Make Architecture Validation — 2026-12-02

The root now follows Popo's variables/include/project-target layout.  Reusable rules live in
`.make/common.mk`, `.make/python.mk` and `.make/policy.mk`.  Each phony target has its own adjacent
PHONY declaration and help description.  Common/policy files are unchanged copies; Python exposes
three root-configurable commands for frozen uv setup, dependency checking and PATH-safe hook
installation.  Pinned source/adopted hashes and the adaptation are in `.make/upstream.json`.

A fresh clone passed `make install`, the quality gate with 36 tests, and an ordinary commit through
installed hooks.  The actual fixture pipeline passed; Dagster was explicitly checked without uv run
after aligning subprocess PATH with the managed environment.  Focused Make tests cover help
discovery, default read-only checks, date overrides, setup lock usage, rejected unsafe environments,
adjacent PHONY declarations and failure propagation.  Shared Make includes and manifests match
across all three demos.  Local upstream checks also verified the source bytes against Popo's
recorded Git revision.  CI validates local provenance offline.

## Validation Consistency Pass — 2026-12-03

The candidate passed 53 tests and its real fixture/dbt smoke pipeline.  Fresh-clone bootstrap passed
the full gate in both default and alternate virtual environments, all-file hooks and ordinary
hook-protected commits.  It asserted that uv.lock and pyproject.toml remained unchanged.  Anonymous
Git access verified the exact declared Popo commit rather than assuming a release tag.

Regressions prove stale locks fail without rewrites, parallel Make waits for checks and suppresses
smoke after failure, and hook paths follow the installing environment.  CommonMark tests cover
linked/reference/Setext headings, emphasis, fences, metadata and genuinely lowercase text.
Installed Popo checks accept the valid linked-heading anchor and still reject a nonexistent one.

The Title Case defect was in the demos.  A separate linked-heading anchor defect was also reproduced
and fixed in Popo PR #16.  This candidate pins its exact unreleased commit; approve that upstream
fix before integrating the dependent consumer PRs.  Popo source quality (3,386 tests), distribution
checks (2 tests), focused wheel/sdist console/module checks (20 tests) and lowest-dependency
Markdown checks (126 tests) passed locally.  The unrelated full platform E2E suite was not
completed; no such result is claimed.  See current PR checks for hosted evidence.

Shared SQL/fixtures/Make includes and the corrected validation tooling match across all three
candidates.  No application data source, visibility, repository rules, package publication or PR
integration was changed by this pass.

## CI and Dependency Repair — 2026-12-09

The develop CI failure was reproduced with DuckDB 2.0.1: relation fetchone raises AttributeError,
while connection execute/fetch returns the expected row.  Updated all affected replay/recovery
assertions and the ETLPlus smoke queries to use the connection API, preserving the same assertions
and the current DuckDB lock.

`make check-pre-push` passed 65 tests, lint/format, strict core typing, Popo v0.24.6 policy,
Markdown checks, parity and the actual fixture pipeline smoke.  The source/hash policy rejects
unapproved registries, unexpected local/Git sources, mutable Popo revisions and missing artifact
hashes.  Its regression suite includes legitimate hashed artifacts and alternate tampering cases.
Two additional setup cases prove preflight permits legitimate installation and rejects an unapproved
source before invoking the installer.

pip-audit 2.10.1 found no known vulnerabilities in the before or after registry inventories.  The
final inventory contains 195 unique locked registry versions, including tools and platform variants.
This is an advisory-service snapshot, not proof of absence of vulnerabilities.  Git Popo is checked
as an immutable source separately; no registry advisory clearance is claimed for it.

Fresh-clone/bootstrap and hosted results belong to the associated feature PR; this local record
alone does not establish those results.  The dedicated audit workflow fails on advisory findings or
lookup errors and retains JSON evidence.  No visibility, rule, tag, deployment or release
publication was changed.

## Shared dbt, Locking and Replay — 2026-12-09

The feature sequence follows the pending 0.1.6 documentation PR.  Local `make check-pre-push` passed
95 tests, strict core types, NumPy source policy, lint/format, headings, package integrity, parity
and the actual fixture pipeline.  The fact relation is explicitly verified to remain an incremental
table after package extraction.  Synthetic outputs retain 24 facts and six airport-day rows across
two dates; correction/deletion tests retain their existing assertions.

New regressions cover package commit/digest/path/link tampering, process/thread/ fork exclusion,
timeout and crash release, complete CLI operation ordering, portable replay, missing/corrupt
archives, legacy audits and raw-only recovery.  Real dbt replay preserves another date and completes
the same 13 SQL tests.  No source HTTP client is used during replay.  Locking supports cooperating
local Linux/macOS processes, not distributed or non-cooperating writers.  Checksums verify bytes,
not external authorship of a supplied manifest.

Fresh-clone and hosted results are recorded in the feature PRs.  All changes remain candidates for
review into develop; no merge, tag or publication follows from these local results.  The shared
bundle pins its exact review commit; review the upstream shared-package PR before its consumers.

[release policy]: ../CONTRIBUTING.md#release-policy
[dependency policy]: DEPENDENCIES.md
[shared dbt setup]: SHARED_DBT.md
[testing guide]: TESTING.md
[release branch CI]: https://github.com/Dagitali/demo-airflow-dbt/actions/runs/48989533386
[release dependency audit]: https://github.com/Dagitali/demo-airflow-dbt/actions/runs/48989537296
[release PR CI]: https://github.com/Dagitali/demo-airflow-dbt/actions/runs/48989537322
[release review]: https://github.com/Dagitali/demo-airflow-dbt/pull/20
[Popo PR #18]: https://github.com/Dagitali/popo/pull/18
