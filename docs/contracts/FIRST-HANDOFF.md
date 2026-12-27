# First source handoff preparation — OR-04

2026-09-06. Draft for owner coordination, not an admitted base package or consumer
acceptance. Original work: SPDX-License-Identifier: BSD-2-Clause.

**2026-12-18 status.** Dash is parked. Its prior sequencing, flags and
candidate observations below document research. The [shell requirements](../evidence/shell-providers/RESULTS.md)
and [source batch contract](BUILD-EVIDENCE.md) supersede Dash-first sequencing.

## Candidate and observed inputs

Userland's BP-01 selects dash 0.5.13.5 for system-shell evaluation. Its current
package inventory explicitly says no utility package has been admitted. The
reference build is x86_64-linux-musl on macOS arm64, not native Aether. Origins
therefore uses the existing archive only to exercise source preservation.

The reviewed source lock identifies SHA-256
`40090101a2a491f13e901d3d48e90414f26634628b9bfff35ff540363c227a7d`.
The local archive is 261,540 bytes, within OR-03's original 16 MiB cap. Its trust label is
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

The original approach began with unpatched Dash. Toybox applet/payload choices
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

## Base closure follow-up — 2026-10-04

[Research results](../evidence/base-closure/RESULTS.md) retain the next source and
owner-boundary slice without importing recipes or changing pins. This supersedes
only the earlier *not yet verified* signature observation: historical evidence
remains unchanged. Archive and package admission are still separate outcomes.

### Upstream dash signature and authority boundary

The upstream HTTP directory lists `dash-0.5.13.5.tar.gz.sha512sum`. Its clear-signed
message contains the exact existing archive's SHA-512, size and filename. Installed
GnuPG verifies it against the Herbert Xu public key observed in the separately
hosted kernel developer keyring, at commit
`d29ca784f24b91593929eaf88a19c50eb94e6496`. The signing **primary** fingerprint is
`9F9D45FE50AE361530983792C7271D0A49B18BA7`. Altering the signed checksum produces
BADSIG/nonzero status; the unchanged message produces VALIDSIG/exit 0. Empty-keyring
verification first failed with NO_PUBKEY as expected. Commands, exact key/response
hashes and all control logs are retained; no user keyring was read or changed.

The Debian descriptor also verifies with its observed public key, fingerprint
`83DCD17F44B22CC83656EDA1E8446B4AC8C77261`. Neither downloaded key is automatically
an independently trusted local anchor. Do not convert a gpgv success into source
eligibility: agree an upstream fingerprint/bootstrap/revocation/update policy, or
explicitly accept a downstream authority and its bootstrap, before intake admission.
The kernel keyring supplies a concrete upstream route, so Debian authority is not
required just to avoid the earlier refused upstream HTTPS connection. HTTP bytes
can be checked against an already trusted signing key; HTTP does not grant that key
trust. The separately linked historical upstream pubkey does not by itself close
this current-key selection. No trust enrollment or released pin changed here.

The new license evidence inventories every regular-file identity in both archives
and selected raw headers, with unresolved marker-free and exceptional cases visible.
Marker matching is a review aid, not license classification. Dash's BSD main-source,
GPL-2-or-later generator, generated output and Autotools exceptions must be reviewed
in their actual contexts. A GPL generator does not, by itself, decide the license of
all generated output or the entire linked program. Preserve COPYING and per-file
notices; final combined redistribution disposition remains an admission gate.

### Toybox vanilla source and concrete selections

The existing unpatched owner 0.8.14 archive is 3,618,474 bytes, SHA-256
`827e4cdfd69f5da973e00e2a59b30b3c9857fb7fae74c362fd0b4f96be7929b0`.
Gentoo's fixed Manifest SHA-512/BLAKE2b and size agree. The creator tag points to
commit `b7ec52ac35e075caffca5d330995d44e8dbfc8c3`; its Config.in equals the archive's
file. The tag reference is a commit reference, not an observed signed tag. The
sampled download listing provides no signature link; this is not proof no other
upstream authentication mechanism exists. Trusted source authentication and security-
fix/update ownership remain open. No replacement archive was fetched.

The top-level LICENSE is the upstream 0BSD grant. Legacy `kconfig/` files separately
carry GPL v2 / v2-or-later notices; that is distinct from the runtime applet license
and from the new `scripts/kconfig.c` helper used by genconfig.sh. Include those terms
in source/build-tool redistribution review even when menuconfig is not used. The
minimal noninteractive path does not require building the legacy curses menu.

[Toybox command mapping](../evidence/base-closure/toybox-command-map.json) identifies
33 required/evaluation command names and exact source declarations, including `[`
via TEST_GLUE, mv sharing cp.c and sha256sum sharing md5sum.c. The existing reference
selects cat/wc/printf/test/true/false plus `[`, not all 33 commands. These mappings
neither enable additional applets nor establish native behavior. Do not copy
`defconfig` to fill the base silently; keep pending, init/login/shell, setuid and
network applets outside this first utility slice.

| Control / boundary | Actual upstream behavior | Initial handoff disposition |
| --- | --- | --- |
| Applet allowlist | `allnoconfig` and KCONFIG_ALLCONFIG drive genconfig.sh; source config dependencies/defaults can add effective symbols | Keep the selected six-app reference distinct from the broader BP matrix; compare effective config and command inventory, reject unknown/unintended requests in the eventual owner path |
| Dispatch and bracket alias | TOYBOX selects multiplexer; TEST_GLUE depends on TEST or SH; single.sh builds standalone commands with its own dependency expansion | Multicall versus standalone remains owner/profile choice; shared executable/argv[0] is not an authority grant |
| Help | TOYBOX_HELP; HELP_DASHDASH depends on HELP; ZHELP compresses help using host gzip/od and a helper | Keep usable normal/rescue help; compression and custom embedded omission require payload/resource evidence, not automatic stripping of notices |
| Floating point | TOYBOX_FLOAT is a global infrastructure setting; printf.c separately uses strtold and long-double formatting | Preserve selected printf behavior; FLOAT=n alone is not proof all floating-point code/dependencies disappear |
| Privilege and Linux security modules | TOYBOX_SUID defaults y; LSM_NONE/SELINUX/SMACK choice exists | Explicitly disable SUID and Linux LSM integrations in this unprivileged native utility proposal; native launch grants remain owner-controlled |
| Fork/no-MMU | Hidden TOYBOX_FORK depends on detected FDPIC and FORCE_NOMMU; it is not an ordinary applet | A disable request is not proof fork is absent; don't invent NO-MMU/ELF support or bypass required native semantics |
| Optional target libraries | LIBCRYPTO/LIBZ exist, while make.sh independently link-probes util/crypt/m/resolv/selinux/smack/attr/crypto/z/log/iconv/tls/ssl | Isolate and pin allowed target SDK libraries and record effective LIBRARIES; feature OFF alone cannot guarantee an edge is absent. No ambient host fallback |
| Build shell/tools | Make targets invoke Bash scripts using Bash-specific syntax and sed/text utilities; portability.sh selects gsed when present | Bash is a real build dependency to hand off through the approved missing-tool path, not a replacement for dash/Zsh. Pin GNU-compatible sed where required; don't rewrite scripts to POSIX shell speculatively |
| Host generators | HOSTCC builds scripts/kconfig.c/mkflags.c; install.c also builds for install/help compression | Pin host compiler/SDK/helpers separately from CC/CROSS_COMPILE target inputs; no target-generator execution claim |
| Optimization/parallel/strip | CFLAGS, OPTIMIZE, LDOPTIMIZE, LDFLAGS, CPUS, NOSTRIP and STRIP are distinct; defaults inspect host platform and CPU availability | Record final target/host flags and explicit parallel budget; strip/debug and help/data controls are separate. No optimization/cache benchmark claim |
| Installation | install.sh can overwrite/delete destinations and create links; --airlock adds host-tool fallbacks | Only future private staging under pkg-mgr policy. No --airlock, real-prefix mutation, implicit tool import or link support inferred from the store |

The pinned Gentoo recipe uses savedconfig/oldconfig, default defconfig fallback,
virtual/libcrypt and donor toolchain helpers. These are donor policies, not our
minimal dependency closure. No Gentoo framework/patch is imported. The sampled
pkgsrc sysutils/toybox paths returned 404; no pkgsrc recipe or patch disposition is
invented from that failure. No donor patch is selected in this slice.

### Build closure and the stopping boundary

The source build has a bootstrap dependency on functioning Bash and text tools,
including external tr/sed/grep/sort/readlink/xargs and selected archive utilities.
The initial six Toybox commands cannot bootstrap its whole own build. Use a pinned
host/bootstrap tool closure first, with separate target tools for local builds;
never call a host executable a native base provider. Existing provisional mawk
1.3.4-20260302 and GNU coreutils 9.11 tr/stty recommendations have bounded consumer
coverage, retained locale/difference/recovery limits and pending owner admission.
BusyBox is a comparison, not an interchangeable tr implementation. These are
existing comparison pins, not new Origins release selections.

Current userland evidence has advanced beyond the historical SDK-08 not-run JSON:
SDK-08-CLOSURE records a matched bounded positive/denial/reclaim run; SESSION-SDK-
BOUNDARY and the lab-image README record sealed bounded ABI23/24 runtime/lab-kit
work. Do not report all native work blocked or use the old JSON as current status.
Those experiments have explicit adaptations, fixed profile/grant/component inputs
and unsupported general filesystem/TTY behavior. They are not an unmodified,
general-purpose dash/Toybox SDK or accepted Origins source-package closure.

The next real OR-04 handoff cannot be constructed honestly yet:

| Required input | Known concrete input | Missing decision/evidence before a real package record/build |
| --- | --- | --- |
| Source authority | Exact dash signed checksum and observed upstream key; exact Toybox archive and donor agreement | Trusted key bootstrap/revocation policy, Toybox authority route and source/update admission |
| Licenses/patches | Full archive identities, raw notices, proposed zero source patches | Combined redistribution disposition; any necessary native adaptation must be explicit, licensed and separately identified |
| Recipe/materialization | Upstream build scripts and real control mappings | Consumer-selected trusted recipe/helper entry points, preserved uppercase paths versus logical labels, modes and local package-name mapping |
| SDK/host/target | Bounded owner runtime/SDK/lab evidence with separate host generators | Exact accepted package target/component/host-tool closure for the intended vanilla variant; no silent reuse of a fixed shell fixture as a general target |
| Consumer schemas | pkg-mgr OC-H1 byte transfer, OC-H2 inert record inspector and OC-H3 synthetic declared-closure implementation exist | Real release-map/SDK/target/review semantics and owner agreement, dual build/target dependency roles and strict source eligibility |
| Native qualification | Existing owner-limited witnesses retained in that project | Shell/utility configuration, command grants, denied/stale inputs, unsupported interfaces and cleanup for the exact selected package; no independent review fabricated |

No placeholder recipe/SDK/reviewer digest, speculative source record or new parser
has been added to hide these gaps. OR-04's package-execution/admission path is now
blocked on these named authority/owner inputs. Further inert source/provider research
is possible, but cannot clear this handoff or authorize builds. Continue the existing
B01/B02/B04/B05 stories when their matching decisions are supplied; do not widen
implementation or modify siblings merely to keep moving.

## Concrete authoring inputs — 2026-10-19

The [local v1 package tree](PACKAGE-TREE.md) and [first two definitions](../../packages/README.md)
now supply real source.kv pins, proposed Make bindings, phase drafts, license text
and Toybox configuration. This advances the recipe/materialization preparation in
the table above; it is not a completed real source record or consumer acceptance.
No package code ran. Extract/test phases explicitly reject until owner intake and
native oracles are bound; the contract names every extra environment/SDK binding.
Use these actual files for the next owner handoff instead of placeholders or a
request to repeat already settled base membership. Source trust, combined licenses,
exact native/generator/bootstrap closure and publication gates remain unchanged.

## Dash intake and exact SDK gate — 2026-10-19

[Dash intake](DASH-INTAKE.md) now supplies a bounded host preparation helper,
real exact-byte private extraction and a concrete upstream signer-bootstrap proposal.
The selected corrected session SDK's seal and 571 files verify, but its bounded
ABI23 recipe includes prebuilt dash/CRT/libc objects. It is not a source-buildable
vanilla dash SDK. No compiler, sibling builder or package recipe ran. The contract's
known/needed table identifies source enrollment, source-level native adaptation,
generator strategy and consumer mapping required before execution/admission. The
recipe extract/test blocks remain closed; this host receipt is research-only.
