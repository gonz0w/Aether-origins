# libuv 1.53.0 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libuv
python3 -B tools/package_choices.py base/libuv --profile lean
```

Build only uv_a and stage usr/lib/libuv.a. Preserve the complete public
include tree with uv.h under usr/include and the thirteen shipped uv/*.h
headers under usr/include/uv. The source tree supplies all public headers.
No pkg-config metadata or CMake exports are staged. Shared libraries,
tests, benchmarks, sanitizers, QEMU mode and clang-tidy are disabled.

Use pinned CMake and Ninja and an owner CMAKE_TOOLCHAIN_FILE for the target
C compiler, archiver, ranlib, SDK, flags and probe answers. Use fresh private
build and stage directories and a single-configuration Ninja generator.
CMAKE_BUILD_TYPE=None leaves the build-type flags empty while upstream
compiler checks and warning flags still apply. The output archive is fixed
to build/out/libuv.a.

Upstream has no Aether platform backend. Its CMake source selection and
uv/unix.h choose platform implementations using explicit system names and
predefined macros. A generic Unix source subset does not supply a complete
Aether backend. Keep the actual target identity and verify polling,
threads, process, filesystem, signal and networking mechanisms before
attempting a native build or linking CMake. A platform adaptation needs its
own owner review; this draft provides no adaptation.

Retain LICENSE, LICENSE-extra and LICENSE-docs under
usr/share/licenses/libuv as license.txt, license-extra.txt and license-docs.txt.
The shipped tree.h retains its BSD notice. Extract the initial ISC notice
from src/inet.c into inet-notice.txt in the same directory. Both profiles
keep all four notice files. Lean omits only the upstream README.md at
usr/share/doc/libuv/README.md. LICENSE-docs preserves the terms referenced
by the upstream overview.

Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
The source remains held. Native backend support, target ABI, static runtime
closure, CMake consumer selection and source admission remain open. Ordinary
checks use synthetic recording tools and execute no upstream build code.
