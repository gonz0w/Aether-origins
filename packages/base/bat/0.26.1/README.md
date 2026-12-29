# bat 0.26.1

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/bat
python3 -B tools/package_choices.py base/bat --profile lean
```

Use src/bin/bat/main.rs with Rust 1.87 or newer. Keep the application
and git defaults and the upstream release profile. Preserve LICENSE-MIT,
LICENSE-APACHE and NOTICE.

Keep the shipped syntax, theme and acknowledgement binaries. Verify
their provenance and licenses separately. Do not fetch submodules or
rebuild those assets. The upstream build/main.rs still uses the manual
and completion templates in lean mode. Clear BAT_ASSETS_GEN_DIR,
PROJECT_NAME and PROJECT_EXECUTABLE so the upstream defaults apply.
Check how the build host selects syntax mappings for the target before
cross-compiling. Verify paging, highlighting and Git behavior on Aether.

Follow the [offline Cargo contract](../../../../docs/contracts/PACKAGE-TREE.md#rust-file-tools).
Both profiles stage usr/bin/bat, licenses and dependency notices.
Lean omits only README.md. Recheck the archive, lock, features, build
inputs and notices on updates. Only recording tools exercise this draft.
Source admission, dependency review and native support remain open.
