# base/dash 0.5.13.5 — recipe draft

SPDX-License-Identifier: BSD-2-Clause (this definition/documentation only).

Role: selected system/recovery shell candidate. Source identity is the existing
261540-byte archive in source.kv; proposed patch set is empty. It is not an admitted
native package. [Source/signature/closure dossier](../../../../docs/contracts/FIRST-HANDOFF.md)
records observed signature validity versus unresolved trusted enrollment, combined
license/output review, update ownership and native generator/SDK acceptance.

| Concern | This draft | Other choices / limits |
| --- | --- | --- |
| Editing | --without-libedit | Libedit ON needs its pinned source/header/runtime closure and new recipe/test selection |
| Script diagnostics | --enable-lineno | Disabled LINENO is not offered in this recipe |
| Pattern operations | --disable-fnmatch --disable-glob | Internal upstream implementations; libc-backed choices need separate correctness/locale witnesses |
| Linux facilities | --disable-tee --disable-memfd-create | Enabling them requires matching native interfaces; flags do not create process/FD support |
| Job control | No JOBS override; preserve upstream intent | No-libedit does not justify JOBS=0; native TTY/job control remains unqualified |
| Manuals | ORIGINS_DOCS=yes by default; no omits install-data | Both retain license texts. Standard normal/rescue help requirements still apply; docs-off is a custom payload choice |
| Linking/performance | Explicit external compiler/linker flags, serial make | No --enable-static because it overwrites LDFLAGS; static/dynamic/native SDK choice must be owner-bound. No CPU-native, LTO/PGO/cache claim |
| Locale | No invented NLS switch | Locale/libc behavior remains required; translation removal is not Unicode removal |

Host/bootstrap inputs: GNU-compatible Make, pinned POSIX shell and configure/text
utilities, compiler/linker/tool wrappers with their host SDK/runtime closure.
Generator inputs: mkinit/mknodes/mksyntax/mksignames plus source templates, shell
mktokens/mkbuiltins and explicit CC_FOR_BUILD/compiler/headers/flags/execution strategy.
The generator's observed signal/type data must match target ABI; default host
compilation or an unqualified target executable is insufficient.

Target inputs: accepted CRT/libc/headers, memory/process/FD/signal/runtime components
and exact profile/grants. Current bounded userland adaptations cannot be silently
labelled unmodified full native dash. Supplied configure/arithmetic parser avoid
Autotools/Bison regeneration on this vanilla path; no Git dependency is introduced.

Test phase intentionally rejects until the owner binds shell-script, expansion,
quoting/locale, pipelines/signals/FD lifetime, failed exec, job-control and recovery
positive/denial/cleanup oracles to this exact configuration. No target executable is
run on the build host as a substitute. Extract phase also rejects until bounded
safe materialization is wired. Only synthetic host phase controls have run; upstream configure/build/stage
remain unexecuted.

Proposed payload is /usr/bin/dash, optional upstream manual data and required notices.
No automatic /bin/sh link or shell-provider switch is performed. COPYING is staged
alongside [the full GPL text](files/gpl-2.0.txt); per-file/output combined obligations
still need redistribution disposition. Upstream source bytes remain unchanged.
