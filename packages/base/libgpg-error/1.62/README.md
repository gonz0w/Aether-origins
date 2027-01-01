# libgpg-error 1.62 static library

**Aether build blocked.** The [pinned archive](source.kv) lacks an Aether
lock definition in src/syscfg and build-aux/config.sub lacks an Aether
target. The release's threaded cross-build lock generator covers only
selected platforms. Libgcrypt 1.12.5 requires at least 1.56 for the
[optional logging dependency](../../../HEADLESS-CATALOG.md). Meeting
that version floor leaves [Libgcrypt discovery](../../libgcrypt/1.12.5/DISCOVERY.md)
open. No encryption provider is selected.

Preview the held vanilla draft from the repository root.

```sh
python3 -B tools/package_choices.py base/libgpg-error
python3 -B tools/package_choices.py base/libgpg-error --profile lean
```

Both profiles stage lib/libgpg-error.a, include/gpg-error.h, include/gpgrt.h
and both COPYING and COPYING.LIB under share/licenses/libgpg-error, all
relative to the private ROOT/stage/libgpg-error/usr. Lean omits the upstream
README under share/doc/libgpg-error. No programs or shared libraries ship.

## Target and generator requirements

The draft requires a three-part HOST_TRIPLE ending in -aether and a matching
src/syscfg/lock-obj-pub.$HOST_TRIPLE.h in the verified source. This is a
draft constraint. The synthetic test triple and layout carry no ABI authority.
Do not copy another target's file, insert a generated definition into the
release, disable threads or substitute the build machine's mutex. A real
target needs separately reviewed source support and evidence for mutex
size, alignment, initializer and POSIX threading behavior.

The owner binds a pristine private WRKDIR/source, fresh build directory,
stable paths, isolated helper search path, target SDK, BUILD_SHELL, MAKE,
AWK, distinct BUILD_TRIPLE and HOST_TRIPLE, target CC, CPP, AR and RANLIB,
and a separate CC_FOR_BUILD. Keep bindings through staging. Supply CFLAGS,
CPPFLAGS and LDFLAGS and their _FOR_BUILD counterparts. Use simple absolute
tool and work paths without spaces or shell metacharacters.

The release ships err-sources.h and err-codes.h. Prepare the remaining
errno tables and public headers before the direct libgpg-error.la target.
The target preprocessor supplies errno values. The build compiler produces
mkerrcodes and mkheader. Require mkheader --cross, matching lock storage
and identical public headers. Preserve failed roots and retry in fresh ones.

Recording tools test the phase contract only. Extraction, actual generator
execution, errno mapping, archive contents, licensing obligations, target
tests and consumer discovery remain separate checks before use.
