# Compatibility, evidence and adoption records

Proposed EV-01–EV-05. Records remain plain JSON/text and may be produced by any
implementation. [Templates](../../templates/README.md) and synthetic examples are
not assertions about current repositories.

EV-01. Each interface record names the subject revision, owner, target/profile,
requirement/interface ID, behavior (proposed, unsupported, adapted or supported),
verification level (not-tested, model-tested, host-tested or target-tested),
limitations and evidence references. These are separate axes: a successful host
experiment does not imply native support. A target-tested unsupported operation
can demonstrate correct rejection. Supported/adapted behavior needs executed
evidence; proposed behavior cannot be marked target-tested as an implementation.
Do not publish a single green badge in place of this matrix.

EV-02. Evidence identifies scope (model, host or target), exact source/artifact
hashes, environment/tool identity, commands, oracle, actual outcome and exclusions.
Each required positive and negative case has an explicit executed status; absent,
skipped, timed-out, infrastructure-failed or unknown cases cannot pass. A negative
case requires the expected semantic rejection and enforcement boundary, not merely
a nonzero exit. Define matching rules for machine results and exact error/marker
identity without rewriting existing protocols.

EV-03. Collection preserves failed/unknown observations. Expected accepted-prefix
counts, before/after state and ownership should establish whether retry is safe.
A result digest identifies evidence bytes, not source authenticity, confinement,
review or reproducibility. Link immutable records from the owning task; do not
copy mutable progress claims into a second central implementation board.

EV-04. Review records distinguish pending, changes-requested and accepted. Name
affected owners, clauses, reviewer identity, review scope, evidence and unresolved
items. A structural checker cannot authenticate a reviewer or infer their sign-off.
Keep pending fields empty rather than inventing names, dates or approvals. Resolve
blocking issues or narrow the accepted scope explicitly before acceptance.

EV-05. Adoption records name the old and new release/manifest pins, consumer,
review record, adopted clauses, exceptions, checks and unresolved runtime work.
Documentation-only adoption explicitly makes no runtime claim. The consumer's own
task executes adoption; the standards task does not edit its checkout. Declining
or deferring an upgrade leaves existing pins valid. Draft paths cannot be used as
released pins, and a new version must not silently replace prior bytes.
