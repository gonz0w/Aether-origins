# Source storage

Proposed deployment requirements; no production backend is qualified.
The [local host fixture](contracts/LOCAL-STORE.md) now implements bounded byte
admission, no-replace publication and verified reads in private storage.

Git holds recipes, small patches and reviewable metadata. Upstream archives are
separate objects addressed by algorithm and digest, for example
`objects/sha256/ab/<full-digest>`. Preserve original bytes and source provenance;
never make moving upstream refs authoritative build inputs. Published release
records name the exact objects. A mutable search index is a rebuildable cache.

Start with a local filesystem prototype. Production may use an open-source
S3-compatible backend after testing exact versions and APIs. The initial prototype's
no-overwrite rule is application behavior, not administrator-resistant immutability.
WORM/object-lock, retention periods, privileged bypass and clock dependencies must
be verified for the actual backend. Do not assume S3 compatibility includes them.

Separate disposable intake, admitted objects, signed metadata, signing material
and backups. Build workers cannot publish; serving credentials cannot sign or
modify stored objects; source upload authority cannot replace trust roots. Keep
keys and credentials out of Git, recipe environments and publicly served paths.

Replicate released source closures and metadata with independent backup credentials.
Test restore with recorded hashes and key-recovery procedures. Keep supported release
inputs according to an explicit license-aware retention policy. Delete only owned,
unpublished scratch by default. Revoked content remains unavailable to ordinary
selection, with restricted evidence retention where lawful. Legal deletion requires
an explicit audited policy; immutability is not a promise of perpetual retention.

A Git mirror protects availability of recipes, not all source objects. Storage
snapshots protect some failures, not a compromised administrator. An S3 endpoint,
filesystem or transport change must preserve artifact identities and client policy.
