# Development and validation

Read [project policy](../PROJECT.md) and the selected finite
[ROADMAP item](../.planning/ROADMAP.md). ROADMAP owns live work and its validation,
review and continuation; STATE retains dated observations. Method adoption and
update checks are documented in PROJECT.md alongside the existing gates below.
Local integration requires passing checks and separate review of the candidate;
it does not establish release, deployment or independent-reader acceptance.

Current executable surfaces: offline project verification and the private host
[source-store fixture](contracts/LOCAL-STORE.md). Python 3.10+ and
POSIX sh and ShellCheck 0.11.0 (tested) are development dependencies, not proposed package-manager runtime needs.
From the checkout run `sh tests/check.sh` (five-minute total operator budget).
The checker runs pinned reference checks with per-process 60-second timeouts,
runs `python3 tests/test_source_store.py` (host object admission/read, fault and
interruption cases), validates source-review snapshot hashes, approval receipt contents and local first-party
Markdown file destinations, and checks coverage document references. It does not
validate remote links, anchors, prose, deployed CI or runtime security. The separate manual gate below requires mandoc. No Mermaid artifact exists.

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

## Host manual checks

The canonical [source-store(1)](man/man1/source-store.1) source uses mdoc and describes
host fixture 0.1.0. From the checkout, with mandoc available, run:

```sh
mandoc -T lint -W warning docs/man/man1/source-store.1
mandoc -T ascii -O width=80 docs/man/man1/source-store.1
mandoc -T ascii -O width=60 docs/man/man1/source-store.1
mandoc -T html docs/man/man1/source-store.1
man -M "$PWD/docs/man" 1 source-store
```

Inspect ordinary/narrow output, synopsis, escaping, examples and HTML headings.
For retained evidence and the explicitly selected example, run
`python3 docs/evidence/source-store-manual/run-validation.py`.
This requires mandoc, man, cmp and mktemp in addition to ordinary check tools;
missing tools fail and nothing is installed automatically. Each run retains its
own evidence and private example root. The ordinary project gate stays separate
from this renderer-dependent check; run both when the manual changes.
Host section lookup uses the checkout's man1 layout. No target package or install
prefix is changed. Packaged Aether lookup, cross-references and independent reader
review remain release work. See [manual evidence](evidence/source-store-manual/RESULTS.md).

## Coverage and extended validation

[Host testing policy](TESTING.md) defines case mapping, stages, evidence freshness,
triage and bounded workloads. Run `python3 tests/check_coverage.py` with ordinary
checks; after store/concurrency changes also run
`python3 tests/test_source_store_extended.py` under a 120-second operator deadline.
The [coverage evidence runner](evidence/coverage/run-validation.py) retains attempts
and supplies that watchdog. No daily service or dependency installation is implied.

Research-only desktop catalog: edit `docs/research/desktop-poc.json`, regenerate
with `python3 docs/research/render-desktop-matrix.py`, then run the same command
with `--check` and `sh tests/check.sh`. This processes inert JSON and reference
hashes only. It does not invoke donor recipes, fetch archives or authorize builds.


## Proportionate design review

The [locally pinned simplicity extension](STANDARDS.md) applies to first-party
code, tooling and process changes. Use the three questions in
[CONTRIBUTING](../CONTRIBUTING.md) within the existing change description; the
[upstream outline](vendor/standards-review/drafts/coding-v0.2.0/templates/design-review.md)
is a prompt, not another required artifact. Reuse existing checks and evidence when
they answer the question. Preserve failed attempts and required input/authority
checks; do not add a runner per documentation change or replace vetted dependencies
with homemade crypto/parsers to lower a dependency count. Record exceptions to SHOULD
requirements with scoped reasons. Existing small-fix and test commands remain unchanged.

## Package draft static checks

The ordinary gate discovers up to 64 phase drafts at packages/*/*/*/phases.sh.in,
requires a nonempty set and uses sh -n plus ShellCheck in sh mode. Neither command
executes recipes. Do not invoke Make, including -n, to inspect package data.
The [v1 contract](contracts/PACKAGE-TREE.md) and [authoring guide](../packages/README.md)
state the missing adapter variables, extraction/native oracle and promotion gates.
Source.kv files use the existing owner checksum shape, not a new source-authenticator.
No real-source configure/build/test/stage command has been executed for these drafts. Once execution
is authorized, owner-matched positive/denial/partial-effect/native witnesses become
required; syntax success cannot substitute for those tests.

The ordinary gate separately runs `python3 tests/test_package_drafts.py` (60-second
suite budget, ten-second child deadlines). It executes first-party phase drafts
with a recording program replacing build/configure tools and synthetic payloads in
private temporary roots. Successful roots are removed; unexpected failure roots,
commands, explicit fixture environment and outputs are retained. Child timeout
kills/reaps the owned process group. Required tools are Python, POSIX sh, cp, mkdir,
chmod, awk, mv, grep, sed and cut. Missing tools fail. This is intentional synthetic execution, not metadata
inspection or upstream compilation. Direct recipe invocation with real sources stays
gated; no owner/SDK/native acceptance follows from host test results.

The [GNU Make draft](../packages/base/make/4.4.1/README.md) uses the
same recording tools to check the shell bootstrap, flags and payload.
The separate [C link check](../packages/BUILD-TOOLS.md#first-c-build)
requires pinned host tools and stays outside the ordinary gate.

The [Toybox development draft](../packages/base/toybox-dev/0.8.14/README.md)
checks the selected configuration, dispatch table and private stage. Host
grep, sed and cut provide expected bytes for Make and manifest examples.
The optional [offline replay](evidence/dev-tools/replay.py.txt) needs the
retained archive, generated header fixtures and matching host Clang.

The [standalone wc draft](../packages/base/wc/0.8.14/README.md) also
checks its generated configuration and preprocessor result. The ordinary
suite records synthetic tool calls only. A separate [reference replay](evidence/wc/observations.json)
used retained headers in private scratch without running upstream generators.
It requires the recorded local inputs and a fresh work directory.

## Dash research preparation

`python3 tools/prepare_dash.py --help` describes the fixed-source host intake. The
[contract](contracts/DASH-INTAKE.md) names its bounds, research-only output, failures
and source-trust/SDK gates. The ordinary gate runs tests/test_dash_intake.py using
inert synthetic archives; no sibling/archive download or package-code execution.
The actual pinned archive round trip is separately retained in dash-intake evidence.
No source-store API, native recipe extract/test gate or published pin is changed.

## Toybox research preparation

Use [private source inspection](../packages/base/wc/0.8.14/README.md#private-source-inspection)
for the standalone wc candidate. Both entry points use
[research_intake.py](../tools/research_intake.py) with a fixed profile.
The ordinary gate runs `python3 tests/test_toybox_intake.py` within 60 seconds.
Only inert synthetic bytes enter these tests. The real archive comparison
and [dash receipt regression](evidence/wc-intake/dash.json) are separate.

## Native import source preparation

Follow the [offline procedure](../packages/README.md#prepare-the-native-import-sources).
The ordinary gate runs `python3 tests/test_import_sources.py` (60 seconds).
It exercises the five local records and synthetic file copies. The
[separate host observation](evidence/import-sources/observations.json) used
real offline inputs, an inspected frozen pkg-mgr verifier and isolated GnuPG
keyrings. It adds no sibling, archive or GnuPG dependency to ordinary checks.
When pins change, review the whole records and upstream notices against the
selected system revision before changing the exact record hashes. Refresh
the real byte comparison, signature observations and consumer controls.
