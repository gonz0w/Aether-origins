# Aether-origins project policy

This is the policy for work on Aether-origins. Read the selected work item in
[GitHub Issues](https://github.com/gonz0w/Aether-origins/issues) and its discussion before implementation. Product scope remains in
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
| Select, resume or change work | [Source of truth and finite work](#source-of-truth-and-finite-work), [bounded delivery](docs/policy/integration.md#bounded-delivery-and-discoveries), selected issue and owner decisions |
| Source intake, admission, recipes, trust, or consumer integration | [Product boundaries and source decisions](docs/policy/product.md), affected contracts and [standards](docs/STANDARDS.md) |
| Generate, retain or retire artifacts and logs | [Artifact retention and test logs](docs/policy/retention.md) |
| Plan or run verification | [verification](docs/policy/verification.md) |
| Review, integrate, or prepare a release | [integration and release](docs/policy/integration.md) |
| Choose or apply an optional role | [optional role selection](docs/policy/routing.md) |

## Selected policy modules

The selected local sections below preserve their heading routes; canonical text
lives in `docs/policy/`. Apply compatible rules together.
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
`238c13edcbcc69809dd7de228c1ecc6a050dcf0c`. The ten upstream files retain their
original paths and BSD-3-Clause [license](.agent-temper/LICENSE);
[SOURCE](.agent-temper/SOURCE.md) and [SHA256SUMS](.agent-temper/SHA256SUMS)
identify the offline copy. **Selected profile: [Codex](.agent-temper/profiles/codex.md).** The local routing
policy below records its selection. Bundled GitHub and strict-test-first profiles
remain reference material, not active requirements.
Cam selected GitHub Issues on 2026-12-17 in [#1](https://github.com/gonz0w/Aether-origins/issues/1).
Keep the local verification and integration rules.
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
| Live scope, priority, dependencies, ownership, progress and continuation | [GitHub Issues](https://github.com/gonz0w/Aether-origins/issues) |
| Current technical behavior and ownership boundaries | [Architecture](docs/ARCHITECTURE.md), topic contracts and source |
| Dated observations and original test identities | [STATE history](.planning/STATE.md) and the linked evidence records |
| Shared standards and local applicability | [Standards adoption](docs/STANDARDS.md) and its immutable pins |

GitHub Issues is the only live work authority. Before implementation, create or select
a finite record there with owner, outcome, non-goals, acceptance, dependencies,
checks and a next action. Keep approaches, findings, review and continuation in
that record. Preserve OR IDs and earlier evidence; select bounded children of
broad milestones instead of treating the milestone as blanket authorization.
Use the active coordination issue's ordered children to select the next ready
item after checking open reviews and work in progress. Record status and owner
in the issue or its discussion. Keep private evidence local and summarize
checks and decisions without exposing restricted inputs. If the tracker is
unavailable, preserve evidence and wait to select or close work.
The [roadmap archive](.planning/ROADMAP.md) and STATE retain historical context.
Do not create another backlog, generated planning tree or agent journal.

Use explicit statuses such as planned, ready, in progress, blocked, in review and
complete, with the reason for a block and what removes it. Preserve historical
setup/accepted labels and their original scope. Resume active authorized work
and review findings before selecting another item; do not take over another
owner's changes. Close an implementation item only after required review and
local integration, then reconcile its dependencies and parent acceptance.

## Product, technology and support boundaries

See the canonical [policy](docs/policy/product.md#product-technology-and-support-boundaries).

## Verification, documentation and preserved inputs

See the canonical [verification policy](docs/policy/verification.md#verification-documentation-and-preserved-inputs).

## Review, local integration and external actions

See the canonical [integration policy](docs/policy/integration.md#review-local-integration-and-external-actions).

## Codex routing selection

See the canonical [routing policy](docs/policy/routing.md#codex-routing-selection).

## Terra product routing update — 2026-10-27

See the canonical [routing policy](docs/policy/routing.md#terra-product-routing-update--2026-10-27).

## Source object budget

See the canonical [policy](docs/policy/product.md#source-object-budget).

## Offline verifier selection

See the canonical [policy](docs/policy/product.md#offline-verifier-selection).

## Offline trust policy

See the canonical [policy](docs/policy/product.md#offline-trust-policy).

## Artifact retention

See the canonical [policy](docs/policy/retention.md#artifact-retention).

## Test log retention

See the canonical [policy](docs/policy/retention.md#test-log-retention).
