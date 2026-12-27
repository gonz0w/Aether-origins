# System and recovery shell review

2026-12-18 UTC, observed host date only. SPDX-License-Identifier: BSD-2-Clause.

**Keep the provider open.** Cam parked Dash in [#15](https://github.com/gonz0w/Aether-origins/issues/15).
Preserve its source, failure evidence and workloads for comparison. No
automatic replacement. Zsh remains the intended interactive shell. Each role
requires its own qualification even when two roles use the same binary.
This [#16](https://github.com/gonz0w/Aether-origins/issues/16) comparison
changes no userland selection, package, interpreter link or boot image.

**First investigate Zsh in sh mode** against the actual script requirements.
It already has a bounded [source record](../../../packages/base/zsh/5.9.2/source.kv)
and separate archive and tag evidence to check. This minimizes new package
intake while the factory is under review. **Keep FreeBSD sh as the first
dedicated alternative** if a complete, independently authenticated source
unit fits the existing limit. Neither has earned a security or compatibility
pass. Avoid choosing an implementation merely because it runs interactively.

## Minimum contract

The inspected Aether checkout was at `18ffb671f44d9c2e036c1f535d21ae4ca1af10cb`.
The private review records hashes of the observed component files. This is
an Origins requirement proposal. Userland owns the mapping and sys-init
owns recovery entry. Existing Dash lab workloads describe behavior to retain.
They confer no acceptance on any other shell.

| Consumer | Required witness before selection | Reject |
| --- | --- | --- |
| pkg-mgr/bin/pkg-mgr, mk/phase.sh and mk/verify-metadata.sh | Invoke the actual mapped `/bin/sh` via script, stdin and `-c`. Exercise functions, dot loading, positional parameters, quoting, substitutions, field splitting, globbing, pipelines and redirection. Compare stdout, stderr, files and status with independently specified expected results. | Interpreter substitution, hidden host fallback, lost failures, altered arguments or publication after failed phases |
| [GNU Make draft](../../../packages/base/make/4.4.1/README.md) | Identify build-host and target shells separately. Verify the pinned configure interpreter, generated config.status interpreter and recipe shell, including subshell, signal, wait and child error behavior. | Assuming a successful interactive prompt qualifies a bootstrap shell, or substituting sh for [Toybox's Bash dependency](../../../packages/base/toybox/0.8.14/README.md) |
| System scripts | Deterministic noninteractive startup with controlled environment, path, locale, umask and descriptors. Check empty and space-containing arguments, failed redirects, interrupted commands and cleanup. | Unexpected startup files, inherited privileges, descriptor leaks, unexpected job control or ignored errors |
| Live and rescue | Measure executable, library and data closure, memory and boot fit. Exercise console, interrupt, EOF, restart and diagnostics with missing home, no network, no package store and unavailable optional terminal data. | Requiring a normal installation, completion plugins, writable startup files or unapproved fallback |
| Interactive Zsh | Preserve separate TTY, line editing, job control, completion and startup requirements. Check native process and terminal contracts. | Transferring evidence from another shell, operating system, invocation name or profile |

Freeze the invoked name, startup rules, library choices, build inputs,
applet list if applicable, and exact test scripts in the selection. Repeat
on every profile change. All future execution requires its own authority.

## Candidate comparison

| Candidate | Release and provenance evidence | Porting, license and security decision |
| --- | --- | --- |
| Zsh 5.9.2 in sh mode | The [release directory](https://www.zsh.org/pub/) lists an archive signature. The observed [tag object](https://api.github.com/repos/zsh-users/zsh/git/tags/1bc5bd9a6e3bd1932a7490ea899a2fab6cd9d478) points to `ddee3e7a751a4f03d5a1041fd44bb7af7bc0cebb`. The hosting service reports an unknown key. | [Invocation rules](https://zsh.sourceforge.io/Doc/Release/Invocation.html) explicitly limit emulation guarantees. Review startup files, modules, terminal libraries, size and the [per-file and function licenses](https://github.com/zsh-users/zsh/blob/zsh-5.9.2/LICENCE). No alias until the contract passes. |
| FreeBSD sh, 15.2 release sample | [Release tag](https://cgit.freebsd.org/src/tag/?h=release/15.2.0) carries a signature. Its ID matches the observed ref. The [release listing](https://download.freebsd.org/releases/amd64/15.2-RELEASE/) reports 229020428 bytes for src.txz, above the 80 MiB per-object cap. The manifest alone cannot authenticate a smaller subset. | The [Makefile](https://github.com/freebsd/freebsd-src/blob/release/15.2.0/bin/sh/Makefile) needs BSD make infrastructure, host sh, generated builtins, nodes and syntax, libedit, and sources from kill, test and printf outside bin/sh. Main has a BSD-3-Clause header. Audit the entire closure. Require a reviewed subset tied to the full authenticated tree or stop. |
| NetBSD sh, 11.0 release sample | The [release announcement](https://www.netbsd.org/releases/formal-11/NetBSD-11.0.html) links a [hash file](https://cdn.netbsd.org/pub/NetBSD/security/hashes/NetBSD-11.0_hashes.asc) listing the source set. The [source index](https://wwwcdn.netbsd.org/pub/NetBSD/NetBSD-11.0/source/sets/) lists src.tgz at 313037 kB, also above the cap. Neither a verified release mapping nor an exact shell export was obtained. | The [netbsd-11 branch Makefile](https://github.com/NetBSD/src/blob/netbsd-11/bin/sh/Makefile) is a feasibility sample only. Check BSD make, host sh, awk, sed, mktemp, generated files, libedit, terminfo and the complete BSD notice set. Do not treat a moving branch as the release. |
| mksh R59c | [MirBSD](https://www.mirbsd.org/mksh.htm) describes gzsig and dates this release to October 2020. The [FreeBSD port digest](https://github.com/freebsd/freebsd-ports/blob/main/shells/mksh/distinfo) agrees on the 442736-byte tarball. Key retrieval timed out. | Smaller standalone source. Check continued support, release-to-revision proof, MirOS and ISC terms, Build.sh host shell, compiler probes and Perl tests. Distinguish mksh from lksh and verify [POSIX and locale choices](https://www.mirbsd.org/mksh-faq.htm) for the actual binary. |
| BusyBox ash, recovery comparator | The [download index](https://busybox.net/downloads/) lists signature and checksum files. The [news page](https://busybox.net/) calls 1.38.0 unstable. A release listing supplies no verification result. | Defer. Require an explicitly supported branch, reviewed ash and libbb configuration, no unintended applet links, no silent replacement of Toybox commands, and [GPLv2 compliance](https://www.busybox.net/license.html). The [Debian tracker](https://security-tracker.debian.org/tracker/source-package/busybox) lists open package issues. Map them to the actual selection before making any impact claim. |

No option demonstrated two qualifying independent archive-to-revision
statements. No shell passed dated dependency and advisory coverage, patch
review, native compatibility or size qualification in this pass. The
[FreeBSD support list](https://www.freebsd.org/security/) led us to 15.2
after checking an older 15.0 sample. A supported release still needs its
security updates reviewed. Check the exact branch and component scope for
both BSDs. Debian's mksh and Zsh records do not establish Aether coverage.

## Evidence boundary

The [37 retained records](inputs.json) cover inert public metadata and
selected build and license text. The [joint offline replay](../zlib-review/RESULTS.md#offline-replay)
checks those hashes. It does not test a shell. The FreeBSD tag signature
and NetBSD source-set size and hash listing were also read on the linked
public pages. Their inspection supplied context only. Local NetBSD release
and key retrievals timed out or returned 404, as did the attempted BusyBox
configuration paths and mksh certificate fetch. No oversize object was
downloaded. Do not bypass the cap by splitting a release into arbitrary
chunks. A derived source unit needs explicit scope, complete provenance
and its own license and dependency review.
