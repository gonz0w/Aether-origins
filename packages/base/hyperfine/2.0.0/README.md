# hyperfine 2.0.0

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/hyperfine
python3 -B tools/package_choices.py base/hyperfine --profile lean
```

Use Rust 1.97.0 or newer with src/main.rs and the shipped release
profile. Keep src/cli.rs for build.rs. Clear SHELL_COMPLETIONS_DIR
to keep completion generation under Cargo's private OUT_DIR. Retain
LICENSE-MIT and LICENSE-APACHE. Check shell selection, child process
handling and timing support before benchmarking on Aether.

Follow the [offline Cargo contract](../../../../docs/contracts/PACKAGE-TREE.md#rust-diagnostics).
Both profiles stage usr/bin/hyperfine, licenses and dependency notices.
Lean omits only README.md. Recheck the archive, lock, features, build
inputs and notices on updates. Only recording tools exercise this draft.
Source admission, dependency review and native support remain open.
