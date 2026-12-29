# ripgrep 15.2.0

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/ripgrep
python3 -B tools/package_choices.py base/ripgrep --profile lean
```

Use the ripgrep package and crates/core/main.rs from ripgrep-15.2.0.
The manifest requires Rust 1.85 or newer. Keep the standard release
profile with debug level 1 and leave optional PCRE2 off. The root
build.rs attempts a Git revision lookup. Omit Git from PATH, exclude
checkout metadata and clear RIPGREP_BUILD_GIT_HASH. Retain COPYING,
LICENSE-MIT and UNLICENSE. Check ignore rules, byte searches, standard
input and exit status before native use.

Follow the [offline Cargo contract](../../../../docs/contracts/PACKAGE-TREE.md#rust-search-tools).
Both profiles stage usr/bin/rg, licenses and dependency notices.
Lean omits only README.md. Recheck the archive, lock, Cargo configuration,
features and notices on updates. Only recording tools exercise this draft.
Source admission, dependency review and native support remain open.
