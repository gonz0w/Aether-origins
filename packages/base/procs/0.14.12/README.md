# procs 0.14.12

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/procs
python3 -B tools/package_choices.py base/procs --profile lean
```

Use Rust 1.88 or newer with src/main.rs. Preserve the default docker
feature and release profile. Keep src/opt.rs for build.rs and clear
COMPLETION_PATH and MAN_PATH to avoid extra output. Retain LICENSE.
Review process visibility and platform support before native use.
The recipe grants no access to a container service or socket.

Follow the [offline Cargo contract](../../../../docs/contracts/PACKAGE-TREE.md#rust-diagnostics).
Both profiles stage usr/bin/procs, licenses and dependency notices.
Lean omits only README.md. Recheck the archive, lock, features, build
inputs and notices on updates. Only recording tools exercise this draft.
Source admission, dependency review and native support remain open.
