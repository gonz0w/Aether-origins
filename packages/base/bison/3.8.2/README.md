# GNU Bison 3.8.2 parser generator

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/bison
python3 -B tools/package_choices.py base/bison --profile lean
```

The draft stages usr/bin/bison and required runtime data under
usr/share/bison. Scoped upstream install targets retain the skeletons,
M4 macros, stylesheet and XSLT transformations. Lean retains all these
files and COPYING under usr/share/licenses/bison. ORIGINS_DOCS=yes adds
the prebuilt doc/bison.1 manual under usr/share/man/man1. The draft omits
the yacc alias, liby and example programs.

Bind the [owner environment](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam)
with absolute BUILD_SHELL, GNU MAKE and GNU M4 wrappers, target compiler,
archiver and ranlib, explicit flags and build and host triples. Configure
records the M4 path for runtime use. Bind that path on the target and retain
the host tool identity separately. Review optional library probes and link
requirements against the confined target SDK. Bind CXX and CXXFLAGS
for target probes and LEX and YACC wrappers for host discovery. NLS is disabled.

A small appended Make rule selects lib/ entries from upstream's configured
BUILT_SOURCES before compiling src/bison. This generates gnulib headers
without the example programs in the upstream all target. Use GNU Make.
Preserve release timestamps and shipped parser and scanner sources to avoid
regeneration cycles. The owner must prevent ambient generator fallback and
review any cross-compilation probe answers.

Staging uses four upstream data install targets in a fresh private DESTDIR.
It checks representative support files, then copies the command and notices.
The owner must inspect the complete manifest and confine every subprocess.
Failed stages remain for inspection and require fresh work for retry.

Source admission, GPL and skeleton exception review, extraction, native M4
and process support, parser generation and target compilation tests and
pkg-mgr integration remain open. Synthetic checks cannot establish usable
native tools.
