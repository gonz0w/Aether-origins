# fd 10.5.0

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/fd
python3 -B tools/package_choices.py base/fd --profile lean
```

Use package fd-find and src/main.rs from fd-10.5.0. The manifest
requires Rust 1.90.0 or newer. Preserve the release profile with LTO,
stripping and one codegen unit. Leave completions enabled and jemalloc
off. Do not generate or install shell integrations. Retain LICENSE-MIT
and LICENSE-APACHE. Check hidden paths, ignore files, symlink traversal
and child execution policy before native use.

Follow the [offline Cargo contract](../../../../docs/contracts/PACKAGE-TREE.md#rust-search-tools).
Both profiles stage usr/bin/fd, licenses and dependency notices.
Lean omits only README.md. Recheck the archive, lock, Cargo configuration,
features and notices on updates. Only recording tools exercise this draft.
Source admission, dependency review and native support remain open.
