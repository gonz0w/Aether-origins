# Aether Foundations 0.1.0

Shared baseline extracted on 2026-09-05 from the four projects at the user's request.
This is a documentation consolidation, not a new runtime or production certification.

- [Ownership and authority](OWNERSHIP.md)
- [Interfaces and state](INTERFACES.md)
- [Inputs, builds and evidence](EVIDENCE.md)
- [Package/service proposal](proposals/PACKAGE-SERVICE.md) — candidate only
- [Origin and scope](PROVENANCE.md)
- [Adoption and verification](ADOPTION.md)

MUST describes a shared requirement for new work within its applicable scope.
SHOULD permits an explicit, reasoned exception recorded by the implementing project.
The package/service proposal retains its candidate status, including PS-01–PS-11.
Its inclusion does not select descriptor syntax, commands, paths or transactions.

The baseline extracts existing shared constraints; it does not standardize project
languages or require a runtime dependency. Exact domain ABIs, model profiles and
on-disk formats remain owned and versioned by their implementations. Experience
v0.1.0 remains the separate, unchanged presentation baseline.

Run `python3 conformance/check.py` from this directory. This checks release bytes
and local document links, not implementation conformance. See EVIDENCE for the
separate acceptance requirements.
