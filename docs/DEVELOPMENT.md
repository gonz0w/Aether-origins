# Development and validation

Current executable surfaces: offline project verification and the private host
[source-store fixture](contracts/LOCAL-STORE.md). Python 3.10+ and
POSIX sh and ShellCheck 0.11.0 (tested) are development dependencies, not proposed package-manager runtime needs.
From the checkout run `sh tests/check.sh` (five-minute total operator budget).
The checker runs pinned reference checks with per-process 60-second timeouts,
runs `python3 tests/test_source_store.py` (host object admission/read, fault and
interruption cases), validates source-review snapshot hashes, approval receipt contents and local first-party
Markdown file destinations, and checks coverage document references. It does not
validate remote links, anchors, prose, deployed CI or runtime security. No manual or
Mermaid artifact exists yet, so renderers are not needed for this scaffold.

Before behavior changes record oracle, forbidden outcomes, affected consumer and
positive/negative tests. Runtime work must add actual fixtures, not a test mirroring
the implementation. Revised shell requires ShellCheck with a recorded tool identity;
missing required tools fail. No auto-install, hidden network or sibling execution.

Update docs/development-inventory.json as commands, formats or workflows change.
Draft status means incomplete review; check success must not promote it to verified.
Retain exact inputs (including dirty-file hashes), command/tool/environment identity,
logs, status and failed attempts in evidence. Budget exhaustion and missing tools
are not semantic rejection. Never fabricate independent review or release approval.

Standards updates require central catalog/registry review, receipt verification and
explicit vendor/pin changes. Never regenerate hashes to hide unexpected drift.
New dependencies require exact origin/version/license, bootstrap/offline/security
impact and an update/removal path. Before release, qualify required host/native
profiles, key recovery, storage failure, documentation and actual independent review.

OR-03 uses the existing Python standard library for descriptor-relative filesystem
operations and SHA-256; it introduces no external dependency or target interpreter
requirement. ShellCheck covers the POSIX shell entry point. Host Python execution
and syntax compilation are recorded; other interpreter/OS versions remain untested.
The fixture tests use owned temporary roots and remove only those roots at teardown.
Injected I/O failures and SIGKILL occur only in tests, not through runtime flags.
Run `python3 docs/evidence/or-03/run-validation.py` to retain a new full attempt,
including dirty-file hashes, tool identities, logs and earlier failures.

Optional TUF host experiment: `work/tuf-venv/bin/python tests/test_tuf_fixture.py`,
after explicit offline provisioning from the [pinned wheel closure](evidence/or-05/RESULTS.md).
The ordinary project gate has no TUF dependency and does not silently skip/install it.
Run this affected suite explicitly on TUF fixture or dependency changes. Missing or
mismatched dependencies fail. No native or production trust behavior is advertised.
