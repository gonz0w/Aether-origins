# IANA tzdata 2026f rule inputs

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/tzdata
python3 -B tools/package_choices.py base/tzdata --profile lean
```

Preserve 18 shipped inputs for later civil time rule generation. These are
version, Makefile, the seven region files, etcetera, factory, backward,
iso3166.tab, zone.tab, zone1970.tab, zonenow.tab, ziguard.awk and zishrink.awk.
The selection follows the release Makefile's default region and backward
inputs and keeps its tables and transformation scripts. Configure and
build validate every selected file and LICENSE. They compare version with
the exact bytes `2026f\n`, including the trailing newline, without invoking
zic, awk, Make or another build tool. The owner binds the original archive,
extracted source, private staging root and the shell, cmp, copy, chmod and
directory tools used by the phases. The archive has files at its root and
needs owner materialization in the private source directory.

Stage the 18 inputs unchanged under usr/share/origins/tzdata with mode
0644. Keep LICENSE under usr/share/licenses/tzdata in both profiles and
preserve embedded notices. The default also copies README to
usr/share/doc/tzdata/README. Lean omits only that overview.

Keep these rules separate from the matching
[tzcode 2026f compiler sources](../../tzcode/2026f/README.md). A later consumer
must verify both release markers, bind the host zic and awk providers and
select its private output path before generating TZif data. The full
Makefile contains targets needing omitted files, so this subset supports
no general Make invocation by itself. Leap-second files, backzone variants,
a default zone and system time configuration remain outside this selection.
No TZif file or localtime link is generated or installed.

Source admission, selected file terms, parser compatibility, rule freshness,
output limits and native civil time behavior remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary recipe checks use synthetic files and execute no upstream code.
