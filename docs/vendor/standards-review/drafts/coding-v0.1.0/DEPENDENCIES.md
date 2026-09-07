# Dependencies, complexity and resource cost

## CD-01 — Dependency decision

A new runtime or build dependency MUST identify its current use case, why existing
facilities are insufficient, direct/transitive closure, origin/version/digest, license,
maintenance/security history, bootstrap/offline implications and removal/update path.
Use the [review outline](templates/dependency.md). Separate optional developer tools
from shipped dependencies and identify build scripts/code generation as executed inputs.
Verify consumed artifacts before executing them. A lockfile alone does not authenticate
a publisher or show that a dependency is necessary.

Prefer a maintained dependency when implementing the same functionality locally would
increase risk or effort. Do not reimplement cryptography or complex parsers merely to
reach zero dependencies. Conversely, a convenience wrapper alone may not justify a
large framework. Avoid hidden default features and review feature closure explicitly.

## CD-02 — Complexity decisions

New long-lived services, configuration knobs, extension points, databases and generic
frameworks need concrete requirements, ownership, failure handling and maintenance
cost. Prefer a direct implementation until an abstraction clarifies an actual shared
contract. Delete obsolete paths through compatibility-aware changes. Do not retain
abandoned experiments as undocumented production alternatives. Simplicity is assessed
through explainability and behavior, not only source-line or dependency counts.

## CD-03 — Resource budgets

Each resource-sensitive component SHOULD declare relevant limits and measurement
methods: shipped binary/debug size, dependency closure, startup cost, allocations,
peak/steady memory, stack, queue sizes and latency/throughput. Distinguish on-disk,
compressed, mapped and resident size; removing debug data is not a runtime optimization.
Use reviewed baselines and the [performance contract](../../distribution/v0.1.0/PERFORMANCE.md).
No universal binary-size cap or no-allocation rule is introduced here.

Budgets MUST state target, workload, build mode/flags, sampling, noise allowance and
owner. Explain meaningful regressions before changing a baseline. Restricted contexts
such as interrupts, early boot or bounded-latency paths need explicit allocation and
blocking rules. A subsystem that requires dynamic allocation must define exhaustion
and cleanup rather than assume success.

## CD-04 — Release implications

Bind dependency/license/provenance and resource evidence to the actual artifact set.
Toolchain, feature or build-flag changes require impact review even without source edits.
Developer formatter binaries need not ship in the target image. All source and binary
third-party terms remain intact. Cost review feeds the applicable [Aether-dist gates](../testing-v0.1.0/AETHER-DIST.md);
a small binary is not evidence of secure enforcement or a small total trusted surface.
