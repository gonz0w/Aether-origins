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

## Dash source dossier — 2026-10-04

The existing owner archive has now been read as bounded inert text after verifying
SHA-256 and size. [Archive inspection](../evidence/dash-dossier/archive-inspection.json)
records all 82 members and selected source/build/license text hashes; no filesystem
extraction or package code execution occurred. The source version/pin remains the
owner's existing 0.5.13.5 comparison anchor, not a newly authenticated release.

### Provenance and authentication findings

- SHA-256/size remain `40090101a2a491f13e901d3d48e90414f26634628b9bfff35ff540363c227a7d`
  / 261,540 bytes. The newly read Debian `dash_0.5.13.5-1.dsc` names exactly these
  bytes as its original archive. It contains an OpenPGP signature, not verified here.
- The observed pkgsrc SHA-512 and BLAKE2s both match the local archive, at pinned
  donor revision `1d0b4bfd1560971538e8ab1f3cb4648c43960c32`. Independent checksum
  agreement strengthens identity; it is not authenticated source eligibility.
- Kernel's Git mirror maps `v0.5.13.5` to commit
  `037bbdfd330017c368caf6242f977974123239b5`, release message 0.5.13.5, tree
  `a4c44c673810492f94904a8ac0ed3aab97eb385c`. Its `configure.ac` and `COPYING`
  decode byte-for-byte equal to those archive members. This is a two-file comparison,
  not full archive/Git equivalence or signature verification.
- Upstream HTTPS file-directory access was refused in this attempt. The complete
  history of retrieval errors/successes is retained. No upstream signature absence
  is inferred from a failed connection. No replacement archive was downloaded.

[Reference receipts](../evidence/dash-dossier/references.json) bind URLs, times,
compressed/decoded bytes and pinned versus moving discovery inputs. A possible next
source-authentication route is the Debian descriptor with independently provisioned
trusted signer keys and an explicitly accepted downstream source authority. That
requires real verification and policy review; a key fetched beside the descriptor
would not close UL-016. Upstream-signature/key evidence remains another research
route. Neither route is silently adopted here. Upstream update/security-contact
verification is still incomplete; the source license names its historical author,
not a newly verified operating security contact.

### License and patch baseline

The complete retained `COPYING` grants three-clause BSD terms for the main source,
then separately identifies `mksignames.c` as GPL version 2 or later and notes that
its output is linked into dash. Source and binary notices plus generated-source
obligations need actual redistribution review; do not label the entire closure BSD
merely because a donor uses that short label. Generated Autotools files and helper
scripts have their own notices to account for. A complete per-file/combined-license
inventory and owner sign-off remain open. Optional docs-off never removes legal
notices required for distribution.

The current reference is unpatched. Preserve it as the proposed vanilla baseline
for further native qualification; this is not a finding that no Aether patch could
be needed. Two pinned pkgsrc patches address Illumos 64-bit type aliases and libedit
`optreset`; both are **not selected** without a matching native defect. pkgsrc's
recipe enables libedit and regenerates Autotools because it patches configure.ac;
we can avoid that extra tooling on the supplied unmodified release path.

Gentoo's pinned recipe at `599ff1a80520909183d8ec1bf8c09187355cfdf8`
provides static/libedit comparison but also edits configure for pkg-config linkage
and explicitly ties `JOBS` to libedit. Upstream `src/shell.h` instead defaults
`JOBS=1`. This coupling is donor policy, not an upstream requirement; omitting
line-editing support does not justify disabling job control. No ebuild, eclass,
patch or donor hook has been imported into an executable recipe tree.

### Actual feature and build controls

These controls were inspected in this exact archive, not run. The proposed choices
must still be accepted against the native ABI and consumer record format.

| Concern | Observed upstream interface / effect | Proposed initial baseline |
| --- | --- | --- |
| Line editing | `--with-libedit` performs explicit libedit/header checks; without it the build defines SMALL | Explicit `--without-libedit`; Zsh supplies the selected rich interactive shell. Keep dash scripting/recovery semantics |
| LINENO | `--disable-lineno` removes WITH_LINENO; otherwise enabled | Keep enabled, including rescue for usable script diagnostics; no measured size reason to remove it |
| Pattern handling | `--enable-fnmatch`; libc glob checked only if fnmatch is selected and `--enable-glob` also selected | Explicit `--disable-fnmatch --disable-glob` for internal implementation as owner reference; test wildcard/quoting/locale/large input behavior later |
| Linux facilities | `--disable-tee`, `--disable-memfd-create` | Keep both explicitly disabled until native interfaces justify enabling; these flags do not create other process/FD/TTY facilities |
| Linking | `--enable-static` sets and exports LDFLAGS to `-static` | Static/dynamic provider policy remains pending; do not blindly use this switch and lose selected linker flags. Bind final effective flags/library closure |
| Job control | `JOBS` is a preprocessor setting, default 1 in shell.h; independent of SMALL | Preserve intended shell behavior. Any scoped JOBS=0 variant needs its own native limitation/acceptance, never an alias for libedit OFF |
| Executable/data split | `src/Makefile.am` has bin_PROGRAMS dash and man_MANS dash.1 | Normal base includes manual/help. Custom embedded data omission is a packaging selection, not an invented docs configure flag; retain notices and recovery help |
| i18n | No dedicated translation/NLS configure option in inspected configure.ac | Do not invent a generic i18n OFF flag; investigate actual locale/libc behavior before claiming size reduction or removing data |
| Build helpers | `CC_FOR_BUILD`, CPPFLAGS/CFLAGS_FOR_BUILD compile mkinit/mksyntax/mknodes/mksignames; shell runs mktokens/mkbuiltins | Pin compiler/scripts/input identities and agree host/target generator ABI. Running with a host compiler is not proof generated signal/type data matches target |
| Target compiler policy | Upstream Make accepts conventional CFLAGS/CPPFLAGS/LDFLAGS; helper flags are separate | Conservative explicit target flags; keep optimization/cache policy separate from features. No PGO/LTO/cache/performance claim from this inspection |

A normal and rescue dash package may share the same no-libedit/LINENO shell build,
with different approved payload selections. They do not require two source forks
or an option resolver now. The existing archive supplies configure and arithmetic
parser sources, so the vanilla release path need not introduce Autoconf/Automake/
Bison regeneration unless a concrete change requires it. GNU-compatible make,
compiler/linker, runtime headers/libraries and actual shell/helper tools remain in
its full build closure; source and host dependencies are still incompletely pinned.

### Local byte path and remaining handoff

[Byte-path receipt](../evidence/dash-dossier/byte-path.json) records an actual existing
source-store init/put/verify/get against the known archive in a retained private
scratch root. Export bytes compare exactly with the input; no archive is in Git or
an installed prefix. This makes the source-byte path concrete, but does not supply
authentication, origins record parsing, consumer agreement or a native package.

OR-04-B01 remains partial: independently authenticate the archive, finish combined
license/maintenance review and exact native SDK/host/generator closure, then obtain
pkg-mgr/userland/source-profile agreement. OR-04-B02 now has real upstream option
and donor-conflict evidence. Define shell positive/rejection witnesses for intended
job control, signals, pipelines/FD lifetime, expansion, diagnostics and recovery;
changing libedit or static selection must update actual dependency/variant evidence.
Existing role/admission/root distinctions and negative cases above still apply.
