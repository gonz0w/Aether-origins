# libedit 20260512-3.1 static line editing library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libedit
python3 -B tools/package_choices.py base/libedit --profile lean
```

Configure a fresh private out-of-tree build with the shipped configure script.
Enable static libraries, disable shared libraries and examples. The owner
supplies pinned shell, Make, AWK, NROFF, target CC, AR and RANLIB wrappers,
explicit CFLAGS, CPPFLAGS and LDFLAGS, distinct build and host triples and
reviewed cross-probe answers. Set CONFIG_SITE to /dev/null and bind
CONFIG_SHELL to the shell wrapper. Clear ambient LIBS, MAKEFLAGS and MFLAGS.
AWK, NROFF and source paths must contain only letters, digits, slash, dot,
underscore and hyphen because upstream generator commands expand them
without shell quoting.

Bind TINFO_PREFIX to the selected target ncurses stage's usr directory,
with its curses.h, term.h and termcap.h, static libtinfo.a and notice.
Prefix CPPFLAGS with its include directory and LDFLAGS with its library
directory. Upstream probes ncurses, curses, termcap and tinfo in that order.
Stop unless both generated Makefiles select only -ltinfo in LIBS and retain
the exact CPPFLAGS, LDFLAGS, AWK and NROFF bindings. Require HAVE_LIBTINFO,
HAVE_CURSES_H and HAVE_TERM_H in config.h. The compiler wrapper must confine
header and library lookup to the selected target SDK and dependencies and
reject host fallback. These checks establish configuration choices only.
Verify provider receipts, actual link inputs, ABI and terminal behavior
independently. No successful library probe is forced by this recipe.

Configure always runs the NROFF wrapper with -mdoc on doc/editrc.5.roff,
including with manuals disabled. Preserve that source input. Its result
chooses upstream's manual format but does not control the direct mdoc
staging below. Pin this transitive host input before an authorized build.

Build only the serialized src all target. Upstream generates vi.h, emacs.h,
common.h, fcns.h, help.h and func.h using src/makelist with its AWK binding.
The shipped rules invoke literal sh and use sed, cat, basename, sort and tr.
Pin those PATH tools and the locale, preserve generated inputs and inspect
the effective host commands. Require the generated headers and the private
Libtool descriptor and static archive after build. Keep all generators and
their outputs private. The ordinary recipe checks use synthetic tools.

Stage usr/lib/libedit.a and usr/include/histedit.h with mode 0644.
The library includes upstream's readline compatibility implementation,
but this selection does not stage editline/readline.h, aliases, examples,
shared libraries or pkg-config metadata. Consumers must deliberately bind
this library and its terminal dependency. It does not replace another
line editor or activate a shell configuration.

Both profiles retain COPYING and the ncurses notice as copying.txt and
ncurses-copying.txt under usr/share/licenses/libedit. The default also
copies the shipped mdoc editline.3.roff, editline.7.roff and editrc.5.roff
to usr/share/man/man3/editline.3, man7/editline.7 and man5/editrc.5.
Lean omits only those manuals. All selected data uses mode 0644.

The shipped config.sub does not recognize Aether. Preserve its actual
target identity and resolve that gap before a native build. Verify termios,
terminal control, signals, locale and wide-character support, user lookup,
allocation and the selected libc compatibility implementations against
Aether contracts. Source admission, native linkage and consumer acceptance
remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
