# 0001 — Source distribution on the homelab

Status: initial project direction, 2026-09-06; implementation and owner acceptance pending.

Context: the maintainer wants secure source-only base packages, Forgejo Git,
Proxmox hosting and optional future storage/website extensions.

Decision: retain Git for authoring, immutable hash-addressed sources outside Git,
signed publication based on an evaluated TUF implementation, explicit overlays and
pinned complete build inputs. Begin with a filesystem prototype and no website.

Alternatives: all archives in Git complicate retention and do not supply freshness
policy; S3 is a potential backend, not trust; a new VCS/storage protocol adds risk
without current need; peer-to-peer and witnessed transparency remain later options.

Consequences: signing, durable trust state and backend qualification are real work.
A recipe commit is not an approved release. Strict source admission requires a
matching pkg-mgr consumer. No library/version or production key threshold selected.
Superseding decisions must retain this history and identify migration impact.
