# Host validation and evidence policy

SPDX-License-Identifier: BSD-2-Clause

Owner: Aether-origins maintainer. Scope: experimental host source-store 0.1.0 and
optional Python-TUF probe and synthetic package-draft phase controls. The [requirement inventory](test-coverage.json) maps all
current store/TUF/extended test IDs to requirements, oracles, forbidden effects,
layer, stage and gaps. Every case is mapped, but that does not mean every contract
branch is tested. `characterization-gap` is a passing observation of an unmet desired
property, especially stale-cache rollback; it never grants release eligibility.

## Required stages and freshness

| Stage | Commands and scope | Budget / freshness |
| --- | --- | --- |
| Local and before merge | `sh tests/check.sh`; `python3 tests/check_coverage.py` | 300 s total; exact affected input revision before each merge |
| OR-05 changes | `work/tuf-venv/bin/python tests/test_tuf_fixture.py` | 120 s; exact helper, fixture, dependency and plan bytes |
| Manual changes | `python3 docs/evidence/source-store-manual/run-validation.py` | 300 s operator budget; exact manual and example inputs |
| Extended local | `python3 tests/test_source_store_extended.py` | 120 s; fixed seed 20260906 and retained corpus; run after store/concurrency changes |
| Scheduled intent | Same bounded extended workload daily while actively changing the store; weekly rerun all affected host suites and matrix | Before a candidate, extended results at most 24 h old and matrix at most 7 days old, with identical relevant inputs |
| Release | Owner-agreed full target, dependency, recovery, manual and source-closure plan | Blocked pending actual inputs/owners; host evidence cannot replace it |

These are local evidence-age ceilings, not uptime or security guarantees. No scheduler,
CI service or automation has been activated. The maintainer must arrange the schedule;
a missed required run is not-run and blocks the corresponding release claim.
Changes to runtime, Python/shell, dependencies, platform, plan or fixture invalidate
affected results immediately regardless of age. Documentation-only changes need
link/inventory/manual checks; retain exact prior runtime evidence with an impact note.

## Bounded workloads and triage

The extended suite uses 32 payloads up to 64 KiB, 17 fixed invalid identity cases,
and 12 rounds of four cooperating writers. It compares full independent expected
bytes, object identities and scratch contents, not timing guesses. This is finite
property/corpus/stress coverage, not a sustained soak or exhaustive fuzz campaign.
No general source parser, upstream package execution, daemon or native lifecycle
implementation is qualified here. Synthetic phase controls separately exercise only
first-party recipe wiring with recording tools and private test payloads.
A longer workload and performance thresholds require the selected pilot's CPU/RAM,
storage and latency needs; do not invent release thresholds from this laptop.

Children have 10-second deadlines. The evidence runner supplies a 120-second outer
watchdog and terminates/reaps its owned process group on timeout. Successful extended
roots are removed by their owner; failures retain their root path. There is no broad
cleanup. The operator must budget the disposable filesystem; expected ordinary
payload/scratch limits do not impose an OS quota on a faulty implementation.

Record pass, fail, skipped, not-run, timeout and infra-error separately. Missing tools,
zero tests, discovery drift or wrong diagnostic categories fail the gate. The first
failed attempt stays in evidence. Classify product versus harness/tool failure,
record exact bytes/seed and reproduction, then make a fresh attempt after the fix.
Retries are diagnostic; intermittent required failures block until understood.
The maintainer owns triage; no exception or independent review is created here.
Authority bypass, unexplained data loss, effects outside owned roots and unauthenticated
release inputs block the relevant claim. Track open owner gates in
[GitHub Issues](https://github.com/gonz0w/Aether-origins/issues) and keep inventory gaps explicit.

Retain all attempts and public synthetic fixture records through any eventual release
support/investigation period (not yet defined). Until a reviewed retention policy
exists, do not delete committed evidence. Never serialize private signing keys.
Track discovery counts, duration, interpreter/shell/platform, open gaps and failures;
new baselines require explanation, not deletion of an old regression.

## Host compatibility

Python 3.10+ remains the intended source-store floor, not a tested matrix claim.
Available 3.13 and 3.14 interpreters and sh/dash/bash-as-sh are exercised through
private PATH shims; Python 3.9 is outside the declared floor. Missing 3.10–3.12,
Linux and native targets remain unqualified. The optional TUF wheel closure is
macOS arm64/Python 3.14-specific; it is never reused on another interpreter by
silently resolving dependencies. See [retained results](evidence/coverage/RESULTS.md).
