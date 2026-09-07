# Interface or unsafe-boundary review

Status: proposed. Owner/reviewer: pending. Source revision and scope: to be supplied.

- Purpose, callers and authoritative requirement/API reference.
- Inputs, units, bounds, output/error/partial-result behavior and compatibility.
- Ownership, borrowing, transfer point and lifetime of each resource.
- Authority/identity checks and exact enforcing boundary.
- Synchronization, execution context, blocking/allocation and cancellation rules.
- Unsafe/FFI assumptions: validity, initialization, alignment, aliasing, representation.
- Success, partial-failure and cleanup paths, including failed cleanup.
- Positive/negative/fault tests and direct evidence at the claimed execution layer.
- Actual findings, scoped deviations and reviewed decision.
