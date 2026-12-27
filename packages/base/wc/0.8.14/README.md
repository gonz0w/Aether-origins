# base/wc 0.8.14 — second development package candidate

SPDX-License-Identifier: BSD-2-Clause (first-party recipe and guidance).

The [Aether development image](../../../../docs/PKG-MGR.md#development-image)
supports `pkg import wc` and `/pkg/wc -l` with redirected home input alongside
bytecount. Its system builder is separate from this incomplete Origins draft.

## Inputs and selection

- [source.kv](source.kv) repeats the [Toybox archive pin](../../toybox/0.8.14/source.kv)
  for an independently named recipe. Tests require byte equality. Use the
  unchanged upstream archive and an empty patch list. The applet source
  `toys/posix/wc.c` is 3,509 bytes with SHA-256
  `7a29091f52c07f9cbd8cfbb2e836c611558f87783f5dea73ccd1a59ac0bdec9a`.
  The two patches used by the system's import trial affect other commands.
- [miniconfig](miniconfig) matches the [userland reference](https://github.com/gonz0w/Aether/blob/7e1027638d7d82fafde63b9ccf60a156f2592ee8/userland/experiments/toybox-reference/miniconfig-wc).
  Keep floating point, ordinary help and double-dash help. Disable SUID,
  compressed help and optional crypto and zlib libraries. No selectable
  aliases, extra commands, languages, manuals or cache in this draft.
  Hidden FORK stayed enabled in the reference. Audit reachable calls separately.
- [package.mk.in](package.mk.in) names wc under the authoring convention
  `/usr`. The consumer must explicitly map its private record, paths, modes
  and guest command. Never install multicall links or replace a selected
  provider by basename.
- [phases.sh.in](phases.sh.in) uses the [private recipe bindings](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
  Require a fresh isolated work tree, C locale, POSIX sh, awk, mv, pinned
  Bash, compatible sed, upstream bootstrap tools, host generator compiler
  and target compiler wrapper. The wrapper must include the SDK policy for
  preprocessing. Clear inherited compiler prefixes. Require CPUS 1–256.
  Upstream generation runs host tools and probes libraries even with NOBUILD.
  Keep real invocations gated.

Configure expects one hidden `CONFIG_TOYBOX=y` from genconfig. Only generated
data changes. The recipe checks the selection before replacing that line,
then rechecks the resulting config before and after header generation.
Build preprocesses the actual NEWTOY and OLDTOY table and requires exactly
one `APPLET(wc)`. An unexpected table fails. Success at this check reaches
an explicit blocked link (exit 2). Extraction, target tests and staging
also stop with exit 2. There is no host executable fallback.

## Private source inspection

Use the [offline Toybox archive](../../../README.md#prepare-the-native-import-sources)
and Python 3.10+ from the Origins root. Choose a stable physical absolute
input path without links. Supply an existing private parent owned by the
caller with mode 0700. Reserve 16 MiB per attempt.

```sh
archive=/absolute/offline/toybox-0.8.14.tar.gz
parent=$(mktemp -d /private/tmp/origins-wc.XXXXXXXX)
python3 tools/prepare_toybox.py "$archive" "$parent"
```

The [host helper](../../../../tools/prepare_toybox.py) accepts only the
3,618,474-byte pinned archive through a single-link regular descriptor.
It checks the complete digest before decompression. It shares the
[dash intake](../../../../docs/contracts/DASH-INTAKE.md#host-use-and-policy)
path, mode, count and expansion limits with these Toybox-specific rules.

- Require root `toybox-0.8.14` and exactly the PAX comment
  `b7ec52ac35e075caffca5d330995d44e8dbfc8c3` on each parsed member.
  Only `www/toycans.png` may exceed 1 MiB, up to 1,273,196 bytes.
- Require the five test aliases for sha224sum, sha256sum, sha384sum,
  sha3sum and sha512sum pointing to `sha1sum.test` in tests, and
  `www/index.html` pointing to `about.html`. Require regular sibling
  targets and no link ancestors. Create these exact six links last
  without opening them. No hard links, substitutions or omitted members.

Success prints a research receipt identical to the fresh child's
`receipt.json`. Inspect the sibling `source/` privately. The receipt
lists link paths and literal targets separately from file hashes and modes.
Failures leave any partial work for inspection. Usage exits 64, policy
rejections 2, I/O failures 1 and interruption 130. Never resume into an
existing child. Keep the stable-ancestor and no-competing-writer assumptions.
The [actual comparison](../../../../docs/evidence/wc-intake/real.json)
checked all 639 members including the root. This private copy carries no
execution approval. The owner recipe extract phase remains blocked.

## Preflight the owner extraction inputs

Run the opt-in source preflight from the Origins root with the same physical
absolute archive path used above. It reads the archive into the existing
validated Toybox plan and writes only one JSON object to standard output.

```sh
python3 -B tools/prepare_toybox.py --wc-preflight "$archive"
```

The [preflight](../../../../tools/wc_preflight.py) requires the exact
source.kv, miniconfig, package.mk.in and phases.sh.in bytes for this draft.
It checks the archive pin and complete member policy before checking twelve
regular members. These include wc.c, LICENSE, the upstream wc tests,
main.c, toys.h, Config.in, lib/toyflags.h, genconfig.sh, make.sh,
portability.sh, kconfig.c and mkflags.c. Paths, sizes and SHA-256 digests
appear in sorted recipe and member rows. Required members cannot be replaced
with directories or links. The result is deterministic for the selected inputs.

The owner_extraction object maps the archive root toybox-0.8.14 to the
literal destination WRKDIR/source. It is a fact for the later
[pkg-mgr binding](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
The preflight creates no work tree and does not run extraction, generators,
Make or a recipe phase. Its status is source-preflight-only. Source authority
remains not-enrolled and the SDK remains unbound. The member list identifies
required source inputs without claiming a complete compiler or SDK closure.

Keep the JSON with the command, selected recipe revision and archive identity
when proposing an isolated pkg-mgr extract. That later plan must bind an owned
private WRKDIR, preserve the whole validated archive tree and its six links,
and retain the existing source and native gates. Recipe extract still exits 2.
Usage exits 64, rejected inputs 2, I/O failures 1 and interruption 130.
The [synthetic tests](../../../../tests/test_toybox_intake.py) exercise these
refusals and check that ordinary research intake keeps its existing path.

## Selected producer contracts

This comparison uses public Aether revision
[`61e74f0`](https://github.com/gonz0w/Aether/tree/61e74f08eb072273a8d5db2456c6087fcf6f6506).
It describes the earlier system development path for Toybox 0.8.14.
The [private registration rehearsal](#private-registration-rehearsal)
below used the Origins recipe and a separate pkg-mgr entry point.

### Standalone build and source identity

The [userland builder](https://github.com/gonz0w/Aether/blob/61e74f08eb072273a8d5db2456c6087fcf6f6506/userland/experiments/package-hash-fit/build.py)
has a `development-wc` profile. It requires a single `APPLET(wc)`, emits
package members and binds the stripped ELF to the tool and source receipt.
The [0.8.14 source lock](https://github.com/gonz0w/Aether/blob/61e74f08eb072273a8d5db2456c6087fcf6f6506/userland/experiments/toybox-reference/source.lock.json)
selects the unchanged Toybox archive with no patches. Its source hash
matches this recipe. The builder's separate candidate option selects a
later source and does not select it for this draft.

The earlier copied headers and recording tests below cover only host
behavior. Keep source authentication, updates and license review under
[the source handoff](../../../../docs/contracts/FIRST-HANDOFF.md#toybox-vanilla-source-and-concrete-selections).

### Frame and notice limits

The [package composer](https://github.com/gonz0w/Aether/blob/61e74f08eb072273a8d5db2456c6087fcf6f6506/pkg-mgr/development_bundle.py)
and [Owner parser](https://github.com/gonz0w/Aether/blob/61e74f08eb072273a8d5db2456c6087fcf6f6506/pkg-mgr/development.rs)
use these limits for the unconfigured base development reference.

| Package | Frame tag | Maximum frame bytes | Notice bytes |
| --- | --- | ---: | ---: |
| bytecount | AEDEV001 | 49,152 | 1,286 |
| wc | AEDEVWC1 | 102,400 | 666 |
| toybox-dev | AEDEVGC1 | 200,704 | 18,652 |

Each frame has a 64-byte header and six nonempty members in order, the ELF,
notice, descriptor, package record, native target and file modes. All three
frames together may use 352,256 bytes. The wc frame leaves at most
**101,670 bytes** for its ELF and four metadata members after subtracting
the header and notice from 102,400. The actual members determine fit.
The old 49,152-byte wc proposal is historical.

The wc notice must be exactly the pinned 666-byte LICENSE. Appending the
[17,986-byte GPL text](../../toybox/0.8.14/files/gpl-2.0.txt) to that member
would fail its length and digest checks. Keep the GPL text available for
legacy kconfig and build-tool review, then resolve any additional source
or distribution notice obligations with the owner. Frame fit cannot settle
license obligations.

The composer records the wc executable as `usr/local/bin/wc` at 0755 and
its LICENSE as `usr/local/share/licenses/wc/LICENSE` at 0644. This draft
still declares `PREFIX := /usr`. Before staging, the consumer must bind
that authoring prefix to the selected record layout and verify one wc
command owner with pkg-mgr's complete sorted owners export. Include
controls for another provider, an alias and a changed executable mode.

### Import, execution and installed identity

The reference contains three packages. The launcher imports bytecount and
wc in the first session, imports toybox-dev in the install session and
reopens all three in the cold session. Its restricted wc invocation is
`/pkg/wc -l` with redirected home input. Inspect the
[launcher checks](https://github.com/gonz0w/Aether/blob/61e74f08eb072273a8d5db2456c6087fcf6f6506/sys-init/scripts/run-development.py)
and [ticket controls](https://github.com/gonz0w/Aether/blob/61e74f08eb072273a8d5db2456c6087fcf6f6506/userland/experiments/filesystem-service/development-store.rs)
for the selected profile. Denied forms must obtain no tool ticket or
package execution. Reclaim every shell child created before refusal.

The [installed identity reader](https://github.com/gonz0w/Aether/blob/61e74f08eb072273a8d5db2456c6087fcf6f6506/sys-init/docs/DEVELOPMENT-IMAGE.md#inspect-installed-package-identities)
is opt-in. It binds independent ISO, envelope, instrumented Owner and
reference pins. It verifies bytecount before wc import, then both packages
after import, during install and after cold reopen. Installed identity
covers the six members without the frame header and requires successful
comparison and handle close. A future campaign still needs approval,
per-command timing, clean export, stopped-media identity and full cleanup.

### Private registration rehearsal

On 2026-12-27, [Origins #59](https://github.com/gonz0w/Aether-origins/issues/59)
reviewed the [f1c7d86 inputs](https://github.com/gonz0w/Aether-origins/tree/f1c7d867e056ac93489bd36849e618c0864bee7a/packages/base/wc/0.8.14)
against [Aether 6c5ad44](https://github.com/gonz0w/Aether/blob/6c5ad4423e4f07161f4797e89ca3aba6f9f31257/pkg-mgr/docs/ORIGINS-CHOICES.md#rehearse-the-complete-standalone-wc-handoff).
The approved offline run preceded a Make diagnostics fix. Synthetic
controls covered that fix. Each fresh run requires separate approval.

Make resolved the pinned draft with an explicit recipe directory and
local archive. pkg-mgr verified extraction and ran configure and build
with sandboxed host generators. Six fresh headers matched their pins.
Only the exact pre-link stop and a single `APPLET(wc)` allowed pkg-mgr
to continue. It linked a clean copy of the same vanilla source against
the guarded target SDK with 54 ordered inputs including startup objects,
Aether providers and libc. Both ELF files passed the host loader checks.

The private root mapped `/usr` to `stage/wc/usr/local`. The v2 record,
staged bytes, modes and sorted owners matched the two paths above.
Only wc owned the command. No package dependencies were declared.
Controls rejected a competing provider, another wc path, an alias and
mode drift. The 97,360-byte stripped ELF, 666-byte notice, four metadata
members and header totaled 100,134 bytes by calculation, leaving 2,266
bytes under the development limit. No frame was published.

### Remaining recipe phases

Generic extraction, target tests and stage-install still return exit 2.
The draft alone stops before linking. The owner rehearsal ends at private
registration. It does not establish guest behavior, source admission,
redistribution approval or a release.

## Host evidence

The [recording tests](../../../../docs/evidence/wc/focused-green.log)
use synthetic tools only. A separate [host replay](../../../../docs/evidence/wc/observe.py.txt)
copied retained reference text into private scratch, replaced both
upstream generators with true and used Clang only as a preprocessor.
The adjusted config matched byte for byte and the table contained only
wc. The historical headers came from a reference build. The private
registration rehearsal used fresh headers instead.
