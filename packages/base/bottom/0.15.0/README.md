# bottom 0.15.0

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/bottom
python3 -B tools/package_choices.py base/bottom --profile lean
```

Use Rust 1.95.0 or newer with src/bin/main.rs and the shipped release
profile. The default deploy feature includes battery, NVIDIA GPU and
ZFS support. Retain LICENSE, keep src/options/args.rs for build.rs
and preserve .cargo/config.toml. Clear BTM_GENERATE, COMPLETION_DIR
and MANPAGE_DIR to avoid extra output. Clear BTM_BUILD_RELEASE_CALLER,
GITHUB_SHA and NIGHTLY_VERSION to prevent a nightly version override.
Check terminal handling and availability of each metrics provider
before native use. No device access is implied.

Follow the [offline Cargo contract](../../../../docs/contracts/PACKAGE-TREE.md#rust-diagnostics).
Both profiles stage usr/bin/btm, licenses and dependency notices.
Lean omits only README.md. Recheck the archive, lock, features, build
inputs and notices on updates. Only recording tools exercise this draft.
Source admission, dependency review and native support remain open.
