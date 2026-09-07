# OR-03 plan, recorded before implementation

2026-09-06. Implement a host-only private filesystem object fixture. No recipe,
source-record parser, extraction, signatures, network or consumer adaptation.
Shell entry point uses the existing Python host dependency for descriptor-relative
no-follow opens and atomic no-replace hard-link publication; shell alone cannot
express these guarantees. No target Python runtime or native support is selected.

Oracle: caller-pinned SHA-256 and byte count must match the entire admitted/read
object. Success exposes exactly those bytes; mismatch or pre-publication failure
exposes no new object. Existing objects never change. Repeat put verifies existing
bytes before reporting success. A published object after interrupted response may
exist, but must be complete; retry verifies it. No power-loss durability claim.

Supported scope: exclusive owner-controlled 0700 store, stable trusted ancestors,
no malicious same-UID/root writer. Each descendant is opened relative to held directory
handles, with no-follow. Reject symlinks, nonregular files and unsafe path components.
Do not reuse old temporary files. Failure/interruption retains private temporary
bytes; no automatic recovery deletion. Concurrent cooperating puts use atomic link.
16 MiB fixture cap, 64 KiB streaming chunks; stricter than the proposed record limit.

Selected tests before coding: empty/binary/executable-looking payloads; exact cap
and cap+1; wrong hash/size; unsafe digest/size/path; root reuse/permissions/marker;
input/root/ancestor/object symlink and FIFO/directory/hardlink rejection; corrupted
object read/retry; missing object; concurrent identical puts; interruption before
and after publication with actual killed subprocesses; short write and ENOSPC
injection at file I/O and publish error; missing Python; help/version/usage and
machine/raw stdout boundaries. Negative oracles require exact error categories and
unchanged prior object bytes, not generic nonzero status. Store snapshots and exact
output bytes are independent test observations.

Run `sh tests/check.sh` and `python3 tests/test_source_store.py`; ShellCheck covers
all new shell. Each command has a 300-second deadline. Preserve all attempts, input
hashes, commands, tool identities and failures. Inject faults only in test processes;
no production bypass or test-mode flags. Host execution alone is the evidence layer.
