# IANA tzcode 2026f source input

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/tzcode
python3 -B tools/package_choices.py base/tzcode --profile lean
```

Preserve the five shipped inputs version, Makefile, zic.c, private.h and
tzfile.h for a later zic compiler build. Configure and build validate each
selected file and LICENSE. They compare version with the exact bytes
`2026f\n`, including the trailing newline, without running upstream code.
The owner binds the original archive, extracted source, private staging
root and the shell, cmp, copy, chmod and directory tools used by the phases.
The upstream archive has files at its root. The owner must materialize them
in the private source directory.

Stage the five inputs unchanged under usr/share/origins/tzcode with mode
0644. Keep LICENSE under usr/share/licenses/tzcode in both profiles and
preserve embedded notices. The default also copies README to
usr/share/doc/tzcode/README. Lean omits only that overview.

The release Makefile declares zic.o as the zic link input and generates
version.h and tzdir.h. A consumer must bind the compiler and other tools,
choose its private generated-header paths and review the generated values
before any build. The selection supplies no generated headers, executable,
libc time routines, default zone or system configuration. The full Makefile
also has targets requiring omitted files, so this staged subset does not
support every upstream target.

Keep these inputs separate from the matching
[tzdata 2026f rules](../../tzdata/2026f/README.md). Any later consumer must
verify both release markers and handle their shared root names explicitly.
Source admission, selected file terms, compiler providers, civil time
behavior and native integration remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary recipe checks use synthetic files and execute no upstream code.
