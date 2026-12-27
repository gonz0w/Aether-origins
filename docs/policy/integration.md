# Aether-origins integration policy

Canonical sections extracted from [PROJECT](../../PROJECT.md). Local policy is
bound to the containing source revision; external pins retain their own identities.
Existing owner change authority and all applicable contracts remain in force.
Commands and literal repository paths below keep their original working directory;
only Markdown links were rebased for this file.

## Review, local integration and external actions

Owner decision, 2026-10-24: **allow local integration after checks and separate
review**. This standing decision permits the assigned lead to integrate a
bounded authorized change into local `main` after its checks pass and a separate
reviewer examines the exact candidate. Record review findings, their resolution,
the checked inputs and accepted revision in the work item. Refresh affected
checks/review when the candidate changes. Use a `codex/` branch by default and
preserve the clone's existing identity, hooks and signing preferences.

A peer-agent review counts as that separate examination; identify it accurately.
It does not supply independent human, specialist, technical-reader, release or
owner acceptance where those remain required. Cam decides unresolved policy or
acceptance gaps; an agent may not waive authority, input-integrity, cleanup or
required evidence failures. Leave affected work blocked when a gate is unmet.

Local integration does not authorize a release, deployment, remote setup/push,
homelab/service activation, credential or trust-root changes, nightly commits,
real-prefix mutation or destructive cleanup. Those actions need their own
explicit scope and authority. Use GitHub Issues as directed in PROJECT.md. Tracking work
confers no publishing authority. Local hooks are bypassable helpers.
Use [SECURITY.md](../../SECURITY.md) for reporting limits and keep secrets out of records.

## Bounded delivery and discoveries

Follow the pinned [workflow](../../.agent-temper/docs/reference/workflow.md) and
[verification stopping rules](../../.agent-temper/docs/reference/verification.md#bound-attempts-and-stop)
with this project's selected local policies. Name the selected issues, bounded
outcome, exclusions, lead and integration acceptance in the owning work record.
Related issues may share one coherent delivery; new findings do not join it
automatically. Repair current acceptance, link genuine blockers and return
unrelated bugs or optimizations for milestone prioritization.

Respect the recorded local priority authority, WIP and execution limits; otherwise
use the workflow defaults. Recheck ownership and remaining acceptance on resumption.
Finish an accepted batch before pulling optional work. At an attempt limit or
repeated unexplained failure, preserve evidence and checkpoint/replan rather than
renewing the attempt or broadening scope. Required checks and action authority
remain binding. Preserve current branches/work and record any WIP transition;
no historical exception, new executor, role or permission is activated here.
