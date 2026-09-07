# Source-store manual validation plan

SPDX-License-Identifier: BSD-2-Clause

Scope: document host fixture 0.1.0 in one canonical mdoc source; preserve runtime,
release pins and prior review evidence. Applicable offline Documentation DM-01–04
and DW-01–06: faithful operands/status/recovery, isolated examples, terminal/HTML
rendering and explicit host versus packaged-target claims.

Oracle: tools/source_store.py and docs/contracts/LOCAL-STORE.md. No new invocation,
authenticity guarantee, overwrite recovery or durability claim may be introduced.
Check all four commands, help/version, operand limits, outputs, partial effects,
recovery, environment and exit categories against those sources. Execute only the
explicit manual example in a fresh private root; compare exact exported bytes and
confirm its wrong-digest control exits 2 without publishing that identity.

Run mandoc warning lint, ASCII rendering at 80 and 60 columns, HTML rendering,
private man-directory section lookup and host sh(1)/man(1) reference lookup.
Inspect both terminal renders and HTML structure/content for escaping, headings,
wrapping and copyable examples. Missing required tools fail. Run sh tests/check.sh
and git diff --check. Retain commands, input hashes, tool identities, results and
failures per attempt. Independent reader review and packaged Aether lookup remain
pending; private host lookup cannot satisfy target release acceptance.
