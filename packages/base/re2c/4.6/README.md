# re2c 4.6 lexer generator

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/re2c
python3 -B tools/package_choices.py base/re2c --profile lean
```

Bind a host PYTHON wrapper for the configure probe (Python 3.7 or later),
BUILD_SHELL, MAKE, CC, CXX, AR, RANLIB, flags including CXXFLAGS and both
triples under the [owner contract](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Pin the confined PATH, including any Bison discovery, and review the C++11
compiler, SDK and runtime. Keep host tools distinct from target commands.

Use the release bootstrap files for lexers, parsers, syntax, help and
manuals. Disable regeneration, libraries and the eleven extra language
commands. Unset JAVA_HOME because configure checks it again after parsing
the Java switch. Serial all prepares generated headers before compilation.
The Python language switch controls re2py independently of host Python.

Stage usr/bin/re2c, the upstream public domain statement under
usr/share/licenses/re2c/license.txt and all 15 standard library files
under usr/share/re2c/stdlib. Upstream installs the twelve syntax files
by basename alongside the three Unicode tables. Lean keeps all of them.
ORIGINS_DOCS defaults to yes and adds bootstrap/doc/re2c.1 under
usr/share/man/man1.

Admission, bundled terms, safe extraction, native execution, standard
library discovery and a generated lexer compile and run remain open.
