# Expat 2.11.0 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/expat
python3 -B tools/package_choices.py base/expat --profile lean
```

The expat target supplies usr/lib/libexpat.a. Retain the release headers
expat.h and expat_external.h and the target-generated expat_config.h under
usr/include. Upstream installs that configuration header in this release.
Keep its feature, type and entropy definitions with the corresponding
archive and inspect them against the SDK before use.

The draft keeps upstream XML parsing feature defaults, including DTD,
general entities and namespaces. It disables shared libraries, xmlwf,
examples, tests, documentation generation, fuzzers, package metadata and
upstream installation. Stage only the static library, the three headers
and COPYING under usr/share/licenses/expat/copying.txt. ORIGINS_DOCS=yes
adds the upstream README.md under usr/share/doc/expat. Lean omits that
optional overview while retaining all headers and the notice.

Follow the [CMake binding rules](../../../../docs/contracts/PACKAGE-TREE.md#data-libraries).
Bind the CMAKE wrapper, CMAKE_TOOLCHAIN_FILE, Ninja, compiler, archiver,
flags and all probe inputs. Review target entropy sources, optional math
library linkage and the actual output filename. Each choice needs a fresh
build directory and private stage. Failed work remains for inspection.

The upstream README warns of unfixed security issues. Source admission,
license review, safe extraction, native entropy and process support,
parser and malformed-input tests, target links and pkg-mgr integration
remain open. This recipe provides no source or runtime qualification.
