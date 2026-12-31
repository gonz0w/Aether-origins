# dust 1.2.8

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/dust
python3 -B tools/package_choices.py base/dust --profile lean
```

Follow the [offline Cargo contract](../../../../docs/contracts/PACKAGE-TREE.md#rust-diagnostics).
Select package `du-dust` and binary `dust`. Keep the upstream Rust 2024
edition, default features and release settings, including LTO and stripping.
Verify the full archive and all 113 registry entries in Cargo.lock before use.

Allow space for a fresh writable copy under `WRKDIR/build/source`.
The upstream build script includes src/cli.rs and rewrites five completions
and man-page/dust.1 in that copy. Keep these outputs private in both profiles.
Recheck the generated paths, build inputs, lock and licenses on updates.

Both profiles stage usr/bin/dust, the Apache-2.0 LICENSE and dependency
notices. Lean omits only README.md. Only recording tools exercise this
draft. Source admission, dependency and license review, native filesystem
support and runtime access decisions remain open.
