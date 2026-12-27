# Ninja 1.13.2 command

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [tag archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/ninja
python3 -B tools/package_choices.py base/ninja --use=+pselect,-docs
```

Use a pinned CMAKE wrapper, CMAKE_TOOLCHAIN_FILE and host MAKE wrapper.
The Unix Makefiles generator builds the ninja target serially without
requiring an installed Ninja or running the newly built command. Each
selection needs a fresh WRKDIR/build. Bind a target C++ toolchain, runtime,
flags, shell and host utilities under the [owner contract](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Review effective probe results, including optional link-time optimization
and browse support. Configure probes src/inline.sh and browse can require
Python at runtime. Keep host fallback and network access blocked. Tests
and their GoogleTest download path are disabled. Use the shipped lexer
and depfile parser without re2c regeneration.

ORIGINS_PSELECT defaults to no, allowing the upstream ppoll probe.
+pselect forces the upstream pselect choice. This requires SDK and
runtime validation. Stage usr/bin/ninja and mandatory COPYING under
usr/share/licenses/ninja. ORIGINS_DOCS=yes retains doc/manual.asciidoc
in usr/share/doc/ninja as source text. Lean omits it.

Source admission, Apache-2.0 and bundled terms, safe extraction, native
process and filesystem support, incremental builds and failure tests
remain open.
