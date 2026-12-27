# jq 1.8.2 JSON command

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/jq
python3 -B tools/package_choices.py base/jq --use=-decnum,-docs
```

ORIGINS_DECNUM defaults to yes and preserves upstream decimal-number support.
The -decnum choice passes --enable-decnum=no. Retain the complete COPYING
notice, including the bundled decNumber terms, for both selections.
ORIGINS_DOCS=yes adds the prebuilt jq.1 manual. Lean omits that manual.
Stage usr/bin/jq and usr/share/licenses/jq/copying.txt. Static linkage
also requires the provider's copying.txt and authors.txt from
ONIG_PREFIX/share/licenses/oniguruma. Keep both under usr/share/licenses/jq
with the oniguruma- prefix even in lean mode.

Bind an explicit target ONIG_PREFIX containing include/oniguruma.h and
lib/libonig.a. Its path must contain only letters, digits, slash, dot,
underscore or hyphen because upstream inserts it into Make flags. The
prefix must have no libonig.so or libonig.la. Use a stable, non-sensitive
path because jq records configure options in src/config_opts.inc.
The SDK must provide ONIG_STATIC for static consumption. Pin the provider, headers,
archive and any transitive link inputs. There is no bundled fallback.
Configure runs without recursion, then the draft checks that generated
Makefile branches leave vendor Oniguruma disabled and record external
paths and HAVE_LIBONIG. A failed probe or feature mismatch stops the phase.

The draft links libjq statically and keeps its archive in the build tree.
Verify that jq is the linked command and carries no libtool wrapper.
Other runtime libraries can remain dynamic and require link inspection.
It stages no libjq development package. Build the shipped parser and lexer
sources with maintainer mode disabled. Prepare builtin, configuration and
version includes before the command target. Pin all required host utilities
including od, sed, xargs and the shell used by scripts/version.

Follow the [owner environment](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam)
for BUILD_SHELL, MAKE, CC, AR, RANLIB, explicit flags and triples. Bind a
host YACC wrapper for configure discovery. Keep library discovery confined
to the target SDK and review POSIX, math and threading probes. Each choice
needs a fresh build and private stage, retaining failed work for inspection.

Source admission, MIT and bundled terms, safe extraction, native regex and
JSON behavior, malformed-input tests, numeric-option semantics, target link
inspection and pkg-mgr integration remain open.
