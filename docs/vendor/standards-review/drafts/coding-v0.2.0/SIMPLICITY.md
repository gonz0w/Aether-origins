# Simplicity and elegance

Applies after explicit local adoption to first-party design, code, tooling and
process. MUST identifies an adopted requirement; SHOULD allows a documented,
scoped reason to choose otherwise. These clauses extend CE-01/08 and CD-02.

## SE-01 — Solve the current problem

Build the smallest understandable system that satisfies the current requirement
securely and correctly. A substantial design change MUST name that requirement
or a concrete design constraint. Future backlog entries alone do not justify
implementing their machinery in the current milestone.

Prefer a direct implementation. Add an abstraction, service, configuration option,
compatibility path or general framework only when its current benefit justifies
its combined implementation, integration, operating and maintenance costs.

## SE-02 — Borrow deliberately

When borrowing from another system, a substantial design review MUST identify the
specific idea, the Aether problem it solves, and the surrounding mechanisms that
are needed or intentionally deferred. Learning from an architecture does not
commit Aether to its full feature set or accumulated compatibility machinery.

Compare a narrow native implementation with a suitable maintained component where
relevant. Reuse can reduce total complexity; source availability or a smaller local
code count does not settle the decision. Preserve upstream terms and provenance.
Do not replace vetted cryptography or subtle parsers with homemade code merely to
reduce dependencies. Upstream code need not be rewritten to resemble local style.

## SE-03 — Make code understandable

Functions and procedures SHOULD have a coherent responsibility, descriptive names,
clear inputs/results, and visible ownership and effects. Prefer straightforward
control flow, explicit state transitions and readable error/cleanup paths. Explain
invariants, units and non-obvious decisions. Avoid cleverness that obscures these.

Choose the simplest algorithm that meets correctness and measured resource or
performance requirements. A more complex algorithm needs a concrete requirement
and evidence appropriate to its claimed benefit. Consider worst-case input-driven
work as well as common cases; simplicity must not remove bounds or security checks.

Do not impose arbitrary function/file length limits or split cohesive operations
into indirection merely to shorten them. A little duplication can be clearer than
an abstraction coupling unrelated responsibilities. Refactor when the shared
concept is understood, preserving useful boundaries and testable behavior.

## SE-04 — Count the whole system

Review total complexity across components, protocols, states, configuration,
dependencies, failure/recovery paths and contributor/operator steps. Moving policy
out of a kernel or splitting a service is useful only when the resulting boundaries
justify the communication, authority and recovery work they introduce.

Standards, tests and evidence tooling follow the same principle. Reuse an existing
record or check when it answers the question; do not create parallel status systems
or a framework for one case. Preserve required safety evidence and failed attempts.
Historical research belongs in an archive, not among active production alternatives.

Obsolete paths SHOULD be removed through scoped, compatibility-aware changes after
identifying their users, replacement and recovery implications. Do not delete
immutable releases or evidence, or perform speculative cleanup to meet a metric.

## SE-05 — Three review questions

Each substantial design review MUST answer, in its existing change description:

1. What is the simpler alternative?
2. Why is it insufficient for this requirement, or why are we choosing it?
3. What complexity can this change remove?

An honest answer of "none now" to the third question is acceptable when additional
complexity is necessary and justified. Record the relevant tradeoff and evidence;
do not manufacture a removal or benchmark. Simple fixes need only explanation
proportionate to their impact, not a separate design document.

Reviewers assess explainability, correctness and whole-system cost. Formatting,
line counts, language choice and passing tests alone do not prove elegance. A
known authority, lifetime, corruption or cleanup defect cannot be accepted merely
because fixing it would add code.
