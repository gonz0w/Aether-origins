# Flex 2.7.22 scanner generator

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/flex
python3 -B tools/package_choices.py base/flex --profile lean
```

The draft stages usr/bin/flex and the C++ scanner header
usr/include/FlexLexer.h. It retains COPYING under
usr/share/licenses/flex/copying.txt. ORIGINS_DOCS defaults to yes and adds
prebuilt doc/flex.1 under usr/share/man/man1. Lean keeps the header and
notice. The draft supplies no lex alias or libfl runtime library. Generated
scanners that use yywrap need an application implementation or an explicit
noyywrap choice. C++ scanner users also need a target C++ toolchain.

Configure disables NLS, libfl and bootstrap. Upstream's bootstrap would
build and execute stage1flex to regenerate a scanner. This draft uses the
shipped src/scan.c, parse.c and parse.h through upstream's supported
--disable-bootstrap route. Serial Make builds only src/flex. Shell and M4
helpers still generate embedded skeleton headers. Preserve release timestamps
and inspect generated rules to prevent unintended parser regeneration.

Follow the [owner bindings](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Bind absolute BUILD_SHELL, MAKE, M4, LEX and YACC wrappers, target toolchain,
flags and explicit build and host triples. Even without bootstrap, configure
probes CXX with CXXFLAGS and CC_FOR_BUILD with CFLAGS_FOR_BUILD and
CPPFLAGS_FOR_BUILD. LEX and YACC are host tools used
by configure. The owner must qualify GNU M4's -P behavior before binding
ac_cv_path_M4 to that wrapper. Configure records its path for subsequent
build and runtime use. Provide a stable target M4 path and keep host tool
identities separate. Bind remaining host utilities and target probe answers
in the confined environment.

Each build and stage needs fresh private work. Failed stages remain for
inspection. Source admission, BSD and bundled terms, extraction, target M4,
scanner generation, SDK and native runtime behavior and pkg-mgr integration
remain open. Synthetic tests establish command and payload controls only.
