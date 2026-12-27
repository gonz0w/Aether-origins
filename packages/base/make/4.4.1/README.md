# GNU Make 4.4.1

SPDX-License-Identifier: BSD-2-Clause (this draft).

This [source pin](source.kv) and the two .in files propose a vanilla
development package. Follow the [package contract](../../../../docs/contracts/PACKAGE-TREE.md).
The package manager still uses GNU Make on the build machine. The target
can start without an installed Make because the release contains build.sh.

## What works

[Offline build evidence](../../../../docs/evidence/make-bootstrap/RESULTS.md)
covers a staged arm64 Mac build, an incremental C build and an x86-64
cross-link against Aether's guarded SDK. The 296,016-byte stripped ELF
exceeds the original three-package image's 176 KiB execution limit.

The [Aether disk trial](../../../../docs/evidence/make-disk/RESULTS.md)
used this exact source record and an offline copy of the vanilla archive.
Aether's builder produced a separate read-only package disk. The guest
installed Make and ran `/pkg/make --version` again after a cold boot with
that disk removed. That profile permits only the version probe. The
[compiler image](../../../BUILD-TOOLS.md#first-c-build) supports direct
compiler recipes with its own embedded Make package.
See the [pkg-mgr handoff](../../../../docs/PKG-MGR.md#read-only-make-disk)
for the supported profile and how it differs from this draft.

For inspection only, with an owned mode 0700 private parent, run

```sh
python3 -B tools/prepare_make.py "$archive" "$parent" > "$receipt"
```

Use absolute physical input and parent paths and a new receipt path outside
the extraction tree. The [helper](../../../../tools/prepare_make.py) checks
the exact size, SHA-256, member bounds and paths, rejects links and writes
a new private source tree and receipt. It never runs the source. The
signature matches the 2023 release but the signing subkey has expired.
Cam allowed isolated offline tests of these exact bytes. The source
record stays deferred. Do not infer general execution authority.

## Inputs and choices

Use an isolated in-tree build. Bind BUILD_SHELL, BUILD_TRIPLE, HOST_TRIPLE,
CC, CXX, AR, RANLIB, CFLAGS, CPPFLAGS and LDFLAGS through the owner adapter.
Set CXX=false for the C-only experiment. Otherwise configure can discover
a host C++ compiler and embed its name as the target default. Bind a
reviewed compiler instead when enabling C++ workflows.
Require a clean environment with pinned utilities including sed, tr, grep,
mkdir and mv. Audit configure probes and the generated build.cfg before
bootstrap. Upstream sources that file, evaluates the prefix and splits tool
and flag values into shell words. Use simple absolute wrapper names and
reviewed flags. Keep SDK paths and complex arguments inside those wrappers.
The evidence covers simple paths and explicitly bound flags only.

The draft disables translations, Guile, dynamic loading and dependency
tracking for Make's own build. Use a single bootstrap job. Keep OUTDIR
unset and use an empty site configuration. Inspect libgnu.a and verify the
resulting make executable against the target ABI before staging. The
private payload requires a fresh usr directory under ROOT/stage/make.

| File under /usr | Selection |
| --- | --- |
| bin/make | Required executable |
| share/licenses/make/copying.txt | Required upstream COPYING |
| share/man/man1/make.1 | ORIGINS_DOCS=yes by default, omit with no |

No plugin header, Info tree or locales are selected. Confirm GPL-3.0-or-later,
bundled terms, corresponding source and all required notices before distribution.
Review each new release against the [source evidence](../../../../docs/evidence/build-tools/observations.json),
including build.cfg.in, build.sh, configure options and payload paths.
Authenticate the release and bind extraction before executing upstream.
The owner extract and target test phases still stop explicitly.

## Bootstrap utilities

The [command audit](../../../../docs/evidence/llvm-core/inspection.json)
compares this release with Aether's
[19-applet import selection](https://github.com/gonz0w/Aether/blob/b46c1bb921b07675b62d8b12ed5a258eb3650151/userland/experiments/package-hash-fit/miniconfig-state-import).
That selection belongs to a separate experiment. The [Origins Toybox draft](../../toybox/0.8.14/README.md)
selects only six applets. Neither currently supplies **grep** or **cut**.
The [development pair](../../toybox-dev/0.8.14/README.md) selects both
from the same upstream release. Host reference tests cover the header
decision, first substitutions and manifest projection. The
[late read controls](../../toybox-dev/0.8.14/README.md#failed-read-controls)
found that grep can report a read error as a match or a non-match.
Require a truthful command status and a caller that checks it before
trusting any generated header.

The [isolated comparison](../../toybox-dev/0.8.14/README.md#isolated-comparison)
tested the decision in a shell model. In build.sh the grep command
followed by && return 0 skips a disabled header on a match. A read
error falls through to the same branch as a miss. Even the corrected
grep cannot prevent generation in that branch. Accept 0 for skip and
1 for generate. Propagate every other status out of the entire bootstrap
before writing a header.

The [opt-in research correction](files/grep-status.patch) changes only
this branch in build.sh (GPL-3.0-or-later, same terms as that file).
Origins owns the experiment. Keep the patch phase empty by default.
[Comparison and hashes](../../../../docs/evidence/make-bootstrap/RESULTS.md#header-decision)
bind the archive, single patch and corrected script. Drop the patch
when upstream propagates errors and the same controls pass. No upstream
submission or permission to distribute a patched package is implied.

Both tested configurations generated alloca.h, fnmatch.h and glob.h.
The first uses the GL_GENERATE_ALLOCA_H_FALSE row in config.status.
The other two probes found no disabling row. All use a filename argument.
The fixed native stdin command for STDIO_H covers none of these paths.

| Step | Bindings and checks |
| --- | --- |
| Bootstrap shell | Dash is parked. Test the [sh-mode candidate](../../../SHELL-CORE.md#shell-entry-points) for functions, dot loading, command substitution, positional parameters, redirection and child failures. Check BUILD_SHELL, generated config.status and recipe shell separately. |
| GNU build.sh | Requires sed, tr, grep, mkdir, mv, CC and AR. The 19 applets include the four file/text tools other than grep. Check multiline sed branching, reading an include file, tr ranges and substitutions, mkdir -p and mv -f. Verify that a missing grep fails preflight. Its use in a conditional can otherwise treat an execution error like a non-match. |
| Configure and generated files | Audit the actual configured path separately. The release script contains probes or branches using awk, grep with extended patterns, expr, ln, rmdir, sleep, touch and uname. Check whether each branch runs before adding commands. Confirm the resulting headers, build.cfg, paths and compiler identities. |
| Stage | The draft uses mkdir, cp and chmod. Test fresh directories, exact mode, retained notices and failed writes. |
| [pkg-mgr phases](https://github.com/gonz0w/Aether/blob/b46c1bb921b07675b62d8b12ed5a258eb3650151/pkg-mgr/mk/phase.sh) | The manifest phase uses cut -f3 on tab-separated hash rows. Require exact paths including spaces, failure on unreadable input and no published manifest on failure. GNU Make is still needed to orchestrate these phases. |
| [Root and manifest checks](https://github.com/gonz0w/Aether/blob/b46c1bb921b07675b62d8b12ed5a258eb3650151/pkg-mgr/mk/verify-metadata.sh) | Bind [mawk](../../mawk/1.3.4-20260302/source.kv) for awk and test the selected basename, dirname, cat, id, ls, find, wc, tr, mktemp, sed, sort, sha256sum, mv and rm. Check physical paths, numeric ownership, find -exec batching, byte counts, C-locale order, hash read errors and failed publication. |

The [native import path](https://github.com/gonz0w/Aether/blob/b46c1bb921b07675b62d8b12ed5a258eb3650151/pkg-mgr/mk/binary.sh)
compares target records directly. Its host fallback uses uname. Keep host
probes out of native identity decisions. The [script trial](../../../README.md#match-the-aether-build)
also needs cmp and stat and applies two system-owned Toybox adaptations.
Keep those separate from vanilla sources. That utility audit covers static inputs only. A native run must still demonstrate the actual utility closure,
including configure and config.status, with ambient host tools unavailable.

## Native acceptance

To qualify builds, run the [two-file C example](../../../BUILD-TOOLS.md#first-c-build) offline.
Check target shell lookup, quoting, child failures, timestamp resolution and
a no-op rebuild. Confirm that disabling documentation leaves the executable
and notices intact. Require owner review of runtime, SDK, installation and
test evidence. Synthetic stage checks grant no installation authority.
