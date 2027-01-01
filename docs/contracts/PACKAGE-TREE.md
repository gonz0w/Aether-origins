# Source package tree — local v1 authoring contract

2026-10-19. SPDX-License-Identifier: BSD-2-Clause.

The **local authoring layout** now includes 111 package drafts.
It is not a published source profile, executable repository adapter, package admission
or affected-owner approval. Source execution/publication still requires the existing
[handoff gates](FIRST-HANDOFF.md) and [trust policy](TRUST-OVERLAYS.md). No new engine,
manifest language, feature solver or crypto protocol is introduced.

## Tree and identity

Use `packages/<namespace>/<name>/<version>/`. Namespace/name obey the existing
[source-record](SOURCE-RECORDS.md) token grammar. These initial version directories
are lowercase tokens, not version-comparison expressions. A different upstream label
needs an explicit reviewed directory mapping; never silently normalize it. No latest
symlink, priority ordering or implicit provider selection. One selected upstream
version per initial package; later coexistence needs explicit selection.

The initial recipe directories use the files below. A source-only
candidate may start with just `source.kv` and an entry in the
[package guide](../../packages/README.md). Such entries have no phase or
local package mapping. Never infer a recipe or installation from their presence.

| File | Responsibility |
| --- | --- |
| source.kv | Existing pkg-mgr descriptive checksum fields; exact archive bytes, origin and deferred authenticity |
| package.mk.in | Literal proposed pkg-mgr recipe variables, including explicit local name and /usr prefix; trusted code, not a metadata inspection interface |
| phases.sh.in | POSIX-shell phase draft; .in marks unintegrated code, not an expansion/substitution language |
| miniconfig | Toybox-only actual upstream configuration, retained as a build input |
| files/gpl-2.0.txt | Verbatim GPL text for notice/source-tool review, shared by reference for wc; upstream notices remain separately required |
| files/grep-status.patch | GNU Make 4.4.1 bootstrap experiment only, excluded from the default recipe |
| files/line-read.patch | Optional Toybox development correction selected explicitly by the Aether fit only |
| README.md | Role, options, dependency/test/native limitations and source/license/update review links; documentation, not an install manifest |

The tar, libarchive and libzip drafts use their directory names as
local package names. Only GNU tar stages usr/bin/tar.
The grep, findutils, gawk, less and tree drafts use their directory names
as local package names. Findutils owns find and xargs only. Keep GNU grep
separate from the Toybox applet and reject unresolved ownership conflicts.
The patch, diffutils, sed, m4, bzip2, gzip, xz and zstd drafts use their directory names as local
package names. GNU diffutils always supplies cmp, diff, diff3 and
sdiff. The bzip2 recover option adds a second command.
The `base/lz4` and `base/xxhash` drafts propose local names `lz4` and `xxhash`.
Repository IDs `base/make`, `base/dash`, `base/toybox`, `base/toybox-dev` and `base/wc` propose the local names
`make`, `dash`, `toybox`, `toybox-dev` and `wc` in their Make definitions. The [wc draft](../../packages/base/wc/0.8.14/README.md)
shares Toybox's exact source pin and has its own standalone selection. The consumer must check collisions
across its whole selected closure. A matching basename does not authorize replacement.
Recipe revision is the selected Git snapshot/object identity; the eventual complete
source record also carries its existing positive integer revision. No self-hash or
fabricated final record is stored beside an incomplete SDK/review closure.

Collected executable/data inputs retain lowercase physical relative names. Source
records can materialize those exact names under their existing path grammar; they
are not virtual labels that can be lowercased later. Upstream archives remain whole
source objects under e.g. `dist/dash-0.5.13.5.tar.gz`; extracted Makefile/COPYING names
are inside a separately validated work tree, not source-record logical paths.
Authoring README.md is not an executable input or materialized recipe path. Thus
these first packages need no source-record grammar or sibling parser amendment.

## Metadata, recipes and phases

Read source.kv as data, never dot/source it. Initial files are at most 8192 bytes,
ASCII printable values and LF separators, one key=value per line with a final LF.
Split only at the first equals sign; no expansion, quoting language or evaluation.
Require each of record_type, source_uri, source_kind, source_hash_alg, source_hash,
source_size, verification_result and result_label exactly once; reject unknown or
duplicate keys. These initial records use record_type=source, source_kind=release-archive, source_hash_alg=sha256, 64 lowercase
hex digits and decimal source_size within the 1 GiB private store cap.
The URI is a bounded opaque provenance string, not a selected transport policy.
This narrows the existing owner format for these drafts; it does not amend that
format's parser or authorize a generic key/value loader. Its eight existing fields retain
verification_result=defer and result_label=source-authenticity-not-proven, including
when a signature observation exists. It supplies identity to the owner verifier;
its source_uri is provenance, never permission to fetch. No remote fetch or archive
is checked into this tree. Inputs are acquired/admitted separately into private
storage with size/hash/authentication evidence.

The proposed owner adapter binds ORIGINS_PACKAGE_DIR to a pinned private materialized
recipe directory and LOCAL_SOURCE to an independently selected verified cache file.
It then includes the trusted package.mk.in through its own mk/pkg.mk recipe workflow.
Do not run make to inspect metadata, even with -n: Make parsing can execute code.
No recipe is runnable as a standalone Makefile and there is no root build-all target.

Existing owner phase order remains fetch → verify → extract → patch → configure →
build → test → stage-install → manifest. Fetch/verify/manifest and all state remain
pkg-mgr-owned. Each phase invokes `sh phases.sh.in PHASE` in the owner workflow;
patch lists are empty in these source drafts. No install, registration, boot or
service activation follows merely from stage completion.

These drafts deliberately reject extract and test with exit2: safe archive intake
and exact target oracles have not been bound. Unknown phases/arguments reject with
exit64. The wc draft also blocks native linking and staging pending owner
bindings. GNU Make, dash and multicall Toybox have concrete configure/build/stage drafts.
The [Make research run](../evidence/make-bootstrap/RESULTS.md) used
separate, exact-pin intake and selected phases in isolated scratch.
Ordinary checks still use only synthetic host controls.
The owner must complete extract/test integration before its phase chain can finish;
there is no environment flag to turn those blocked phases into success.

## Owner environment and confinement seam

The inspected mk/pkg.mk currently exports its own ROOT/PKGNAME/PREFIX/work/stage/
source fields and CC. It does **not** supply every new variable below; the adapter
must explicitly bind/forward them and record effective values. This is a proposed
seam, not a drop-in compatibility claim or permission to change sibling code.

| Binding | Rule |
| --- | --- |
| WRKDIR/source | Owner-validated extracted source in its private work tree, original source identity already checked; no symlink/host fallback |
| ORIGINS_PACKAGE_DIR | Absolute stable materialized recipe/input directory; bind every helper/config/license hash |
| ROOT, STAGEDIR | Owner's checked private root and exactly ROOT/stage/ followed by the chosen local name; stage install never uses a live prefix |
| MAKE, BUILD_SHELL, BASH_FOR_BUILD, CC, CXX, CC_FOR_BUILD, HOSTCC, SED, AR, RANLIB | Bind applicable executable/wrapper identities and transitive host/SDK inputs; no implicit compiler/tool lookup accepted as provenance |
| BUILD_TRIPLE, HOST_TRIPLE | Actual agreed build-machine and produced-program conventions; a GNU triple is not a native-runtime support claim |
| CFLAGS/CPPFLAGS/LDFLAGS and generator flags | Explicit applicable values, possibly empty; exact argv/environment recorded; no host CPU auto-selection |
| OPTIMIZE, LDOPTIMIZE, CPUS | Toybox requires explicit target policy and parallel budget 1..256; preserve unstripped artifact with NOSTRIP=1 |
| PATH, locale, source/temp environment | Owner pins the required bootstrap tools, C locale and absence of ambient SDK/library fallback, plus any extra upstream environment inputs |

Shell path/equality checks are sanity checks, not hostile filesystem isolation,
no-follow extraction or native authority enforcement. The owner validates stable
ancestor/type/mode/confinement and provides its execution isolation before invoking
trusted recipes. Upstream calls can have partial effects; stop on failure, retain
owned work/logs, and let the owner reconcile/clean up. These drafts do no cleanup.

Dash's generator strategy must produce runnable helpers with target-correct signal,
type and syntax data. A host CC_FOR_BUILD name alone proves neither. Toybox's HOSTCC
helpers differ; its target library probes require an isolated allowed SDK and an
effective linked-library audit. No native ABI/component/grant or SDK digest is guessed.

## Options, payloads and dependencies

Use actual upstream switches/config files as the first explicit selections. Package
README tables identify fixed, selectable and unsupported choices. The
[local catalog](../../packages/choices.json) binds the 111 drafts to the
[read-only preview](../../packages/CHOICES.md). It rejects unknown flags,
keeps fixed options separate and emits only declared environment choices.
The [LZ4](../../packages/base/lz4/1.11.1/README.md) and
[xxHash](../../packages/base/xxhash/0.8.4/README.md) CLI drafts use
ORIGINS_DOCS and respectively ORIGINS_THREADS or ORIGINS_DISPATCH.
Each uses a single absolute CC wrapper that owns compiler, SDK, flags
and link policy. Bind its identity and options separately from the preview.
Use a fresh source and stage per selection. Never reuse a prior binary.
The preview has no dependency resolver. Consumer validation remains required.

GNU grep, findutils, gawk and less use release configure scripts and serial
Make targets. Bind the shell, build tools, target SDK and probe inputs.
Only grep generates its selected manual during the build. Bind the same
manual choice through staging. Tree passes its C inputs directly to the
pinned compiler wrapper. All five retain notices with manuals off.

GNU patch, diffutils, sed and M4 use the release configure scripts and
serial Make calls. Bind the shell, compiler, archiver, ranlib, Make,
SDK, build and host triples and flags. The lean profile omits manuals
and retains COPYING. Keep the patch merge, sed i18n and M4 changeword
choices independent of manual selection and any overlay.

The [compression choices](../../packages/CHOICES.md#available-flags) also
control the bzip2 recovery command, XZ small mode and XZ or Zstandard
threading. bzip2 and Zstandard use the same wrapper contract.
gzip and XZ need a pinned build shell, Make, target toolchain and explicit
build and host triples. Configure probes and generated files need review
before target use. No draft runs an upstream install target into a live prefix.

[GNU Make](../../packages/base/make/4.4.1/README.md) selects its man page with
ORIGINS_DOCS=yes (default) or no. COPYING remains mandatory. The private
stage uses 0755 for make and 0644 for both data files when present.
Configure requires explicit CXX. Use false for C-only probes.
Dash implements one narrow payload choice in its stage draft: ORIGINS_DOCS=yes
(default) or no, controlling install-data independently of install-exec. Legal
notices are always staged. Toybox uses its committed miniconfig and keeps uncompressed
help. The [development pair](../../packages/base/toybox-dev/0.8.14/README.md)
shares the Toybox source and notice bytes. It stages two separate single-link
copies for grep and cut in an empty private stage. Check both command
paths for collisions and retain the full cost of both files in accounting.
General applet/feature editing remains a reviewed input change, not a
working consumer option resolver. Final generated configuration and dependencies
must be compared with the requested input before admission.

Keep application features, payload/docs/locale, compiler/CPU/debug policy and caches
separate. Source reuse, compiler caches and complete build-output reuse remain owner
facilities, optional with a cache-off baseline. Relevant source/recipe/config/patch/
SDK/target/flags/policy changes invalidate reuse; no cache or speed claim is made.

Package docs declare host/bootstrap, generator, target-runtime and test requirements
with known versus unresolved identities. They are not a dependency lock. Promotion
needs exact package records for all required roles, including the same provider in
multiple roles; never drop an edge to fit a synthetic homogeneous owner fixture.

### Python build inputs

The [build frontend](../../packages/base/python-build/1.6.1/README.md)
in the [offline wheel toolchain](../../packages/inputs/README.md#python-build-tools)
depends on
[packaging](../../packages/base/python-packaging/26.4/README.md) and
[pyproject_hooks](../../packages/base/python-pyproject-hooks/1.3.3/README.md).
Stage each module tree under its own name in `usr/share/origins/python`.
Keep the nested license lookup modules in packaging and the subprocess
helper in pyproject_hooks. Both of these dependencies ship an empty `py.typed` marker.

Keep the empty `build/_compat/__init__.py` that marks the compatibility
subpackage. The [wheel installer](../../packages/base/python-installer/1.1.0/README.md)
imports `installer/_scripts` even on the POSIX path. Keep its initializer
and exclude all eight Windows launcher binaries from staging. The original
archive still contains those binaries and remains subject to source review.

[Flit Core](../../packages/base/python-flit-core/4.2.0/README.md) supplies
the declared build backend for those four projects. Keep its bundled
tomli 1.2.3 sources, type marker, vendor README, license and metadata
together even in lean mode. Review the bundled dependency separately.
The nested metadata does not register a Python distribution.

[Meson](../../packages/base/meson/1.12.1/README.md) stages the mesonbuild
modules and their CMake data. Omit the Windows shell helper, command
entry point and system policy. A future wheel build still needs a
reviewed setuptools backend. Ninja selection remains a consumer decision.

[Setuptools](../../packages/base/python-setuptools/84.2.1/README.md)
supplies candidate sources for Meson's declared wheel backend. Preserve
`setuptools` and `_distutils_hack` as sibling directories without creating
a `.pth` file. The 12 bundled distributions remain inside `setuptools/_vendor`.
Review their versions, licenses and import precedence before use. In
particular, the bundled packaging 26.3 differs from the separate 26.4 draft.

These files contain executable Python code. Keep them off the import path.
Staging does not register these projects or provide a working frontend.
The consumer still needs to approve the interpreter, dependency metadata,
build backend and subprocess isolation before use.

### Time zone sources

The [tzcode](../../packages/base/tzcode/2026f/README.md) and
[tzdata](../../packages/base/tzdata/2026f/README.md) archives both contain
top-level files named Makefile, version, LICENSE and README. Extract them
separately. Stage the compiler inputs under `usr/share/origins/tzcode`
and the rules under `usr/share/origins/tzdata`. Each draft checks its own
version file against the exact bytes `2026f` followed by one line feed.

The rule selection includes the seven regions, etcetera, factory, backward,
four lookup tables and the two AWK scripts for producing tzdata.zi.
Leave backzone and leap-second variants outside this selection.
Review the two pins together on updates. A consumer must bind the matching
compiler and transformation tools before generating TZif files for schedules
and log timestamps. Neither draft chooses a local zone.

### Hardware databases

[hwdata](../../packages/base/hwdata/0.414/README.md) supplies pci.ids
and usb.ids under usr/share/hwdata. Confirm each consumer's search path
and ownership before use. Device enumeration and module configuration
remain outside this selection.

[smartmontools](../../packages/base/smartmontools/7.5/README.md) supplies
only the drive database under usr/share/smartmontools. Despite its .h
suffix, drivedb.h belongs with the data files. Its patterns and presets
can change how a consumer handles a drive. Review parser compatibility,
precedence and device access separately before use.

Stage the shipped bytes directly without running upstream tools or
refreshing either database. Keep notices in both profiles. A database
change requires a new reviewed input.

### Encoding libraries

[libtasn1](../../packages/base/libtasn1/4.21.0/README.md) uses the
release parser ASN1.c and generates libtasn1.h for the target. Configure
resets modification times on NEWS.md and doc/libtasn1.texi even when
documentation is disabled. Supply an isolated writable copy with no
links to the original archive or shared source files. Keep the bundled
gnulib build private. Check target ABI and link closure before considering
this library for GnuTLS.

[libcbor](../../packages/base/libcbor/0.15.2/README.md) pairs its source
headers with configuration.h and cbor_export.h from the same build.
Keep host dpkg discovery and automatic release link-time optimization
off. Bind the SDK and review byte order, resource limits and compiler
feature probes before linking a consumer such as libfido2.

Neither draft selects a provider. Lean omits only the overview files.

### Static GDBM and libb2

Pair [GDBM](../../packages/base/gdbm/1.26/README.md) with the gdbm.h
generated by the same target configuration. Keep utilities, compatibility
interfaces and database creation outside this draft. Before selecting an
index backend for man-db, verify target file locking, persistence and
recovery with that consumer.

Use the reference sources for [libb2](../../packages/base/libb2/0.98.1/README.md).
Disable native CPU tuning and fat dispatch. Upstream configure can replace
compiler flags with -O3. Verify the effective target flags and archive
contents before native use. This draft selects no trusted provider.

Both drafts stage only a static archive, a public header and COPYING,
plus an optional README for GDBM. Leave target linking and execution
to separately authorized checks.

### Shipped scripts

[GNU Parallel](../../packages/base/parallel/20261122/README.md) keeps
its original interpreter line. Require a reviewed env, Perl, modules,
job shell and runtime tools before use. Keep all three license texts.

[Zsh developer completions](../../packages/base/zsh-completions/0.36.0/README.md)
stay under usr/share/zsh-completions/src. Preserve LICENSE and inline
notices. Treat these files as code. Even a completion request can cause
`_cmake` to invoke project commands. Leave fpath and startup files alone
pending shell and command review.

For both drafts configure and build only validate shipped inputs.
Stage unchanged files without invoking them or selecting interpreters.

### GNU calculators

[GNU bc 1.08.2](../../packages/base/bc/1.08.2/README.md) supplies both
bc and dc 1.5.2. Link each command against the private libbc.a from the
same build. Keep shell escapes in dc and optional line editors disabled.
Use the release parser, scanner and math header. Regenerating libmath.h
would run a target bootstrap executable during the build. Require GNU
Make and preserve the recipe's explicit exclusions for these inputs.

Verify the target link, arithmetic, input handling and shell restrictions
before native use. Keep both license files with the commands. The dc
manual cites the GNU Free Documentation License. Resolve the missing
standalone license text before distributing that manual.

### Terminal dependencies

Bind [tmux](../../packages/base/tmux/3.8a/README.md) and
[libedit](../../packages/base/libedit/20260512-3.1/README.md) to the
target [libtinfo](../../packages/base/ncurses/6.6/README.md) headers and
archive. For tmux also bind the combined static
[libevent](../../packages/base/libevent/2.1.13/README.md) provider.
Verify probe results, host generators, final links and provider receipts
before native use. Keep generated files in private build directories.
Supply the ncurses.h spelling of curses.h only for the tmux build.
For libedit keep the editrc.5.roff probe input even in lean builds.
Verify all six generated headers and review the host shell and AWK
used by the upstream makelist script.

The current ncurses selection supplies dumb, vt100 and xterm-256color.
It lacks the screen entry for tmux's cross-build default. The terminal
outside tmux and the terminal emulated inside a pane need separate checks.
Keep sessions on hold pending matching data, PTY and socket support and
review of the platform fallback. Neither draft selects a system shell or
changes the existing terminal database.

### File administration tools

Stage [attr](../../packages/base/attr/2.6.0/README.md) first.
[acl](../../packages/base/acl/2.4.0/README.md) needs its target
attr/error_context.h. Keep the upstream public header transformations
in the private stage. Preserve both sets of notices even without manuals.
Leave xattr.conf under usr/share/examples/attr for review.

The build owner must verify static links and target headers. Both drafts
require configure to retain openat2 support and unsafe restore warnings.
Keep native use on hold until the platform owners verify path resolution,
extended attributes, ACL enforcement and restore behavior on Aether.
Neither recipe activates configuration or changes live file permissions.

### Logging libraries

[libestr](../../packages/base/libestr/0.1.11/README.md) uses its shipped
configure script. [libfastjson](../../packages/base/libfastjson/0.99.8/README.md)
requires offline preparation. Run the pinned autoreconf wrapper only in
a fresh private copy during an authorized build. Bind its tools and macro
search paths, preserve the original tree and record generated inputs.
The owner must enforce network isolation and review host detection,
target probes and effective compiler and linker settings.

Keep the seven libfastjson headers together under usr/include/libfastjson.
Check atomic operations, thread and math dependencies and the static
consumer link before use. Both profiles retain the shipped notices.
The libfastjson archive lacks the Apache 2.0 license file referenced by
atomic.h. Keep distribution on hold pending notice review. Neither draft
selects an rsyslog configuration or starts a service.

### BSD utility dependencies

Use the [base libmd](../../packages/base/libmd/1.3.0/README.md) stage for
[libbsd](../../packages/base/libbsd/0.12.2/README.md). Verify the provider
receipt, target SDK, include search order and actual static link inputs.
Check for conflicts with libc and existing digest headers before installation.
The [desktop libmd pin](../../packages/desktop/libmd/1.1.0/source.kv)
remains separate.

Keep libbsd headers under usr/include/bsd. Check the configured interfaces
and time definitions against the target ABI. Do not substitute another
system's host triple or add the BSD include directory to global compiler
flags. A consumer must select any header overlay explicitly. Both drafts
retain notices when optional documentation is disabled.

### Command-line libraries

Both drafts use private static builds. Check the staged public header and
archive together against the target SDK. Both profiles keep the license.

- [popt](../../packages/base/popt/1.19/README.md) parses command options.
  Match the target libiconv receipt to the selected SDK. Review the
  system configuration path and locale behavior before linking a consumer.
- [libpipeline](../../packages/base/libpipeline/1.5.8/README.md) uses the
  release's bundled gnulib support. Keep generated wrappers private.
  Bind /bin/sh inside the isolated build environment and check the
  configured shell path before staging. Confirm the target provides
  /bin/sh and working fork, exec, pipes, signals and
  child status handling before use. A cross-configuration guess cannot
  establish those capabilities.

### TLS library inputs

[Nettle 4.0](../../packages/base/nettle/4.0/README.md) pairs the static
Nettle and Hogweed archives with their headers and target metadata. Require
the 64-bit external GMP configuration even when configure would accept a
reduced build. Keep the host table generator separate from target tools.
The [consumer checks](../../packages/base/gnutls/3.8.14/COMPATIBILITY.md)
remain open.

### Logging dependencies

[librelp](../../packages/base/librelp/1.15.0/README.md) requires target
GnuTLS and OpenSSL and checks the certificate verification callback before
building the archive. The rsyslog consumer still needs explicit discovery
and a complete static link. Neither profile enables forwarding.

[libgpg-error](../../packages/base/libgpg-error/1.62/README.md) requires
an exact target lock layout before configure. The pinned release lacks
the Aether definition. Keep real builds blocked. The fixture prepares the
errno tables and paired headers before the static library. Both profiles
keep COPYING and COPYING.LIB. Lean omits README.

### Toybox build host

[Bash 5.3](../../packages/base/bash/5.3/README.md) uses the build triple
for both configure identities. Keep the shell and generated helpers on
the build host. Only bash, COPYING and the optional manual enter the
private stage. Review fixes before use. The draft leaves BASH_FOR_BUILD
unbound and does not select a system shell.

### Rescue commands

[Coreutils](../../packages/base/coreutils/9.12/README.md) prepares the
configured gnulib and version files before building only src/tail and
src/sort. Stage both commands and COPYING. Lean omits both shipped manuals.
Keep cut and all other provider decisions separate.

### Log rotation command

[logrotate](../../packages/base/logrotate/3.22.0/README.md) uses the private
target popt and libiconv archives. Build only the logrotate target. Stage
the command under usr/sbin with the original and dependency licenses.
Keep the section 5 reference and generated section 8 manual together.
Leave configuration, state, scheduling and helper selection to the owners.
The draft excludes optional ACL and SELinux support. No use on live logs
is authorized.

### Public suffix and stylesheet libraries

Both drafts require a fresh private build and stage. Verify the dependency
receipts, common target SDK and actual static link inputs before use.
Lean omits the upstream overview and keeps mandatory notices.

- [libpsl](../../packages/base/libpsl/0.23.3/README.md) uses the shipped
  suffix table and the target libidn2, libunistring and libiconv stages.
  Preserve the list with its release and suppress regeneration on the direct
  library target. Reassess the list's age and data provenance before relying
  on it for cookie boundaries. Never refresh it during the build.
- [libxslt](../../packages/base/libxslt/1.1.45/README.md) requires the
  [libxml2](../../packages/base/libxml2/2.15.4/README.md) stage. Keep
  xsltconfig.h paired with its build. Restrict this combination to serial
  use with trusted local documents and stylesheets. The consumer must
  independently restrict file and network access.

### Offline IDNA library

[libidn2](../../packages/base/libidn2/2.3.8/README.md) requires the two
[Unicode libraries](#unicode-libraries) below. Bind ICONV_PREFIX and
UNISTRING_PREFIX to their respective staged usr directories. Verify both
receipts against one target SDK and confirm the static link order.

Preserve the verified release tree read-only. The lib Makefile can download
missing Unicode inputs and compile generators with the target compiler.
Use the two shipped C tables in the private build directory and suppress
both remake rules on the direct libidn2.la invocation. Keep network access
and target execution disabled independently. Reject missing tables or
mismatches. Never repair them by refreshing the data during a build.

Recheck the archive contents, rule names, generated header, provider
selection and [Make controls](../DEVELOPMENT.md#offline-idna-tables)
when changing the source or toolchain. Source admission, target support
and Unicode data currency require separate review.

### Unicode libraries

Preview the libraries separately. For a future build, use a fresh private
source tree, build directory and stage for each selection.

1. [GNU libiconv](../../packages/base/libiconv/1.19.1/README.md) supplies
   libiconv.a and usr/include/iconv.h. Take the public header from the
   configured include/iconv.h.inst. Keep the build header private.
2. [libunistring](../../packages/base/libunistring/1.5/README.md) takes
   ICONV_PREFIX pointing to the libiconv stage's usr directory. Preserve
   the unistring subdirectory under usr/include so public includes resolve.
   The rule for unistring/stdint.h tests absolute paths under /usr/include.
   Isolate those paths to reflect the target SDK before a real build.
   Compiler sysroot flags alone cannot redirect shell file tests.

Keep both stages tied to the same target SDK. The owner must verify the
dependency receipt and actual link inputs, exclude ambient providers and
check target recognition, locale behavior and conversion support before
native use. Lean omits the overview and keeps the supplied license texts.

### Arithmetic libraries

Preview each library separately. The preview selects no dependencies.
For a future build, use a fresh private tree and stage for each library.

1. [GMP](../../packages/base/gmp/6.3.0/README.md) supplies libgmp.a
   and the generated gmp.h. Pin the compiler for host generators separately
   from the target compiler. Keep the header with its target ABI.
2. [MPFR](../../packages/base/mpfr/4.2.2/README.md) needs GMP_PREFIX
   pointing to the staged GMP usr directory. Retain that dependency identity
   with libmpfr.a, mpfr.h and mpf2mpfr.h.
3. [GNU MPC](../../packages/base/libmpc/1.4.1/README.md) uses the same
   GMP_PREFIX and the MPFR stage's usr directory as MPFR_PREFIX.
   Its upstream archive name starts with mpc. The catalog key is base/libmpc.
   Quoted includes can select the release tree's mpc-impl.h and mpc.h.
   Require both to match their configured copies before building or staging.

The owner must verify dependency receipts, isolate search paths and check the
actual compiler and linker inputs. A file at the expected path cannot prove
provider identity. Verify target recognition and cross-compile probe answers
before native use. Lean omits the overview and keeps the license files.

### CPython libraries

Preview libffi and mpdecimal independently. Neither draft enables a Python
module. Both require a fresh private source tree and stage, explicit build
and host identities, and pinned tools. Neither bundled config.sub recognizes
Aether. Stop before a native build until the target identity is supported.
Do not substitute a different operating system.

- For [libffi](../../packages/base/libffi/3.8.3/README.md), keep libffi.a,
  ffi.h and ffitarget.h from the same configuration. Verify the target
  calling convention and callback memory requirements before using _ctypes.
- For [mpdecimal](../../packages/base/mpdecimal/4.0.1/README.md), pair
  libmpdec.a with its generated mpdecimal.h. Check the 64-bit arithmetic
  configuration against the SDK before using _decimal.

Lean drops only the overview. Both profiles retain the license notices.

### Event libraries

Use the names libevent and libuv with the existing private CMake and
Ninja workflow. Bind CMAKE and CMAKE_TOOLCHAIN_FILE to pinned host tooling
and the actual Aether SDK. Keep separate fresh source, build and stage
directories. Both profiles keep all selected headers and required notices.
Lean omits only the upstream README.

- For [libevent](../../packages/base/libevent/2.1.13/README.md), pair
  libevent.a with the generated event2/event-config.h from the same build.
  Disable kqueue because the cross-build assumes it works without a runtime
  check. Verify polling, clocks, sockets and signal behavior before tmux use.
- For [libuv](../../packages/base/libuv/1.53.0/README.md), retain the
  upstream header layout. The release lacks an Aether backend. Keep the
  actual target identity and defer CMake integration until the platform
  implementation and link dependencies are reviewed.

### Rust search tools

The [ripgrep](../../packages/base/ripgrep/15.2.0/README.md) and
[fd](../../packages/base/fd/10.5.0/README.md) drafts request a single
release binary with default features. Use an absolute pinned CARGO
wrapper and a fresh private WRKDIR. Bind the verified source tree under
source, a dedicated cargo-home with verified locked inputs and complete
reviewed dependency notices in notices.txt. Check every registry checksum
against the [crate index](../../packages/inputs/crates.json) and verify
workspace members against the archive. Include host build dependencies.

The owner must isolate Cargo configuration and ancestors, clear ambient
compiler, profile and target overrides, and deny network and VCS access.
Confine build scripts and procedural macros. Frozen offline resolution
alone cannot enforce those boundaries. Bind the experimental
x86_64-unknown-aether target, standard library, linker and SDK explicitly.
Reject host fallback. No native toolchain or working port is assumed.

The build uses one Cargo job and a new build directory. Verify the
target binary under build/x86_64-unknown-aether/release before staging.
Keep the original licenses and dependencies.txt under usr/share/licenses
in the package directory. Lean omits only the standalone README.md under
usr/share/doc. Neither recipe adds aliases or installs shell hooks.

### Rust file tools

[bat](../../packages/base/bat/0.26.1/README.md) and
[eza](../../packages/base/eza/0.23.5/README.md) use the same
[offline Cargo requirements](#rust-search-tools). Both keep upstream
Git support. Verify the locked native dependencies and prevent host
library discovery or implicit downloads. Preserve the full pinned tree,
including embedded data, build templates and notices. The recipe checks
selected files only. The owner verifies every archive member and confines
all host code before use. Keep Cargo's generated files private in both
profiles. Stage no shell integrations or aliases for cat or ls.

### Rust diagnostics

[hyperfine](../../packages/base/hyperfine/2.0.0/README.md),
[procs](../../packages/base/procs/0.14.12/README.md) and
[bottom](../../packages/base/bottom/0.15.0/README.md) follow the
[offline Cargo requirements](#rust-search-tools). Preserve the shipped
build scripts and their CLI inputs even in lean mode. Clear overrides
for generated files and nightly versions. Stage only the command,
licenses, dependency notices and optional README. Keep btm under the
bottom package identity. Retaining upstream features grants no process,
service or device access. Leave runtime permissions and support to the
respective owners.

[dust](../../packages/base/dust/1.2.8/README.md) requests the dust binary
from package du-dust under the same offline Cargo requirements. Its build
script rewrites completions and the manual in the package directory.
Build in a fresh private copy under build/source to preserve the original.
Stage neither the generated files nor a du alias.

### Go shell tools

The [fzf](../../packages/base/fzf/0.74.3/README.md),
[shfmt](../../packages/base/shfmt/3.15.0/README.md),
[direnv](../../packages/base/direnv/2.38.2/README.md) and
[yq](../../packages/base/yq/4.55.1/README.md) drafts use their directory
names for both package and command. Bind an absolute GO wrapper for an
independently reviewed Aether amd64 toolchain. This target request is
experimental. Stop if the toolchain cannot support it. Never substitute
a host target. Disable network access and telemetry in the owner sandbox,
pin the SDK and tools, and supply a clean environment and private home.

Prepare a fresh private WRKDIR with the unmodified release under source,
a dedicated verified Go module cache under modules and a reviewed
notices.txt covering all linked dependencies and runtime terms. Pin these
inputs with the owner receipt. Compare the [module index](../../packages/inputs/README.md#go)
and root go.sum against the actual dependency graph. Root requirements
alone cannot establish closure. Reject missing sums or any source changes.
The recipe checks file shape only. It cannot authenticate the cache or
establish notice completeness.

Build serially with a local toolchain, readonly module mode, proxy and
VCS access disabled, no cgo or workspace, and fresh build/cache and
build/tmp directories. Keep failed work for review. Start again with
fresh private paths. Stage only usr/bin/NAME, license.txt and dependencies.txt
in usr/share/licenses/NAME, and optionally usr/share/doc/NAME/README.md.
No shell configuration or alternative command registration follows.
Keep direnv's embedded standard library and exact release version.
Leave Bash selection and directory authorization to a separate review.
Keep yq's default build tags and shipped version declaration.

### Go storage tools

[duf](../../packages/base/duf/0.9.1/README.md) and
[rclone](../../packages/base/rclone/1.76.1/README.md) follow the same
[offline Go requirements](#go-shell-tools). Build the module root
without custom tags and set the upstream release version through
the linker. Keep filesystem providers, credentials and service
activation outside the recipe. Verify the complete source tree,
including embedded files, against the pinned archive. The rclone
checks for regular files and YAML counts cannot establish exact
membership or authenticate the bundled web interface. Review the
embedded bytes and their licenses separately before admission.

### Development libraries

The pcre2, sqlite, rhash and libxml2 drafts use their directory names as package
names. Use a fresh private source tree and stage per selection. Both
profiles retain public headers and notices. Lean omits only the upstream
overview. Keep the following bindings explicit.

- Use a pinned CMAKE wrapper, Ninja and a target CMAKE_TOOLCHAIN_FILE
  for PCRE2 and libxml2. Pair each static archive with headers generated
  in the same build. Keep private configuration headers out of the stage.
  Use the eight-bit PCRE2 API without JIT. Restrict libxml2 to trusted
  input as advised in the upstream README.
- For [RHash](../../packages/base/rhash/1.4.7/README.md) bind target CC and
  AR directly. Keep the release version definition on rhash.c and the
  upstream library source order. Leave OpenSSL and SHA-NI disabled.
  Check CMake discovery separately before selecting a system library.
- For SQLite use target CC and AR wrappers on the release amalgamation.
  The owner supplies the SDK and flags. Verify threading, filesystem
  semantics and consumer feature requirements before enabling a binding.

These recipes leave ripgrep, CPython, libxslt and their provider choices
unchanged. No tool or shared library is staged.

### HTTP libraries

The brotli, nghttp2, nghttp3 and ngtcp2 drafts use their directory names as
package names. Bind a pinned CMAKE wrapper, Ninja and an absolute
CMAKE_TOOLCHAIN_FILE for the target SDK. Use private fresh build and stage
directories. Keep compiler flags and probe answers under owner control.
Use single-configuration Ninja and only the named static targets. Check
each archive under build/out. Never run a target probe on the host.

Brotli supplies the decoder and common library only. For each nghttp
library pair its public source header with the version header generated
in that same build. Preserve notices in both profiles. The docs flag
selects only the upstream overview. Consumers must verify the target ABI,
static definitions, link order, runtime dependencies and actual behavior.
The [ngtcp2 draft](../../packages/base/ngtcp2/1.27.0/README.md) selects
only the static QUIC core. Pair its public ngtcp2.h with version.h from
the same build. The release also ships a version.h, so verify header
search order before native acceptance. Explicitly disable the OpenSSL
default and leave all TLS adapters off. A curl HTTP/3 build still needs
a compatible TLS adapter, nghttp3 framing and consumer integration.

### Terminal and shell tools

Use separate build and host triples, a pinned BUILD_SHELL, GNU MAKE,
target CC, AR, RANLIB and explicit CFLAGS, CPPFLAGS and LDFLAGS.
Each draft uses its directory name as the local package name. The docs
choice never removes required license files. Keep clean source and
stage directories for every choice.

- ncurses uses host compiler and preprocessor wrappers for generators.
  Bind a separate host TIC for the three terminal entries unless the
  preview explicitly sets ORIGINS_TERMINFO=no. Verify the database format,
  entry paths and actual terminal against the target reader.
- Zsh consumes the target ncurses stage through TINFO_PREFIX. Bind a
  physical usr prefix without spaces or shell metacharacters. Check
  the exact libtinfo archive and notice, linked modules and final SDK
  closure. Disabling terminal data requires another compatible provider.
- mawk uses a separate CC_FOR_BUILD and explicit CFLAGS_FOR_BUILD and
  CPPFLAGS_FOR_BUILD for generators. Bind a simple absolute host wrapper
  path. Keep the release parser and target configuration consistent.

Only the owner selects shell and awk roles. None of these drafts creates aliases.
The [system import profile](../../packages/README.md#prepare-the-native-import-sources)
has separate native adaptations. These drafts do not apply them.

### Shell utilities

Build the static Oniguruma selection first with the target SDK, host
CMake and Ninja. Bind its staged usr as jq's ONIG_PREFIX. Confine all
header and library probes to approved inputs. Record their hashes and
verify the final link separately. The recipe checks configure output to
reject bundled Oniguruma even when a failed external probe looks successful.
Keep jq decimal support unless explicitly disabled with -decnum.

For jq, GNU time and GNU which, bind BUILD_SHELL, GNU MAKE, build and
host triples, target CC, AR and RANLIB, flags and all host helpers.
Use a fresh private source tree and stage for each choice. Preserve failed
work. Lean drops manuals or README files and keeps notices and headers.
Resolve command conflicts with shells and other providers before selection.

### Data libraries

Expat, libyaml, JsonCpp and utf8proc use a pinned host CMAKE wrapper,
Ninja and an absolute CMAKE_TOOLCHAIN_FILE. Bind the target compilers,
archiver, flags, SDK, probe results and runtime libraries explicitly.
Confine discovery to approved inputs and block network access. In
particular, utf8proc test configuration can download Unicode data.

Give each selection a fresh WRKDIR/build and private stage. Build only
the named static target, serially. Copy its archive from build/out,
the public headers and required notices together. Lean drops only the
upstream README. Preserve failed directories for inspection. These drafts
omit shared libraries, command suites, package metadata and CMake exports.

Check target definitions for static consumers and inspect the generated
Expat configuration against the SDK. Verify JsonCpp header and library ABI
agreement. The pinned Expat README warns of unfixed security issues.
Keep that warning in the admission review even for lean selections.

### Source generators

Use fresh private work and stage directories. Preserve release timestamps
and pin all host helpers. Keep generated source files from the archives.
Never use a target executable as a build-host generator. Bind GNU M4 for
Flex and Bison at a path that also resolves on target. Bind host LEX and
YACC for Flex probes. Neither draft registers a lex or yacc alias.

Bison uses an extra GNU Make rule from standard input to prepare configured
library headers without running the example grammars. Confine upstream data
installation to the private DESTDIR and check the complete support manifest.
Keep FlexLexer.h, Bison data, re2c syntax and Unicode tables in lean mode.
Bind CXX and CXXFLAGS for gperf and re2c and host PYTHON for re2c.
Verify generated code separately before qualifying a native generator.

### Build tools

Keep host wrappers and target runtime paths distinct. Bind pkgconf to
target metadata directories and review its libpkgconf linkage. It supplies
no pkg-config alias. Ninja needs a pinned CMAKE wrapper, CMAKE_TOOLCHAIN_FILE
and host MAKE for Unix Makefiles. Check C++ SDK probes and runtime support
for the chosen wait primitive. Keep the build offline.

Bind PERL and M4 for Autoconf, PERL, AUTOCONF and AUTOM4TE for Automake,
and the target toolchain for Libtool. Use stable paths that also resolve
correctly in installed scripts. Inspect shebangs, embedded tool and data
paths, generated configuration and every staged entry before use.

These three GNU tools use named upstream install targets in a fresh private
DESTDIR. Confine all hooks and subprocesses. Preserve failed stages for
inspection and retry in fresh work. The scripts check representative files.
The owner must verify the full manifest, modes, aliases and path ownership.
Keep required macros, modules, helpers and notices even in lean mode.
Libtool includes libltdl source support without installing a runtime library.

### Static archive libraries

The libarchive and libzip drafts require absolute paths to a pinned
CMAKE wrapper and a reviewed CMAKE_TOOLCHAIN_FILE. The owner must bind
Ninja, compilers, archiver, flags, target SDK and every probe input.
Confine package and library discovery to the target, disable ambient
registries and network access, and review any cross-compile probe answers.
Neither a generated header nor the preview proves dependency identity.

Use a fresh WRKDIR for each selection. Configure creates WRKDIR/build
exclusively next to source. Build only archive_static or zip, serially,
with output in build/out. Never run an upstream install target. Keep
the archive, both headers and notices together under the private usr
tree. Lean drops only the section 3 overview. These drafts omit shared
objects, command suites, CMake exports and pkg-config metadata.

Bind target zlib for libzip and for libarchive with +zlib. Retain its
identity and downstream link requirements separately. A failed configure
or build leaves its directory for inspection. Start again in fresh work.

## Vanilla patches and overlays

Keep original source archives unchanged. All default drafts remain vanilla.
The [toybox-dev development build](../../packages/base/toybox-dev/0.8.14/README.md#development-build-inputs)
has a separate approved correction. Presence under files/ never selects it.
The host preview checks an explicitly requested correction or a pinned
[user series](../../packages/CHOICES.md#keep-a-patch-series-outside-the-base).
Recipe patch phases remain empty. An overlay preview cannot substitute
for a required correction, even when it names the same file.
Necessary native/correctness/security exceptions need exact licensed ordered patches,
reason, tests, owner/upstream/removal path and explicit patched identity. User feature
patches follow the existing exact-base overlay contract, not copied baseline trees.
An overlay binds the base release/record plus ordered patch/config/recipe changes
and the full effective closure. New repositories add namespaced packages only;
core or transitive replacement still needs explicit exact-base approval. No overlay
resolver or replacement is implemented by this authoring layout.

## Promotion and maintenance

Review the immutable upstream/archive/signer and update-contact evidence; complete
license and source obligations; select exact host/native SDK and recipe inputs;
agree real consumer profiles/materialization/eligibility; then run private offline
positive/rejection/native tests. Bind all inputs and reviews into origins-source-v1
and the owner-agreed release/SDK/evidence records. Publish only through separately
qualified authenticated distribution. Never call the local drafts an authenticated
release, installable package or complete base.

Author changes as a new reviewed Git snapshot; preserve historical pins/evidence.
Updating upstream version, patch order, options or target requires fresh applicable
closure/native tests. Standards/source-profile changes remain canonical-owner work.
Further package order stays in ROADMAP: SDK/runtime closure, Toybox extension, build/
archive/text prerequisites, then selected shell/network/editor/toolchain packages.

## Synthetic phase qualification — 2026-10-19

The ordinary gate also runs tests/test_package_drafts.py as a separate **execution
test**, after static inspection. It invokes trusted first-party phase code against
private synthetic source/data and recording tools; no upstream configure, Make,
Bash build script, compiler, generator or target executable runs. Metadata inspection
remains inert. These tests cover argument/environment wiring, payload requests,
usage/path/parallel-budget guards and propagation/retention of failures. They do
not qualify upstream outputs, hostile filesystem isolation or native packages.
Source trust, safe extraction, real test-oracle and affected-owner gates stay open.
