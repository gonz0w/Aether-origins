# Development and validation

Read [project policy](../PROJECT.md) and the selected finite
[GitHub issue](https://github.com/gonz0w/Aether-origins/issues) and its discussion.
Record validation, review and continuation there. STATE retains dated observations. Method adoption and
update checks are documented in PROJECT.md alongside the existing gates below.
Local integration requires passing checks and separate review of the candidate;
it does not establish release, deployment or independent-reader acceptance.

Host tools include offline project verification, the private
[source-store fixture](contracts/LOCAL-STORE.md) and the
[package preview](../packages/CHOICES.md). Python 3.10+ and
POSIX sh and ShellCheck 0.11.0 (tested) are development dependencies, not proposed package-manager runtime needs.
From the checkout run `sh tests/check.sh` (five-minute total operator budget).
The checker runs pinned reference checks with per-process 60-second timeouts,
runs `python3 tests/test_source_store.py` (host object admission/read, fault and
interruption cases), validates source-review snapshot hashes, approval receipt contents and local first-party
Markdown file destinations, and checks coverage document references.
The link scan includes new Markdown before staging and works without Git.
It skips the private checkout roots `work/`, `distfiles/`, `stage/`, `logs/`,
`secrets/`, `.jj/` and `.tmp/`. A directory such as `docs/work/` stays in scope.
The scan also skips `.git`, `vendor` and `__pycache__` directories at any depth.
Inventory and pinned snapshot checks run separately. The link scan does not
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
Allow 4 GiB of disposable space on a private temporary volume and 120 seconds
for this optional suite. It streams one full 1 GiB synthetic target through
verification and storage. The ordinary project gate has no TUF dependency.
Run this affected suite explicitly on TUF fixture or dependency changes. Missing or
mismatched dependencies fail. No native or production trust behavior is advertised.

## Standalone wc source preflight

Use the [wc preflight](../packages/base/wc/0.8.14/README.md#preflight-the-owner-extraction-inputs)
to compare the fixed recipe inputs and required source members before proposing
an owner extraction. Run `python3 -B tools/prepare_toybox.py --wc-preflight ARCHIVE`
with a physical absolute archive path. The command reads the validated archive
plan and emits deterministic facts, including the WRKDIR/source mapping.
It creates no source directory. Source eligibility and recipe execution keep
their existing gates.

## Offline source inventory

From a stable checkout, run the following command with Python 3.10 or later.
Keep its JSON private. The tool writes only to stdout and reports errors on
stderr. It never fetches archives, contacts advisory services or evaluates recipes.

```sh
python3 -B tools/source_review.py
```

Exit 0 means the report completed. The only decision is `hold`. All 172
records defer authenticity. This report runs no advisory or archive checks.
In `sources`, `partial` means there is some dependency manifest evidence.
`unknown` includes native dependencies that the indexes cannot describe.
Neither means dependency closure. All 172 source records fit the 1 GiB
per-target limit in the [experimental profile](contracts/TUF-TOP-LEVEL-PROFILE.md).
The `above_tuf_limit` count covers only these records. See the
[storage estimate](STORAGE.md#offline-pilot-sizing) for the separate indexes.

The report separates fzf requirements from checksum history and preserves
the cataloged Go toolchain as a separate candidate. For Helix, compare the
requested Rust version from the [inventory notes](../packages/inputs/README.md)
with the cataloged toolchain. Review the alternate gotmpl location and the
unassessed grammar commits. For dash, an HTTP location and a recorded digest
leave source authority open. Use the consumer keys to trace other inputs in
the four [pinned indexes](evidence/catalog-03/observations.json).
The older receipt retains the previously missing Rust LLVM revision.
The current report sets `rust_llvm_uncollected` to null and identifies
the matching source record in `rust_llvm`.

The pilot checks the exact catalog snapshot. It hashes sorted SHA-256 manifest
lines for every `packages/base/NAME/VERSION/source.kv` and checks the existing
receipt and its four index hashes. Limits are 256 records, 4 KiB per record,
32 KiB for the receipt and 1 MiB per index. A local snapshot pin detects drift.
Someone who controls the checkout can change the pins and tool together.

Exit 2 blocks on missing or changed inputs. Investigate against reviewed
history before revising pins and expected cases together. Exit 1 indicates
an operational error. Check permissions and storage. For exit 64, use
`--help`. Discard output after any failure or interruption (Ctrl-C exits 130).
Run `python3 -B tests/test_source_review.py` for the focused host cases.

To verify all top-level originals outside Dash quarantine, use the
[offline store check](evidence/base-originals/RESULTS.md).
To check actual stored bytes for a fixed subset, follow the
[54-archive developer replay](evidence/developer-originals/RESULTS.md).
It runs separately because the originals stay outside Git.

### Installed desktop review

From a stable checkout, run the following command to review the installed
AF_UNIX selection separately. Keep its JSON private.

```sh
python3 -B tools/source_review.py --desktop-installed
```

The [installed ledger](evidence/desktop-installed/aether-desktop-installed.json)
and 15 adjacent records are exact copies from Origins
`aff1bf5b1ed48bfe10bebb0e3bd0cc27c05ba795` on the separate
[desktop branch](https://github.com/gonz0w/Aether-origins/issues/26).
Each `NAME.kv` copies the ledger's `packages/desktop/NAME/VERSION/source.kv`.
The tool checks the complete ledger digest before using any field,
including the launch ABI, order, host tool and file list. In ledger order,
hash each original record, then hash the concatenated lines of lowercase
SHA-256, two spaces, original record path and LF. Require exact directory
membership. No live branch, Git command or upstream package code is needed.

Exit 0 returns `origins-installed-desktop-review-v1` with every decision
on hold. Read the four packages in dependency order. The file list names
four executables and 121 expected notices. Each entry now includes the
expected SHA-256 from the [pkg-mgr receipt](evidence/desktop-payloads/installed.json).
A digest-map match requires exact input coverage and the installed ledger
pin. See the [separate producer comparisons](evidence/desktop-payloads/RESULTS.md)
for local observations, discrepancies and remaining holds.

| Package | Review inputs and unresolved evidence |
| --- | --- |
| xvfb-aether | Check all 15 X.Org and supporting sources. Require the actual adaptations and build receipt for the installed server. |
| aether-desktop | The [paired receipt comparison](evidence/desktop-payloads/RESULTS.md#fvwm-and-fvwmmfl-input-comparison) identifies older process inputs. The [replacement pair](evidence/desktop-payloads/RESULTS.md#paired-rebuild-for-the-replacement-selection) reproduced with the installed adapter and a fixed output layout. Its notices name libX11 1.8.14 and zlib 1.3.2, different from the server selection. |
| fvwm-mfl | The prebuilt module has no separate notice entry. The replacement selection adds the complete cJSON notice through the manager dependency. Keep guest and license review separate. |
| go-command-client | Development only. The [retained client](evidence/desktop-payloads/RESULTS.md#go-client-follow-up-on-the-installed-selection) matched its pin. [Homebrew defaults](evidence/desktop-payloads/RESULTS.md#go-and-cgo-compiler-defaults) reproduced both tool differences. [Production authentication](evidence/desktop-payloads/RESULTS.md#go-bootstrap-authentication) remains open. |

`review_sources` and `review_tools` identify leads. Empty lists leave
dependencies unknown. Compare desktop libmd 1.1.0 with base 1.3.0 and
desktop zlib 1.4 xz with base 1.4 gzip. Never transfer approval between
these inputs. Keep the base zlib review parked. The report checks no
archive or payload bytes, advisory status or license sufficiency. Run the
base inventory separately for the default selection.

On rejection discard output and follow the exit guidance above. Check
the exact snapshot with the desktop owner before changing pins, including
the source names, executable and notice roles, dependencies and ABI.
Never substitute a diskless selection. The
[source admission policy](contracts/SOURCE-CONFIDENCE.md) still applies.

### Visible desktop comparison

Run from a stable checkout and keep the JSON private.

```sh
python3 -B tools/source_review.py --desktop-visible
```

This compares the frozen report above with the [visible selection](../packages/inputs/aether-desktop-installed-visible.json)
and [visible receipt](evidence/desktop-payloads/installed-visible.json)
copied from Aether pkg-mgr's local #246 fixture under its
[BSD license](evidence/desktop-payloads/LICENSE). This is the exact
receipt recorded in [#53](evidence/terminal-53/RESULTS.md). The Aether
recipe revision identifies source inputs only.

The report compares the 15 declared source identities and host compiler,
retained package versions and dependencies, and file ownership, paths,
modes and expected hashes. It also checks the [ABI record](../packages/desktop/visible-abi.json),
terminal build receipt, normalized link map and literal manager arguments.
Of 125 prior inputs, 122 retain their digest. Xvfb, fvwm3 and FvwmMFL
changed. The display service, terminal, manager arguments and cJSON
notice bring the total to 129. Read added and changed as input names.

Exit 0 returns a comparison with six packages on hold. It does not read
installed payloads, authenticate producers or check license sufficiency.
On rejection discard output and reconcile the precise evidence with
the package owner. Keep the frozen report and later selections separate.

## Offline quarantine

The historical [catalog provenance screen](evidence/provenance-screen/RESULTS.md)
covers the original 138 archives. Its private replay checks today's inventory
against that snapshot minus [six retired records](../packages/README.md#retired-sources)
plus the [two toolchain originals](../packages/README.md#full-toolchain-sources)
and [developer dependencies](../packages/README.md#developer-toolchain-dependencies).
Only the current graph links the newly recorded Rust LLVM source.
It verifies archived pins separately and excludes later additions from the screen. All selections remain on hold.

Run `python3 -B tests/test_reconstruction.py` for synthetic archive and
Git tree comparisons. The [c-ares reconstruction](evidence/cares-reconstruction/RESULTS.md)
requires a separate private snapshot and Python 3.14 for its Zstandard
reader. Keep raw comparison reports private. The ordinary gate uses only
the synthetic inputs for this check.

Run `python3 -B tests/test_verify_cpython.py` for CPython fixtures.
The [private verification procedure](evidence/cpython-reconstruction/RESULTS.md#private-replay)
reconstructs the full 3.14.11 tar and keeps the source on hold.
The [CPython attestation replay](evidence/cpython-attestations/RESULTS.md#offline-replay)
checks the release signature against both retained Rekor responses and
distinguishes downstream package records from source provenance.

The [zlib review replay](evidence/zlib-review/RESULTS.md#offline-replay)
checks the [shell comparison](evidence/shell-providers/RESULTS.md) inputs
and pinned zlib evidence in private storage. Dash remains parked. The
ordinary gate requires no private archives. The [zlib follow-up](evidence/zlib-followup/RESULTS.md#offline-replay)
rebuilds the release tar from Git payloads and checks the historical
bin-writer inputs without executing a package. The [build dependency
screen](evidence/build-source/RESULTS.md#offline-replay) checks the
Python release contents and signed Python and LLVM evidence offline.

For [source confidence](contracts/SOURCE-CONFIDENCE.md), run
`python3 -B tests/test_source_confidence.py`. The [Dash assessment](evidence/dash-confidence/RESULTS.md),
[release comparison](evidence/dash-versions/RESULTS.md) and
[0.5.13.6 advisory review](evidence/dash-disposition/RESULTS.md) use separately
retained public records and archives outside the ordinary gate.

The [traditional release assessment](evidence/traditional-sources/RESULTS.md)
replays the active decision from pinned reports without importing new trust.

Use the [quarantine contract](contracts/QUARANTINE.md) to review the private
store boundary, synthetic identity evidence, release differences and failure
recovery. Run `python3 -B tests/test_quarantine.py` for the focused cases.
The ordinary gate uses disposable synthetic inputs and never executes a
package or fetches a key. A completed receipt always holds the candidate.

## Offline advisory evidence

Use [synthetic snapshot checks](contracts/ADVISORY-SNAPSHOTS.md) to review
dated evidence without opening package files or contacting providers.
Run `python3 -B tests/test_advisory_snapshots.py` for the focused cases.
These checks belong to the ordinary gate. Provider coverage and age limits
are test assumptions. No real feed or package is cleared by this command.

## Source coverage and consumers

Use `python3 -B tools/source_coverage.py` for private JSON describing
the pinned sources, dependency records and consumers. The separate
[fictional review exercise](contracts/SOURCE-COVERAGE.md) shows how
coverage gaps affect review decisions. It never matches a real advisory.
Run `python3 -B tests/test_source_coverage.py` for the focused cases.
The existing source inventory shares the same catalog reader.

## Offline version comparison

Use the [version review contract](contracts/VERSION-REVIEW.md) to replay a
fictional supported line and a candidate. Run
`python3 -B tests/test_version_review.py` for disposable examples. Inspect
the report for changes in dependencies, dated coverage and holds. An urgent
proposal still requires human review. Leave the real package pins alone.

## Decision rehearsal

Run `python3 -B tests/test_decision_draft.py` for the
[decision draft](contracts/DECISION-DRAFT.md). These local examples compare
a fixed fictional review with fresh evidence. They never accept decisions
from a client or grant publication rights.

## Withdrawal rehearsal

Run `python3 -B tests/test_withdrawal.py` to trace a fictional recall and
check replacement evidence. Follow the [withdrawal procedure](contracts/WITHDRAWAL.md)
for the exposure window, review sequence and blocked outcomes. No client
or publisher is required.

## Build evidence rehearsal

Run `python3 -B tests/test_build_evidence.py` to compare two sets of
inert files against the same pinned selection. The
[batch plan](contracts/BUILD-EVIDENCE.md) describes the evidence needed
for real execution. The examples never invoke package code.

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

## Offline IDNA tables

Run `python3 -B tests/idn_make_probe.py` from the repository root when
changing the libidn2 or libpsl recipe or its Make assumptions. This separate control
uses the host GNU Make on the system search path (tested with 3.81) and
a temporary first-party Makefile. It reads no package files. The labels
printed by its rules stand in for fetching and generating data.

For libidn2 without flags expect all three labels and the library. Each single
`-o` leaves the other rule active. With both `-o data.c` and
`-o tr46map_data.c`, expect only the library, even with a newer input
and a missing prerequisite. The recipe separately requires all release
inputs. The libpsl control checks a newer list input. Without the guard
expect regeneration and the library. With `-o suffixes_dafsa.h` expect
only the library. The recipe also checks the shipped binary data files.
Before a native trial, pass the absolute path of the selected GNU
Make executable as the optional argument and repeat the control. The ordinary gate checks the recipe's actual arguments with
recording tools. Neither check establishes sandbox isolation.

## Package draft static checks

The offline checker accepts 1 through 128 recipe phase scripts and stops
on the first excess match. Each accepted script still receives path,
shell syntax and ShellCheck checks. The preview catalog has its own
128 KiB byte limit.

Run `python3 -B tests/test_choices.py` for the package flag and overlay
checks in one process. The ordinary gate divides both this suite
and `tests/test_package_drafts.py` into groups of at most six tests.
It distributes sorted names round-robin within each suite and runs up to
four groups concurrently. Keep fixtures private to each test. Output can
interleave, so use the `Passed package tests` lines to check completed groups.
A failed or timed-out group fails the gate. Each process still has 60 seconds
and the full gate has five minutes. Preview is read-only. Separate synthetic
tests check the selected manual and notice payloads. Synthetic Python
module fixtures check the exact source lists, empty type markers, notices,
optional READMEs and input rejection without importing staged code.
They verify that the empty build compatibility initializer survives and
the eight Windows launcher templates stay out of the installer stage.
Check Flit Core’s bundled tomli files in both profiles and verify that
Meson retains its CMake data while omitting the Windows shell helper.
For Setuptools, compare the two module trees with the selected archive
inventory. Preserve paths containing spaces and required empty files.
Check that staging excludes Windows launchers and Python startup hooks.
Synthetic time zone fixtures check exact release markers, separate staging
paths, file modes and selected bytes without running zic or AWK.
Synthetic hardware database fixtures check selected bytes, modes, notices, optional READMEs
and failure handling without invoking device tools. Synthetic encoding
library fixtures check parser reuse, static targets, header selection,
staging and failed tool calls for libtasn1 and libcbor. Synthetic GDBM
and libb2 fixtures check cross configuration, library targets, headers,
notice retention and error handling. Synthetic Parallel
and Zsh completion fixtures check exact staged bytes, modes, notices,
optional docs, inactive paths and failed copies without running the
shipped scripts. The calculator
fixtures check the shipped parser and math inputs, disabled dc shell
escape and both command payloads using synthetic tools. The tmux and libedit
fixtures check target provider bindings, build outputs and optional
manuals without opening a terminal session. The attr and acl
fixtures check restore safeguards, target headers and staged file tools
without operating on live attributes or access lists. The libestr and
libfastjson fixtures check library targets, private build preparation,
headers and notices without running upstream code. The libmd and libbsd tests cover public headers, target library selection and installed
time definitions. The popt and libpipeline tests check the direct library targets, private build inputs
and staged headers. For Nettle, run ChoiceTests.test_nettle_profiles and
ChoiceTests.test_nettle_rejections in tests/test_choices.py. Check the
external GMP limb width, both libraries and static metadata. Use recording
tools only, including for the build-host generator boundary.

For librelp, run ChoiceTests.test_relp_profiles and
ChoiceTests.test_relp_rejections in tests/test_choices.py with the recording
tools. Check both provider versions, TLS macros, the GnuTLS callback and
thread, clock and socket searches. Keep the target link and live transport
outside this fixture. For libgpg-error, use only the synthetic target
lock fixture. Check the build compiler, target preprocessor, cross-mode
header generation and paired header bytes before staging the archive.
For Bash, check patch level zero, build-host tools in both
Makefiles, and the private stage without a sh alias. Keep the generators
synthetic. For Coreutils, check the generated prerequisites,
separate tail and sort targets, stale output rejection and paired manuals.
For logrotate, check the popt probe, explicit archive
order, disabled optional integrations, license payload and paired manuals
with recording tools. Reject changed configuration and stale objects before
Make. Never run the command on host logs. The libpsl and libxslt tests check dependency bindings, the shipped suffix data and the
configured public headers. Unicode tests distinguish the installed iconv.h from its build header and check the
libunistring header tree and target dependency. Arithmetic library
tests check the GMP generator bindings and the required target dependency
prefixes for MPFR and GNU MPC. For libffi and mpdecimal, synthetic tools check the static archive targets, generated
headers and notices in each profile. Development library tests
check the generated libevent, PCRE2 and libxml2 headers, the libuv
header tree and ISC notice, and the SQLite compiler and archiver calls.
For the Rust command drafts, record the frozen offline Cargo command and private
target directory with a fake wrapper. Check the package and binary names,
both documentation profiles, retained notices and rejection of stale or
linked paths. Confirm bat clears asset and naming overrides, even with
docs off. Check eza's nested license files. Verify that hyperfine, procs
and bottom clear their generator overrides and that bottom requests btm
without nightly settings. For dust, simulate completion and manual writes
in the private copy. Check the original bytes and exclude generated files
from both staged profiles. Do not invoke Cargo or run build scripts in these tests.
For fzf, shfmt, direnv, yq, duf and rclone, use a recording wrapper to check the offline environment,
entry points and stage contents. Retain license and dependency notices in
both profiles. Check the storage commands' linker version arguments,
rclone's embedded inputs and both YAML counts. No Go toolchain or
live module cache is used in these tests.
For RHash check the complete object order, version definition on rhash.c,
both public headers and retention of COPYING in lean mode.
HTTP library tests distinguish
the Brotli decoder pair from the encoder and check generated HTTP version
headers against the expected fixture outputs. For ngtcp2, check that the
recorded configuration disables every TLS adapter and that the shipped
version.h cannot substitute for a missing generated header.
For terminal tools they check
the host generator bindings, explicit terminal data selection, target
libtinfo dependency and absence of implicit aliases. For shell utilities they also
check the external regex dependency and GNU which allocator selection.
For data libraries they verify
exact CMake arguments, static archives and headers in both profiles.
For generators they check
host tool bindings, the Bison header rule and lean runtime data.
For build tools they check
pinned arguments, optional manuals, support data and partial stage rejection.
For archive recipes they also check
serial tool arguments, generated headers and static library payloads.
For text and file utilities, source preparation,
compression and checksum drafts they also record compiler or configure and Make
arguments. The fixtures use synthetic files and tools throughout. The
[two-correction comparison](evidence/choices/RESULTS.md) uses private
source copies and a pinned patch tool outside the ordinary gate.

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

The [offline dash checksum replay](evidence/dash-quarantine/RESULTS.md)
compares the exact signed plaintext with the retained archive and records
negative controls. It uses an isolated public keyring. The original archive,
GnuPG and the observed signer remain outside the ordinary test gate.
The [Dash evidence refresh](evidence/dash-refresh/RESULTS.md) checks the full
observed Git tree, keyring certifications and Debian's signed source descriptor.
Its private-input replay always reports a hold on successful comparison.
The [anchor comparison](evidence/dash-anchors/RESULTS.md) checks separately
obtained witness keys and reproduces the stricter verifier's rejection.

## Toybox research preparation

Use [private source inspection](../packages/base/wc/0.8.14/README.md#private-source-inspection)
for the standalone wc candidate. Both entry points use
[research_intake.py](../tools/research_intake.py) with a fixed profile.
The ordinary gate runs `python3 tests/test_toybox_intake.py` within 60 seconds.
Only inert synthetic bytes enter these tests. The real archive comparison
and [dash receipt regression](evidence/wc-intake/dash.json) are separate.

## Offline puff comparison

Use the same checker with [`--bin-writer`](../packages/base/zlib/1.4/README.md#vanilla-bin-writer)
to select the separate hex-to-binary utility.

Run `python3 -B tests/test_puff.py` for the synthetic selection checks.
The [full comparison](../packages/base/zlib/1.4/README.md) requires two
offline archives and an isolated Aether checkout. It reads files only
and stays outside the ordinary gate.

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
