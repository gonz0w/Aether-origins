# Source records — OR-02 draft 1

Local design proposal, 2026-09-06. No parser, signed format or consumer acceptance
is implemented. This is an origins source format, not a revision to pkg-mgr records
or Distribution's binary profile. Original specification: SPDX-License-Identifier: BSD-2-Clause.

## Representation and identity

Proposed media is plain JSON, schema `origins-source-v1`. Read as data only; never
source shell, invoke make, expand variables, fetch URLs or execute hooks to inspect it.
Recipes and helpers are trusted executable inputs handled later by pkg-mgr.

A record is at most 1,048,576 bytes including its final LF, with nesting at most 8
containers. Reject before unbounded allocation. Encoding is ASCII (a UTF-8 subset),
no BOM, NUL, duplicate keys, unknown keys, null, booleans, floats or negative numbers.
Integers use decimal without leading zeroes and are at most 9,007,199,254,740,991.
Strings contain printable ASCII only; decoded length at most 4096 bytes unless a
smaller bound follows. Reject unknown schema or required feature before admission.
Bounds are initial fixture budgets, not measured performance or package-size claims.

Canonical output sorts object keys by ASCII order, uses no insignificant whitespace,
escapes only quote and backslash, writes integers in decimal and adds exactly one LF.
Arrays preserve their specified order. Admission requires canonical bytes: alternate
escaping, key ordering or whitespace is a format rejection. A parser must detect
duplicates before constructing a map. Never normalize received bytes and then claim
the original record was verified. Use a reviewed JSON parser before implementation;
this document selects no new runtime dependency.

`digest` means exactly 64 lowercase hexadecimal SHA-256 characters. Record identity
is SHA-256 of its complete canonical bytes, supplied externally, never a self-hash.
An object reference has exactly `sha256` (digest) and `size` (integer, 0..1,073,741,824
bytes). The digest and size must both match original bytes. No extraction, rewriting
or recompression is part of object admission. These hashes establish identity only.

A `token` is 1..64 ASCII characters matching `[a-z0-9][a-z0-9._-]*`.
A package ID is exactly two tokens joined by `/` (namespace/name). A logical path is
1..240 bytes, slash-separated components each 1..64 characters matching the token
alphabet; reject empty, `.` and `..` components, absolute paths, backslashes and
case folding. Logical paths are destinations inside a future private recipe tree,
never host paths. Every ancestor must be a directory; links and special files reject.
No path can equal another path or be a file-prefix of another path.

## Complete record fields

Every field below is required and no others are accepted. Empty arrays are allowed
only where stated. Descriptive strings have no authority and must be escaped in output.

| Field | Type and meaning |
| --- | --- |
| schema | Exact string `origins-source-v1` |
| package | Package ID; unique in a selected closure |
| version | 1..128 printable ASCII bytes; opaque upstream label, never a comparison rule |
| revision | Integer 1..2^53-1; origins recipe revision, not a freshness counter |
| required_features | Sorted unique token array, at most 32; empty allowed; v1 baseline needs none |
| inputs | 1..4096 input entries defined below, sorted by path |
| recipe | Logical path naming exactly one input of kind `recipe` |
| patches | Ordered array of at most 256 distinct paths of kind `patch`; empty allowed |
| helpers | Sorted unique array of at most 256 paths of kind `helper`; empty allowed |
| options | At most 256 entries with exactly `name` (token), `value` (printable ASCII, 0..1024 bytes); sorted unique by name; empty allowed |
| dependencies | At most 1024 entries with exactly `package` (ID), `record` (object reference), `role` (`build` or `target`); sorted unique by package; empty allowed |
| sdk | Object reference to the complete pinned SDK manifest described below |
| build | Token naming an explicitly agreed build-machine profile |
| host | Token naming the machine profile on which the produced tools run |
| target | Token naming the intended code-generation/runtime target profile |
| licenses | 1..256 entries with exactly `expression` (1..256 printable bytes), `text` (object reference); sorted unique by expression |
| evidence | 1..256 object references, sorted unique by sha256; admission/license/owner review records, not fabricated approvals |

Each input has exactly `path` (logical path), `kind` (`source`, `recipe`, `patch`,
`helper` or `data`), `object` (object reference), `origin` (1..4096 printable ASCII
bytes identifying provenance), and `upstream_revision` (0..256 printable bytes;
empty only when provenance is not VCS-based). Require at least one source and exactly
one recipe. Every patch/helper input must appear in the corresponding list; lists
cannot refer to another kind. Origin is an inert reference, never an implicit fetch
instruction. Preserve signature/signer evidence in the referenced evidence objects;
its mere presence is not upstream authentication or approval. License expressions
are advisory until actual redistribution review is bound to this record.

SDK manifest schema, target-profile definitions and approval-record schemas remain
owner handoff decisions: opaque references cannot pass strict eligibility until
pkg-mgr/userland accept and validate their exact formats. Do not invent SDK or target
support here. Records can be inspected locally while those decisions remain open.

## Closure and consumption

Resolve dependencies only from a pinned release mapping of package ID to exact
record reference. No URL fallback, version ranges, provider solver or moving Git
reference. Require each dependency reference to equal its release-map entry. Reject
cycles, competing records for one package, absent nodes and unsupported roles/features.
The complete walk is bounded to 4096 records, 65,536 edges, depth 128, 65,536 distinct
objects and 16 GiB aggregate unique object bytes (including records and SDK/evidence
closure); exhaustion rejects rather than truncates. Count before increment/allocation.
SDK/evidence closures need owner-defined traversal and bounds within these totals.

All source archives, submodules, LFS payloads, vendored language dependencies, recipe,
patches, helpers, licenses and SDK inputs must be bound. A build that still needs a
network fetch is incomplete. No archive extraction is authorized by this format;
archive path/link/count/expansion policy and enforced isolation belong to a separate
pkg-mgr/intake implementation contract before extraction is added.

Future handoff supplies the exact release digest, record digest, object references,
policy revision and selected profiles to an explicit private cache. pkg-mgr must
recheck bytes and policy at consumption and authorize recipe execution separately.
Its current metadata helper exit zero can mean a missing signature tool; it cannot
be mapped to authenticated eligibility. Existing formats/exit conventions stay owned
by pkg-mgr; an adapter requires matching producer/consumer fixtures in OR-04.

## Outcomes and next implementation boundary

Proposed semantic categories: `format-invalid`, `limit-exceeded`,
`unsupported-feature`, `closure-missing`, `closure-conflict`, `identity-mismatch`,
`policy-ineligible`, `io-error`, `tool-unavailable`, and `interrupted-unknown`.
These are review vocabulary, not a new CLI/exit contract. Do not classify generic
nonzero exits, timeouts or missing infrastructure as expected semantic rejection.

Inspection returns descriptive data only and changes no trust/cache/install state.
Rejected admission publishes nothing; preserve owned partial evidence for diagnosis.
OR-03 may implement object put/get in a private filesystem using externally supplied
size/digest, without this record parser or any authenticated eligibility claim.
See [trust/overlay policy](TRUST-OVERLAYS.md), [review gates](OR-02-REVIEW.md)
and the planned [test oracles](../evidence/or-02/PLAN.md).
