# Aether-origins project policy

This is the policy for work on Aether-origins. Read the selected work item in
[ROADMAP](.planning/ROADMAP.md) before implementation. Product scope remains in
[project intent](.planning/PROJECT.md) and [architecture](docs/ARCHITECTURE.md).

## Stage-specific guidance

Keep [policy.toml](policy.toml) as the sole declaration of selected
modules and dependencies. Directory presence does not select a module. Read the owning work record
and the [method entry](.agent-temper/METHOD.md#start-here). Follow the
[reading paths](.agent-temper/docs/reference/workflow.md#find-the-guidance-for-your-next-step)
and applicable local requirements before each action. Read any governing
prerequisites and current exceptions before relying on their scope.
Use the sections of the local rules that govern the action.

| Before this action | Local policy |
| --- | --- |
| Plan or run verification | [verification](docs/policy/verification.md) |
| Review, integrate, or prepare a release | [integration and release](docs/policy/integration.md) |
| Choose or apply an optional role | [optional role selection](docs/policy/routing.md) |

## Selected policy modules

The root [policy.toml](policy.toml) is the sole declaration of selected modules and dependencies.
Use the [stage-specific guidance](#stage-specific-guidance) for each action.
The selected local sections below keep their original requirements and heading
routes; canonical text now lives in `docs/policy/`. Apply compatible rules together.
An unresolved required conflict stops dependent work for the existing owner process;
manifest order or a passing helper cannot override a clause or grant authority.

Local policies bind to their containing source revision. Existing immutable
external inputs, active decisions and historical/expired evidence retain their
identities and scope. Historical or consumed decisions are not reactivated by this
selection and are not declared as active manifest exceptions. The existing owner
change process governs module, dependency, exception and policy updates.
The manual [selection checker](tools/temper/SOURCE.md) reports mechanical errors;
policy meaning, approval, event expiry, conformance and execution need review.

## Adopted method and settled choices

Adopt the [Agent Temper method](.agent-temper/METHOD.md) at revision
`94c09a95c1915c4cf07f81e98971f60e7767a2d2`. The ten upstream files retain their
original paths and BSD-3-Clause [license](.agent-temper/LICENSE);
[SOURCE](.agent-temper/SOURCE.md) and [SHA256SUMS](.agent-temper/SHA256SUMS)
identify the offline copy. **Selected profile: [Codex](.agent-temper/profiles/codex.md).** The local routing
policy below records its selection. Bundled GitHub and strict-test-first profiles
remain reference material, not active requirements.
This repository uses its existing local work tracker and verification rules.
No departure from a core method requirement is selected.

Cam owns changes to product direction, authority, adopted method/pins, exceptions
and consequential scope. Record each explicit decision and its effect in the
owning work item and update this policy when it changes a standing rule. These
decisions persist across sessions; apply them without asking again. A newer
upstream revision, silence or another agent's preference cannot change them.
Stop only dependent work when required policy is missing or conflicts.

Agents may choose routine implementation details and focused checks within an
authorized finite item. That delegation does not admit packages, select trust
roots, change an owner's interfaces, waive gates or expand product scope.

## Source of truth and finite work

| Question | Authority |
| --- | --- |
| Method, standing policy and action authority | This file and its pinned method |
| Product purpose, accepted scope and non-goals | [.planning/PROJECT.md](.planning/PROJECT.md) |
| Live scope, priority, dependencies, ownership, progress and continuation | [.planning/ROADMAP.md](.planning/ROADMAP.md) |
| Current technical behavior and ownership boundaries | [Architecture](docs/ARCHITECTURE.md), topic contracts and source |
| Dated observations and original test identities | [STATE history](.planning/STATE.md) and the linked evidence records |
| Shared standards and local applicability | [Standards adoption](docs/STANDARDS.md) and its immutable pins |

ROADMAP is the only live work authority. Before implementation, create or select
a finite record there with owner, outcome, non-goals, acceptance, dependencies,
checks and a next action. Keep approaches, findings, review and continuation in
that record. Preserve OR IDs and earlier evidence; select bounded children of
broad milestones instead of treating the milestone as blanket authorization.
STATE's dated next-action prose is historical; it cannot override ROADMAP.
Do not create another backlog, generated planning tree or agent journal.

Use explicit statuses such as planned, ready, in progress, blocked, in review and
complete, with the reason for a block and what removes it. Preserve historical
setup/accepted labels and their original scope. Resume active authorized work
and review findings before selecting another item; do not take over another
owner's changes. Close an implementation item only after required review and
local integration, then reconcile its dependencies and parent acceptance.

## Product, technology and support boundaries

Origins owns source collection, preservation and publisher/distribution policy.
pkg-mgr owns execution, local state, trust enforcement and installation;
userland owns base selection, sys-init lifecycle and Aether native mechanisms.
Their components now live under the [Aether system repository](../Aether/docs/REPOSITORY.md).
The source ownership split still needs the OR-02 shared/consumer agreement.
Method adoption cannot claim that agreement or native acceptance.

Keep POSIX shell, make and inert plain metadata; host tools use Python 3.10+
and its existing dependencies. Inspect recipe metadata without executing Make
(including `make -n`), shell phases or package code. Recipes are trusted
executable code, not inert metadata. The existing synthetic phase tests use
recording tools and private payloads and have their own explicit test scope.
Do not add custom cryptography, a resolver, VCS, mandatory daemon/database,
website or binary distribution to the initial scope.

Host fixtures do not establish authenticated production distribution, native
package support or power-loss durability. Preserve source-signing, license,
SDK/generator, consumer and native gates in OR-04; NVIDIA-gated desktop research
does not authorize builds. Use owned disposable roots and prove cleanup without
modifying real prefixes, host devices, other owners' artifacts or sibling code.

## Verification, documentation and preserved inputs

See the canonical [verification policy](docs/policy/verification.md#verification-documentation-and-preserved-inputs).

## Review, local integration and external actions

See the canonical [integration policy](docs/policy/integration.md#review-local-integration-and-external-actions).

## Codex routing selection

See the canonical [routing policy](docs/policy/routing.md#codex-routing-selection).

## Terra product routing update — 2026-10-27

See the canonical [routing policy](docs/policy/routing.md#terra-product-routing-update--2026-10-27).

## Source object budget

Cam approved an 80 MiB per-object cap for private source storage and package
records on 2026-12-13 (OR-04-B05-02). This leaves the restricted TUF download
and archive extraction policies unchanged. See [local store](docs/contracts/LOCAL-STORE.md).

## Artifact retention

Follow the adopted [artifact lifecycle](.agent-temper/docs/reference/artifact-lifecycle.md).
Before substantial generated output, record the location, storage limit, owner
and retention trigger in the owning work item. Keep required receipts and unique
inputs separate from temporary output. Preserve release and recovery assets,
active work and applicable holds under existing local authority.
