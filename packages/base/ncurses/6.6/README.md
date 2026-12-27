# ncurses 6.6 terminal library and data draft

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/ncurses
python3 -B tools/package_choices.py base/ncurses --profile lean
python3 -B tools/package_choices.py base/ncurses --use=-terminfo
```

This draft builds only the static low-level terminal library libtinfo.a.
It stages usr/lib/libtinfo.a and the generated/public curses.h, term.h,
termcap.h, unctrl.h and ncurses_dll.h headers under usr/include. Keep
include/ncurses_cfg.h private to the build. This narrow-character ABI
matches the selected import profile. Curses screen libraries, programs,
shared and debug libraries, C++ and Ada bindings, termcap fallback and
home-directory terminfo lookup are disabled. No commands or shell aliases
are installed. The original COPYING is always retained as
usr/share/licenses/ncurses/copying.txt.

ORIGINS_TERMINFO defaults to yes. A pinned host tic compiles the upstream
misc/terminfo.src with extended capability support and selects dumb,
vt100 and xterm-256color. Require letter directories (d, v and x).
A hexadecimal directory layout fails the output check. Stage only those three canonical entries under
usr/share/terminfo. No aliases or host database are copied. The target
library searches /usr/share/terminfo. The consumer must select TERM to
match its actual terminal. Disabling terminfo explicitly requires the
consumer to provide compatible terminal data separately. Lean keeps the
terminal data and omits only the optional upstream INSTALL overview at
usr/share/doc/ncurses/INSTALL. Raw manual sources contain unresolved build
substitutions and are not installed by this draft.

Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Configure requires the target CC, AR, RANLIB, flags and BUILD_TRIPLE/HOST_TRIPLE.
Use distinct build and host triples and distinct host and target compiler wrappers.
Host generators have separate HOSTCC, BUILD_CPP, BUILD_CFLAGS,
BUILD_CPPFLAGS, BUILD_LDFLAGS and BUILD_LIBS bindings. Bind BUILD_SHELL,
MAKE and TIC to pinned absolute host wrappers. Empty flag strings are
allowed. Target wrappers must carry the guarded SDK and cross-configuration
answers. Make generates sources and then builds ../lib/libtinfo.a in the
ncurses directory. It never invokes target test programs through this draft.
Use fresh source and terminfo outputs and a separate absent private stage.
Retain failures for inspection.

The upstream configure, header generators and host tic are trusted executable
inputs requiring separate execution authorization. No package build or
upstream execution is covered by the ordinary synthetic tests. The Aether
import profile applies its own directory-reader adaptation outside Origins.
This vanilla draft includes no patch. Native linkage, terminal behavior,
encoding, source admission, notice review and pkg-mgr integration remain
owner work.
