# duf 0.9.1

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/duf
python3 -B tools/package_choices.py base/duf --profile lean
```

Build the module root with main.go and the shipped Go 1.23.0
directive. Set main.Version to 0.9.1 and leave main.CommitSHA empty.
Do not run release hooks or rewrite the module graph. Keep LICENSE
as license.txt. Verify native mount enumeration, filesystem usage
and output formats before use. The pinned source supplies no dedicated
Aether mount implementation. Leave df unchanged.

Follow the [offline Go contract](../../../../docs/contracts/PACKAGE-TREE.md#go-storage-tools).
Both profiles stage usr/bin/duf, license.txt and dependencies.txt.
Lean omits only README.md. Recheck the archive, module requirements,
checksums, version and notices on updates. Only recording tools exercise
this draft. Source admission, dependency review and native support remain open.
