# GNU Make 4.4.1

SPDX-License-Identifier: BSD-2-Clause (this draft).

This [source pin](source.kv) and the two .in files propose a vanilla
development package. Follow the [package contract](../../../../docs/contracts/PACKAGE-TREE.md).
The package manager still uses GNU Make on the build machine. The target
can start without an installed Make because the release contains build.sh.

## Inputs and choices

Use an isolated in-tree build. Bind BUILD_SHELL, BUILD_TRIPLE, HOST_TRIPLE,
CC, AR, RANLIB, CFLAGS, CPPFLAGS and LDFLAGS through the owner adapter.
Require a clean environment with pinned utilities including sed, tr, grep,
mkdir and mv. Audit configure probes and the generated build.cfg before
bootstrap. Upstream sources that file, evaluates the prefix and splits tool
and flag values into shell words. Use simple absolute wrapper names and
reviewed flags. Keep SDK paths and complex arguments inside those wrappers.
The recorder only tests transfer to the shell. It cannot establish that
upstream handles arbitrary paths or flag strings.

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
Both extraction and target testing stop explicitly today.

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
before writing a header. Test the real function and its callers with a
present template, prior good header and failed input before accepting
any change. No Make source or recipe exception is selected.

| Step | Bindings and checks |
| --- | --- |
| Bootstrap shell | Qualify [dash](../../dash/0.5.13.5/README.md) for shell functions, dot loading, command substitution, positional parameters, redirection and child failures. The import experiment used Zsh. Test both the configured shell and the interpreter selected by generated config.status. |
| GNU build.sh | Requires sed, tr, grep, mkdir, mv, CC and AR. The 19 applets include the four file/text tools other than grep. Check multiline sed branching, reading an include file, tr ranges and substitutions, mkdir -p and mv -f. Verify that a missing grep fails preflight. Its use in a conditional can otherwise treat an execution error like a non-match. |
| Configure and generated files | Audit the actual configured path separately. The release script contains probes or branches using awk, grep with extended patterns, expr, ln, rmdir, sleep, touch and uname. Check whether each branch runs before adding commands. Confirm the resulting headers, build.cfg, paths and compiler identities. |
| Stage | The draft uses mkdir, cp and chmod. Test fresh directories, exact mode, retained notices and failed writes. |
| [pkg-mgr phases](https://github.com/gonz0w/Aether/blob/b46c1bb921b07675b62d8b12ed5a258eb3650151/pkg-mgr/mk/phase.sh) | The manifest phase uses cut -f3 on tab-separated hash rows. Require exact paths including spaces, failure on unreadable input and no published manifest on failure. GNU Make is still needed to orchestrate these phases. |
| [Root and manifest checks](https://github.com/gonz0w/Aether/blob/b46c1bb921b07675b62d8b12ed5a258eb3650151/pkg-mgr/mk/verify-metadata.sh) | Bind [mawk](../../mawk/1.3.4-20260302/source.kv) for awk and test the selected basename, dirname, cat, id, ls, find, wc, tr, mktemp, sed, sort, sha256sum, mv and rm. Check physical paths, numeric ownership, find -exec batching, byte counts, C-locale order, hash read errors and failed publication. |

The [native import path](https://github.com/gonz0w/Aether/blob/b46c1bb921b07675b62d8b12ed5a258eb3650151/pkg-mgr/mk/binary.sh)
compares target records directly. Its host fallback uses uname. Keep host
probes out of native identity decisions. The [script trial](../../../README.md#match-the-aether-build)
also needs cmp and stat and applies two system-owned Toybox adaptations.
Keep those separate from vanilla sources. The audit covers static inputs
only. A native run must still demonstrate the actual utility closure,
including configure and config.status, with ambient host tools unavailable.

## Native acceptance

Run the [two-file C example](../../../BUILD-TOOLS.md#first-c-build) offline.
Check target shell lookup, quoting, child failures, timestamp resolution and
a no-op rebuild. Confirm that disabling documentation leaves the executable
and notices intact. Require owner review of runtime, SDK, installation and
test evidence. Synthetic stage checks grant no installation authority.
