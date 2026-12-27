# Aether-origins routing policy

Canonical sections extracted from [PROJECT](../../PROJECT.md). Local policy is
bound to the containing source revision; external pins retain their own identities.
Existing owner change authority and all applicable contracts remain in force.
Commands and literal repository paths below keep their original working directory;
only Markdown links were rebased for this file.

## Codex routing selection

Owner decision, 2026-10-24: the requested fleet update in OR-10 selects
[the Codex profile](../../.agent-temper/profiles/codex.md) at immutable source
`c07af93dc99e770bf4f3ec6f30a0536cb2ae14c5`.
This explicitly supersedes only the earlier no-optional-profile selection.
Use the tracker selected in PROJECT.md. Keep verification, review, integration and external
action boundaries. Presence of other bundled profiles does not select them.

| Role | Assignment | Model | Reasoning effort |
| --- | --- | --- | --- |
| `temper_workflow` | Bounded read-only inspection and evidence summaries | `gpt-6-luna` | `medium` |
| `temper_product` | Product documentation, visual inspection, bounded browser tasks and small specified UI fixes | `gpt-6.1-terra` | `medium` |
| `temper_implementer` | Accepted implementation, tests and ordinary debugging | `gpt-6.1-sol` | `high` |
| `temper_analyst` | Ambiguity, architecture and difficult failures or separate review | `gpt-6-astra` | `high` |
| `temper_reviewer` | Separate examination of the final change and evidence | `gpt-6.1-sol` | `high` |

The local files in [.codex/agents](../../.codex/agents/temper_workflow.toml) set both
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
