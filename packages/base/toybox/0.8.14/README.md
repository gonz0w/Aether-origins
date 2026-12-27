# base/toybox 0.8.14 — recipe draft

SPDX-License-Identifier: BSD-2-Clause (this definition/documentation only).

Role: selected initial utility experiment, not the whole base utility set. source.kv
retains the existing 3618474-byte archive; proposed patch set is empty.
[Source/options dossier](../../../../docs/contracts/FIRST-HANDOFF.md) records checksum
comparisons, real controls and source/SDK/consumer gates. Authentication/update and
native admission remain open; donor versions are not promoted to release pins.

miniconfig deliberately selects cat, wc, printf, test, true and false, plus the
upstream dependent bracket alias. It starts from allnoconfig using genconfig.sh -n.
No pending applets, Toybox shell/init/login, network or setuid provider is added.
The [provider proposal](../../../SHELL-CORE.md#command-map) narrows the
earlier 33-name comparison. It does not expand this miniconfig.

| Concern | This draft | Other choices / limits |
| --- | --- | --- |
| Help | HELP and HELP_DASHDASH ON, ZHELP OFF | Usable uncompressed help; ZHELP ON needs gzip/od/install helper closure and memory/size evidence |
| Floating point | FLOAT ON; preserve printf semantics | FLOAT OFF alone does not remove printf's long-double code; no unsupported lean-profile promise |
| Privilege | SUID OFF, LSM_NONE | Native launch grants still enforced by owner; no automatic privilege or daemon |
| Libraries | LIBCRYPTO/LIBZ OFF | Upstream still probes target libraries. Owner isolates SDK and checks effective LIBRARIES and actual linked symbols |
| Fork | No false claim of disabling hidden FORK | Generated configuration and actual reachable native operations require inspection |
| Payload | /usr/bin/toybox plus notices, embedded help | No symlinks or automatic replacement of existing commands. External cat/test/etc require an explicit link or standalone delivery choice before complete-base acceptance |
| Performance | Explicit CFLAGS/LDFLAGS/OPTIMIZE/LDOPTIMIZE; CPUS 1..256; unstripped | No auto CPU optimization, cache service, whole-package reuse or claimed size/speed gain |

Host bootstrap requires pinned Bash, compatible GNU sed and text and file tools
from an owner-selected host environment. See the [host source candidates](../../../README.md#toybox-build-host).
No network acquisition or airlock fallback is allowed. The system shell
decision remains open and Zsh retains its interactive role. HOSTCC/host SDK build kconfig/mkflags; install/help variants may add the
install helper and other tools. This noninteractive draft does not build legacy
kconfig's curses menu and does not require target-generator execution.

Target inputs: pinned compiler/linker, headers/CRT/libc and native stream/path/
process/metadata facilities required by the selected applets, with exact runtime
components/grants. The first six commands cannot bootstrap Toybox's full own build;
required grep/sed/sort/tr/readlink/xargs/etc need separate host and eventual native
providers. Off flags do not establish absence of ambient target libraries.

Test phase intentionally rejects until effective generated config, exact dispatch
inventory, allowed target-library linkage and upstream plus independent per-applet
success/error/output-failure/native-denial/cleanup oracles are bound. Extract phase
also rejects pending safe intake. Only first-party synthetic phase controls have run; no upstream build code or
target test was executed.

Top-level LICENSE is 0BSD. Legacy kconfig source has separate GPL terms even though
its menu is not built here; retain per-file notices and source obligations. Stage
includes upstream LICENSE and [full GPL text](files/gpl-2.0.txt); that is not a
completed combined redistribution review. No donor hooks/patches are imported.
