# Interfaces, state and recovery

I-01. Before implementing a shared operation, specify required rights, valid
states, input bounds, successful effects, resource cost, errors and cleanup.
Keep client contracts independent of implementation language and private data
structures. Prefer small explicit operations; add mechanisms for a current
consumer or documented constraint, not a speculative framework.

I-02. Critical metadata MUST be inert data. Parsing/inspection MUST NOT evaluate
package-supplied shell, make expressions or hooks. Trusted build recipes are
code and MUST be labelled separately. A versioned format MUST define bounds,
path/type rules, duplicate handling and unsupported-field/version behavior.
Do not silently ignore an unknown field that changes authority or behavior.

I-03. Unsupported required behavior MUST fail explicitly. Do not return successful
no-ops for missing native operations, security restrictions, durability or POSIX
semantics. Preserve existing machine-output bytes, exit contracts, kernel smoke
markers and emergency diagnostics while adopting presentation standards.

I-04. Desired configuration, selected artifact/definition revision, observed
instance generation and operation identity MUST remain distinct. An accepted
request is not completion; running is not ready; unobserved is not stopped.
Late evidence MUST NOT satisfy a replacement generation. Define observation
retention and ownership through cleanup, and expose unknown/incomplete outcomes.
Exact state enums and retry algorithms remain domain contracts.

I-05. Operations and queues MUST have declared bounds and explicit exhaustion or
backpressure outcomes. Optional logging/display sinks MUST NOT silently prevent
critical lifecycle progress. Preserve bounded emergency diagnostics independently
of normal presentation. Diagnostics MUST NOT promote untrusted text into trusted
identity or expose secrets/usable grants by default.

I-06. Revalidate the exact inputs and relevant policy before applying a plan.
Stale validation MUST NOT authorize changed bytes or changed operator intent.
Conflicting mutation and interruption behavior MUST be specified before exposing
an apply interface. Preserve evidence on ambiguous outcomes. Operation IDs alone
are not exactly-once execution; retry of arbitrary side effects is not safe by
assumption.

I-07. Local configuration, disable intent and application data MUST NOT be silently
overwritten or deleted by vendor updates. A package removal is not a data purge.
Keep vendor defaults and local intent conceptually separate; exact layout, merge
policy and privileged writes require their own contracts. Existing pkg-mgr
private-root rules may be stricter and remain unchanged.

I-08. Package selection, service activation and data migration MUST have separate
outcomes and authority. File rollback MUST NOT claim to undo arbitrary service,
database or external effects. An atomic rename of one file is not a transaction
across records and services. Process-interruption recovery does not establish
power-loss durability; storage ordering/flush semantics need separate evidence.

See the [package/service proposal](proposals/PACKAGE-SERVICE.md) for the existing
candidate integration requirements. It does not authorize live installation.
