# GNU Coreutils 9.12 for tail and sort

Preview the [rescue selections](../../../SHELL-CORE.md) BP-10 and BP-13
with `python3 -B tools/package_choices.py base/coreutils`. Add
`--profile lean` to omit both shipped section 1 manuals. Both profiles
stage separate `/usr/bin/tail` and `/usr/bin/sort` executables and
`/usr/share/licenses/coreutils/COPYING` (GPL-3.0-or-later for the commands).
The vanilla draft leaves cut and the Toybox development profile alone.

## Build boundary

The source remains on hold. The owner must verify the archive and supply a
pristine private WRKDIR/source, stable paths, isolated offline environment,
target SDK and audited flags (CFLAGS, CPPFLAGS and LDFLAGS). Bind absolute
CC, AR, RANLIB, BUILD_SHELL and GNU MAKE tools, distinct BUILD_TRIPLE and
HOST_TRIPLE, and the helper search path. Use simple paths without whitespace
or shell metacharacters. Keep these bindings through staging.

Configure in a fresh WRKDIR/build. Disable translations, ACLs, extended
attributes, capabilities, Smack, SELinux, external GMP and OpenSSL.
The release Makefile prepares generated files on its all target. Read its
configured BUILT_SOURCES through a second Make input to prepare gnulib and
version files before requesting src/tail and src/sort. Skip the full suite,
upstream install and manual regeneration. Stage once under ROOT/stage/coreutils.
Preserve any failed work and start over with fresh private roots.

## Remaining checks

Recording tools exercise the phase contract only. Before integration check
the actual generated files, target link map, thread and locale support,
runtime dependencies, rescue image fit and license obligations. Test tail
on pipes and read errors, and sort with C-locale tab keys and exhausted
temporary space. Require complete output or an error before publishing
a manifest. Follow mode remains deferred. Extraction and target tests
remain blocked in this draft.
