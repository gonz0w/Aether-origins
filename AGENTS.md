# Working on Aether-origins

Read [PROJECT](PROJECT.md), the root [module selection](policy.toml), and every
selected policy module before the owning work record and affected contracts.
Keep the distinct requirements below; selection/checker success grants no authority.

Read [PROJECT.md](PROJECT.md), the [pinned Agent Temper method](.agent-temper/METHOD.md)
and the selected finite item in [.planning/ROADMAP.md](.planning/ROADMAP.md) first.
PROJECT.md records the local tracker, selected Codex profile, persistent decisions,
checks, separate review and local integration authority. Upstream updates do not
change that policy automatically.

## System source organization — 2026-10-22

The maintainer consolidated kernel, userland, sys-init and pkg-mgr into the
[Aether system repository](../Aether/docs/REPOSITORY.md). Kernel sources remain
at its root; the other components are `userland/`, `sys-init/` and `pkg-mgr/`.
Use these paths for new work; the original sibling checkouts may be removed.
Component names and backlog IDs still identify responsibilities, not repositories.
All four components target Aether only; other-OS product support and portability
qualification campaigns are retired. Host tools/tests and POSIX conventions remain
useful development inputs. Preserve capability boundaries, exact native contracts,
release pins, upstream source and historical evidence. This organizational change
is not native acceptance or release qualification.


Read README.md, .planning/PROJECT.md, .planning/ROADMAP.md, .planning/STATE.md,
docs/ARCHITECTURE.md, CONTRIBUTING.md and docs/DEVELOPMENT.md before major work.
Read docs/STANDARDS.md and applicable offline pinned profiles before interfaces,
build/evidence, trust or presentation changes. Aether-standards is canonical for
shared rules; never edit immutable vendor bytes to make a check pass.

Use .planning/PROJECT.md for product intent and ARCHITECTURE for boundaries.
ROADMAP alone owns live work, acceptance, priority, dependencies and continuation;
STATE preserves dated evidence history and links back to the current work record.
Do not introduce generated planning trees or a parallel backlog. Preserve failed
evidence and user work.

This project owns source package collection and distribution. pkg-mgr owns the
build engine, local state, installation and client enforcement; userland owns base
selection; sys-init owns lifecycle; Aether owns native mechanisms. Consult their
contracts before integration. Do not rewrite sibling implementation or claim
owner acceptance. The origins ownership split is a local proposal for shared
catalog coordination, not a silent revision to Foundations.

Start with POSIX shell, make and inert plain metadata. Do not execute package code
while inspecting metadata. Reuse established cryptographic protocols and evaluate
an established TUF implementation before dependency selection. No invented crypto,
new VCS, mandatory daemon/database, website or binary publishing in initial scope.
Only base candidates enter the current queue; experimental success does not admit
a package to the base. All recipes remain trusted executable code.

Build the smallest understandable system that satisfies the current requirement
securely and correctly. Borrow proven ideas deliberately, justify whole-system
complexity and remove obsolete paths only through scoped compatibility-aware work.
Apply the locally adopted SE-01–SE-05 snapshot linked from docs/STANDARDS.md to
new/changed first-party design, code, tooling and process. Substantial changes answer
the three simplicity questions in the existing change description (CONTRIBUTING.md);
routine fixes need no extra form. Simplicity never removes authority checks, bounds,
required failure evidence or vetted cryptography. Backlog ideas alone do not justify
new frameworks, options, services or compatibility paths in the current milestone.

Keep private scratch roots, no secrets in Git, no unrequested deployment, remote
push, service activation, real-prefix mutation or deletion. Scope overlays explicitly;
adding a repository must not implicitly replace a base/toolchain package. Never
claim production security, native readiness or immutability from documentation.

Before behavior changes record oracle, forbidden outcomes and selected positive /
negative tests. Run sh tests/check.sh and affected implementation tests. Retain
exact dirty-tree input hashes, commands, tool identities, logs and failures. Update
docs/development-inventory.json. Missing required tools fail; no fabricated reviews.
Use Markdown, future mdoc manuals and Hearth for first-party presentation; upstream
command behavior remains upstream-owned. Original work uses BSD-2-Clause with SPDX
headers where appropriate; preserve third-party licenses and immutable evidence.

## Codex routing

Apply the Codex routing profile selected in PROJECT.md. When a bounded handoff
is useful, assign routine inspection to `temper_workflow`, accepted implementation
to `temper_implementer`, difficult analysis to `temper_analyst`, and final separate
review to `temper_reviewer`. Supply the owning work record and discussion,
applicable policy, relevant inputs, acceptance, checks and edit boundaries.
Follow the recorded resource, escalation and fallback rules; the lead verifies
returned evidence and owns integration. Installation does not change an existing
chat's model or prove runtime role discovery.

For accepted product documentation, visual inspection, bounded browser tasks and
small specified UI fixes, the lead may assign `temper_product` under PROJECT.md.
Use its recorded Sol implementer fallback only through the lead, with suitable
available tools and unchanged permissions/checks; retain separate final review.

## Bounded delivery and discoveries

Follow the pinned [workflow](.agent-temper/docs/reference/workflow.md) and
[verification stopping rules](.agent-temper/docs/reference/verification.md#bound-attempts-and-stop)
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

Before substantial generated output, follow the
[artifact lifecycle](.agent-temper/docs/reference/artifact-lifecycle.md) and the project's retention decisions.
