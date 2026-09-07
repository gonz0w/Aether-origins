# Draft validation — 2026-09-05

Scope: standards records and synthetic policy decisions only. No product tests,
sibling CI, actual release approvals or consumer adoption were executed.

## Checks

The reference suite exercises 70 policy/parser/CLI cases against a synthetic plan
with ten gates and twenty illustrative observations. It covers:

- Complete synthetic evidence and an explicitly scoped noncritical exception.
- Missing cases, zero attempts, skipped/unrun/failed/unknown/infrastructure outcomes.
- Required target layers, native semantic rejection, candidate identity supplied
  independently of the report, plan/target/profile mismatch and evidence age.
- Cleanup, retained evidence, retry history and exact independent oracle matching.
- Critical exception rejection, expiry, unnecessary and malformed exceptions.
- Duplicate/unknown fields and cases, malformed dates/digests, nonstandard JSON,
  bounded record input and the documented CLI exit contracts.

The pending plan starter passes structural validation but is not an accepted plan.
All evidence-complete results explicitly retain publication_authorized false.
The complete repository checker also passed in an isolated temporary copy with no
sibling repositories. Existing release checksums and Hearth contrast checks passed.
The existing documentation checker reported its optional Mermaid renderer NOT RUN
on the normal PATH; its checked-in preview integrity checks passed.
The repository runner includes this suite alongside existing immutable-release,
contrast, example and local-file-link checks. Local links do not verify external
sources, Markdown anchors or sibling state.

## Remaining work

Affected owners must review the scope, test selection, native gates and exceptions.
Aether-dist ownership, actual inventories, workloads/budgets, runners, independent
reviews and the full release-set index remain pending. The record evaluator cannot
verify log bytes from a digest alone, authenticate reviewers, query findings or
prove that a plan includes every relevant case. These remain release-owner duties.

Published release bytes, manifests and consumer pins remain unchanged. No new release
family is registered or distributed by this draft.
