# Building software on Aether

SPDX-License-Identifier: BSD-2-Clause.

The first developer milestone is a user compiling, linking and running a
small C program **on Aether, offline**. Start with the compiler and linker
directly. Repeat with a Makefile and rebuild after a header changes. That
separates toolchain problems from shell, process and timestamp problems.

## First source inputs

These are vanilla source-only candidates for the [development base](../docs/BASE-PACKAGES.md).
There are no patches, runnable recipes or target binaries for these three tools.
Their source records follow the [existing layout](../docs/contracts/PACKAGE-TREE.md).
The package manager owns build execution, staging and installation.

| Candidate | Creator archive | Bytes | Independent checksum comparison |
| --- | --- | ---: | --- |
| [GNU Make 4.4.1](base/make/4.4.1/source.kv) | [make-4.4.1.tar.gz](https://ftp.gnu.org/gnu/make/make-4.4.1.tar.gz) | 2,348,200 | [Aether userland lock](https://github.com/gonz0w/Aether/blob/0396738c2b26eb53cf03055627f4eb9f7502e51c/userland/experiments/linux-uapi/source.lock.json) for a host tool |
| [Ninja 1.13.2](base/ninja/1.13.2/source.kv) | [v1.13.2 tag archive](https://github.com/ninja-build/ninja/archive/refs/tags/v1.13.2.tar.gz) | 292,385 | [Homebrew Ninja formula](https://raw.githubusercontent.com/Homebrew/homebrew-core/HEAD/Formula/n/ninja.rb) |
| [pkgconf 3.0.11](base/pkgconf/3.0.11/source.kv) | [pkgconf-3.0.11.tar.xz](https://distfiles.ariadne.space/pkgconf/pkgconf-3.0.11.tar.xz) | 429,908 | [Homebrew pkgconf formula](https://raw.githubusercontent.com/Homebrew/homebrew-core/HEAD/Formula/p/pkgconf.rb) |

The [observations](../docs/evidence/build-tools/observations.json) retain
the actual hashes, inspected files and host verifier results from 2026-12-13.
The formula links can move. Use the recorded hashes, never a newer formula
or a regenerated tag archive as an automatic replacement. No donor recipes,
patches or binaries were imported. Checksum agreement leaves signer trust,
license review, update ownership and safe materialization open. Preserve
upstream notices even for builds without manuals or translations.

## Build order and acceptance

1. **C toolchain.** First cross-build tools that run on Aether. Pin a matching
   target SDK, [musl](base/musl/1.2.6/source.kv) headers and libraries, startup
   objects, Clang resource headers, compiler runtime, LLD, llvm-ar and
   llvm-ranlib. A host Clang producing Aether objects cannot serve as the
   installed compiler. Test an Aether executable compiled from two C files,
   one using an archive built from the other. Require a known output and
   exit status. Reject a missing target header or library without consulting
   host paths. Repeat from a clean workspace with the cache disabled.
2. **GNU Make.** The [pkg-mgr workload](https://github.com/gonz0w/Aether/blob/0396738c2b26eb53cf03055627f4eb9f7502e51c/pkg-mgr/docs/NATIVE-PACKAGE-PREREQUISITES.md)
   uses GNU Make features. The release README documents a bootstrap with
   configure and `sh build.sh` when Make is absent. Supply a shell, a C
   compiler, archive tools and the associated utilities. Start with
   `--without-guile --disable-load --disable-nls` and one job. Keep a
   separate choice for translations and docs. Preserve COPYING and review
   GPL-3.0-or-later and bundled components. Test quoting, environment,
   shell and child exit status, no-op rebuilds and a failed compile.
3. **pkgconf.** Evaluate it as a provider of the `pkg-config` interface.
   Build from the release configure script with the C toolchain and Make.
   Bind `--with-pkg-config-dir` to approved target directories. Record
   libpkgconf linkage and keep the extra tools listed in Makefile.am out
   of the minimal payload unless needed. Preserve COPYING and AUTHORS.
   Test a private .pc pair, version rejection, static private dependencies
   and absence of host search paths. Require compatibility before mapping
   the command name.
4. **Ninja.** The Python bootstrap uses a C++14 compiler on its Unix path
   and runs the generated bootstrap tool. Pin the build machine's Python,
   C++ toolchain and generator separately. Do not execute a cross-built
   Ninja on the build host. Aether needs a C++ runtime and working process,
   filesystem and dependency tracking. Preserve Apache-2.0 COPYING and
   review bundled notices. Test a handwritten graph before adding CMake or
   Meson. Require correct incremental builds and failure propagation.

The persistent development profile also selects Python, CMake, Meson and
Rust/Cargo. Keep the compiler stacks and build systems out of rescue.
Version and size the larger archives separately before any intake. This
batch leaves the existing 16 MiB per-object limit unchanged.

The [current guest](../docs/PKG-MGR.md#development-image) admits two fixed
commands. It still needs scoped access to a writable project tree, target
headers and libraries, child processes, and newly linked executables before
it can perform these tests. Removal support is independent of source preparation.

## Repeat the source check

With the three archives named as in the receipt under private
`work/or04-build-tools/`, point the [observation script](../docs/evidence/build-tools/verify.py.txt)
at a reviewed checkout of Aether containing revision `0396738` and its
unchanged verifier. From the Origins root run

```sh
python3 -B docs/evidence/build-tools/verify.py.txt /absolute/path/to/Aether
```

It reads selected archive members as data and calls the existing host
`verify-source` helper on copies. Each original must match. A one-byte edit
must fail the digest check and a truncated copy must fail the length check.
The ordinary offline suite checks the records against the retained receipt.
Neither check executes upstream code.
