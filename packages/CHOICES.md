# Choose features and preview a patch overlay

SPDX-License-Identifier: BSD-2-Clause.

Run these read-only commands from the Origins checkout with Python 3.10+.
Start with the package alone to see its upstream pin, supported choices,
fixed settings and unpatched selection.

```sh
python3 -B tools/package_choices.py base/tzcode --profile lean
python3 -B tools/package_choices.py base/tzdata --use=-docs
python3 -B tools/package_choices.py base/python-setuptools --use=-docs
python3 -B tools/package_choices.py base/python-flit-core --profile lean
python3 -B tools/package_choices.py base/meson --use=-docs
python3 -B tools/package_choices.py base/python-build --profile lean
python3 -B tools/package_choices.py base/python-installer --use=-docs
python3 -B tools/package_choices.py base/python-packaging --profile lean
python3 -B tools/package_choices.py base/python-pyproject-hooks --use=-docs
python3 -B tools/package_choices.py base/hwdata --profile lean
python3 -B tools/package_choices.py base/smartmontools --use=-docs
python3 -B tools/package_choices.py base/libtasn1 --profile lean
python3 -B tools/package_choices.py base/libcbor --use=-docs
python3 -B tools/package_choices.py base/gdbm --use=-docs
python3 -B tools/package_choices.py base/libb2 --profile lean
python3 -B tools/package_choices.py base/parallel --profile lean
python3 -B tools/package_choices.py base/zsh-completions --use=-docs
python3 -B tools/package_choices.py base/bc --profile lean
python3 -B tools/package_choices.py base/bc --use=-docs
python3 -B tools/package_choices.py base/tmux --profile lean
python3 -B tools/package_choices.py base/libedit --use=-docs
python3 -B tools/package_choices.py base/attr --profile lean
python3 -B tools/package_choices.py base/acl --use=-docs
python3 -B tools/package_choices.py base/libestr --profile lean
python3 -B tools/package_choices.py base/libfastjson --use=-docs
python3 -B tools/package_choices.py base/libmd --profile lean
python3 -B tools/package_choices.py base/libbsd --use=-docs
python3 -B tools/package_choices.py base/popt --profile lean
python3 -B tools/package_choices.py base/logrotate --profile lean
python3 -B tools/package_choices.py base/libpipeline --use=-docs
python3 -B tools/package_choices.py base/libpsl --profile lean
python3 -B tools/package_choices.py base/libxslt --use=-docs
python3 -B tools/package_choices.py base/libidn2 --profile lean
python3 -B tools/package_choices.py base/libiconv --profile lean
python3 -B tools/package_choices.py base/libunistring --use=-docs
python3 -B tools/package_choices.py base/gmp
python3 -B tools/package_choices.py base/mpfr --profile lean
python3 -B tools/package_choices.py base/libmpc --use=-docs
python3 -B tools/package_choices.py base/libffi --profile lean
python3 -B tools/package_choices.py base/mpdecimal --use=-docs
python3 -B tools/package_choices.py base/libevent --profile lean
python3 -B tools/package_choices.py base/libuv --use=-docs
python3 -B tools/package_choices.py base/pcre2 --profile lean
python3 -B tools/package_choices.py base/sqlite --use=-docs
python3 -B tools/package_choices.py base/rhash --profile lean
python3 -B tools/package_choices.py base/fzf --profile lean
python3 -B tools/package_choices.py base/shfmt --use=-docs
python3 -B tools/package_choices.py base/direnv --profile lean
python3 -B tools/package_choices.py base/yq --use=-docs
python3 -B tools/package_choices.py base/ripgrep --profile lean
python3 -B tools/package_choices.py base/fd --use=-docs
python3 -B tools/package_choices.py base/bat --profile lean
python3 -B tools/package_choices.py base/eza --use=-docs
python3 -B tools/package_choices.py base/hyperfine --profile lean
python3 -B tools/package_choices.py base/procs --use=-docs
python3 -B tools/package_choices.py base/bottom --profile lean
python3 -B tools/package_choices.py base/dust --profile lean
python3 -B tools/package_choices.py base/duf --profile lean
python3 -B tools/package_choices.py base/rclone --use=-docs
python3 -B tools/package_choices.py base/libxml2
python3 -B tools/package_choices.py base/brotli --profile lean
python3 -B tools/package_choices.py base/nghttp2 --use=-docs
python3 -B tools/package_choices.py base/nghttp3
python3 -B tools/package_choices.py base/ngtcp2 --profile lean
python3 -B tools/package_choices.py base/ncurses --profile lean
python3 -B tools/package_choices.py base/ncurses --use=-terminfo
python3 -B tools/package_choices.py base/zsh --profile lean
python3 -B tools/package_choices.py base/mawk --profile lean
python3 -B tools/package_choices.py base/jq --profile lean
python3 -B tools/package_choices.py base/oniguruma --profile lean
python3 -B tools/package_choices.py base/time --profile lean
python3 -B tools/package_choices.py base/which --profile lean
python3 -B tools/package_choices.py base/expat --profile lean
python3 -B tools/package_choices.py base/libyaml --profile lean
python3 -B tools/package_choices.py base/jsoncpp --profile lean
python3 -B tools/package_choices.py base/utf8proc --profile lean
python3 -B tools/package_choices.py base/flex --profile lean
python3 -B tools/package_choices.py base/bison --profile lean
python3 -B tools/package_choices.py base/gperf --profile lean
python3 -B tools/package_choices.py base/re2c --profile lean
python3 -B tools/package_choices.py base/pkgconf --profile lean
python3 -B tools/package_choices.py base/ninja --use=+pselect,-docs
python3 -B tools/package_choices.py base/autoconf --profile lean
python3 -B tools/package_choices.py base/automake --profile lean
python3 -B tools/package_choices.py base/libtool --profile lean
python3 -B tools/package_choices.py base/tar --profile lean
python3 -B tools/package_choices.py base/libarchive --use=+zlib,-docs
python3 -B tools/package_choices.py base/libzip --profile lean
python3 -B tools/package_choices.py base/grep --profile lean
python3 -B tools/package_choices.py base/findutils --use=-docs
python3 -B tools/package_choices.py base/gawk --use=-lint
python3 -B tools/package_choices.py base/less --use=+secure
python3 -B tools/package_choices.py base/tree --profile lean
python3 -B tools/package_choices.py base/patch --use=-merge
python3 -B tools/package_choices.py base/diffutils --profile lean
python3 -B tools/package_choices.py base/sed --use=-i18n,-docs
python3 -B tools/package_choices.py base/m4 --use=+changeword
python3 -B tools/package_choices.py base/bzip2 --use=+recover
python3 -B tools/package_choices.py base/gzip --profile lean
python3 -B tools/package_choices.py base/xz --use=+small,-threads,-docs
python3 -B tools/package_choices.py base/zstd --use=+threads
python3 -B tools/package_choices.py base/lz4 --profile lean --use=+threads
python3 -B tools/package_choices.py base/xxhash --use=+dispatch,-docs
python3 -B tools/package_choices.py base/make
python3 -B tools/package_choices.py base/make --use=-docs,+grep-status
python3 -B tools/package_choices.py base/dash --profile lean --use=+docs
python3 -B tools/package_choices.py base/toybox-dev --use=+line-read
```

Each command prints one JSON preview. No command runs a recipe, downloads
a source, applies a patch, installs a program or changes a saved setting.
`vanilla` means an empty patch list. The build can still have deliberate
upstream settings. Source authenticity remains deferred.

## X11 source previews

The source-only entries for desktop/xorg-server 21.1.26 (Xvfb) and
desktop/xtrans 1.6.0 (UNIXCONN) default to vanilla. Each binds source.kv
and one fixed setting. To inspect Aether's installed display changes,
supply each package's separate pinned overlay using the instructions below.
These previews carry no hardware selection or build authorization.

```sh
python3 -B tools/package_choices.py desktop/xorg-server
python3 -B tools/package_choices.py desktop/xtrans
```

## Available flags

| Package | Default | Effect of changing it |
| --- | --- | --- |
| [base/tzcode](base/tzcode/2026f/README.md) | +docs | Lean omits only README. Both profiles keep the zic source inputs, version and LICENSE. |
| [base/tzdata](base/tzdata/2026f/README.md) | +docs | Lean omits only README. Both profiles keep the rules, tables, transformation inputs, version and LICENSE. |
| [base/python-setuptools](base/python-setuptools/84.2.1/README.md) | +docs | Lean omits only README.rst. Both profiles retain LICENSE, setuptools, _distutils_hack and bundled notices. Neither enables a startup hook. |
| [base/python-flit-core](base/python-flit-core/4.2.0/README.md) | +docs | Lean omits only README.rst. Both profiles retain LICENSE and the complete module tree, including bundled tomli and its notices. |
| [base/meson](base/meson/1.12.1/README.md) | +docs | Lean omits README.md. Both profiles retain Python modules, CMake data and COPYING. Neither stages the Windows helper. |
| [base/python-build](base/python-build/1.6.1/README.md) | +docs | Lean omits README.md. Both profiles keep the frontend sources, empty type marker, empty compatibility initializer and LICENSE. |
| [base/python-installer](base/python-installer/1.1.0/README.md) | +docs | Lean omits README.md. Both profiles keep Python sources, py.typed and LICENSE and exclude Windows launchers. |
| [base/python-packaging](base/python-packaging/26.4/README.md) | +docs | Lean omits README.rst. Both profiles keep the module tree, py.typed and all three license files. |
| [base/python-pyproject-hooks](base/python-pyproject-hooks/1.3.3/README.md) | +docs | Lean omits README.rst. Both profiles keep the module tree including the helper, py.typed and LICENSE. |
| [base/hwdata](base/hwdata/0.414/README.md) | +docs | Lean omits README. Both profiles keep pci.ids, usb.ids, COPYING and LICENSE. |
| [base/smartmontools](base/smartmontools/7.5/README.md) | +docs | Lean omits README. Both profiles keep drivedb.h, COPYING and AUTHORS. No executables. |
| [base/libtasn1](base/libtasn1/4.21.0/README.md) | +docs | Lean omits the README. Both profiles keep libtasn1.a, generated libtasn1.h and notices. |
| [base/libcbor](base/libcbor/0.15.2/README.md) | +docs | Lean omits README.md. Both profiles keep libcbor.a, shipped and generated headers and notices. |
| [base/gdbm](base/gdbm/1.26/README.md) | +docs | Lean omits README. Both profiles keep libgdbm.a, generated gdbm.h and COPYING. |
| [base/libb2](base/libb2/0.98.1/README.md) | Fixed | Both profiles keep libb2.a, blake2.h and COPYING. The release has no optional docs. |
| [base/parallel](base/parallel/20261122/README.md) | +docs | Lean omits parallel.1. Both profiles keep the script and all three license texts. |
| [base/zsh-completions](base/zsh-completions/0.36.0/README.md) | +docs | Lean omits README.md. Both profiles keep the five inactive scripts and LICENSE. |
| [base/bc](base/bc/1.08.2/README.md) | +docs | Lean omits bc.1 and dc.1. Both profiles keep both commands and notices, with dc shell escapes disabled. |
| [base/tmux](base/tmux/3.8a/README.md) | +docs | Lean omits tmux.1. Both profiles need matching terminal data at runtime. |
| [base/libedit](base/libedit/20260512-3.1/README.md) | +docs | Lean keeps libedit.a, histedit.h and notices. |
| [base/attr](base/attr/2.6.0/README.md) | +docs | Lean drops command manuals and keeps the inactive xattr.conf example. |
| [base/acl](base/acl/2.4.0/README.md) | +docs | Lean drops command manuals and keeps both tools, libacl.a, headers and notices. |
| [base/libestr](base/libestr/0.1.11/README.md) | +docs | Lean keeps libestr.a, libestr.h and notices. |
| [base/libfastjson](base/libfastjson/0.99.8/README.md) | +docs | Lean keeps the archive, seven namespaced headers and notices. |
| [base/libmd](base/libmd/1.3.0/README.md) | +docs | Lean keeps the archive, 11 public headers and notices. |
| [base/libbsd](base/libbsd/0.12.2/README.md) | +docs | Lean keeps the archive, selected bsd/ headers and notices. |
| [base/popt](base/popt/1.19/README.md) | +docs | Lean keeps libpopt.a, popt.h and the license. |
| [base/nettle](base/nettle/4.0/README.md) | +docs | Both libraries, public headers, metadata and licenses stay fixed. Lean omits README. |
| [base/librelp](base/librelp/1.15.0/README.md) | +docs | Lean omits README. Both profiles require both TLS providers, callback, library, header and notices. |
| [base/libgpg-error](base/libgpg-error/1.62/README.md) | +docs | Lean omits README. Both profiles require the target lock layout, library, headers and both licenses. |
| [base/bash](base/bash/5.3/README.md) | +docs | Lean omits the manual. Both profiles keep the build-host command and COPYING. |
| [base/coreutils](base/coreutils/9.12/README.md) | +docs | Lean omits both manuals. Both profiles keep tail, sort and COPYING. |
| [base/logrotate](base/logrotate/3.22.0/README.md) | +docs | Lean omits both manual pages. Both profiles keep the command and license notices. |
| [base/libpipeline](base/libpipeline/1.5.8/README.md) | +docs | Lean keeps libpipeline.a, pipeline.h and the license. |
| [base/libpsl](base/libpsl/0.23.3/README.md) | +docs | Built-in suffix list and explicit IDNA providers. |
| [base/libxslt](base/libxslt/1.1.45/README.md) | +docs | Static library for serial use with trusted XML and stylesheets. |
| [base/libidn2](base/libidn2/2.3.8/README.md) | +docs | Shipped IDNA tables only. Unicode notices stay in both profiles. |
| [base/libiconv](base/libiconv/1.19.1/README.md) | +docs | Static conversion library and public iconv.h. |
| [base/libunistring](base/libunistring/1.5/README.md) | +docs | Unicode library with public headers and an explicit libiconv prefix. |
| [base/gmp](base/gmp/6.3.0/README.md) | +docs | Static C library and matching gmp.h. |
| [base/mpfr](base/mpfr/4.2.2/README.md) | +docs | Requires a private target GMP prefix. |
| [base/libmpc](base/libmpc/1.4.1/README.md) | +docs | Requires matching target GMP and MPFR prefixes. |
| [base/libffi](base/libffi/3.8.3/README.md) | +docs | Static library with both target headers. |
| [base/mpdecimal](base/mpdecimal/4.0.1/README.md) | +docs | Static C library with 64-bit portable arithmetic. |
| [base/libevent](base/libevent/2.1.13/README.md) | +docs | Combined static library without OpenSSL, threads or kqueue. |
| [base/libuv](base/libuv/1.53.0/README.md) | +docs | Static library and public headers. Native backend unresolved. |
| [base/pcre2](base/pcre2/10.49/README.md) | +docs | Eight-bit Unicode library. No JIT. |
| [base/duf](base/duf/0.9.1/README.md) | +docs | Lean omits README.md. Both profiles use the same version and notices. |
| [base/rclone](base/rclone/1.76.1/README.md) | +docs | Lean omits README.md. Embedded assets and notices remain. |
| [base/hyperfine](base/hyperfine/2.0.0/README.md) | +docs | Lean omits README.md. Generated completions stay private. |
| [base/procs](base/procs/0.14.12/README.md) | +docs | Lean omits README.md. The docker feature stays enabled. |
| [base/bottom](base/bottom/0.15.0/README.md) | +docs | Lean omits README.md. Both profiles request btm with deploy enabled. |
| [base/dust](base/dust/1.2.8/README.md) | +docs | Lean omits README.md. Both profiles build dust from du-dust. |
| [base/bat](base/bat/0.26.1/README.md) | +docs | Lean omits README.md. The application and Git features stay enabled. |
| [base/eza](base/eza/0.23.5/README.md) | +docs | Lean omits README.md. Git support and license files remain. |
| [base/ripgrep](base/ripgrep/15.2.0/README.md) | +docs | Lean omits README.md. Both profiles leave PCRE2 off. |
| [base/fd](base/fd/10.5.0/README.md) | +docs | Lean omits README.md. Completion support stays compiled in. |
| [base/direnv](base/direnv/2.38.2/README.md) | +docs | Lean omits README.md. Embedded stdlib.sh and version.txt remain. No hooks. |
| [base/yq](base/yq/4.55.1/README.md) | +docs | Lean omits README.md. Both profiles retain the default formats and notices. |
| [base/fzf](base/fzf/0.74.3/README.md) | +docs | Lean omits README.md. Embedded shell and manual resources stay intact. |
| [base/shfmt](base/shfmt/3.15.0/README.md) | +docs | Lean omits README.md. Both profiles retain the license and dependency notices. |
| [base/rhash](base/rhash/1.4.7/README.md) | +docs | Static librhash and both public headers. Lean omits README.md and retains COPYING. |
| [base/sqlite](base/sqlite/3.55.0/README.md) | +docs | Serialized threading by default. No loadable extensions. |
| [base/libxml2](base/libxml2/2.15.4/README.md) | +docs | Static XML library for trusted input only. |
| [base/brotli](base/brotli/1.2.1/README.md) | +docs | Decoder and common static libraries only. |
| [base/nghttp2](base/nghttp2/1.71.0/README.md) | +docs | Static HTTP/2 library and headers. |
| [base/ngtcp2](base/ngtcp2/1.27.0/README.md) | +docs | Static QUIC core and headers. Lean omits README.rst and retains COPYING. No TLS adapter. |
| [base/nghttp3](base/nghttp3/1.19.0/README.md) | +docs | Static HTTP/3 library and headers. Bind QUIC separately. |
| [base/ncurses](base/ncurses/6.6/README.md) | +docs +terminfo | Lean keeps terminal data. Use -terminfo only with a separate data provider. |
| [base/zsh](base/zsh/5.9.2/README.md) | +docs | Require target libtinfo. No sh alias. |
| [base/mawk](base/mawk/1.3.4-20260302/README.md) | +docs | Use the release parser and built-in regex. No awk alias. |
| [base/jq](base/jq/1.8.2/README.md) | +docs +decnum | Require external Oniguruma. Use -decnum to disable decimal support. |
| [base/oniguruma](base/oniguruma/6.9.10/README.md) | +docs | Keep libonig.a and both public headers. |
| [base/time](base/time/1.10/README.md) | +docs | Stage GNU time with optional Info manual. |
| [base/which](base/which/2.23/README.md) | +docs | Require the internal allocator and keep the manual optional. |
| [base/expat](base/expat/2.11.0/README.md) | +docs | Keep the generated configuration header with both XML headers. |
| [base/libyaml](base/libyaml/0.2.7/README.md) | +docs | Keep yaml.h and the static YAML library. |
| [base/jsoncpp](base/jsoncpp/1.9.8/README.md) | +docs | Keep all ten public C++ headers. |
| [base/utf8proc](base/utf8proc/2.12.0/README.md) | +docs | Keep utf8proc.h and the Unicode data notice. |
| [base/flex](base/flex/2.7.22/README.md) | +docs | Keep FlexLexer.h with the scanner generator. |
| [base/bison](base/bison/3.8.2/README.md) | +docs | Keep parser skeletons, macros and transforms. |
| [base/gperf](base/gperf/3.3/README.md) | +docs | Stage only the command, notice and optional manual. |
| [base/re2c](base/re2c/4.6/README.md) | +docs | Retain syntax files and Unicode tables. |
| [base/pkgconf](base/pkgconf/3.0.11/README.md) | +docs | Stage pkgconf without a pkg-config alias. |
| [base/ninja](base/ninja/1.13.2/README.md) | +docs, -pselect | +pselect forces pselect instead of probing for ppoll. |
| [base/autoconf](base/autoconf/2.73/README.md) | +docs | Retain all seven scripts and macro data. |
| [base/automake](base/automake/1.20/README.md) | +docs | Keep versioned commands and aclocal macros. |
| [base/libtool](base/libtool/2.6.2/README.md) | +docs | Stage Libtool and Libtoolize with support files. |
| [base/tar](base/tar/1.35/README.md) | +docs | Stage GNU tar without rmt. |
| [base/libarchive](base/libarchive/3.8.11/README.md) | +docs, -zlib | +zlib requires target zlib for the static library. |
| [base/libzip](base/libzip/1.12.1/README.md) | +docs | The static library always requires target zlib. |
| [base/grep](base/grep/3.12/README.md) | +docs | This draft stages GNU grep without PCRE or aliases. |
| [base/findutils](base/findutils/4.11.0/README.md) | +docs | This draft stages find and xargs together. |
| [base/gawk](base/gawk/5.4.2/README.md) | +docs, +lint | This draft can omit lint checking with -lint. |
| [base/less](base/less/692/README.md) | +docs, -secure | This draft can compile in secure mode with +secure. |
| [base/tree](base/tree/2.3.2/README.md) | +docs | This draft stages tree with an optional manual. |
| [base/patch](base/patch/2.8.1/README.md) | +docs, +merge | -merge omits merge support from GNU patch. |
| [base/diffutils](base/diffutils/3.12/README.md) | +docs | -docs omits manuals for cmp, diff, diff3 and sdiff. |
| [base/sed](base/sed/4.10/README.md) | +docs, +i18n | -i18n disables the upstream i18n option. Translated messages are disabled in both modes. |
| [base/m4](base/m4/1.4.21/README.md) | +docs, -changeword | +changeword enables the upstream extension. |
| [base/bzip2](base/bzip2/1.0.8/README.md) | +docs, -recover | +recover adds bzip2recover. -docs omits bzip2.1. |
| [base/gzip](base/gzip/1.15/README.md) | +docs | -docs omits gzip.1. The command stays enabled. |
| [base/xz](base/xz/5.8.5/README.md) | +docs, -threads, -small | +small favors library size over speed. +threads requests POSIX threads. -docs omits xz.1. |
| [base/zstd](base/zstd/1.6.0/README.md) | +docs, -threads | +threads requests pthread workers. -docs omits zstd.1. |
| [base/lz4](base/lz4/1.11.1/README.md) | +docs, -threads | +threads requests pthread workers. -docs omits lz4.1. |
| [base/xxhash](base/xxhash/0.8.4/README.md) | +docs, -dispatch | +dispatch requests x86 runtime dispatch. -docs omits xxhsum.1. |
| [base/dash](base/dash/0.5.13.5/README.md) | +docs | -docs skips install-data and keeps install-exec and both notices. |
| [base/make](base/make/4.4.1/README.md) | +docs, -grep-status | -docs omits make.1 and keeps COPYING. +grep-status selects the research correction for build.sh read failures. |
| [base/toybox-dev](base/toybox-dev/0.8.14/README.md#development-build-inputs) | -line-read | +line-read selects the reviewed grep/cut read-error correction. |
| [base/toybox](base/toybox/0.8.14/README.md), [base/wc](base/wc/0.8.14/README.md) | Fixed | Inspect the existing applet choices. Neither accepts a development correction by name. |

Start with the [package defaults](choices.json). The optional `lean`
profile changes only declared docs choices to no. Explicit per-package
flags override the profile. Use one comma-separated `--use=` argument
(up to 256 characters after the equals sign). Prefix each flag with
`+` or `-`. Unknown, repeated or contradictory flags fail. No ambient USE,
ORIGINS_DOCS, compiler variables or host library probes influence the plan.
Documentation choices map to ORIGINS_DOCS=yes or no. For the four
[data libraries](../docs/contracts/PACKAGE-TREE.md#data-libraries), lean
omits only the upstream README. LZ4, XZ and Zstandard map threads to ORIGINS_THREADS.
The other feature switches are ORIGINS_DISPATCH for xxHash,
ORIGINS_SMALL for XZ and ORIGINS_RECOVER for bzip2.
Only Ninja maps +pselect to ORIGINS_PSELECT=yes. Its default allows
the upstream probe. Lean [build tools](../docs/contracts/PACKAGE-TREE.md#build-tools)
retain required scripts, macro data and notices while dropping manuals.

Only libarchive maps the zlib switch to ORIGINS_ZLIB. Both library
drafts retain headers and license notices in lean mode. Their overview
manuals are optional. A preview cannot approve a dependency.
GNU grep is separate from the Toybox development applet. The catalog
does not resolve overlapping command paths. gawk maps lint to ORIGINS_LINT
and less maps secure to ORIGINS_SECURE. Secure mode limits pager features
and grants no additional system permissions.
GNU patch, sed and M4 use ORIGINS_MERGE, ORIGINS_I18N and
ORIGINS_CHANGEWORD respectively. Choosing GNU patch does not apply a
patch overlay. All switches accept yes or no. The owner must separately
verify target support before building. Lean never removes legal notices.
The corrections are separate research selections. A vanilla preview
does not waive correctness requirements for a supported image. Keep the
[development image's required correction](base/toybox-dev/0.8.14/README.md#development-build-inputs)
and its existing gates. None of these choices adds a dependency provider.

## Keep a patch series outside the base

For a working example with a separate guest recipe, see the
[Toybox comm overlay](overlays/aether-comm/README.md). Its preparation
helper checks the recipe and port output in addition to the series.

The following example reuses the existing Make correction as a local
overlay. The example digest pins the exact reviewed manifest. Use a fresh
physical directory you own. Keep it for inspection.

```sh
umask 077
series_dir=$(mktemp -d /private/tmp/origins-series.XXXXXXXX) &&
cp docs/evidence/choices/series.json packages/base/make/4.4.1/files/grep-status.patch "$series_dir/" &&
python3 -B tools/package_choices.py base/make --use=-docs \
    --overlay "$series_dir/series.json" 9e925f34aa89cfaacf122e67babf5677cf597b879d0bfc5af5b5232f4e150c0c
```

For your own series, start from the [example](../docs/evidence/choices/series.json).

1. Inspect the package without an overlay. Record the exact package,
   version and base_sha256. Review its sources, recipe and notices.
2. Set the overlay owner and name. Place each patch beside the manifest.
   Record each filename, SHA-256 and license label in application order.
   Review the patch contents, provenance, applicable terms, tests and
   retirement conditions separately. Keep the original archive unchanged.
3. Review the manifest and retain its SHA-256 independently. Pass that
   pin to `--overlay` with the absolute manifest path. Never recompute the
   expected pin from an incoming file as a substitute for review.
4. Check the order and resulting selection_sha256. A changed base needs
   a fresh review. A changed patch or order needs a new manifest pin.
   Omit the overlay to return to the unpatched preview. There is no
   priority search, repository enablement, automatic merge or rollback.

Only one series is accepted. Combining it with a named correction or
another series fails. Review a single explicit composition instead.
Patch files are opaque here. Matching hashes do not establish that a
patch is safe, applicable, licensed or equivalent to a named correction.

## Local file and output rules

Use stable, physical absolute paths under the [store path rules](../docs/contracts/LOCAL-STORE.md).
No links or special files. Files must have one hard link. The
`origins-overlay-v1` manifest is 1–8,192 bytes of ASCII JSON. Whitespace
is part of the pin. Use exactly the seven fields in the example. Reject
duplicate fields, unknown keys and versions. The owner and name are
[lowercase tokens](../docs/contracts/SOURCE-RECORDS.md), with owner
`base` reserved. They are labels, not verified identities. Supply 1–16
patches. Each entry has exactly file, sha256 and license strings. Use
distinct token basenames ending in .patch, distinct lowercase SHA-256
digests and 1–1,048,576 bytes per patch. License labels are 1–64 ASCII
letters, digits, dots, plus or minus signs, starting with a letter or
digit. A label does not replace a license review. Check all inputs again
at use time. This reader assumes a stable checkout and overlay directory.

The local preview accepts up to 128 KiB (131,072 bytes) for choices.json.
It reads at most one extra byte to detect overflow and checks the pinned
SHA-256 before parsing JSON. This limit applies only to the catalog.
On a recipe change, review the affected fields, exact file hashes and tests before
updating the catalog pin in the tool. Each listed base input is bounded
at 64 KiB. Use paths relative to the package version directory except
for wc's shared notice, whose base/ path starts under packages/. Fixed
entries describe configure switches, commands or applets. They are never executed.

The `origins-choices-v1` JSON result always has status `preview-only`.
It includes the deferred source record, profile, modification label,
decisions (default, value and from), selection and two SHA-256 values.
The base covers the selection's package, version, inputs and fixed fields.
The full selection also covers effective options, phase environment,
ordered patches and, when supplied, the overlay owner, name and manifest
digest. Hash each of these two objects independently using sorted ASCII
keys, compact JSON separators and a single final LF. Equivalent effective
choices share an identity regardless of profile or argument order.
The hashes omit SDK and dependency closure. Never use them as a build
cache key, signed source record or replacement approval.

Exit 0 means preview, help or version succeeded. Exit 64 means invalid
arguments. Exit 2 means an input or combination was rejected. Exit 1
means an I/O failure. Interrupting with Ctrl-C exits 130. Inspect stderr,
correct the inputs and rerun. Discard incomplete output on failure.
See the [comparison](../docs/evidence/choices/RESULTS.md) and
[pkg-mgr handoff](../docs/PKG-MGR.md#package-choice-preview).
