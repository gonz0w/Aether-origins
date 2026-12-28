# GNU bc 1.08.2 and dc 1.5.2 calculators

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/bc
python3 -B tools/package_choices.py base/bc --profile lean
```

Configure a fresh private out-of-tree build with the shipped configure script.
The owner binds shell, GNU Make, LEX, YACC, target CC, AR and RANLIB wrappers,
explicit CFLAGS, CPPFLAGS and LDFLAGS, distinct build and host triples and
reviewed cross-probe answers. LEX and YACC paths must contain only letters,
digits, slash, dot, underscore and hyphen. Upstream expands generator commands
without shell quoting. Set CONFIG_SITE to /dev/null and bind CONFIG_SHELL.
Clear ambient LIBS, MAKEFLAGS and MFLAGS. Preserve doc/bc.1 even in a lean
build because configure uses it to identify the source directory.

Disable the /usr/pkg search path, libedit, readline and dc's bang shell escape
with upstream options. Require configure's commented #undef markers for ENABLE_DC_BANG_SHELL,
LIBEDIT and READLINE in config.h. Reject definitions even when set to zero.
The owner must also exclude definitions of these macros in compiler flags
and verify the effective preprocessor settings.
Check both generator bindings and empty LIBS, LEXLIB and READLINELIB in all four
selected Makefiles. The compiler wrapper must isolate target header and library
lookup. Verify configure probes, effective compiler flags and link inputs
independently. GNU configure may add compiler-specific flags. The host LEX and
YACC probes remain transitive inputs even though this draft uses the shipped
parser and scanner for its selected build.

Copy the release bc.c, bc.h, scan.c and libmath.h into the private bc build
directory, preserving their source counterparts. Compare all four copies before
later phases. Build lib/libbc.a, bc/bc and dc/dc serially with GNU Make.
For the bc target, pass -o bc.c, -o bc.h, -o scan.c and -o libmath.h so timestamp
ordering cannot regenerate these inputs. Regenerating libmath.h would build
and execute fbc-bootstrap for the target. Keep that path excluded. Do not run
the optional testmul, muldigits.h or specialnumber targets. Fresh-output checks
reject existing objects, commands and bootstrap artifacts. Preserve generated
configure output, source hashes, commands and link maps for review.

Stage usr/bin/bc and usr/bin/dc with mode 0755. The shared libbc.a stays private
to this build. Keep COPYING and COPYING.LIB under usr/share/licenses/bc with
mode 0644 in both profiles. The default additionally stages the shipped bc.1
and dc.1 under usr/share/man/man1 with mode 0644. Lean omits those manuals.
The dc manual declares GNU Free Documentation License terms, while the archive
has no standalone GFDL text. Resolve its notice and license-text obligations
before distribution. This draft supplies no new license text or admission.

The archive does not ship a config.sub target map. Passing distinct triples to
configure does not qualify cross compilation or Aether support. Verify native
startup, libc, stdio, signals, locale, arbitrary-precision arithmetic, scanner
input and error behavior, allocation failures and disabled shell escape against
Aether contracts before use. Check each final executable's ELF format, symbol
providers and static runtime closure. Source approval, native support and
consumer acceptance remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic tools and execute no upstream code.
