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

On 2026-12-17 Cam selected [confidence-based source review](docs/contracts/SOURCE-CONFIDENCE.md)
for [#15](https://github.com/gonz0w/Aether-origins/issues/15).
Use multiple independent evidence sources. Do not contact upstream maintainers.
Cam retains individual anchor and source decisions. The review alone cannot
authorize a build, publication or installation.

Cam parked Dash in [#15](https://github.com/gonz0w/Aether-origins/issues/15)
on 2026-12-18. Keep its existing evidence and quarantine. Review the
[system shell role](docs/evidence/shell-providers/RESULTS.md) separately
from interactive Zsh. An existing base candidate can enter review for
[#12](https://github.com/gonz0w/Aether-origins/issues/12) independently of
Dash. All source gates still apply. No alternative provider was selected.

Cam prioritized a usable build system in
[#22](https://github.com/gonz0w/Aether-origins/issues/22). Before spending
more effort on a held source, name the selected base role or concrete build
that needs it. Retire unneeded candidates with unresolved gates from the
active catalog and preserve their evidence. Missing dependency information
alone cannot establish that a package is unused. A required source still
needs the same checks and owner decision.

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

On 2026-12-21 Cam approved 1 GiB (1,073,741,824 bytes inclusive) per original
archive in private storage and package records (#31), replacing the 80 MiB
limit of 2026-12-13 (OR-04-B05-02). Collection of needed base sources resumes
with deferred authenticity. In [#45](https://github.com/gonz0w/Aether-origins/issues/45)
Cam approved the same inclusive ceiling per signed target in the offline
TUF profile. Metadata, admission and extraction retain separate rules. See [local store](docs/contracts/LOCAL-STORE.md).

## Offline verifier selection

Cam selected Python-TUF 7.0.0 for the offline host reference in
[#56](https://github.com/gonz0w/Aether-origins/issues/56). Require
consistent snapshots, no delegations or automatic retries, at most seven
metadata requests including four root probes and 6 MiB reserved in total.
Limit timestamp to 16 KiB, other roles to 1 MiB each and one payload to
1 GiB. See the [profile](docs/contracts/TUF-TOP-LEVEL-PROFILE.md).
Native verifier selection and pkg-mgr limits remain separate decisions.

## Offline trust policy

Cam selected the first Origins profile in [#55](https://github.com/gonz0w/Aether-origins/issues/55)
under #13. Defer trust advances until independently recorded, including
by offline media. Require two of three independent recovery custodians
separate from publication for signed checkpoints. New trust decisions and
signed repairs require independently protected TPM 2.0, trusted boot and
authenticated time with bounded uncertainty. Otherwise inspect only.
See [recovery](docs/contracts/ROLLBACK-RECOVERY.md). This sets Origins
requirements without enrolling authorities or changing pkg-mgr.

## Artifact retention

Follow the adopted [artifact lifecycle](.agent-temper/docs/reference/artifact-lifecycle.md).
Before substantial generated output, record the location, storage limit, owner
and retention trigger in the owning work item. Keep required receipts and unique
inputs separate from temporary output. Preserve release and recovery assets,
active work and applicable holds under existing local authority.

## Test log retention

`sh tests/check.sh` captures the offline suite. Extended and optional trust
experiments retain their separate execution and evidence controls.
Cam authorizes retirement only for logs created by this runner. The
[limits](retention.toml) apply to the private POSIX store under
`$HOME/.temper-test-logs-v1/aether-origins/` across linked checkouts. Reserve
64 MiB per run, cap project logs at 512 MiB and leave 1 GiB free, in
addition to existing checks. Estimates cannot reserve concurrent capacity.
On overflow keep forwarding both streams, mark the private capture truncated
and block a successful result. An existing failed status survives. Signal
the complete process group when supervising an interrupted command.

Each suite groups host OS and architecture separately. Count the last three
completed passes or failures. Keep compact reports, failed logs and interrupted
logs. Interruptions do not advance the count. Before removing older unheld
logs, verify a fresh matching plan and the exact file identities and digests.
Never include earlier output, Git, active work, dependencies, media or caches.

Inspect a group's private directory with
`python3 -B tools/retention.py inspect "$GROUP"`. Use the helper's
`set_hold` function with the cycle ID and reason before the next check for
other holds. Only the authorized owner may release a hold. Stop on refusal,
partial writes or unexpected files. Preserve remaining evidence for recovery.
Use `python3 -B tools/test_run_retained.py` for disposable runner tests.
The retention and storage helpers derive from the pinned Temper source under
its [BSD-3-Clause license](.agent-temper/LICENSE). No package install is needed.
