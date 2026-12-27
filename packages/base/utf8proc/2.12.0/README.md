# utf8proc 2.12.0 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [tag archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/utf8proc
python3 -B tools/package_choices.py base/utf8proc --profile lean
```

Build the utf8proc target with the shipped utf8proc_data.c. Disable
installation and tests. The upstream testing path downloads Unicode
fixtures, so it must remain off for this offline draft. Stage
usr/lib/libutf8proc.a and usr/include/utf8proc.h. Consumers should
carry the UTF8PROC_STATIC definition from the upstream CMake target.
Retain all of LICENSE.md, including the Unicode data terms.

The notice lives at usr/share/licenses/utf8proc/license.txt. ORIGINS_DOCS=yes
also copies README.md to usr/share/doc/utf8proc/README.md. Lean omits only
that file. Use utf8proc-2.12.0.tar.gz as the local name for the pinned archive.

Follow the [CMake and SDK requirements](../../../../docs/contracts/PACKAGE-TREE.md#data-libraries).
Source admission, license review, extraction, target header and link checks,
normalization and character property checks and pkg-mgr integration
remain open.
