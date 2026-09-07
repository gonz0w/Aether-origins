# Initial base scope

Scope is the Aether-userland-defined tools and later explicitly selected basics.
The reviewed userland inventory is provisional: it is not an admitted install set.
See the exact [input receipt](evidence/setup/input-identities.json). Navigation to
[sibling package research](../../Aether-userland/docs/research/PACKAGES.md) is for
review only; builds will not read a moving sibling checkout.

| Source package/provider | Initial role and status |
| --- | --- |
| dash | System/recovery shell candidate; userland experiment pin 0.5.13.5; not admitted here |
| Toybox | Selected utility applets; userland 0.8.14 reference experiments; explicit allowlist, not all applets |
| musl | C runtime evaluation; target acceptance and exact release handoff required |
| Clang/LLD | Accepted development direction; distinguish host/bootstrap SDK from target base payload |
| Zsh | Interactive-shell destination; separate closure and native acceptance pending |
| ncurses/terminfo | Terminal support candidate; data/tool split and target needs pending |
| awk provider | One True Awk/mawk/gawk review pending; do not select automatically |
| tr/stty providers | GNU/BusyBox comparison; no automatic inclusion of whole suites |
| make/archive/patch/verification tools | Audit actual pkg-mgr workflows before provider/target selection |
| sys-init/pkg-mgr | First-party packages subject to their owner contracts; no implicit service activation |

Userland's BASE-PROGRAMS matrix owns exact commands and builtins versus external
utilities. Command names are not necessarily separate source packages. Toybox
awk/stty/tr are excluded from its first candidate selection. Additional editor,
pager, login or other basics remain open. Bytecount/zlib/zpipe are pkg-mgr host
fixtures, not implicitly admitted base members or the initial origins package list.

For each admission retain owner-selected role, exact source digest/revision,
license/redistribution review, recipe/patches, options/applet list, dependency/SDK
closure, host/target requirements, upstream tests, negative cases, maintenance
owner and review evidence. No package recipes are imported during project setup.
