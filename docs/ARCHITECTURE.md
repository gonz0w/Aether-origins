# Architecture

Proposed distribution system. A [private host object fixture](contracts/LOCAL-STORE.md)
implements bounded byte admission/read; authenticated distribution is unimplemented.

## Data path

Upstream source -> isolated intake -> verified immutable source objects.
Forgejo recipe review -> pinned recipe/patch/helper snapshot.
These inputs plus dependency/toolchain identity and approvals -> signed source
release -> static mirror -> pkg-mgr verification/cache -> offline build/test/stage.
Installation and service activation remain separate operations outside origins.

## Ownership

Origins owns collection metadata, source preservation, publisher policy and release
assembly. pkg-mgr owns recipe execution, client trust enforcement, local package
records, update/recovery and installation. Origins must not implement a competing
transaction engine or change pkg-mgr formats. Userland decides base membership and
provider/app choices. Kernel owns native ABI/capabilities; sys-init owns lifecycle.
Shared trust/handshake changes go through Aether-standards and affected-owner review.
Foundations currently groups recipe/artifact/trust ownership under pkg-mgr; this
new split needs central coordination in OR-02 without changing published bytes.

## Records and boundaries

Metadata is inert, versioned and bounded. Specify duplicate/unknown-field behavior,
path grammar, sizes, hashes, target identity, required features and errors before
writing parsers. Parsing must never invoke make, source shell or run recipe hooks.
Recipe execution happens only after admission and under pkg-mgr's explicit policy.

A source release binds original source archives, upstream revision/evidence,
recipe and ordered patches, shared helpers, options, dependencies, bootstrap SDK,
host/target identities, licenses, base/overlay selections and review evidence.
A source URL is provenance; a content hash is identity; neither is signer authority.
Complete inputs include submodules, LFS and language dependencies when applicable.
Exact formats and deterministic serialization are OR-02 work, not frozen here.

Trust validation and source retention remain usable without a website. Any future
website reads inert records and escapes hostile metadata; it cannot grant trust,
change approvals or run recipes. No private source/identity data is automatically
sent to a public transparency log.

## Local package-authoring boundary

[PACKAGE-TREE](contracts/PACKAGE-TREE.md) fixes the v1 local authoring layout using
existing checksum metadata and trusted Make/shell drafts. [Package definitions](../packages/README.md)
keep observed source identity separate from pending SDK/trust/review admission.
They are not a new publisher/consumer format or executable engine. All collected
input paths remain lowercase; archive-internal upstream paths are preserved.
Native dependency/option enforcement and private materialization remain owner-bound.
