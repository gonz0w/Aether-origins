# JsonCpp 1.9.8 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [tag archive](source.kv) from the repository root.
The local DISTNAME jsoncpp-1.9.8.tar.gz identifies the pinned 1.9.8.tar.gz
tag archive without changing its bytes.

```sh
python3 -B tools/package_choices.py base/jsoncpp
python3 -B tools/package_choices.py base/jsoncpp --profile lean
```

The draft builds the upstream jsoncpp_static target and stages
usr/lib/libjsoncpp.a and all ten public headers under usr/include/json.
It retains LICENSE under usr/share/licenses/jsoncpp/license.txt.
ORIGINS_DOCS defaults to yes and adds the upstream README.md under
usr/share/doc/jsoncpp. Lean keeps the library, headers and notice.

Configure selects static output with an empty archive suffix. Shared and
object libraries, examples, tests and automatic post-build test execution
are disabled. The draft omits upstream install rules, pkg-config metadata
and CMake exports. It preserves upstream exception and secure-memory
defaults. Consumer compiler definitions must match the selected library.

Follow the [CMake binding rules](../../../../docs/contracts/PACKAGE-TREE.md#data-libraries).
Bind a pinned CMAKE wrapper, Ninja, CMAKE_TOOLCHAIN_FILE, C++11 compiler,
archiver, flags, SDK and target C++ runtime. Review locale and memset_s
probes against the target. Confine tool and library discovery and keep
network access blocked. Use a fresh build directory and private stage for
each selection, retaining failed work for inspection.

Source admission, MIT and bundled terms, safe extraction, C++ ABI and
linkage, native JSON round trips and malformed input tests and pkg-mgr
integration remain open. Synthetic checks cannot establish native support.
