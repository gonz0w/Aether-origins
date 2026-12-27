# GNU Make 4.4.1 build observations

This public summary for [#3](https://github.com/gonz0w/Aether-origins/issues/3)
describes the original local experiment. The full 76-entry manifest, raw
diagnostics, receipts and replay scripts remain in the local history.
Only the [intake](intake-green.log) and [phase](phase-green.log) test
summaries accompany this account. They do not reproduce the build.

2026-12-13, [B05-06a](../../../.planning/ROADMAP.md#b05-06a--gnu-make-441-source-and-bootstrap).
The [draft](../../../packages/base/make/4.4.1/README.md) built GNU Make
from source without an installed target Make. Only the Mac build ran.
No package was published or imported. No trust, system or installer change.

| Check | Result |
| --- | --- |
| Host configure and bootstrap | arm64 Darwin, Clang 21, dash, GNU sed, 4.4.1. Disabled NLS, Guile, load and dependency tracking. |
| Private host stage | Both docs choices. The staged Make ran the serial C witness with -rR. Exit 42, unchanged timestamps and no tool calls, then four rebuilt outputs and exit 43. Missing header and failing CC each stopped with exit 2 and no output program. |
| Guarded SDK | All 231 entries match the retained system receipt. The C witness linked with startup, development-grep-cut providers and libc. No external undefined symbols or relocations. |
| Cross configure and bootstrap | Static x86-64 ELF, 350,576 bytes. No unresolved external or relocation. 23 upstream compiler warnings, including old declarations and string comparisons. |
| Private target stage | Same binary 0755 and COPYING 0644 for both choices. Only docs=yes adds the 0644 manual. These are private files, without an owner manifest. |
| Loader geometry | Stripped 296,016 bytes. Both forms passed the kernel parser and launch layout with four segments and 98 backing pages. No direct syscall instruction found. Loaded bytes compared including TLS apart from ELF section metadata. |

## What blocks Aether

The [system parser](https://github.com/gonz0w/Aether/blob/a8657c41d23ff9cf7f41d79c0eb1219052ea05c2/kernel/native_fs_package_import.zig#L30-L54)
accepts three fixed records, 344 KiB combined and 176 KiB per executable.
Stripped Make alone exceeds that file limit by 115,792 bytes. Its license
adds 35,151 bytes and the manual adds 11,853, before record overhead.
The stage keeps the unstripped file. The stripped copy is a measurement.
No fourth slot, buffer increase or generic launch authority follows.

The cross probes used musl header and linker conventions.
The generated MAKE_HOST string says x86_64-pc-linux-musl. Configure
guessed working fork and vfork and enabled USE_POSIX_SPAWN despite a
synchronous-failure result of "no (cross-compiling)". Check child failure,
signals, wait, shell lookup, private tree reads/writes and timestamp precision
on Aether before choosing spawn or the upstream --disable-posix-spawn path.
The development command bindings do not implement a general build shell.
A successful link does not show that these operations work. Require a
native compiler, archive tools, runtime, SDK and the same witness on Aether.

## Source and license scope

The [archive record](../../../packages/base/make/4.4.1/source.kv) remains
deferred. Verification compared the [published fingerprint](https://make.mad-scientist.net/2016/10/),
maintainer key, Ubuntu copy, GNU keyring and detached signature. Signing
subkey B2508A90102F8AE3B12A0090DEACCAAEDB78137A signed on 2023-02-26
and expired 2026-10-20. gpgv returned zero with VALIDSIG **and EXPKEYSIG**.
Modified archive and signature each gave BADSIG. Empty keyring gave NO_PUBKEY.
Cam approved only isolated offline tests of these pinned bytes and an
opt-in correction. Do not enroll a signer or infer release approval.

Receipt and comparison cover every
materialized entry, 395 regular files and 20 subdirectories, 8,780,526
file bytes. The no-link profile reuses the existing size and path limits.
The upstream script and manual specify GPL-3.0-or-later. The archive
members glob and fnmatch cite Library GPL 2 or later, concat-filename
and findprog-in cite Lesser GPL 2.1 or later. Complete the bundled terms,
runtime notices and corresponding-source review before any distribution.
COPYING alone is not a distribution review.

## Header decision

Vanilla and opt-in ran the
real release build.sh with controlled Makefiles, alloca template, prior
good header, a config.status stand-in and a stopping compiler. The match
skipped conversion. The miss generated a new header. In both cases the
compiler sentinel then deliberately failed. Redirecting real grep to an
absent file or forcing 2 or 127 still replaced the header and reached the
compiler on vanilla. The corrected script exited 2 or 127 before conversion,
temporary headers or compilation. This isolates caller behavior. It does
not cover a faulty grep that returns 0 or 1 after a late read error.

Apply only [this patch](../../../packages/base/make/4.4.1/files/grep-status.patch)
in a fresh research copy with patch -p1 -F 0. The single ordered change
is bound by SHA-256 in the comparison.

| Input | SHA-256 |
| --- | --- |
| build.sh | 21f5b940e68da33ce933cfe11a7778ef40c42a23b331a855931e9495aecee618 |
| patch | f3f07bed39b032edbfd1fc1ae2565ce58081f2a07e364ebeff0cd9bcd5981588 |
| corrected build.sh | e96802576fa4ab509c800437e05675d367257ee209446cf93a2d4509ce8b0db1 |

With the same reviewed target configure outputs, the second build
matched all three generated headers, libgnu.a and the full target executable
byte for byte. The default phase applies nothing. The correction covers
only grep status. Upstream sed pipelines and command substitutions can
still hide earlier failures. Validate generated inputs and outputs separately.

## Earlier failures

The initial SDK lookup failed. A discarded configure run discovered the
host C++ compiler. The repeat used fresh trees with CXX=false. The first
stage also left the notice and manual readable only by the owner. The
phase tests now require explicit data modes. The initial coverage check
failed on a missing evidence field, corrected before the gate passed.
The original failed attempts and command records remain local.
