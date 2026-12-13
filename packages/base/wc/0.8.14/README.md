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

## What the system owners need

These are the original pre-integration requirements at Aether 7e10276.
See the [updated results and limits](../../../../docs/PKG-MGR.md#second-command-standalone-wc)
for the later system build, revised size bounds and remaining Origins work.

1. Resolve [source authentication, updates and license review](../../../../docs/contracts/FIRST-HANDOFF.md#toybox-vanilla-source-and-concrete-selections).
   The [archive inspection](../../../../docs/evidence/wc/observations.json)
   found 596 files, 37 directories and six relative symlinks under tests
   and www. The PAX comment matches the creator commit. The website PNG is
   1,273,196 bytes. Keep the original archive. The dash-only extractor
   rejects this layout. Agree a bounded Toybox materialization with pkg-mgr
   before execution. Never silently discard members or follow links.
2. In userland, add a standalone development target. The [native Toybox builder](https://github.com/gonz0w/Aether/blob/7e1027638d7d82fafde63b9ccf60a156f2592ee8/userland/experiments/package-hash-fit/build.py)
   exposes only dirname and sha256sum as standalone choices. Its state-import
   profile includes wc in a 19-command dispatcher. Use the wc table above,
   main.c, toys/posix/wc.c and reviewed lib sources. Bind generated headers,
   host tools, version, actual compiler and linker flags, static x86_64
   Aether startup objects, guarded libc and the development descriptor
   providers. Check symbol closure, stack, allocation, locale, umask,
   input reads, diagnostics, buffered output and exit status. Deny extra
   filesystem, process, device and network authority.
3. Measure the final ELF. Under the current 49,152-byte limit, subtract
   the 64-byte header and upstream 666-byte LICENSE. At most **48,422 bytes**
   remain for the ELF, descriptor, record, target and modes together.
   Keep the [17,986-byte GPL text](../../toybox/0.8.14/files/gpl-2.0.txt)
   available for legacy kconfig source and build-tool review. If also
   carried in the guest, the remaining budget drops to 30,436 bytes
   before any added framing. The current envelope has one notice slot.
   Actual fit and notice placement are open.
4. pkg-mgr and sys-init need a distinct wc record, complete bundle digest
   and second image input. Userland needs separate installed state and an
   exact launcher rule. Maintain verified disk rereads, fail closed on
   partial imports or corruption, and keep the bytecount record intact.
   Run the [guest checks](../../../../docs/PKG-MGR.md#second-command-standalone-wc)
   after owner integration. No new installer, distribution protocol or
   source trust root is selected here.

## Host evidence

The [recording tests](../../../../docs/evidence/wc/focused-green.log)
use synthetic tools only. A separate [host replay](../../../../docs/evidence/wc/observe.py.txt)
copied retained reference text into private scratch, replaced both
upstream generators with true and used Clang only as a preprocessor.
The adjusted config matched byte for byte and the table contained only
wc. The historical headers came from a reference build. Repeat with
fresh target-generated headers and the selected SDK before admission.
