# Brotli 1.2.1 decoder

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/brotli
python3 -B tools/package_choices.py base/brotli --profile lean
```

This held draft prepares the decoder for a future curl build. Bind the
original archive to the local name brotli-1.2.1.tar.gz. Follow the
[HTTP library contract](../../../../docs/contracts/PACKAGE-TREE.md#http-libraries)
for CMake, Ninja, the target SDK and private staging.

Build only brotlidec and brotlicommon. Stage libbrotlidec.a and
libbrotlicommon.a under usr/lib and decode.h, port.h, shared_dictionary.h
and types.h under usr/include/brotli. The encoder, CLI, shared libraries
and tests are excluded. Retain LICENSE at usr/share/licenses/brotli/license.txt.
Lean omits only usr/share/doc/brotli/README.md.

The consumer must verify static link order (decoder before common), target
runtime and math dependencies and decoding behavior. No curl feature is
enabled here. Synthetic phase checks do not qualify native binaries.
