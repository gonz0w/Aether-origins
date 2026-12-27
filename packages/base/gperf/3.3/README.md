# GNU gperf 3.3 lookup table generator

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/gperf
python3 -B tools/package_choices.py base/gperf --profile lean
```

Use the [owner bindings](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam)
for BUILD_SHELL, MAKE, CC, CXX, AR, RANLIB, flags including CXXFLAGS,
triples and target SDK. Configure visits lib, src, tests and doc. Pin
the host tools for all four probes and review cross compilation answers.
Keep the target C++ runtime and any math library linkage explicit.

Build lib first to prepare the configured headers and private libgp.a.
Then build only gperf in src. Stage usr/bin/gperf and the GPL notice
under usr/share/licenses/gperf/copying.txt. ORIGINS_DOCS defaults to yes
and adds doc/gperf.1 under usr/share/man/man1. Lean omits the manual.
The static helper archive stays in the build tree.

Admission, bundled terms, safe extraction, native linkage and a generated
lookup test with known and unknown keywords remain open. Verify generated
code with a target compiler before accepting the tool.
