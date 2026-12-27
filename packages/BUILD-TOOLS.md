# Building software on Aether

SPDX-License-Identifier: BSD-2-Clause.

The [first offline guest trial](../docs/evidence/offline-c/RESULTS.md)
compiled, archived, linked and ran a two-file C program **on Aether**.
The direct build and the GNU Make build both returned 42. Make skipped
an unchanged build, then rebuilt all four outputs after a header change.
The new program returned 43. Invalid C stopped the build before linking.

[LLVM 21.1.8](LLVM.md) has ten measured source inputs including LLVM core
and Clang. The trial used the existing TinyCC development image.

## First source inputs

These are vanilla candidates for the [development base](../docs/BASE-PACKAGES.md).
GNU Make, Ninja, pkgconf, Autoconf, Automake and Libtool have
[draft recipes](README.md#recipe-drafts).
The [Make experiment](../docs/evidence/make-bootstrap/RESULTS.md) built
vanilla on the host and cross-linked an Aether ELF. A separate opt-in
correction handles grep errors. The [development guest](../docs/evidence/make-disk/RESULTS.md)
installed vanilla Make and ran its version probe without the source disk
after reboot. No target package has been admitted.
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

**The direct test needs no extra packages** on Aether's
[compiler image](https://github.com/gonz0w/Aether/blob/6f2e3dbb8a13c170377c284563118f16c5e04740/sys-init/docs/DEVELOPMENT-IMAGE.md#build-and-run-native-c).
The `--with-cc` image includes read-only TinyCC and its matching runner.
Verify the exact ISO and session before use. AENFS018 alone cannot identify
the build.
The [Make disk profiles](../docs/PKG-MGR.md#development-image) cannot run this test.
LLVM remains the intended general toolchain.

### Direct guest commands

For a separately authorized offline trial, put [main.c](../tests/fixtures/developer-build/main.c),
[answer.c](../tests/fixtures/developer-build/answer.c) and
[answer.h](../tests/fixtures/developer-build/answer.h) in a fresh writable
`/home`. Use the image's Zsh prompt. Run one command at a time. Require
zero from each build step before continuing. Stop on failure, even if a
previous output still exists.

```sh
/bin/cc -c main.c answer.h -o main.o
/bin/cc -c answer.c answer.h -o answer.o
/bin/cc -ar answer.o -o libanswer.a
/bin/cc main.o libanswer.a -o program
aether-run program
print $?
```

The program must print nothing. The final shell command should print
`42`. Each compile explicitly grants access to the shared header. No
system header is used. The image's [archive reader](https://github.com/gonz0w/Aether/blob/6f2e3dbb8a13c170377c284563118f16c5e04740/sys-init/docs/DEVELOPMENT-IMAGE.md#static-libraries-and-multiple-make-outputs)
scans unindexed short-name archives of Aether objects. It rejects a symbol
index. Skip ranlib here. Keep the direct object before the archive.
The [runner](https://github.com/gonz0w/Aether/blob/6f2e3dbb8a13c170377c284563118f16c5e04740/userland/experiments/filesystem-service/development-cc-runner.c#L35-L55)
enters the checked program and propagates its status. Never mix these
objects or programs with LLVM output or another image.

Use separate clean controls. Try a missing `answer.h`, then restore it
but omit it from the compiler arguments. Both compiles must fail.
Link only `main.o` and require failure because `answer` is unresolved.
None of these cases may yield a usable
new output. Never run a stale file to determine success.

### Repeat with the image's Make

Use a fresh compiler session and the same three files. Import embedded
[Make 4.4.1](base/make/4.4.1/source.kv) once early with `pkg import make`
and check `pkg verify make`. Save [Makefile.cc](../tests/fixtures/developer-build/Makefile.cc)
as `/home/Makefile` with literal tabs. Run `/pkg/make -f/home/Makefile program`
and check the result as above. Make [launches each simple command directly](https://github.com/gonz0w/Aether/blob/6f2e3dbb8a13c170377c284563118f16c5e04740/sys-init/examples/recase/Makefile).
No recipe shell, recursion, parallel jobs or host tools are needed.

- Require zero compiler calls on an unchanged second build.
- Change BUILD_ANSWER to 43. Verify the header is newer than both objects.
  Rebuild both objects, the archive and the program. Expect silence and exit 43.
- In separate scratch, give the compiler invalid C. Require a failed Make
  status and no final link. A missing prerequisite alone only tests
  Make's file check.

### Which sources are missing?

The [image builder](https://github.com/gonz0w/Aether/blob/6f2e3dbb8a13c170377c284563118f16c5e04740/sys-init/scripts/build-development.py#L178-L209)
includes Make even when the direct test never invokes it. The following
comparison covers the C tools only.

- **TinyCC is the first compiler source missing from Origins.** Aether
  [pins](https://github.com/gonz0w/Aether/blob/6f2e3dbb8a13c170377c284563118f16c5e04740/sys-init/scripts/build-development-cc.py#L17-L33)
  `tcc_0.9.27+git20200814.62c30a4a.orig.tar.bz2`, 708,943 bytes, SHA-256
  `d63c113bcdd657f51c8ee197a0b0a24203603313e19a52b5f678d40ab7f5df35`.
  The builder embeds libtcc with [Aether's driver](https://github.com/gonz0w/Aether/blob/6f2e3dbb8a13c170377c284563118f16c5e04740/userland/experiments/filesystem-service/development-cc.c)
  and preserves COPYING.
  A standalone tcc package would not reproduce the pair. Keep it outside
  intake. [Debian lists open findings](https://security-tracker.debian.org/tracker/source-package/tcc)
  for this family. Aether's [internal review](https://github.com/gonz0w/Aether/blob/6f2e3dbb8a13c170377c284563118f16c5e04740/sys-init/docs/R1-CANDIDATE.md#L191-L196)
  limits evaluation to reviewed offline workloads. No untrusted builds,
  redistribution or source approval follows.
- **Already recorded.** Make and [musl 1.2.6](base/musl/1.2.6/source.kv)
  match the archive digests in the [system input lock](https://github.com/gonz0w/Aether/blob/6f2e3dbb8a13c170377c284563118f16c5e04740/sys-init/scripts/r1-combined-lock.json#L38-L43).
  Both remain deferred. This comparison does not transfer candidate approval.
- **Host only for this test.** The [compiler builder](https://github.com/gonz0w/Aether/blob/6f2e3dbb8a13c170377c284563118f16c5e04740/sys-init/scripts/build-development-cc.py#L106-L125)
  checks Clang, LLD, nm, objcopy, objdump, readelf and Zig. It
  [links the compiler and runner](https://github.com/gonz0w/Aether/blob/6f2e3dbb8a13c170377c284563118f16c5e04740/sys-init/scripts/build-development-cc.py#L169-L196)
  with guarded musl, startup objects and Aether providers.
  These tools and the full sysroot need no guest installation for this example.

### SDK handoff

For the **indexed LLVM build**, the first missing deliverable is an
Aether-hosted Clang driver with a matching SDK. Origins has source records
only for these tools. The compiler image does not supply that driver.

| Step | Origins input | Required binding |
| --- | --- | --- |
| Compile both files separately | [Clang](base/clang/21.1.8/source.kv) and [LLVM core](base/llvm/21.1.8/source.kv) | CC, resource headers and target-only includes. Keep the project header explicit. |
| Archive and index | Same LLVM core | AR = llvm-ar and RANLIB = llvm-ranlib. No additional source archives. |
| Link via CC | [LLD](base/lld/21.1.8/source.kv) and musl | Verify ld.lld, crt1.o, crti.o, main.o, libanswer.a, required providers and wraps, libc.a and crtn.o against an approved SDK. Exact startup and provider selection remains open. |
| Resolve runtime helpers | [compiler-rt](base/compiler-rt/21.1.8/source.kv) if required | Check actual symbols and driver defaults. This example alone cannot prove a [builtins](LLVM.md#vanilla-compiler-rt-builtins) dependency or its absence. |

Keep [LLVM CMake modules](base/llvm-cmake/21.1.8/source.kv), host CMake,
C++ bootstrap tools and generators on the build side. Qualify the tools'
own runtime and the SDK separately. The [Make disk comparison](../docs/evidence/make-disk/RESULTS.md#guarded-sdk)
covers 231 SDK entries. Its version wrapper cannot supply general program startup.

Repeat the same success and failure checks from clean scratch with the
[original Makefile](../tests/fixtures/developer-build/Makefile). Bind the
recipe shell, CC, AR, RANLIB and flags explicitly. Run serially with built-in
rules and variables disabled. This invocation needs a broader Make and
process contract than the compiler image provides.

### Earlier host link

The [host check](../docs/evidence/developer-bootstrap/observations.json)
verified six tool hashes against a local Aether tool lock, then used only
the example's header. Both expected failures occurred. The successful
static link produced x86-64 ELF with no unresolved symbols. The link uses
main as a placeholder entry, without startup files or libc. **Do not run
that output.** That first check did not run Make. Reproduce the
host check from this repository with the same trusted tool lock and a
private work/or04-bootstrap directory. Compare tool hashes with the receipt
before using another checkout.

```sh
python3 -B docs/evidence/developer-bootstrap/observe.py.txt ../Aether/.deps/hash-leaf-work/.deps/source-tools.json
```

## Build order and acceptance

1. **General C toolchain.** Cross-build the [SDK tools](#sdk-handoff)
   for Aether. Repeat the indexed build on Aether with the cache disabled.
   Reject a missing target header or library without consulting host paths.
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
4. **Ninja.** The [draft](base/ninja/1.13.2/README.md) uses CMake with
   host Make and the shipped parsers. The alternative Python bootstrap uses a C++14 compiler on its Unix path
   and runs the generated bootstrap tool. Pin the build machine's Python,
   C++ toolchain and generator separately. Do not execute a cross-built
   Ninja on the build host. Aether needs a C++ runtime and working process,
   filesystem and dependency tracking. Preserve Apache-2.0 COPYING and
   review bundled notices. Test a handwritten graph before adding CMake or
   Meson. Require correct incremental builds and failure propagation.

The persistent development profile also selects Python, CMake, Meson and
Rust/Cargo. Keep the compiler stacks and build systems out of rescue.
Check larger archives against the [1 GiB object limit](../docs/contracts/LOCAL-STORE.md)
and budget for safe extraction separately.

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
