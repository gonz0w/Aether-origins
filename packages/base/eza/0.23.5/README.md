# eza 0.23.5

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/eza
python3 -B tools/package_choices.py base/eza --profile lean
```

Use src/main.rs with the shipped Rust 1.90 toolchain declaration.
Bind the toolchain directly and prevent automatic installation.
Keep the default git feature and upstream release profile. The root
build.rs writes version text under Cargo's OUT_DIR. Keep the source
outside a Git checkout and deny VCS access during the build.

Retain LICENSE.txt and the original EUPL-1.2, MIT and CC-BY-4.0 files
under LICENSES. Verify permissions, symbolic links, terminal output and
Git status handling on Aether.

Follow the [offline Cargo contract](../../../../docs/contracts/PACKAGE-TREE.md#rust-file-tools).
Both profiles stage usr/bin/eza, licenses and dependency notices.
Lean omits only README.md. Recheck the archive, lock, features, build
inputs and notices on updates. Only recording tools exercise this draft.
Source admission, dependency review and native support remain open.
