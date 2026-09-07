# Contribution, support and release policy

RL-01. Label releases research, experimental or supported with exact target/profile
and limitations. Initial Aether remains experimental. A clean checkout must have
pinned setup, offline build after setup, positive test and semantic negative test,
expected outputs, tool/platform versions and a small contributor task with oracle.
Do not label missing host/native coverage passing.

RL-02. Changes describe problem, producer/consumer impact, compatibility, tests and
limits. Security/authority and shared ABI changes require affected-owner review;
record reviewer identity and scope rather than inventing sign-off. Existing
published standard bytes stay immutable. Deprecation names replacement, affected
consumers, migration witness and explicit pin transition; no silent version upgrade.

RL-03. Before public distribution, maintainers must select first-party license(s),
confirm contribution licensing and inventory third-party obligations. This draft
does not apply a license or relicense upstream code. Use SPDX identifiers once
chosen. A permissive/copy-left preference is not a complete license decision.

RL-04. Publish an actual monitored security-reporting channel and who triages it
before claiming security support. Do not invent email addresses, response SLAs,
keys or maintainers. Define private intake, affected versions, coordinated fix,
advisory and disclosure handling. Until configured, release readiness reports
missing-security-contact and does not tell users to submit secrets to public issues.

RL-05. Release evidence binds sources, outputs, dependencies, tests, trust policy,
known defects and recovery instructions. Reproducibility, source authenticity,
confinement and runtime compatibility are separate claims. Publication is an
explicit action after these gates, not implied by writing standards or building.

Acceptance: an independent clean-checkout witness and a narrow contributor task;
license/contact/owner fields contain real reviewed values; no placeholder passes
the release gate. Missing decisions block public distribution, not ongoing local
engineering. A maintainer decision is still required for license and contact.
