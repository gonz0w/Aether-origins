# Source package authoring tree

SPDX-License-Identifier: BSD-2-Clause.

Start with the [local v1 contract](../docs/contracts/PACKAGE-TREE.md).
Repository checks never download, build or install an upstream package.
The base catalog tracks 170 distinct upstream archives across 172 package
directories. The separate [desktop development ledger](desktop/README.md)
adds fifteen source records with explicit offline input checks. Its
[parallel live selection](inputs/aether-desktop-live.json) preserves those inputs
and records the manager, Go helper, window check and private owner payloads.
The [111 draft recipes](#recipe-drafts) include Python module sources, hardware databases, commands, shell completions and static development libraries.
All candidates still need Origins package admission.
[Check the private originals offline](../docs/evidence/base-originals/RESULTS.md)
to distinguish recorded pins from locally available archives.

The [standalone comm overlay](overlays/aether-comm/README.md) uses the
existing Toybox archive and a separate guest Makefile. Select it explicitly
for the Aether compiler image. The default Toybox draft stays unchanged.

## System shell and utilities

See the [normal and rescue command map](SHELL-CORE.md) for Zsh invocation,
Toybox applets and individual GNU and mawk programs selected by userland.
The [rescue source inventory](SHELL-CORE.md#rescue-source-inventory)
accounts for the original archives. The import profile and recipe drafts
remain separate.

## Full toolchain sources

These are separate, vanilla build-tool candidates. Neither selects a provider,
replaces a package or adds an executable recipe. Follow each record for the
creator URL, exact SHA-256 and deferred authenticity decision.

| Original | Bytes | Scope still to review |
| --- | ---: | --- |
| [LLVM project 23.1.8](base/llvm-project/23.1.8/source.kv) | 179,149,036 | Clang and LLVM build inputs, runtimes, Apache-2.0 WITH LLVM-exception and component notices. Keep the [split 21.1.8 inputs](LLVM.md) separate. |
| [Rust compiler 1.100.1](base/rustc-src/1.100.1/source.kv) | 263,344,852 | Bootstrap compiler, bundled LLVM, crates, MIT OR Apache-2.0 and third-party terms. The [Git and Cargo inventory](inputs/README.md) covers different inputs. |

On 2026-12-21 both originals matched previously recorded release checksums
and passed private store `put` and `verify` ([#31](https://github.com/gonz0w/Aether-origins/issues/31)).
The [LLVM release bundle](../docs/evidence/build-source/inputs.json) also
verified offline against an unenrolled root. Rust has a checksum match only.
Dependency and advisory coverage remain unknown. Keep both on hold.

For another original, compare its bytes with a separately recorded pin,
then follow the [private store procedure](../docs/contracts/LOCAL-STORE.md).
Keep archive bytes outside Git. Add a source-only directory, document the
review gaps here and update the [offline inventory](../docs/DEVELOPMENT.md#offline-source-inventory)
pin and counts together. The 1 GiB limit applies to each original archive.
It grants no extraction, build or publication authority.

## Developer toolchain dependencies

[Verify 54 developer archives offline](../docs/evidence/developer-originals/RESULTS.md)
for the existing build utilities, generators and supporting libraries.
The intake host keeps those originals in a separate private store.

The [compiler bootstrap sources](inputs/README.md#compiler-bootstrap-sources)
include the pinned Rust LLVM fork and earlier Rust and Go compiler sources.
The [Python build tools](inputs/README.md#python-build-tools) cover Meson's
backend and a candidate offline wheel workflow. Five [system library
options](inputs/README.md#system-library-options) support CPython, Cargo
and CMake. All fourteen are vanilla source records. The default toolchains
and rescue set stay unchanged.

### Toybox build host

The existing [Toybox](base/toybox/0.8.14/README.md), [wc](base/wc/0.8.14/README.md)
and [development commands](base/toybox-dev/0.8.14/README.md) drafts require
host tools before their target applets exist. The following two source
candidates grant no shell, alias, command replacement or installation.

| Source | Static evidence from Toybox 0.8.14 |
| --- | --- |
| [GNU Bash 5.3](base/bash/5.3/source.kv) | Both `scripts/genconfig.sh` and `scripts/make.sh` request Bash. |
| [GNU coreutils 9.12](base/coreutils/9.12/source.kv) | The generators use commands including `sort -s`, `tr`, `head` and `readlink -f`. Keep the normal and rescue command sets separate. |

Both original archives matched the recorded Homebrew formula digests.
The Bash formula reported 5.3.20 while the original `bash-5.3.tar.gz`
declares `PATCHLEVEL 0` in patchlevel.h. Only the unpatched 5.3 base is
recorded. Review upstream fixes, both projects' GPL-3.0-or-later terms,
bundled components and build configuration before use.

[Issue 35](https://github.com/gonz0w/Aether-origins/issues/35) preserved both
originals plus the existing Toybox and [mawk](base/mawk/1.3.4-20260302/source.kv)
inputs in the private `work/toybox-host-35/store`. The [developer archive
set](../docs/evidence/developer-originals/RESULTS.md) supplies candidate
sources for Make, GNU sed, grep, cmp, xargs and gzip. Confirm host egrep
compatibility, the awk provider, generated helpers, host compiler, SDK and
target library probes separately. Git is conditional on a Git checkout.
The release archive requires no checkout.

## Headless source candidates

The [developer toolchain and Helix inventory](inputs/README.md) covers
[Rust 1.100.1](base/rust/1.100.1/source.kv),
[Cargo 0.101.0](base/cargo/0.101.0/source.kv) and
[Go 1.27.5](base/go/1.27.5/source.kv). Dependency versions and grammar
archives are grouped by consumer outside the top-level package count.

Browse the [developer and administration catalog](HEADLESS-CATALOG.md)
for 99 more source records, grouped by purpose.

- [Developer dependencies](HEADLESS-CATALOG.md#developer-dependencies)
- [Shell utilities](HEADLESS-CATALOG.md#shell-utilities)
- [Diagnostics](HEADLESS-CATALOG.md#diagnostics)
- [System administration](HEADLESS-CATALOG.md#system-administration)
- [Administration inputs](HEADLESS-CATALOG.md#administration-inputs)
- [Network administration](HEADLESS-CATALOG.md#network-administration)
- [Storage administration](HEADLESS-CATALOG.md#storage-administration)

The 31 entries below are vanilla source records. Each link opens a
source.kv file with the upstream URL, byte count and SHA-256. The groups
describe possible uses.
No donor patches or build instructions were imported. Provider choices
and optional dependencies remain open.

### Interactive tools

| Source record | Purpose |
| --- | --- |
| [helix 25.07.1](base/helix/25.07.1/source.kv) | Editor with [offline grammar sources](inputs/README.md#helix-grammars) and runtime data in the pinned tag |
| [ripgrep 15.2.0](base/ripgrep/15.2.0/source.kv) | Recursive text search (rg) |
| [fd 10.5.0](base/fd/10.5.0/source.kv) | File search |
| [bat 0.26.1](base/bat/0.26.1/source.kv) | Syntax-aware file display |
| [fzf 0.74.3](base/fzf/0.74.3/source.kv) | Interactive fuzzy selection |
| [less 692](base/less/692/source.kv) | Pager candidate |

### Development

| Source record | Purpose |
| --- | --- |
| [python 3.14.11](base/python/3.14.11/source.kv) | CPython interpreter and build tooling |
| [cmake 4.5.1](base/cmake/4.5.1/source.kv) | C and C++ project configuration |
| [meson 1.12.1](base/meson/1.12.1/source.kv) | Python-based build configuration |
| [patch 2.8.1](base/patch/2.8.1/source.kv) | GNU patch for explicit patch series |
| [gettext 1.0](base/gettext/1.0/source.kv) | Translation tools and runtime libraries |

### Archives and compression

| Source record | Purpose |
| --- | --- |
| [tar 1.35](base/tar/1.35/source.kv) | GNU tar |
| [libarchive 3.8.11](base/libarchive/3.8.11/source.kv) | Multi-format archive library and tools, including ZIP support |
| [gzip 1.15](base/gzip/1.15/source.kv) | Gzip streams |
| [bzip2 1.0.8](base/bzip2/1.0.8/source.kv) | Bzip2 streams |
| [xz 5.8.5](base/xz/5.8.5/source.kv) | XZ utilities and liblzma |
| [zstd 1.6.0](base/zstd/1.6.0/source.kv) | Zstandard |
| [lz4 1.11.1](base/lz4/1.11.1/source.kv) | LZ4 |
| [zlib 1.4](base/zlib/1.4/source.kv) | Deflate library, [vanilla puff](base/zlib/1.4/README.md) and [bin-writer](base/zlib/1.4/README.md#vanilla-bin-writer) |
| [brotli 1.2.1](base/brotli/1.2.1/source.kv) | Brotli library and tools |

### Transfer and administration

| Source record | Purpose |
| --- | --- |
| [curl 8.24.0](base/curl/8.24.0/source.kv) | Transfer client and libcurl |
| [openssh 10.6p2](base/openssh/10.6p2/source.kv) | Portable OpenSSH, client and server source |
| [opendoas 6.8.2](base/opendoas/6.8.2/source.kv) | Portable doas candidate |
| [openssl 3.5.10](base/openssl/3.5.10/source.kv) | TLS and cryptographic libraries |
| [nghttp2 1.71.0](base/nghttp2/1.71.0/source.kv) | HTTP/2 support for curl |

### Supporting libraries

| Source record | Purpose |
| --- | --- |
| [expat 2.11.0](base/expat/2.11.0/source.kv) | XML parsing |
| [libffi 3.8.3](base/libffi/3.8.3/source.kv) | Foreign function calls |
| [sqlite 3.55.0](base/sqlite/3.55.0/source.kv) | SQLite amalgamation with configure script |
| [pcre2 10.49](base/pcre2/10.49/source.kv) | Optional regular expression engine for ripgrep |
| [libiconv 1.19.1](base/libiconv/1.19.1/source.kv) | Character encoding conversion |
| [libedit 20260512-3.1](base/libedit/20260512-3.1/source.kv) | Alternative line editor |

The [archive measurements](../docs/evidence/catalog-01/observations.json)
record which checksums matched Void, Homebrew or Flathub. These comparisons
establish byte identity only. Review signer authority, upstream notices,
offline inputs and the target recipe before any build or distribution.
Recheck moving references on updates and keep the recorded hashes fixed.

- Helix uses the upstream tag archive because the bundled release exceeded
  the earlier 80 MiB object limit. Its grammar archives are stored separately.
- The Python archive uses the upstream capitalized filename.
- The network and administration sources grant no access. TLS trust data,
  key-only SSH policy and elevation rules stay with the system owners.

See [headless tools](HEADLESS.md) for the development pair, proposed
disk and process diagnostics and isolated library discovery tests.

## Retired sources

[Issue 22](https://github.com/gonz0w/Aether-origins/issues/22) removed six
unapproved sources from discovery. None of the recipe drafts or the
[first C build](BUILD-TOOLS.md#first-c-build) requires them. The original
[screen](../docs/evidence/provenance-screen/RESULTS.md) recorded SHA-1
signature packets for the last five. This does not establish compromise.

| Archived record | Why it can wait |
| --- | --- |
| [c-ares](../docs/evidence/retired-sources/base/c-ares/1.34.9/source.kv) | [curl 8.24.0](https://github.com/curl/curl/blob/curl-8_24_0/CMakeLists.txt#L171) defaults ENABLE_ARES to OFF. Its native resolver and secure DNS still need qualification. |
| [ed](../docs/evidence/retired-sources/base/ed/1.22.6/source.kv) | Helix is the selected editor. No recipe needs ed scripts. |
| [lzip](../docs/evidence/retired-sources/base/lzip/1.26/source.kv) | ed was the only top-level .lz archive. |
| [file](../docs/evidence/retired-sources/base/file/5.46/source.kv) | No selected build requires standalone file or libmagic. |
| [help2man](../docs/evidence/retired-sources/base/help2man/1.49.3/source.kv) | No draft generates manuals from command help. |
| [readline](../docs/evidence/retired-sources/base/readline/8.3/source.kv) | No selected recipe requires GNU Readline. [Python 3.14](https://docs.python.org/3.14/using/configure.html#cmdoption-with-readline) supports other choices. |

These pins serve historical replay only. Reconsider a source when a named
consumer needs it, with fresh review under the [same policy](../docs/contracts/SOURCE-CONFIDENCE.md).

## Preview flags and patches

Run `python3 -B tools/package_choices.py base/make --use=-docs` to
preview Make without its manual. The [flag and overlay guide](CHOICES.md)
shows the vanilla defaults, lean profile, named corrections and
an example user patch series. Previewing never changes a recipe.

## Developer tools

The [first offline C build](BUILD-TOOLS.md#first-c-build) uses the compiler
image's built-in tools, then repeats with Make. The separate
[LLVM 21.1.8 source review](LLVM.md) covers ten
compiler, linker and runtime inputs including LLVM core and Clang. Developer sources stay separate from the five
inputs to the script trial below.

- [GNU Make 4.4.1](base/make/4.4.1/README.md) passed development import and `--version` after cold boot without the package disk. That disk profile cannot run recipes.
- [pkgconf 3.0.11](base/pkgconf/3.0.11/source.kv) for library discovery
- [Ninja 1.13.2](base/ninja/1.13.2/source.kv) for generated build graphs

## Prepare the native import sources

Use this host procedure to collect the upstream inputs for the
[native package script trial](../docs/PKG-MGR.md#development-image).
The output contains exactly five unchanged archives. The [system build guide](https://github.com/gonz0w/Aether/blob/31c58e0b79f7969680620d04fd85778c89141d67/sys-init/docs/PACKAGE-IMPORT-FIT.md)
owns compilation, SDK, tool locks, patches and execution. The output alone
cannot build the full image or install a program.

| Original file and source record | Role at Aether revision 31c58e0 | Upstream notice to retain |
| --- | --- | --- |
| [musl-1.2.6.tar.gz](base/musl/1.2.6/source.kv) | Guarded static C runtime, headers and startup objects | COPYRIGHT |
| [ncurses-6.6.tar.gz](base/ncurses/6.6/source.kv) | Static libtinfo for Zsh, separate terminal data | COPYING |
| [zsh-5.9.2.tar.xz](base/zsh/5.9.2/source.kv) | Shell running the package scripts | LICENCE |
| [toybox-0.8.14.tar.gz](base/toybox/0.8.14/source.kv) | Fixed multicall utility set for the import | LICENSE and separate kconfig terms |
| [mawk-1.3.4-20260302.tgz](base/mawk/1.3.4-20260302/source.kv) | Record validation and package views | COPYING |

1. On a Python 3.10+ host, put the first four files under their exact names
   in one offline directory. Supply the mawk archive separately. Obtain inputs
   through reviewed channels and retain signature evidence. A source URI is
   provenance only. This helper checks byte identity only.
2. From the Origins root, set the first two paths below to your copies.
   Use stable physical absolute paths without symlinks, dot components or
   trailing slashes. Use a private parent you own with mode 0700. For the
   system builder, keep the output path to letters, digits and `_./+@-`.

   ```sh
   inputs=/absolute/offline
   mawk=/absolute/mawk-1.3.4-20260302.tgz
   parent=$(mktemp -d /private/tmp/origins-import.XXXXXXXX)
   python3 tools/prepare_import_sources.py "$inputs" "$mawk" "$parent"
   ```

3. Require exit 0 and use the printed `import-…/sources` directory for
   inspection. The [recorded run](../docs/evidence/import-sources/observations.json)
   compared all five files with the system locks and ran the frozen pkg-mgr
   `verify-source` operation. It rejected a same-size mawk mutation. Separate
   offline GnuPG checks matched Zsh and ncurses primary fingerprints. Origins
   has enrolled no signer. Complete signature, license, adaptation and SDK
   reviews remain required before package admission.

The helper requires the exact five pinned records before reading their
digest and size fields. It reads single-link regular files through the
[store's path and byte checks](../docs/contracts/LOCAL-STORE.md) with the
1 GiB per-object cap. It creates a fresh 0700 child, copies into 0600
files in `pending`, then renames that directory to `sources` after all five
copies verify and close. Allow 13 MiB per attempt. It never runs recipes,
unpacks, downloads or removes data. Assume stable ancestors and no competing
writer with the same user ID. Power-loss recovery is unqualified.

Usage exits 64, record or byte-policy rejection 2, I/O errors including
missing files 1, and interruption 130. Preserve the diagnostic and any
partial output. A late error can leave a renamed directory. Inspect it
before retrying with corrected inputs. Each retry gets a fresh child.

### Match the Aether build

The following paths are relative to `userland/experiments/` in the
[pinned system tree](https://github.com/gonz0w/Aether/tree/31c58e0b79f7969680620d04fd85778c89141d67/userland/experiments).
Use the original archives for every derivation. The system applies its
native changes in its own build trees.

- `native-c/build.py --io --source-build` takes musl via `--musl-archive`.
  Its syscall and I/O bindings, allocator protection and error handling
  remain required for the guarded SDK.
- `filesystem-service/r1-zsh-source.py --import-only` reads musl, ncurses
  and Zsh from `--sources`. It adapts the terminfo directory reader and
  Zsh execution, stack and wait handling for this profile.
- `awk-reference/build-native.py --import` takes mawk via `--archive`.
  It preserves the released parser, builds generators for the host and
  links the target against Aether's import providers.
- `package-hash-fit/build.py --profile state-import` takes Toybox via
  `--archive`. Its `miniconfig-state-import` selects basename, cat, chmod,
  cmp, cp, dirname, find, id, ls, mkdir, mktemp, mv, rm, sed, sha256sum,
  sort, stat, tr and wc. The builder applies `sha256-read-error.patch`
  to prevent digest success on failed reads and `id-numeric-uid.patch`
  to allow numeric effective UID without a passwd lookup. Keep both
  separate from the six-applet draft below.

## Recipe drafts

Do not execute package.mk.in or phases.sh.in by hand. The .in suffix marks pending
owner integration; no text-substitution engine exists.

- [base/tzcode 2026f](base/tzcode/2026f/README.md) — source inputs for the IANA zone compiler.
- [base/tzdata 2026f](base/tzdata/2026f/README.md) — matching civil time rules, tables and transformation scripts.
- [base/python-setuptools 84.2.1](base/python-setuptools/84.2.1/README.md) — Meson backend sources and bundled dependencies without startup hooks or Windows launchers.
- [base/python-flit-core 4.2.0](base/python-flit-core/4.2.0/README.md) — Python build backend sources with bundled tomli.
- [base/meson 1.12.1](base/meson/1.12.1/README.md) — Meson modules and CMake data without the Windows shell helper.
- [base/python-build 1.6.1](base/python-build/1.6.1/README.md) — Python build frontend sources only.
- [base/python-installer 1.1.0](base/python-installer/1.1.0/README.md) — wheel installer sources without Windows launchers.
- [base/python-packaging 26.4](base/python-packaging/26.4/README.md) — Python packaging utilities as source files.
- [base/python-pyproject-hooks 1.3.3](base/python-pyproject-hooks/1.3.3/README.md) — build hook caller and helper sources.
- [base/hwdata 0.414](base/hwdata/0.414/README.md) — PCI and USB ID lists only.
- [base/smartmontools 7.5](base/smartmontools/7.5/README.md) — drive database only. No smartctl, smartd or updater.
- [base/libtasn1 4.21.0](base/libtasn1/4.21.0/README.md) — static ASN.1 library using the shipped parser.
- [base/libcbor 0.15.2](base/libcbor/0.15.2/README.md) — static CBOR library with shipped and generated headers.
- [base/gdbm 1.26](base/gdbm/1.26/README.md) — static GDBM and its generated header for optional database consumers.
- [base/libb2 0.98.1](base/libb2/0.98.1/README.md) — static BLAKE2 library and header without host CPU tuning.
- [base/parallel 20261122](base/parallel/20261122/README.md) — GNU Parallel script only.
- [base/zsh-completions 0.36.0](base/zsh-completions/0.36.0/README.md) — five developer completions without activation.
- [base/bc 1.08.2](base/bc/1.08.2/README.md) — GNU bc and dc calculators with shell escapes disabled in dc.
- [base/tmux 3.8a](base/tmux/3.8a/README.md) — Terminal multiplexer using libevent and libtinfo.
- [base/libedit 20260512-3.1](base/libedit/20260512-3.1/README.md) — Static line editing library for interactive tools.
- [base/attr 2.6.0](base/attr/2.6.0/README.md) — getfattr, setfattr and static libattr for extended attributes.
- [base/acl 2.4.0](base/acl/2.4.0/README.md) — getfacl, setfacl and static libacl for file access lists.
- [base/libestr 0.1.11](base/libestr/0.1.11/README.md) — Static string library for logging tools.
- [base/libfastjson 0.99.8](base/libfastjson/0.99.8/README.md) — Static JSON library with private offline build preparation.
- [base/libmd 1.3.0](base/libmd/1.3.0/README.md) — Static digest interfaces for base utilities.
- [base/libbsd 0.12.2](base/libbsd/0.12.2/README.md) — Static BSD utility interfaces with namespaced headers.
- [base/popt 1.19](base/popt/1.19/README.md) — Static option parsing library.
- [base/nettle 4.0](base/nettle/4.0/README.md) — Static Nettle and Hogweed with target GMP and a separate host compiler.
- [base/librelp 1.15.0](base/librelp/1.15.0/README.md) — Static RELP library with both TLS backends. Consumer linking remains open.
- [base/libgpg-error 1.62](base/libgpg-error/1.62/README.md) — Static library and paired headers. Blocked on the Aether lock layout.
- [base/bash 5.3](base/bash/5.3/README.md) — Private Toybox build host only, patch level 0.
- [base/coreutils 9.12](base/coreutils/9.12/README.md) — Standalone tail and sort for rescue.
- [base/logrotate 3.22.0](base/logrotate/3.22.0/README.md) — Log rotation command without scheduling or configuration.
- [base/libpipeline 1.5.8](base/libpipeline/1.5.8/README.md) — Static process pipeline library with bundled gnulib support.
- [base/libpsl 0.23.3](base/libpsl/0.23.3/README.md) — Static public suffix library using shipped data.
- [base/libxslt 1.1.45](base/libxslt/1.1.45/README.md) — Static stylesheet processing for trusted local inputs.
- [base/libidn2 2.3.8](base/libidn2/2.3.8/README.md) — Static IDNA library using the release's Unicode tables offline.
- [base/libiconv 1.19.1](base/libiconv/1.19.1/README.md) — Character encoding conversion library with its install header.
- [base/libunistring 1.5](base/libunistring/1.5/README.md) — Unicode string handling with a target libiconv dependency.
- [base/gmp 6.3.0](base/gmp/6.3.0/README.md) — Multiple-precision arithmetic with a target-specific header.
- [base/mpfr 4.2.2](base/mpfr/4.2.2/README.md) — Correctly rounded floating-point arithmetic using GMP.
- [base/libmpc 1.4.1](base/libmpc/1.4.1/README.md) — GNU MPC complex arithmetic using MPFR and GMP.
- [base/libffi 3.8.3](base/libffi/3.8.3/README.md) — Static foreign function interface for future ctypes support.
- [base/mpdecimal 4.0.1](base/mpdecimal/4.0.1/README.md) — Static C decimal arithmetic library.
- [base/libevent 2.1.13](base/libevent/2.1.13/README.md) — Combined static event library for future tmux builds.
- [base/libuv 1.53.0](base/libuv/1.53.0/README.md) — Static asynchronous I/O library for CMake, pending an Aether backend.
- [base/pcre2 10.49](base/pcre2/10.49/README.md) — Eight-bit Unicode regex library without JIT.
- [base/fzf 0.74.3](base/fzf/0.74.3/README.md) — Interactive fuzzy selection without shell activation.
- [base/shfmt 3.15.0](base/shfmt/3.15.0/README.md) — Shell formatter without editor integration.
- [base/duf 0.9.1](base/duf/0.9.1/README.md) — Report filesystem usage.
- [base/rclone 1.76.1](base/rclone/1.76.1/README.md) — Transfer and synchronize files.
- [base/hyperfine 2.0.0](base/hyperfine/2.0.0/README.md) — Benchmark commands.
- [base/procs 0.14.12](base/procs/0.14.12/README.md) — Inspect processes.
- [base/bottom 0.15.0](base/bottom/0.15.0/README.md) — Monitor system resources with btm.
- [base/dust 1.2.8](base/dust/1.2.8/README.md) — Show disk usage by directory.
- [base/bat 0.26.1](base/bat/0.26.1/README.md) — Display files with syntax highlighting.
- [base/eza 0.23.5](base/eza/0.23.5/README.md) — List directory contents with Git support.
- [base/ripgrep 15.2.0](base/ripgrep/15.2.0/README.md) — Search file contents with rg.
- [base/fd 10.5.0](base/fd/10.5.0/README.md) — Find paths with fd.
- [base/direnv 2.38.2](base/direnv/2.38.2/README.md) — Directory environments without shell hook activation.
- [base/yq 4.55.1](base/yq/4.55.1/README.md) — Structured data queries with upstream format defaults.
- [base/rhash 1.4.7](base/rhash/1.4.7/README.md) — Static librhash and public headers for CMake evaluation.
- [base/sqlite 3.55.0](base/sqlite/3.55.0/README.md) — Static SQLite amalgamation without runtime extension loading.
- [base/libxml2 2.15.4](base/libxml2/2.15.4/README.md) — XML library for trusted input only.
- [base/brotli 1.2.1](base/brotli/1.2.1/README.md) — Decoder and common library for HTTP content.
- [base/nghttp2 1.71.0](base/nghttp2/1.71.0/README.md) — Static HTTP/2 library.
- [base/ngtcp2 1.27.0](base/ngtcp2/1.27.0/README.md) — Static QUIC transport core without a TLS adapter.
- [base/nghttp3 1.19.0](base/nghttp3/1.19.0/README.md) — Static HTTP/3 library without a QUIC provider.
- [base/ncurses 6.6](base/ncurses/6.6/README.md) — Static libtinfo and headers with optional terminal data.
- [base/zsh 5.9.2](base/zsh/5.9.2/README.md) — Shell command using the selected target libtinfo.
- [base/mawk 1.3.4-20260302](base/mawk/1.3.4-20260302/README.md) — Separate host generators and target command.
- [base/jq 1.8.2](base/jq/1.8.2/README.md) — Require external Oniguruma. Use -decnum to disable decimal support.
- [base/oniguruma 6.9.10](base/oniguruma/6.9.10/README.md) — Keep libonig.a and both public headers.
- [base/time 1.10](base/time/1.10/README.md) — Stage GNU time with optional Info manual.
- [base/which 2.23](base/which/2.23/README.md) — Require the internal allocator and keep the manual optional.
- [base/expat 2.11.0](base/expat/2.11.0/README.md) — Keep the generated configuration header with both XML headers.
- [base/libyaml 0.2.7](base/libyaml/0.2.7/README.md) — Keep yaml.h and the static YAML library.
- [base/jsoncpp 1.9.8](base/jsoncpp/1.9.8/README.md) — Keep all ten public C++ headers.
- [base/utf8proc 2.12.0](base/utf8proc/2.12.0/README.md) — Keep utf8proc.h and the Unicode data notice.
- [base/flex 2.7.22](base/flex/2.7.22/README.md) — Keep FlexLexer.h with the scanner generator.
- [base/bison 3.8.2](base/bison/3.8.2/README.md) — Keep parser skeletons, macros and transforms.
- [base/gperf 3.3](base/gperf/3.3/README.md) — Stage only the command, notice and optional manual.
- [base/re2c 4.6](base/re2c/4.6/README.md) — Retain syntax files and Unicode tables.
- [base/pkgconf 3.0.11](base/pkgconf/3.0.11/README.md) Stage pkgconf without a pkg-config alias.
- [base/ninja 1.13.2](base/ninja/1.13.2/README.md) +pselect forces pselect instead of probing for ppoll.
- [base/autoconf 2.73](base/autoconf/2.73/README.md) Retain all seven scripts and macro data.
- [base/automake 1.20](base/automake/1.20/README.md) Keep versioned commands and aclocal macros.
- [base/libtool 2.6.2](base/libtool/2.6.2/README.md) Stage Libtool and Libtoolize with support files.
- [base/tar 1.35](base/tar/1.35/README.md) stages GNU tar without rmt.
- [base/libarchive 3.8.11](base/libarchive/3.8.11/README.md) offers optional zlib support.
- [base/libzip 1.12.1](base/libzip/1.12.1/README.md) requires target zlib and a generated header.
- [base/grep 3.12](base/grep/3.12/README.md) stages GNU grep without PCRE or aliases.
- [base/findutils 4.11.0](base/findutils/4.11.0/README.md) stages find and xargs together.
- [base/gawk 5.4.2](base/gawk/5.4.2/README.md) can omit lint checking with -lint.
- [base/less 692](base/less/692/README.md) can compile in secure mode with +secure.
- [base/tree 2.3.2](base/tree/2.3.2/README.md) stages tree with an optional manual.
- [base/patch 2.8.1](base/patch/2.8.1/README.md) -merge omits merge support from GNU patch.
- [base/diffutils 3.12](base/diffutils/3.12/README.md) -docs omits manuals for cmp, diff, diff3 and sdiff.
- [base/sed 4.10](base/sed/4.10/README.md) -i18n disables the upstream i18n option. Translated messages are disabled in both modes.
- [base/m4 1.4.21](base/m4/1.4.21/README.md) +changeword enables the upstream extension.
- [base/bzip2 1.0.8](base/bzip2/1.0.8/README.md) can add the separate recovery command.
- [base/gzip 1.15](base/gzip/1.15/README.md) stages gzip with an optional manual.
- [base/xz 5.8.5](base/xz/5.8.5/README.md) offers small mode and POSIX threads independently.
- [base/zstd 1.6.0](base/zstd/1.6.0/README.md) can enable pthread workers.
- [base/lz4 1.11.1](base/lz4/1.11.1/README.md) stages the compression command with optional worker threads.
- [base/xxhash 0.8.4](base/xxhash/0.8.4/README.md) stages xxhsum with optional x86 dispatch.
- [base/make 4.4.1](base/make/4.4.1/README.md) bootstraps via the release shell script and stages an optional manual.
- [base/dash 0.5.13.5](base/dash/0.5.13.5/README.md): small shell, explicit configure
  arguments and manual payload choice.
- [base/toybox 0.8.14](base/toybox/0.8.14/README.md): six selected applets plus bracket
  alias, concrete miniconfig and regular-file multicall stage proposal.
- [base/toybox-dev 0.8.14](base/toybox-dev/0.8.14/README.md) selects grep and cut
  for generated headers and package manifests using the same archive.
  The [development build](base/toybox-dev/0.8.14/README.md#development-build-inputs)
  takes one explicit correctness patch. The default stays vanilla.
- [base/wc 0.8.14](base/wc/0.8.14/README.md) uses the same upstream Toybox
  archive with a standalone applet check. The draft stops before linking.
  A separate [pkg-mgr rehearsal](base/wc/0.8.14/README.md#private-registration-rehearsal)
  continued through native linking and private registration.

Inspect metadata as text; never source it or invoke Make to read it. Ordinary
`sh tests/check.sh` applies ShellCheck and sh -n to the recipe text without executing
it. Separate synthetic phase controls execute first-party drafts with recording
tools and private test payloads only. Source authority, extraction, native test/SDK
closure and consumer integration
remain required; test/extract phases currently fail explicitly. No desktop build
gate, source/standards pin or sibling implementation is changed by this tree.
