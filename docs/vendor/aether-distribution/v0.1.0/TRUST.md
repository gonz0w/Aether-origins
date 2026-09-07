# Binary eligibility and supply-chain policy

TR-01. Integrity, authenticity, freshness, target compatibility and installation
authority are separate predicates. Binary eligibility requires all, bound to
exact artifact and metadata digests and the current policy revision. Tool absence,
untrusted signer, insufficient signature threshold, expiry, rollback/replay,
unknown target or changed bytes MUST yield ineligible, never a successful fallback.
Existing metadata helpers' exit conventions remain unchanged; a new eligibility
layer MUST consume explicit structured outcomes instead of treating exit 0 as trust.

TR-02. Bootstrap trusted keys/policy through an independently authenticated channel.
Separate release/root authority from online publishing authority. Define threshold,
rotation, revocation and recovery; rotation must be authorized under the previous
trust state and establish the next. Persist monotonic accepted metadata versions
under a specified durability contract. A new key found beside an artifact is not
its trust root. Signatures alone do not establish safe recipes or confinement.

TR-03. Offline use may consume already authenticated, unexpired metadata with
known target binding and trusted time under its policy. Unknown time or expired
metadata cannot claim fresh eligibility. A separately authorized research mode may
inspect/rebuild pinned bytes with explicit not-authenticated status; it cannot
silently authorize distribution installation or overwrite trusted version state.
No verification bypass flag satisfies strict mode.

TR-04. Build records bind source, patches, dependency closure, toolchain, options,
host/target, sandbox mode, outputs and license inventory. Reproducibility requires
comparison of specified artifact bytes from independent repeated builds, not just
repeatable instructions. Source builds remain trusted code execution; distinguish
fetch from no-network build and actual enforced isolation from labelled weaker modes.

Acceptance: exercise each false predicate, exact-byte change after eligibility,
key rotation/revocation, missing verifier, stale version, unknown time and offline
expiry. Reference fixtures test policy composition only and do not verify real
signatures. Before remote binary distribution, pkg-mgr must supply a reviewed
cryptographic verifier and durable trust-state implementation with negative tests.
TUF is prior-art input for rollback/freeze/key separation, not a claimed dependency
or TUF-compatible implementation; see [sources](SOURCES.md).
