# Adoption handoffs — pending

All entries are proposed work for the owning repository's task. No CI, scheduled
run, issue, runtime implementation or consumer pin is changed by this draft.

| Owner | First adoption slice |
| --- | --- |
| Aether | Inventory loader/authority/ABI/process/FD/memory invariants; map native positive/negative witnesses, SMP/fault/resource tests and preserved markers |
| Aether-userland | Map supported libc/POSIX/commands and shell workflows; select upstream suites, host/native layers, sanitizers where supported and compatibility gaps |
| sys-init | Extend its existing layered/model strategy to real-child/native lifecycle, framing, cleanup, stress and candidate consumption evidence |
| pkg-mgr | Map parser/archive/trust boundaries, transactions and interrupted/full-storage recovery; retain corpora and artifact-bound integration results |
| Aether-dist (proposed) | Confirm assembly/release ownership; enumerate shipped targets/features; create full ten-gate plans and a release-set index; execute final-image tests |
| Aether-standards | Maintain shared drafts, record semantics and synthetic controls; publish only after review and immutable assembly |

Each owner returns an adoption proposal naming current implementation revision,
applicable clauses, required/missing runners, test inventory, commands, local/merge/
extended cadence, evidence budgets, triage/cleanup ownership and migration exceptions.
No placeholder reviewer or CI provider is selected here. The release owner decides
research/experimental/supported scope and exact initial platforms using real evidence.

Suggested sequence: review this draft and risk rules; inventory existing tests; wire
fast local/merge checks in owner tasks; add missing negative/integration cases; provision
extended/target runners; assemble an experimental candidate and perform the first full
release rehearsal. A rehearsal can remain blocked and still identify useful gaps.
Its results must not be presented as a supported-product release.

Before accepting this standard, review the exception policy, mandatory native gates,
record format and evidence retention. Publish a complete new immutable family version
and hand the manifest pin to owners for explicit adoption. Existing pins remain valid.
