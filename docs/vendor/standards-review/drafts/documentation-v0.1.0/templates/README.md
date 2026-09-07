# Authoring templates

Copy outlines into the owning repository and replace every placeholder. Templates
are advisory starting points; the normative requirements are in the profile.

- [Guide](guide.md): tutorial or how-to, with observable results and recovery.
- [Reference](reference.md): configuration, API or protocol contract.
- [Explanation](explanation.md): architecture, invariants and Mermaid context.
- [Decision](decision.md): consequential architectural choices.
- [Manual](command.1): mdoc command outline.
- [Coverage inventory](coverage.json): valid draft example, rooted at this profile.

The inventory schema is `aether-documentation-coverage-v1`. Top-level fields are
schema, scope (nonempty text) and entries (nonempty array). Each entry has exactly:

| Field | Meaning |
| --- | --- |
| id | Unique stable local identifier |
| surface | Named interface, workflow or subsystem |
| kind | command, configuration, api, protocol, workflow, subsystem or repository |
| owner | Responsible project/team |
| status | draft, blocked, verified or excluded |
| revision | Exact implementation revision; null until known |
| documents | Array of canonical relative file paths |
| evidence | Array of relative evidence file paths |
| reviewer | Actual review reference/name; null until reviewed |
| exclusion | Scope/reason for excluded status; null otherwise |

Paths are relative to the inventory's declared checkout base, not the reader's
working directory. They MUST stay inside that base and resolve to regular files;
links through symlinks are rejected by the sample validator. External evidence needs
a local receipt identifying its revision, location and digest. A verified entry
requires documents, evidence, revision and reviewer. An excluded entry requires a
reason, revision, reviewer and review evidence. Draft/blocked entries are incomplete.
The release validator rejects either incomplete state. The inventory cannot prove
that all surfaces were enumerated or that a reviewer actually approved them.

The [draft checker](../conformance/check.py) exposes `validate_inventory` as a small
reference implementation. Owning projects may use other languages or tools that
enforce the same record rules. Keep complete reviewer identity/evidence under the
owning project's normal review process; avoid fabricated placeholder approvals.
