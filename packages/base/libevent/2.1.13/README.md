# libevent 2.1.13 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libevent
python3 -B tools/package_choices.py base/libevent --profile lean
```

Build only event_static, which combines the upstream core and extra sources
in usr/lib/libevent.a. Stage the five compatibility headers, including
event.h, under usr/include and the 24 public event2 source headers under
usr/include/event2. Pair them with the generated build/include/event2/event-config.h.
The draft excludes bufferevent_ssl.h, OpenSSL, the pthread addon, shared
libraries, samples, benchmarks, regression tests and documentation generation.
No pkg-config metadata or CMake exports are staged.

Use pinned CMake and Ninja and a target CMAKE_TOOLCHAIN_FILE that binds
the compiler, archiver, SDK, flags and probe answers. Use fresh private
build and stage directories. CMAKE_BUILD_TYPE=None keeps optimization
selection with the owner while upstream compiler options still apply.
CMAKE_POLICY_VERSION_MINIMUM=3.5 permits the unchanged project's older
minimum with CMake 4.0 and later. The selected archive output is build/out.

An empty GIT_EXECUTABLE keeps version detection on the release defaults
and prevents a parent checkout from supplying its own version.
The draft disables kqueue explicitly because upstream assumes it works
when cross compiling. Before selecting a backend on Aether, verify the
SDK's poll or select declarations and behavior, clocks, sockets, signals,
file descriptors and resolver facilities. Consumers must verify the final
static link and event behavior. Thread support and cross-thread dispatch
are excluded from this draft. The tmux provider decision remains open.

Retain the complete LICENSE at usr/share/licenses/libevent/license.txt in
both profiles. Lean omits only usr/share/doc/libevent/README.md.
Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
The source remains held. Native backend and ABI acceptance, runtime behavior,
source admission and consumer integration remain open. Ordinary checks use
synthetic tools and execute no upstream build code.
