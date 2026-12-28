# tmux 3.8a terminal multiplexer

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/tmux
python3 -B tools/package_choices.py base/tmux --profile lean
```

Configure a fresh private out-of-tree static build using the shipped
configure script. The owner binds shell, Make, CC, AR, RANLIB, YACC and
PKG_CONFIG wrappers, explicit CFLAGS, CPPFLAGS and LDFLAGS and distinct
build and host triples. Keep WRKDIR, dependency prefixes, YACC and
PKG_CONFIG paths free of spaces and shell metacharacters. The owner must
supply reviewed target probe answers and isolate compiler and host search
paths. Set CONFIG_SITE to /dev/null and bind CONFIG_SHELL. Clear ambient
LIBS, YFLAGS, MAKEFLAGS, MFLAGS and pkg-config search directories.

Bind EVENT_PREFIX to the selected combined static libevent stage's usr
and TINFO_PREFIX to the selected narrow-character ncurses stage's usr.
Require their archives, public header inputs and notices. Supply explicit
LIBEVENT_CORE and LIBTINFO compile and link overrides. The pkg-config
wrapper must accept the tool version handshake and reject every module
query, including tinfow. It must not search host or system metadata.
Configure appends --static to that wrapper. Verify the exact overrides,
effective AM_CPPFLAGS include order and both archives in generated LIBS.
Only the enumerated system library flags are accepted alongside them.
Review each such provider and the final link independently.

Upstream selects ncurses.h after finding tinfo, while the existing
ncurses draft stages curses.h. Copy that target header byte for byte to
build/include/ncurses.h for this private build. Verify the copy before each
later phase. The alias is build-only. No source header, provider output or
installed public header is changed.

Disable systemd, cgroups, utempter, jemalloc, utf8proc, sixel, fuzzing,
ASAN and debug support. Retain upstream optimization defaults and owner
compiler flags. Require event2, ncurses and forkpty definitions and reject
enabled optional feature definitions in the generated Makefile. The
release uses Makefile DEFS instead of config.h. Its shipped cmd-parse.c
and cmd-parse.y must be present. Bind YACC for any parser regeneration in
the private build and retain generated inputs and commands for review.
Require fresh build-tree parser and object outputs before building the
serialized tmux target. Check executable format, static
closure, symbol providers and target ABI separately.

Use the upstream screen terminal type explicitly to avoid executing
terminal probes during cross configuration. The current ncurses terminfo
selection has no screen entry. A compatible pane terminal description and
accurate outer TERM remain runtime prerequisites. This recipe does not
expand that selection. The chosen default does not qualify terminal use.

Stage usr/bin/tmux with mode 0755. Keep COPYING and both dependency notices
under usr/share/licenses/tmux with mode 0644 in both profiles. The default
also stages tmux.1 under usr/share/man/man1 after replacing @SYSCONFDIR@
with /etc using a pinned SED wrapper, matching upstream's mdoc install
rule. Reject empty output or an unresolved placeholder. Lean omits that
manual. No example configuration, aliases or session activation is staged.
Review individual source and compatibility-file notices and static-link
distribution obligations before distributing an executable.

The shipped config.sub does not recognize Aether. Preserve the actual
target identity. The unknown-platform path requires a verified forkpty
provider because no forkpty-unknown.c fallback is shipped. Qualify PTYs,
terminal control, sockets and credentials, descriptors, process lifecycle,
signals, clocks, locale and Unicode width behavior against Aether contracts
before native use. The upstream configure script also observes host /proc
state. Review that result and all cross fallbacks against target contracts.
Keep source admission and native/runtime acceptance open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic tools and execute no upstream code.
