# popt 1.19 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/popt
python3 -B tools/package_choices.py base/popt --profile lean
```

Configure a fresh private out-of-tree static build. Bind ICONV_PREFIX to
its target libiconv stage's usr directory containing include/iconv.h and
lib/libiconv.a. Keep that dependency receipt and the common SDK identity
with this build. The owner supplies pinned shell, Make, CC, AR and RANLIB
wrappers, explicit CFLAGS, CPPFLAGS and LDFLAGS, actual build and host
triples and reviewed configure probe answers.

Disable shared libraries, NLS and the linker version script. Keep ordinary
upstream behavior for command-line option parsing, aliases and character
conversion. Start configure with empty LIBS. Require HAVE_ICONV and the
exact target archive in the configured LIBICONV. Reject nonempty LTLIBINTL
or LIBS so an extra detected library needs explicit review. The prefix
checks cannot authenticate a dependency or exclude compiler fallback. The
owner must inspect actual header, link and SDK inputs.

Build only the serialized src libpopt.la target. The release substitutes
LTLIBICONV directly into libpopt_la_LDFLAGS. Bind that variable to the
exact archive while preserving the no-undefined and version flags for
this release with the linker script disabled. Stage the resulting
build/src/.libs/libpopt.a as usr/lib/libpopt.a and the release src/popt.h as
usr/include/popt.h. The static archive does not contain libiconv. Consumers
need the selected libiconv and complete target runtime closure.

Both profiles retain COPYING at usr/share/licenses/popt/COPYING. The
default also stages README at usr/share/doc/popt/README. Lean omits only
that overview. All payload files use mode 0644. Test programs, translations,
manuals, PDF documentation and pkg-config metadata are outside this payload.

The shipped config.sub does not recognize Aether. Preserve the actual
target identity and resolve that gap before a native build. Review libc
and wide-character interfaces, locale conversion and failure behavior,
option aliases, environment access and configuration-file access with each
consumer. Source admission, native support and real consumer linkage remain
open. Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic recording tools and execute no upstream code.
