# First source handoff preparation — OR-04

2026-09-06. Draft for owner coordination, not an admitted base package or consumer
acceptance. Original work: SPDX-License-Identifier: BSD-2-Clause.

## Candidate and observed inputs

Userland's BP-01 selects dash 0.5.13.5 for system-shell evaluation. Its current
package inventory explicitly says no utility package has been admitted. The
reference build is x86_64-linux-musl on macOS arm64, not native Aether. Origins
therefore uses the existing archive only to exercise source preservation.

The reviewed source lock identifies SHA-256
`40090101a2a491f13e901d3d48e90414f26634628b9bfff35ff540363c227a7d`.
The local archive is 261,540 bytes, within OR-03's 16 MiB cap. Its trust label is
not-authenticated: HTTP source with matching HTTPS packaging digest; UL-016 open.
No network verification was performed here. These are observations of the pinned
local owner records, not current upstream release recommendations.

The existing build lists no patches and uses Clang/LLD 21.1.8 and musl 1.2.6.
Configure requests `/usr`, no libedit, disabled tee and memfd_create; target ABI
build generators run through QEMU in a pinned container. The script also depends
on host Python/shell/utilities, generated wrappers, SDK manifests and Podman.
Its own report says host tools/shared libraries are not a fully hermetic closure.
Copying just the archive or build.py would not supply a complete source package.

Read-only references and exact dirty-file hashes are retained in the numbered
input manifest under docs/evidence/or-04. No sibling build script was executed.

## Concrete owner decisions before consumption

| Owner | Required deliverable | Why current evidence is insufficient |
| --- | --- | --- |
| Userland | Select first base candidate, exact role/commands, target and license/admission receipt | BP-01 specifies evaluation only; Linux feasibility is not base or native acceptance |
| Userland with pkg-mgr | Complete pinned SDK, generators, host tools/libraries, helper and recipe closure | Current experiment explicitly leaves host closure incomplete |
| pkg-mgr | Agree source-record/release-map/SDK/target schemas and mapping to its existing source verifier | Origins JSON is a proposal; no accepted adapter consumes it |
| pkg-mgr | Supply matching private-cache positive and semantic rejection witness | Its existing fetch copies LOCAL_SOURCE and verifies DISTFILE, but no origins candidate is consumed here |
| Aether-standards and affected owners | Record shared source-profile/ownership decision | Maintainer approval of local OR-02 prose does not amend the central catalog |

Preserve pkg-mgr's GNU Make 3.81+ fixture behavior. Its ROOT must already be empty,
owned and mode 0700 for init-root; origins init instead creates a nonexistent ROOT.
These are separate roots and markers. Do not point pkg-mgr at the origins store or
reuse either tool's marker. The eventual adapter should export verified bytes to a
separate private cache, then invoke only the owner-approved recipe workflow.

Consumer tests must show exact-byte success and rejection of changed cache bytes,
wrong size, missing closure, unsupported target/features, stale policy/selection
and missing verifier. A helper's successful inspection is not authenticated
eligibility. Actual execution remains trusted recipe code under pkg-mgr policy.
No source build, installation or service activation is authorized by a digest.

## Offline byte-preservation walkthrough

This walkthrough is for the existing local evaluation archive, not package builds.
Python, POSIX sh and the local checkout are required. Use a physical absolute path
without symlink components for INPUT and choose a new STORE beneath a private parent.
If the archive is absent, obtain it separately through the owner's intake workflow;
these commands never fetch it. Substitute the two paths before executing:

```sh
input=/absolute/private-parent/dash-0.5.13.5.tar.gz
store=/absolute/private-parent/new-origins-store
digest=40090101a2a491f13e901d3d48e90414f26634628b9bfff35ff540363c227a7d
sh tools/source-store.sh init "$store"
sh tools/source-store.sh put "$store" "$digest" 261540 "$input"
sh tools/source-store.sh verify "$store" "$digest" 261540
```

Stop on any failure and inspect the retained state as described in the
[store contract](LOCAL-STORE.md). To export, redirect get into a new private output
file and check its exit status before consuming it. Get writes raw archive bytes;
never send it to an interactive terminal. A partial failed output is not usable.

The retained preparation runner performs the exact-byte get comparison, same-size
corruption rejection and wrong-size rejection in a fresh private root:

```sh
python3 docs/evidence/or-04/prepare.py
```

That development runner expects the reviewed sibling archive/reference paths and
is deliberately separate from `sh tests/check.sh`, which stays offline and independent
of sibling checkouts. It retains its root and logs without importing the archive
into Git. Review the exact result JSON for executed outcomes; the walkthrough is
not independent reader review. A real pkg-mgr package tutorial awaits owner selection
and complete closure. OR-04 remains pending those gates.

## Preparation refresh — 2026-10-04

Read-only inspection still finds dash 0.5.13.5 and the same SHA-256 in userland's
source.lock.json, with `patches: []` and explicit not-authenticated status. Its
reference README still describes a Linux/musl comparison, not native package
admission. Current userland STATE separately reports independently qualified native
sys-init/session work; those results do not authenticate this archive or complete
its source/SDK closure. The older evidence above is preserved, not re-run or promoted.
Owner input identities are retained under docs/evidence/base-preparation.

| First dash dossier item | Current usable input | Work that can proceed without building |
| --- | --- | --- |
| Upstream identity | Existing exact archive digest/version and empty patch list | Resolve independent source authentication/UL-016; inspect licenses and maintenance route before intake eligibility |
| Vanilla baseline | Owner reference says no upstream patch; generated configure/parser sources supplied | Keep original archive unchanged; justify any future native patch separately or record explicit zero-patch disposition |
| Small configuration | Reference reports SMALL/no libedit, LINENO, internal glob/fnmatch, tee/memfd_create disabled | Map each observation to exact upstream version's supported switch or generated config; distinguish required semantics from optional feature; do not invent flags |
| Payload variants | No origins embedded/development configuration accepted | Prepare explicit docs/data/debug choices and preserve shell/runtime/license requirements; record desired versus supported settings |
| Performance policy | Reference compiler/SDK observations exist, no performance acceptance | Specify conservative target CPU/compiler settings and cache-off baseline; measurements and optional optimization/cache evaluation follow owner-qualified execution |
| Generators/tool closure | Four target build generators in owner reference, executed through QEMU there | Pin generator inputs and actual host/target SDK tools; agree execution strategy rather than copy Linux reference machinery into a native recipe |
| Patch overlay example | Current origins overlay proposal only | Describe one exact-base derivation with placeholder-free source/patch identities only when real user patch exists; until then use a labelled conceptual case, no fabricated digest |
| Handoff | Current source record remains a local proposal | Obtain consumer schema/target/profile/closure agreement, then exact-byte success and semantic rejection witnesses; no new engine in origins |

Prioritize the unpatched dash dossier first. Toybox applet/payload choices then
supply the first real feature-rich comparison. A full USE-style solver, target cache
service or option DSL is not needed to prepare either source dossier.
