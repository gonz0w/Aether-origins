# LZ4 1.11.1 command

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched command from the repository root. The second
example requests pthread workers and omits the manual.

```sh
python3 -B tools/package_choices.py base/lz4
python3 -B tools/package_choices.py base/lz4 --profile lean --use=+threads
```

| Flag | Default | Selection |
| --- | --- | --- |
| docs | yes | Stage programs/lz4.1 as usr/share/man/man1/lz4.1. |
| threads | no | Enable LZ4IO_MULTITHREAD and LZ4F_MULTITHREAD with -pthread only on explicit request. |

The [archive pin](source.kv) covers lz4-1.11.1. The draft uses the
C inputs from programs/Makefile, including the bundled library and
its namespaced xxHash. It calls the owner's target CC wrapper once
with explicit inputs. This avoids the upstream build cache symlink
and automatic host thread probe. The single-threaded selection sets
both macros to zero. A threaded target needs verified pthread support.

Only usr/bin/lz4 is staged as a command. The package supplies no aliases,
headers or linkable library. Keep LICENSE, lib/LICENSE and programs/COPYING
as overview.txt, license.txt and copying.txt under usr/share/licenses/lz4.
Review the BSD library, GPL CLI, bundled terms and corresponding source
obligations before distribution.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Use a fresh private source tree per selection. The source remains deferred.
Extraction, SDK and wrapper binding, native round trips with both modes,
corrupt input rejection, notice review and pkg-mgr integration remain open.
