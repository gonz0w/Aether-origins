# Local coverage completion plan

SPDX-License-Identifier: BSD-2-Clause

Record before test changes. Scope: existing OR-03/05 host fixtures and OR-08 evidence;
no runtime changes, release pins, source admission, services or sibling edits.
Apply offline Testing TD-01–05, TC-01–04, TE-01–06 and Coding CD-01–04.

Map every discovered store/TUF test to an independently stated requirement, oracle,
forbidden effect, execution layer, owner, stage and evidence. Distinguish observed
upstream behavior from desired enforcement. Missing assertions and unsupported
profiles remain explicit gaps. Inventory validation must reject missing or duplicated
test IDs and missing referenced files; it cannot establish semantic completeness.

Extend only local byte-store coverage: deterministic seed 20260906, 32 payloads
(0..65536 bytes), exact independent hash/byte comparison on put/get/retry; fixed
malformed identity corpus with exact rejection and unchanged objects; 12 rounds of
four cooperating writers with exact final bytes and no successful scratch leaks.
Deadline 120 seconds for the extended suite, 10 seconds per child; use a fresh owned
root, retain failed roots, kill/wait only owned children, no sleeps or host mutation.
No performance acceptance threshold or exhaustive fuzz/soak claim. Record timing as
a host observation. Maximum payload corpus is 2 MiB and retained scratch under 8 MiB
for these selected ordinary operations; OS resource limits remain operator-owned.

Run existing 16 store tests on available Python 3.13/3.14 and sh/dash/bash-as-sh
combinations through private PATH shims; do not install missing 3.10–3.12 or run
unsupported 3.9. Explicitly identify absent hosts/versions as blocked coverage.
Run sh tests/check.sh, all 38 provisioned TUF tests and its unprovisioned missing-tool
control. Audit local wheel hashes/metadata/installed RECORD without executing package
metadata; preserve distinctions between artifact identity and publisher authority.
Retain commands, dates, exact dirty inputs, tools, logs, failures and dependency gaps.
