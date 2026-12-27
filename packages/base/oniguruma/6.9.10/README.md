# Oniguruma 6.9.10 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/oniguruma
python3 -B tools/package_choices.py base/oniguruma --profile lean
```

Build the onig target and stage usr/lib/libonig.a with the public
oniguruma.h and oniggnu.h headers under usr/include. Keep the generated
config.h private to the build. Static consumers should carry ONIG_STATIC
from the upstream CMake target and retain the target archive and SDK
identity. This library supplies the explicit regex dependency for jq.

The draft disables shared libraries, both POSIX API options, test builds,
upstream documentation installation and example installation. It stages
no onigposix.h, onig-config, package metadata or CMake exports. Retain
COPYING and AUTHORS as copying.txt and authors.txt under
usr/share/licenses/oniguruma. ORIGINS_DOCS defaults to yes and adds the
upstream README.md under usr/share/doc/oniguruma. Lean omits that overview.

Follow the [CMake and SDK requirements](../../../../docs/contracts/PACKAGE-TREE.md#data-libraries).
Bind the CMAKE wrapper, Ninja, CMAKE_TOOLCHAIN_FILE, target compiler,
archiver, flags and probe inputs. Review endianness, type sizes and
allocation support against the target. Use fresh build and stage
directories and preserve failed work for inspection.

Source admission, BSD and bundled notice review, extraction, target
linkage, regex and encoding behavior, malformed input tests and pkg-mgr
integration remain open. Synthetic tests cannot qualify native support.
