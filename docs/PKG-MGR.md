# Package-manager compatibility plan

## Development image

For the [two-file C example](../packages/BUILD-TOOLS.md#first-c-build),
use Aether's separate compiler image. Its compiler and runner are built in.
Only the Make step needs an embedded package import. Neither the read-only
Make disk nor the configurable Make disks add a compiler.

The [comm build and cold boot trial](evidence/comm/RESULTS.md) uses the same
compiler profile. Origins prepares the standalone source, Makefile
and license. Aether's existing launcher reads those three files from
the isolated recipe directory. The guest built and installed the local
package. After a cold boot with the working executable gone, `pkg verify`
and `pkg run` both succeeded. This path has no Origins catalog connection.

The [puff handoff](../packages/base/zlib/1.4/README.md) uses the optional
`--with-cc --with-puff` profile. The three raw DEFLATE sources selected
from zlib 1.4 [match the image input](evidence/puff/RESULTS.md). The
builder still reads its own pinned zlib 1.3.2 archive. In the
[guest trial](evidence/puff/RESULTS.md#guest-build-and-cold-boot), Make
built two objects and linked the utility. After a cold boot the installed
copy verified and expanded the test stream with one explicit read grant.

The [bin-writer recipe](../packages/base/zlib/1.4/README.md#vanilla-bin-writer)
uses the plain compiler image. The launcher sends one unmodified C file
and the Makefile over the console after Make import. The
[first trial](evidence/bin-writer/RESULTS.md#first-boot-stopped-during-make-import)
timed out during import. In a [fresh trial](evidence/bin-writer/RESULTS.md#guest-build-and-cold-boot)
the guest compiled and installed the utility, removed the working copy
and verified the installed package after a cold boot. The installed copy
produced the expected text, binary and empty outputs.

### Read-only Make disk

The opt-in [AENFS016 profile](https://github.com/gonz0w/Aether/blob/0db712c96a3f726d98aaa31740103b2f022efd18/sys-init/docs/DEVELOPMENT-IMAGE.md#read-only-make-disk)
keeps the three baseline packages on the ISO. The host
[intake and packer](https://github.com/gonz0w/Aether/blob/0db712c96a3f726d98aaa31740103b2f022efd18/pkg-mgr/docs/BINARY-PACKAGE.md#image-independent-gnu-make-intake)
read one pinned [source record](../packages/base/make/4.4.1/source.kv)
and a separately supplied archive. They use Aether's guarded builder,
register the executable and COPYING in a private root and pack one
read-only disk. The [Origins draft](../packages/base/make/4.4.1/README.md)
has its own staging paths and optional manual. Its phases did not run.

The [four-boot trial](evidence/make-disk/RESULTS.md) installed bytecount
and wc first, then toybox-dev. Only the third boot attached the Make
disk. The guest ran `pkg import make` early in that boot, with at least
90 of 96 mutation attempts remaining. The fourth boot checked
`pkg verify make` and `/pkg/make --version` without the disk or another
import. This profile has a 320 KiB execution window and the same 64 MiB
pool. Only that pinned version probe is supported. Network retrieval,
general recipe execution and installer inclusion remain outside this path.

### Original three-package profile

The [Aether development build](https://github.com/gonz0w/Aether/issues/253#issuecomment-7683879521)
has three local packages and four fixed commands. Aether builds these
from pinned inputs. It does not run the Origins draft recipes or fetch
packages at the prompt.

1. On a fresh disposable disk import bytecount with `pkg import` and
   wc with `pkg import wc`. Exit cleanly and wait for the stopped export.
2. Reopen that disk with the same ISO. Run `pkg import toybox-dev` early
   in this session. All three imports together exceed the 80 mutation
   attempts available per boot.
3. Use `pkg list`, `pkg verify`, `pkg verify wc` and
   `pkg verify toybox-dev`. After another clean restart, repeat the
   checks without importing again.

The two new commands accept these exact forms on readable home files.
The example uses the rows and conf files from the system check.

```sh
/pkg/cut -f3 < /home/rows
/pkg/grep 'GENERATE_STDIO_H_FALSE"]=""' < /home/conf
```

The existing commands remain `/pkg/bytecount --decimal` and `/pkg/wc -l`
with redirected input. These checks establish neither general search
nor access to build directories. The
[package inputs](../packages/base/toybox-dev/0.8.14/README.md#development-build-inputs)
record the exact read correction. The STDIO_H example is a fixture.
[Make 4.4.1](../packages/base/make/4.4.1/README.md#bootstrap-utilities)
uses different patterns and a filename. Vanilla still treats a grep
error as a miss. The opt-in correction passed in isolation. The original
AENFS014 importer has no slot for Make.
The real manifest writer must reject partial output.

The [script import trial](https://github.com/gonz0w/Aether/blob/31c58e0b79f7969680620d04fd85778c89141d67/sys-init/docs/PACKAGE-IMPORT-FIT.md)
uses Zsh, mawk and Toybox to run package scripts with its own 19 inputs.
Origins can [prepare the five upstream archives](../packages/README.md#prepare-the-native-import-sources)
used to build these tools. The interactive bundle and the trial's staged
package records have different layouts. Neither accepts source archives at
the guest prompt.

### Capacity for two commands in one package

The [development fit](evidence/dev-handoff/inputs.json) has one
177,152-byte stripped executable in a 198,803-byte record. The three
records total 338,268 bytes. Cam approved development limits of
196 KiB for toybox-dev, 344 KiB combined and a single 176 KiB execution
buffer. Bytecount and wc retain their 48 and 100 KiB limits. The
[system check](https://github.com/gonz0w/Aether/issues/253#issuecomment-7683879521)
used 167 of 208 Owner pages and kept the 64 MiB pool.

The package has one identity, one installed object and two exact launch
names. The [Origins draft](../packages/base/toybox-dev/0.8.14/README.md)
keeps its two regular files. A future packer consuming this stage must
check both are identical in digest, mode and bytes before representing
them once. Bind both logical paths, modes, program digest, source,
recipe, patch selection, tools, config, both notices and permitted entry
points in the pinned record. No links, core tool replacement or public
toybox entry point.

#### Original sizing comparison

The original [system pair](#second-command-standalone-wc) left 12,087
bytes of combined intake. The [measurements](evidence/dev-compare/observations.json)
use the local Aether experiment at `4d48bc54e4efabaffc7f9c4d65e0dfe103f6d94c`.
Use stripped ELF lengths only for this estimate. Retain both 666 and
17,986 byte notices and reserve one 4,096 byte page per new record for
all framing, modes, evidence and dispatch metadata, including a 64-byte
header. For comparison wc uses 2,040 bytes for framing and records.
These estimates predate serialization. The measured sizes above
govern the tested development build.

| Design | ELF copies | Estimated new bytes | With existing 139,465 | Reference pages | Install mutations |
| --- | ---: | ---: | ---: | ---: | ---: |
| Vanilla shared | 1 | 199,644 | 339,109 | 83 | 51 |
| Corrected shared | 1 | 199,900 | 339,365 | 83 | 51 |
| Vanilla duplicated | 2 | 376,540 | 516,005 | 126 | 94 |
| Corrected duplicated | 2 | 377,052 | 516,517 | 127 | 95 |

The [offline calculation](evidence/dev-compare/capacity.py.txt) and
[results](evidence/dev-compare/focused.log) use 4 KiB pages. The new
record is appended once. Duplicated cases still count the notices only
once. The simple two-copy representation exceeds even an entire boot's
mutation budget. One package avoids another independently mutable copy
and another installation transaction. It couples both commands for
update, verify, recovery and eventual removal. No new repository service
or general alias mechanism is needed.

#### Development constraints and remaining checks

* **Bytes.** Keep 48 and 100 KiB caps. Allow 196 KiB for the new
  record (804 bytes above the corrected estimate), 344 KiB combined
  and a single 176 KiB execution buffer. A separate development format
  must preserve the existing ordered pair, reject old/new confusion
  and carry explicit offsets and lengths. Require checked arithmetic,
  exact end, no overlaps, missing/extra entries, duplicate names,
  swapped programs, stale pins, wrong patch IDs or altered notices.
  Regenerate the full immutable pin. Do not raise the shared import
  profile's 72-page ceiling. Isolate the development parser and outer
  size calculation in the kernel and sys-init.
* **Memory.** The [Aether sizing review](https://github.com/gonz0w/Aether/issues/250#issuecomment-7683126909)
  uses a maximum 33 pages for Owner code, 4 stack, 8 runtime, 1
  workspace, 86 read-only reference and 44 reusable writable NX scratch.
  That is 176 of 208 Owner pages. The 67 child backing pages include
  its own stack and are separate. Preserve guard pages and the 64 MiB
  pool. Clear the buffer before each load, require installed readback,
  exact digest, address and selected length. Repeat the assembled
  loader, stack, heap, pool and deadline checks with all three packages.
* **Storage.** Charge one create, one mutation per 4 KiB write of the
  installed bytes excluding the header, then one non-replacing rename.
  A shared package takes 49 writes in ten groups of at most five.
  The measured pair already needs 39 mutations, so all three need at
  least 90 before startup, cleanup or user activity. Keep the limit of
  80. Install the pair first and toybox-dev on a later clean boot.
  Check remaining attempts, leases, requests and time before creating a
  private candidate. Never interpret progress as success. Check occupied
  names, cross-publication, interrupted staging, failed final readback,
  cold verification and recovery without replacing a good object.
* **Commands.** Bind an explicit package and applet at the Owner,
  then supply the approved argv[0]. Allow only the exact
  header-pattern query and cut -f3 against bounded caller-provided
  input. No arbitrary pathname, options, aliases or dispatcher access.
  Define how the actual callers hand over config.status and validated
  hash rows. Home redirection alone cannot grant build-root access.
  Prove truthful statuses, output failure, EOF, denied operands,
  partial publication refusal and unchanged bytecount/wc behavior
  before inviting interactive use.

Aether owns these decisions and tests. The local calculation checks
bounds and failed controls. It cannot authorize a package, change the
installer or establish guest behavior.

### Second command, standalone wc

Cam selected [standalone Toybox wc](../packages/base/wc/0.8.14/README.md)
as the second development candidate. The initial interface is `/pkg/wc -l`. It adds line counting using the same
redirected input as bytecount and needs no arbitrary path argument. The
[existing standalone configuration](https://github.com/gonz0w/Aether/blob/31c58e0b79f7969680620d04fd85778c89141d67/userland/experiments/toybox-reference/miniconfig-wc)
has SHA-256 `9bf90c55c72b9db6b0c048c5aabb6fc768bff889f8ba14a4f875e4483fa78eac`.
It uses the same [upstream archive](../packages/base/toybox/0.8.14/source.kv).
Neither the six-applet draft nor the 19-applet package tool should replace it.

The [system results](https://github.com/gonz0w/Aether/issues/222#issuecomment-7680742710)
report a 97,472-byte stripped wc executable and 100,178-byte wc bundle.
The pair used 139,465 bytes with one shared execution buffer. The original
caps were 48 KiB for bytecount, 100 KiB for wc and 148 KiB combined. First
and cold boots on the same disk verified both and produced 6 bytes, 2 lines,
0 lines and 6 bytes without reinstalling on cold boot. The [merge record](https://github.com/gonz0w/Aether/issues/222)
distinguishes those pre-rebase guest runs from hosted checks. The system
builder did not consume the Origins draft recipe.

The [selected producer comparison](../packages/base/wc/0.8.14/README.md#selected-producer-contracts)
at public Aether 61e74f0 describes the earlier three-package reference,
100 KiB wc frame, exact notice, restricted invocation and opt-in installed
identity reader. The later [private registration rehearsal](../packages/base/wc/0.8.14/README.md#private-registration-rehearsal)
used the Origins draft through pkg-mgr and verified the prefix mapping
and sole command ownership. The earlier guest results apply only to the
system build.

Keep the following acceptance cases for any future Origins-built replacement.
Expect `2` followed by LF for `one\ntwo\ntail` and `0` followed by LF for empty input. Verify
the 12-byte sample independently with bytecount. Do not infer coverage of
every case from the development boot.

| Future development image check | Required observation |
| --- | --- |
| Import into a disposable system with bytecount already installed | Both records list and verify independently. Existing bytecount bytes and identity stay unchanged. |
| Redirect an unterminated line, then 4,096 LF bytes in separate files | Exactly `0\n` and `4096\n` with success. Count LF bytes only. |
| Omit `-l`, use `-w`, append a file, or request another path | Issue no tool ticket and execute no package. Fully reclaim any shell child created before refusal. Grant only the declared descriptors. |
| Force a short read followed by an error or fail the final output flush | Require failure even if a partial count was printed. |
| Corrupt wc payload or metadata, or interrupt its import | No execution of incomplete or changed bytes. Preserve evidence and the independent bytecount installation. |
| Clean shutdown and cold boot from the same disk | Repeat list, verify and both redirected commands without reimport. |

Extend the system's development bundle test, engine checks and first,
cold and failure boot checks with these cases. Preserve the separate
failure disk and independent bytecount controls.

## Origins adapter

The [Make handoff](#read-only-make-disk) consumes one source record.
The general recipe adapter below remains a design target owned by pkg-mgr.
The [input receipt](evidence/setup/input-identities.json) identifies reviewed
local contracts; sibling links are navigation, not build dependencies.

| pkg-mgr surface | Origins responsibility and acceptance |
| --- | --- |
| Shell/Make recipes and ordered phases | Supply pinned recipe/source/patch/helper inputs compatible with mk/pkg.mk and mk/phase.sh; no replacement build engine |
| Source verification and distfiles | Deliver exact verified bytes to an explicit private cache; no hidden build-time fetch or executing metadata |
| Host/target, options and dependency evidence | Bind complete build inputs and required features; reject mismatched/unsupported targets, do not relabel host binaries |
| Staging, manifests, permissions and package records | Preserve owner formats and evidence; pkg-mgr generates records after its build/stage validation |
| world, dependencies, reverse dependencies and orphan reports | Repository metadata provides inputs; local selection/state authority stays with pkg-mgr |
| Update preflight and retained private-root replacement | Exact old/new recipe/release identities; stale inputs fail; no repository-triggered mutation or cleanup |
| Import/recovery and existing binary formats | Preserve existing owner interfaces; binary publication is deferred here |
| Configuration preservation, pending transactions and uncertainty | Distribution cannot bypass local guards, claim completion or overwrite local intent |
| Future native install, deletion, generations/rollback/GC | Track as owner-planned capabilities, not implemented origins support; versioned integration and explicit scope required |
| Boot/service handoff | Preserve current owner protocols; source admission does not authorize boot selection, service start or capabilities |
| CLI inspection and future metadata website | Inert bounded records; Hearth for first-party output; preserve machine contracts |

Current references: [architecture](../../Aether/pkg-mgr/docs/ARCHITECTURE.md),
[CLI](../../Aether/pkg-mgr/docs/CLI.md), [state](../../Aether/pkg-mgr/docs/PACKAGE-STATE.md),
[replacement](../../Aether/pkg-mgr/docs/REPLACEMENT-POLICY.md),
[distribution](../../Aether/pkg-mgr/docs/DISTRIBUTION.md).

Before each handoff: identify producer/consumer revisions and required capabilities,
freeze input hashes, define positive/semantic rejection oracles and preserve old
formats. Run origins checks plus affected pkg-mgr fixtures in its owning work.
Unknown required features fail explicitly. Repository manifests must not duplicate
the installed-state database or claim authenticity from descriptive hash metadata.


The desktop [source/options proposal](contracts/DESKTOP-SOURCE-OPTIONS.md) and
[OR-08 stories](../.planning/ROADMAP.md) separate existing recipe/state foundations
from owner-planned generalized feature resolution. The current origins resolved
option pairs are not a USE-style option definition or solver, and current pkg-mgr
advisory evidence must not be described as complete feature-variant binding.

## Package choice preview

Package authors can check an [Origins preview](../packages/CHOICES.md)
with the [pkg-mgr host inspector](https://github.com/gonz0w/Aether/blob/185fe181fed9778626bd8310c1c12f2734aaf484/pkg-mgr/docs/ORIGINS-CHOICES.md)
from Aether PR #312. Supply the local package tree and independent SHA-256
pins for the preview bytes, base and effective selection. Obtain the pins
from a separately reviewed selection. For a user overlay, also supply
the series manifest. Use stable absolute paths.

The inspector checks local inputs, reports sorted options and preserves
patch order. All 105 drafts default to vanilla. The earlier inspector
evidence covers the original five. Validate the [recipe previews](../packages/CHOICES.md#available-flags) separately in pkg-mgr.
Bind every selected feature and reject unknown settings before execution.
For [Python build inputs](contracts/PACKAGE-TREE.md#python-build-inputs),
preserve the source trees without importing them or registering a Python
distribution. Leave backend execution and interpreter selection unbound.
Keep bundled tomli metadata inside flit_core. Do not invoke build,
installer, Flit Core, Meson or Setuptools, create entry points or install wheels.
Keep Setuptools’ bundled dependencies private to its tree. Do not activate
`_distutils_hack` or generate a Python startup hook.
For [time zone sources](contracts/PACKAGE-TREE.md#time-zone-sources),
keep the two release trees separate and check both versions before use.
Leave compiler execution, zoneinfo installation and local zone selection
to a separate integration review.
For [hardware databases](contracts/PACKAGE-TREE.md#hardware-databases),
preserve the selected files under usr/share. Check ownership and search
paths before binding consumers. Leave hardware access and updates disabled.
For [libtasn1 and libcbor](contracts/PACKAGE-TREE.md#encoding-libraries),
keep generated headers with their target archive. Isolate libtasn1
timestamp changes and keep libcbor configuration independent of host dpkg.
For [GDBM and libb2](contracts/PACKAGE-TREE.md#static-gdbm-and-libb2),
bind the generated GDBM header to its archive and verify libb2 target
flags independently of the build host. Leave consumer selection open.
For [Parallel and Zsh completions](contracts/PACKAGE-TREE.md#shipped-scripts),
keep the shipped bytes and notices. Leave interpreter selection, execution
and shell activation on hold.
For [bc and dc](contracts/PACKAGE-TREE.md#gnu-calculators), preserve the
shipped generated files and keep libbc.a private. Verify the disabled
shell escape in dc before use.
For [tmux and libedit](contracts/PACKAGE-TREE.md#terminal-dependencies),
verify target libtinfo for both and combined libevent for tmux. Check the
pane's terminal description separately before starting a session.
For [attr and acl](contracts/PACKAGE-TREE.md#file-administration-tools),
bind the target attr headers before building acl. Verify restore safeguards
and filesystem support before use. Leave the configuration example inactive.
For [libestr and libfastjson](contracts/PACKAGE-TREE.md#logging-libraries),
distinguish shipped configure inputs from private autoreconf output.
Verify the host tools, macro inputs and target runtime dependencies.
For [libmd and libbsd](contracts/PACKAGE-TREE.md#bsd-utility-dependencies),
check header ownership, the base libmd provider and the configured time ABI.
Keep overlay mode opt-in for individual consumers.
For [popt and libpipeline](contracts/PACKAGE-TREE.md#command-line-libraries),
verify target configuration paths and runtime dependencies. Check the
process and shell requirements before selecting libpipeline.
For [libpsl and libxslt](contracts/PACKAGE-TREE.md#public-suffix-and-stylesheet-libraries),
verify the suffix data and Unicode providers for libpsl. Check the serial
libxml2 profile and consumer access restrictions for libxslt.
For the [offline IDNA library](contracts/PACKAGE-TREE.md#offline-idna-library),
verify the two Unicode providers, pin GNU Make and deny both network access
and execution of target generators. Keep the shipped tables unchanged.
For [Unicode libraries](contracts/PACKAGE-TREE.md#unicode-libraries),
bind the target libiconv archive and install header before libunistring.
Verify the provider against its receipt and the consumer link.
For [arithmetic libraries](contracts/PACKAGE-TREE.md#arithmetic-libraries),
bind GMP before MPFR and use the same GMP for both MPFR and GNU MPC.
Keep host generators separate from the target toolchain and verify
the selected static archives in the final link.
For [CPython libraries](contracts/PACKAGE-TREE.md#cpython-libraries),
keep native builds on hold until the upstream configuration recognizes
the target. Check the ABI, callback permissions and decimal configuration
before binding either library to a consumer.
For [event libraries](contracts/PACKAGE-TREE.md#event-libraries), verify
the target event backend and match the headers to the selected static
archive before binding tmux or CMake.
For [development libraries](contracts/PACKAGE-TREE.md#development-libraries),
check generated headers, target compile definitions and the consumer's
threading, filesystem and input requirements before use.
For [Rust search tools](contracts/PACKAGE-TREE.md#rust-search-tools),
bind CARGO, the target SDK and the private Cargo home to reviewed inputs.
Isolate host code, verify the resulting ABI and retain dependency notices
in both profiles. Leave grep and find unchanged.
For [Rust file tools](contracts/PACKAGE-TREE.md#rust-file-tools),
reuse those bounds. Check bat's asset provenance and platform mappings,
eza's toolchain declaration and both tools' native Git dependencies.
For [Rust diagnostics](contracts/PACKAGE-TREE.md#rust-diagnostics),
keep host generators confined and verify the toolchain for each package.
Review timing, process visibility and metrics providers before native use.
For [Go storage tools](contracts/PACKAGE-TREE.md#go-storage-tools),
apply the same offline Go controls described below. Verify duf's
filesystem bindings and rclone's embedded assets. Keep network,
mount, plugin and update authority separate from package staging.
For [Go shell tools](contracts/PACKAGE-TREE.md#go-shell-tools), bind the GO
wrapper and private module cache to the approved target and dependency
receipts. Require complete notices even when docs are off. Keep shell
activation and native qualification separate. Staging direnv must never
authorize an .envrc file. Staging yq performs no configuration edits.
For [RHash](../packages/base/rhash/1.4.7/README.md), bind target CC and AR
without optional feature defines. Keep CMake provider selection separate.
For [HTTP libraries](contracts/PACKAGE-TREE.md#http-libraries), bind
static archives and matching headers explicitly. Keep curl feature
selection and transport provider review separate. Consumers of libngtcp2.a
must carry `NGTCP2_STATICLIB` and verify the generated version header.
The transport core alone cannot enable an HTTP/3 client.
For [terminal and shell tools](contracts/PACKAGE-TREE.md#terminal-and-shell-tools),
bind the target libtinfo separately from host generators and check the
terminal data provider. Preserve the historical wc rehearsal's pinned
Origins revision when replaying it. This expanded catalog changes the
preview helper digest and requires a separate consumer pin review.
For [shell utilities](contracts/PACKAGE-TREE.md#shell-utilities), bind
the exact target Oniguruma inputs to jq and verify the final link.
Resolve command ownership before installation.
For [data libraries](contracts/PACKAGE-TREE.md#data-libraries), verify
header ownership, consumer definitions and SDK linkage as one selection.
For [source generators](contracts/PACKAGE-TREE.md#source-generators),
bind build-host commands separately from their target counterparts. Verify
data paths and generated output before considering any provider aliases.
For [build tools](contracts/PACKAGE-TREE.md#build-tools), check generated
script paths, interpreter identities, versioned aliases and complete support
trees before accepting any payload. Keep host tools separate from target ones.
For the [static libraries](contracts/PACKAGE-TREE.md#static-archive-libraries),
bind the target toolchain and dependency identities and verify headers
and archive ownership together. Neither library supplies a tar command.
Account for find and xargs together. Resolve any grep path conflicts
before activation and never add an implicit awk alias for gawk.
Reserve cmp, diff, diff3 and sdiff together for diffutils. Check command
ownership against the chosen base before staging. No utility replacement
is implicit. Account for the extra bzip2recover command only when selected. Make and toybox-dev each have an opt-in correction.
A named correction cannot be combined with an overlay. On rejection,
discard the output and check the inputs against the reviewed selection.

A successful report says `inspection-only` and leaves eligibility
`not-evaluated`. Neither the preview nor the report can substitute for
the complete record required by the [source inspector](https://github.com/gonz0w/Aether/blob/185fe181fed9778626bd8310c1c12f2734aaf484/pkg-mgr/docs/ORIGINS-SOURCE-INSPECTION.md).
The [private GNU Make build](#private-gnu-make-build) exercises one
bounded selection. General builds and replacement still require these checks.

- Check dependency providers and actual generated settings against
  the selected profile and effective options.
  Forward only reviewed bindings such as ORIGINS_DOCS. Never evaluate
  JSON or import the caller's environment as a recipe.
- Bind every patch as an input with provenance and retain application
  order. Recheck source, preimages, tools and exact results in private
  staging. Reject missing patches, offsets, fuzz and unexpected output.
- Require [explicit replacement authority](contracts/TRUST-OVERLAYS.md#explicit-overlays)
  for the selected releases, record digests and affected providers.
  The preview cannot grant it. Include the SDK, dependencies, target,
  toolchain and policy in a complete identity before considering reuse.

The [checked example](evidence/choices/RESULTS.md) exercises publisher
inputs only. Package installation and the development image are unchanged.

### Private GNU Make build

For `base/make` 4.4.1, use the
[pkg-mgr build instructions](https://github.com/gonz0w/Aether/blob/aa844874781726336f25dfad340f1651a1fb4d21/pkg-mgr/docs/ORIGINS-CHOICES.md#build-a-private-gnu-make-stage)
from Aether PR #316. The host command repeats inspection and requires
a separate reviewed SHA-256 for `source.kv`, the pinned archive, SDK
and tools. Run it in an offline sandbox with a fresh private destination.
The build executes the extracted configure and bootstrap scripts as
trusted code. Origins templates remain data.

| Arguments after `tools/package_choices.py base/make` | Bootstrap | Manual |
| --- | --- | --- |
| `--profile default` | Upstream | Included |
| `--profile lean` | Upstream | Omitted |
| `--profile lean --use=+docs` | Upstream | Included |
| `--profile default --use=+grep-status` | Corrected | Included |

Each [tested selection](https://github.com/gonz0w/Aether/issues/313#issuecomment-7772730122)
kept `usr/bin/make` and COPYING. Lean omitted only the 11,853-byte
`make.1`. The correction checks the exact script, patch and result.
It stops bootstrap on grep errors while preserving normal match and
miss behavior. User overlay series remain inspection-only.

Compare the selection, generated configuration and file hashes in
`stage/receipt.json` with the reviewed inputs. The payload lives under
`stage/usr`. This step neither registers a package nor authorizes
replacement. The earlier disk trial used its own pinned Make binary.

### Private GNU Make registration

After reviewing the build, keep a separate SHA-256 pin for its receipt.
Use the [pkg-mgr installation instructions](https://github.com/gonz0w/Aether/blob/e9415cf48fb281bc5ca2066bb6be4bda8a9be053/pkg-mgr/docs/ORIGINS-CHOICES.md#install-the-selected-make-stage)
with the original package tree, preview and choice pins. The host command
`origins_make_install.py` checks the receipt and the exact payload before
installing into an initialized disposable root. Keep one writer and use a
fresh root to try another Make selection. No package code runs during
registration.

All [four selections](https://github.com/gonz0w/Aether/issues/319#issuecomment-7776774311)
produced identical executables. The v2 record in `state/packages/make.tsv`
keeps the receipt hash in `materials_ref` and the effective selection hash
in `command_label`. Default and lean with explicit `+docs` have the same
effective selection but different receipts. Keep the reviewed receipt
outside the payload for comparison.

Reopen the root with pkg-mgr and check `list`, `owners`, `files make`
and `verify`. Registration leaves `state/world` untouched, so a fresh
root lists Make as a dependency. After an interruption, check both
`stage/make` and the record. Verification alone can miss an unregistered
stage. Preserve the root and retry in fresh scratch.

### Configurable GNU Make in a development guest

The optional AENFS019 image accepts four registered Make builds. Start
with `vanilla` for unmodified upstream source and the manual. Use `lean`
to omit the manual, `docs` for lean with explicit `+docs`, or `corrected`
for the default profile with the opt-in `+grep-status` patch.

1. [Prepare all four read-only disks](https://github.com/gonz0w/Aether/blob/eff79426912fbcf0638cdb1aed3373df692617f4/pkg-mgr/docs/ORIGINS-CHOICES.md#prepare-four-read-only-make-disks)
   from separate private registrations. Check each disk and stored object
   against its registration. Keep the independently approved digest of
   the eight hashes outside the media directory.
2. [Build one development image and follow the guest procedure](https://github.com/gonz0w/Aether/blob/eff79426912fbcf0638cdb1aed3373df692617f4/sys-init/docs/DEVELOPMENT-IMAGE.md#four-configurable-make-packages).
   Use a fresh disposable pool per selection. Attach only the matching
   688-sector disk for import. On a cold boot without the disk, check
   that `pkg verify make` reports the selected name and that
   `/pkg/make --version` succeeds. Stop on failure or uncertain shutdown.

All four executables were identical in the [development trial](https://github.com/gonz0w/Aether/issues/341#issuecomment-7781891654).
The version string alone cannot tell them apart. The trial passed 16
boots on `45497de`. The [merged tree](https://github.com/gonz0w/Aether/issues/341#issuecomment-7784103886)
passed host and linked checks with fresh receipts and pins. It has no
guest replay. Changed pins require a fresh image. This profile supports
neither replacement nor recipe execution.
