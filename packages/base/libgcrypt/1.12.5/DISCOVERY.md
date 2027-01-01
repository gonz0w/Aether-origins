# How Libgcrypt finds libgpg-error

**The current stage is insufficient.** [Libgcrypt 1.12.5](source.kv)
requires libgpg-error 1.56 or later. [Version 1.62](../../libgpg-error/1.62/source.kv)
meets that minimum, but the [Origins draft](../../libgpg-error/1.62/README.md)
omits both discovery helpers and the package metadata. An isolated
build must stop here. The missing Aether lock layout is a separate blocker.

## What the pinned sources do

Both original archives matched their recorded sizes and SHA-256 hashes.
The references below are relative to their respective release roots.
This was a source inspection only. No configure script or helper ran.

1. **Find a helper.** Libgcrypt checks for the older `gpg-error-config`
   and separately searches for `gpgrt-config`. A working `gpgrt-config`
   takes precedence. It receives a library directory chosen using the
   helper prefix and compiler search paths. If the existence check fails,
   configure can fall back to the older helper. Setting only
   `--with-libgpg-error-prefix` cannot isolate both searches.
   See `m4/gpg-error.m4` lines 19–137 and `configure` lines 17531–17611.
2. **Resolve metadata.** The newer helper reads `gpg-error.pc`.
   An explicitly empty `PKG_CONFIG_LIBDIR` makes it ignore `--libdir`
   and rely on `PKG_CONFIG_PATH`. With a nonempty library directory,
   inherited search paths can still follow it. The provider generates
   both files, but the [stage phase](../../libgpg-error/1.62/phases.sh.in)
   copies only the static archive, paired headers, licenses and optional
   README. See libgpg-error `configure.ac` lines 779–781,
   `src/gpgrt-config.in` lines 526–565 and `src/gpg-error.pc.in` lines 1–14.
3. **Check the target.** Libgcrypt rejects missing library flags. A reported
   host mismatch produces a warning, and a failed host query can yield
   `none` and skip that comparison. The generated script therefore cannot
   establish target identity on its own. See `configure.ac` lines 77,
   835–839 and 4666–4674, `m4/gpg-error.m4` lines 155–225 and
   `configure` lines 17613–17694.
4. **Trace the actual inputs.** For the draft's /usr prefix and /usr/lib
   directory, the provider can omit explicit include and library paths.
   A bare `-lgpg-error` leaves selection to the linker. Libgcrypt consumes
   `GPG_ERROR_CFLAGS` and `GPG_ERROR_LIBS` for its library. See libgpg-error
   `configure.ac` lines 559–609 and Libgcrypt `src/Makefile.am` lines
   50 and 116–121, also shipped in `src/Makefile.in` lines 472 and 514–519.

## Evidence for a future isolated build

Prefer one pinned build-host helper with target metadata from the same
reviewed provider build. Keep executable tools outside the target payload.
Before pkg-mgr uses this route, check the following cases in isolation.

| Observation | Decision |
| --- | --- |
| Only the current library and headers are available | Stop before configure. Never search the live host for a missing helper. |
| A different helper or metadata file answers, even with the right version | Reject. Record the actual paths and digests and inspect the search environment. |
| The host query fails, returns none or names another target | Reject even if configure succeeds. |
| The version and target match but the linker selected another archive | Reject. Preserve the link map and header dependency trace. |
| One approved helper and metadata pair resolves the pinned version, target, SDK, headers and archive | Accept the discovery evidence only after matching the recorded file digests and compile, thread and link flags. |

No helper is selected here. Source admission, native locking, actual
linking, consumer behavior and any use of log encryption remain open.
