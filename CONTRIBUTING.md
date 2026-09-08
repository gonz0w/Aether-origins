# Contributing

Read [development](docs/DEVELOPMENT.md), [standards](docs/STANDARDS.md), architecture
and current STATE before changes. Original contributions use BSD-2-Clause; preserve
upstream terms. Package recipes never relicense upstream payloads.

Keep scope base-source distribution. Record requirements, oracle, forbidden outcomes
and selected tests before behavior changes. Update the canonical reference and
coverage inventory. Run `sh tests/check.sh` and affected implementation tests.
Review authority, input handling, partial effects and recovery before style.
Independent technical/reader review remains distinct from author checks.


For substantial design changes, include these questions in the existing change/PR
description, alongside the requirement, oracle and review evidence:

1. What is the simpler alternative?
2. Why is it insufficient for this requirement, or why are we choosing it?
3. What complexity can this change remove?

Apply [SE-01–SE-05](docs/vendor/standards-review/drafts/coding-v0.2.0/SIMPLICITY.md).
Name the current requirement; for borrowed ideas, identify the useful mechanism,
Aether need and surrounding machinery deferred. Assess responsibility, control flow,
state/ownership, failure/cleanup and total dependency/operator/maintenance cost where
relevant. “None now” is a valid removal answer with a reason. Preserve correctness,
authority, resource bounds and compatibility. No line-count metric or rewrite quota.
Routine small fixes keep the existing proportionate workflow; no separate review
record is required. Triage concrete existing complexity in ROADMAP by delivery impact
and risk, and assess the next real design change rather than declaring blanket
implementation conformance from this process adoption.
