# Building software on Aether

SPDX-License-Identifier: BSD-2-Clause.

The first developer milestone is a user compiling, linking and running a
small C program **on Aether, offline**. Start with the compiler and linker
directly. Repeat with a Makefile and rebuild after a header changes. That
separates toolchain problems from shell, process and timestamp problems.

[LLVM 21.1.8](LLVM.md) has ten measured source inputs including LLVM core
and Clang. Native compilation remains open.

## First source inputs

These are vanilla candidates for the [development base](../docs/BASE-PACKAGES.md).
GNU Make has a draft recipe. Ninja and pkgconf have source records only.
None has a patch, integrated build or target binary here.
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

## First C build

The [developer queue](../.planning/ROADMAP.md#or-04-b05--developer-package-issues)
starts with B05-01. Compile [main.c](../tests/fixtures/developer-build/main.c)
and [answer.c](../tests/fixtures/developer-build/answer.c) separately. Archive
answer.o and index it, then link main.o against that library. The future
native program should exit with status 42 and print nothing. A missing
[header](../tests/fixtures/developer-build/answer.h) must fail compilation.
Omitting the archive must leave answer unresolved.

Repeat using the [Makefile](../tests/fixtures/developer-build/Makefile)
and [Make draft](base/make/4.4.1/README.md) in fresh private scratch. Bind
the target shell, CC, AR, RANLIB and flags explicitly. Run serially with
built-in rules and variables disabled. Expect no tool calls on the second
build. Change BUILD_ANSWER to 43 with a newer header timestamp. Both objects,
the archive and the program must rebuild and the program must exit 43.
Check that a failed compiler stops the build before linking.

### SDK handoff

The [userland experiment](https://github.com/gonz0w/Aether/blob/b46c1bb921b07675b62d8b12ed5a258eb3650151/userland/experiments/package-hash-fit/build.py)
separates host generators from target objects. It provides a comparison for
these bindings. It does not supply an installable SDK.

| Issue | Observed input | Needed for the installed package |
| --- | --- | --- |
| B05-02/03 | Host Clang 21.1.8, explicit x86_64-linux-musl code generation and isolated includes | Reviewed source release, Aether-hosted driver, resource headers and target sysroot. The triple alone says nothing about syscall compatibility. |
| B05-04 | Host ld.lld, llvm-ar and llvm-ranlib | Native tools and a driver selecting the correct linker and archive index with no host fallback |
| B05-05 | crt1.o, crti.o, program objects, ABI providers and wraps, libc.a, crtn.o | Matching startup, headers, libc, compiler builtins and audited providers for each actual workload |
| B05-06/07 | [pkg-mgr phase environment](https://github.com/gonz0w/Aether/blob/b46c1bb921b07675b62d8b12ed5a258eb3650151/pkg-mgr/mk/pkg.mk) includes CC | Bind the recipe directory, shell, tools, flags, triples and payload choice explicitly before use |

The [host check](../docs/evidence/developer-bootstrap/observations.json)
verified six tool hashes against a local Aether tool lock, then used only
the example's header. Both expected failures occurred. The successful
static link produced x86-64 ELF with no unresolved symbols. The link uses
main as a placeholder entry, without startup files or libc. **Do not run
that output.** The Makefile and upstream Make have not run. Reproduce the
host check from this repository with the same trusted tool lock and a
private work/or04-bootstrap directory. Compare tool hashes with the receipt
before using another checkout.

```sh
python3 -B docs/evidence/developer-bootstrap/observe.py.txt ../Aether/.deps/hash-leaf-work/.deps/source-tools.json
```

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
   GPL-3.0-or-later and bundled components. Review the [utility gaps](base/make/4.4.1/README.md#bootstrap-utilities).
   Test quoting, environment,
   shell and child exit status, no-op rebuilds and a failed compile.
3. **pkgconf.** Use the [offline fixture and build choices](HEADLESS.md#library-discovery).
   Evaluate it as a provider of the `pkg-config` interface.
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
Check larger archives against the [80 MiB object limit](../docs/contracts/LOCAL-STORE.md)
and budget for safe extraction separately.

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
