# Aether-origins project policy

This is the policy for work on Aether-origins. Read the selected work item in
[ROADMAP](.planning/ROADMAP.md) before implementation. Product scope remains in
[project intent](.planning/PROJECT.md) and [architecture](docs/ARCHITECTURE.md).

## Adopted method and settled choices

Adopt the [Agent Temper method](.agent-temper/METHOD.md) at revision
`4e6804a2c10be6e9ffc9fd057a7d109dcc167504`. The nine upstream files retain their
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

Follow [development](docs/DEVELOPMENT.md) and [testing](docs/TESTING.md).
Before behavior changes record the oracle, forbidden outcomes, affected
consumers and meaningful positive/negative cases. Prefer test-first changes;
reproduce defects before repair or record the unavailable reproduction and
the alternative evidence. Prose changes use source, policy, link, navigation
and applicable example/manual checks; do not invent a behavior red run.

The ordinary gate is `sh tests/check.sh` from the checkout root. It includes
coverage checks, pinned reference checks and owned host/synthetic fixtures.
Run affected TUF, extended-storage or manual gates only when their inputs or
contracts change, as specified in the existing guides. Missing required tools,
zero cases and unexplained required failures are not passes. Keep the scoped
host/interpreter, optional experiment and unqualified native/platform distinctions.

For method adoption or updates, verify the exact manifest membership, compare
upstream bytes with the selected revision, and run from `.agent-temper`:

```sh
shasum -a 256 -c SHA256SUMS
```

Check local links and walk one finite item through acceptance, verification,
separate review and integration. Do not run profile examples merely because
they are present. A checksum establishes identity, not independent assurance.

Retain executed source identities, tool/environment details, commands, logs and
failed attempts. Existing source revisions and evidence remain resolvable;
never refresh an old receipt to new bytes. Preserve `docs/vendor`, release locks,
review snapshots, approval receipts, package pins and historical evidence.
Update [the documentation inventory](docs/development-inventory.json) for affected
surfaces without promoting draft reviews to verified. Markdown, mdoc and Hearth
remain the local documentation/presentation choices. Keep the existing three
simplicity questions in [CONTRIBUTING](CONTRIBUTING.md); no new review framework.

Original work retains [BSD-2-Clause](LICENSE). Preserve upstream/package terms
and the method's BSD-3-Clause notice. New dependencies need pinned source,
license, bootstrap/offline/security cost and an update/removal path; use the
existing standards process rather than changing immutable releases locally.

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
explicit scope and authority. No remote tracker, PR review, hosted CI or Forgejo
service is configured by this adoption; local hooks are bypassable helpers.
Use [SECURITY.md](SECURITY.md) for reporting limits and keep secrets out of records.

## Codex routing selection

Owner decision, 2026-10-24: the requested fleet update in OR-10 selects
[the Codex profile](.agent-temper/profiles/codex.md) at immutable source
`c07af93dc99e770bf4f3ec6f30a0536cb2ae14c5`.
This explicitly supersedes only the earlier no-optional-profile selection.
Keep the existing local tracker, verification, review, integration and external
action boundaries. Presence of other bundled profiles does not select them.

| Role | Assignment | Model | Reasoning effort |
| --- | --- | --- | --- |
| `temper_workflow` | Bounded read-only inspection and evidence summaries | `gpt-6-luna` | `medium` |
| `temper_product` | Product documentation, visual inspection, bounded browser tasks and small specified UI fixes | `gpt-6.1-terra` | `medium` |
| `temper_implementer` | Accepted implementation, tests and ordinary debugging | `gpt-6.1-sol` | `high` |
| `temper_analyst` | Ambiguity, architecture and difficult failures or separate review | `gpt-6-astra` | `high` |
| `temper_reviewer` | Separate examination of the final change and evidence | `gpt-6.1-sol` | `high` |

The local files in [.codex/agents](.codex/agents/temper_workflow.toml) set both
model and effort. Read all five files with this policy. They are adapted project
configuration outside the immutable bundle; an upstream update cannot replace
them automatically. No primary-chat model, personal defaults, provider, trust,
sandbox, approval, integration or permission setting changes.

The lead assigns finite tasks with the owning work record and discussion,
applicable policy, relevant inputs, acceptance, checks and nonoverlapping edit
boundaries. The lead owns tracker updates, returned-evidence review and integration.
The required separate reviewer must not have authored the implementation.
Complexity or repeated failure returns to the lead for a narrower task or a
separately assigned analyst; it does not authorize automatic model escalation.

At most three subagents may run simultaneously, excluding the primary, within
any lower client or task limit. This selects no extra spending authority.
No recursive helpers, higher effort or model changes without a bounded lead
assignment consistent with this policy. Cam authorizes changes to this standing
role/model/effort, fallback or resource selection through the existing policy
change process. Agents choose suitable tasks within the recorded routes.

If a named role or model is unavailable, report the outcome. The lead may perform
the bounded task on its current model only when that model, permissions and
resource limits satisfy the applicable policy. Otherwise stop dependent work
for the required owner decision. Never silently substitute or claim that the
requested model ran. A supporting runtime that cannot load named files may use
an explicit fresh-agent mapping to the same role/model/effort and full brief;
record requested and observed settings separately before relying on that mapping.

Runtime routing is unverified. Configuration syntax and source checks do not
verify runtime routing. The current
chat cannot prove discovery or model selection in a fresh consumer session.
OR-10 records that limit; use the fallback until a fresh trusted client exposes
actual role and model/effort metadata for each selected route. Record client/version,
source revision, requested/observed settings, outcome and limits in the owning item.
Do not infer support from an agent's self-description. No trust or permissions
change is authorized merely to make routing work.

## Terra product routing update — 2026-10-27

The owner explicitly selected upstream revision
`fcfb819f62d1a1091010db1df8fc5b7560cd1b8a` and the new
`temper_product` role with Terra/medium for accepted product-facing work. This supplements the existing four routes.
The lead may assign its bounded task to `temper_implementer` with Sol/high when
Terra or its needed tools are unavailable, only when that fallback has suitable
available tools and meets the same permissions, acceptance and resource limits.
Record this fallback explicitly; no silent model substitution or tool installation.
Substantial implementation remains with the implementer, ambiguity with the analyst,
and final separate review with a reviewer who did not author the change.

This owner decision supersedes only the previous four-role selection and its
unavailable-role rule for this explicit product fallback. All other fallback,
resource, work-authority, verification, integration and effect-specific gates remain.
Codex CLI requires version 0.159.0 or newer for Terra; desktop/account support must
be checked in the intended client. Runtime discovery/model routing remain unverified
until observed metadata establishes them. The primary chat's model is unchanged.
