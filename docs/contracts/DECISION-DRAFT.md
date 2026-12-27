# Human review of one exact selection

SPDX-License-Identifier: BSD-2-Clause

Local discussion draft for [issue 10](https://github.com/gonz0w/Aether-origins/issues/10).
This exercise answers one question. Would a previously reviewed selection
still match the evidence in front of the reviewer? Every result stays on
hold, including an exact match. There is no signing format, new client
input, production policy or admission path.

## What the reviewer sees

Start with the [version comparison](VERSION-REVIEW.md). Show the package,
old and proposed version, source digests, authority, branch, first observation,
support period, dependencies added and removed, and every dated provider
result. Expand the candidate's entire reviewed closure with each consumer,
scope and status. Display notice dispositions, including the exact evidence,
reviewer and deadline for any [supported exclusions](SOURCE-COVERAGE.md).
Never collapse an unknown, a history-only observation or an exclusion into a
claim of safety. Include the reason for the proposed change.

Bind the following together in the retained review. Keep original bytes
available to the reviewer alongside their hashes.

| Part | Required binding |
| --- | --- |
| Selection | Enrolled repository, namespace and name, exact release and source record, base provider mapping, build/host/target, SDK and bootstrap inputs |
| Source and evidence | Verified upstream identity, exact source, complete role-aware dependency graph, provenance, license, dated review, feed manifest and exclusions |
| Build | Recipe with helpers, effective profile and flags, requested overrides, compiler options and an explicit ordered list of patch identities and provenance |
| Decision | Policy revision, named authorized human, disposition and rationale, issue and expiry times, selection generation and previous state |

These are proposed review requirements. The [worked examples](../../tests/test_decision_draft.py)
use a single fictional repository, package and profile. They do not
verify the truth, completeness or authorship of these inputs.

## Rehearsal

Run `python3 -B tests/test_decision_draft.py` in the checkout. The tests
construct records in memory. No new external parser or command accepts
decisions. Use the existing fixture JSON identity convention, retaining
array order. The independently supplied prior record digest covers the
entire record including the reviewer, rationale and expiry. A digest alone
cannot establish human authority.

1. Start from the independently retained prior decision and the current
   selection and policy. Require the reviewer's expected identity, an
   affirmative fictional review, a nonempty reason, an active interval
   including issue time and excluding expiry, and the exact next generation
   following the separately supplied previous digest and counter. A missing,
   repeated or skipped predecessor requires reconciliation. No state advances.
2. Require exact selection equality. The pinned versions file commits to the
   candidate, its source and dependency identities and the nested review and
   provider snapshots. Recheck those files at issue time and again at the
   simulated current time. Both comparisons must propose the same candidate.
   Require every additional named evidence object to exist and match its pin.
   Missing, stale or changed inputs require a new review.
3. In this rehearsal only an unchanged vanilla selection with no patches
   can match. Show ordered patch hashes and their separate origin even on
   failure. Swapping patches changes the subject. A user overlay is a
   separate derivation and cannot inherit publisher review. Even a new
   matching record cannot authorize a base replacement, changed provider
   or local overlay. Follow the [overlay requirements](TRUST-OVERLAYS.md).
4. Report only a comparison result and the continuing hold. A match grants
   no build, installation, publication, trust or recovery permission.

The extra objects are small inert stand-ins. The exercise uses one fixed
namespace, original provider and mapping, an empty series by default,
and fictional policy, reviewer and clock inputs. A real review must inspect
the referenced contents, bind role and target semantics, and require
independently authenticated time and persistent anti-replay state. Replaying
the entire fixture including its simulated state proves nothing about rollback.

## Shared example for owner review

The [fixture generator](../../tests/test_decision_draft.py) creates
the existing pkg-mgr OC-H3 host selection without extending its schema.
On 2026-12-17 the public [closure inspector](https://github.com/gonz0w/Aether/blob/7124da4e86374bb7995e7705e88731d1e5467034/pkg-mgr/tests/origins_closure.py)
read these exact bytes. Its result covered 12 referenced objects, 3,350
bytes, two packages, one target dependency and one synthetic SDK.

| File | SHA-256 |
| --- | --- |
| Local selection in mapping.json | `7295be17dc8c57e99a3a57cf9f9e5075fdd4bdc7fdd5d4c0bc8dbf649aa13857` |
| Release in release.json | `7e6ee9b3f6adfc23c971536b6756e8128729226870d99b79c955af2acd298124` |

- **Origins** supplies the fictional source records, options and dated
  evidence. Only the private rehearsal links those records to a proposed
  decision. The published-side example contains no local policy or mapping.
- **Userland** would select the sole root `base/fixture-tool` as
  `fixture-tool` and the exact dependency `base/fixture-library` as
  `fixture-library`. These are fictional names. Preserve the namespace,
  reject missing or colliding names and require a new decision for any
  provider change. A unique mapping alone cannot select a base member.
- **pkg-mgr** checks the pinned selection, release, objects and graph.
  A changed selection under the old pin, colliding or incomplete mappings
  under new pins, and missing recipe, dependency or evidence objects all
  failed inspection. A structurally valid change still needs local consent.
  The separate [choice inspector](https://github.com/gonz0w/Aether/blob/7124da4e86374bb7995e7705e88731d1e5467034/pkg-mgr/docs/ORIGINS-CHOICES.md)
  exercised options and ordered overlays on its own fixtures. Neither
  inspector reads a human decision or enforces its lifetime.
- **Aether-standards** retains shared contract authority. This example
  preserves Foundations v0.1.0 O-01. pkg-mgr retains recipe, identity,
  installation and trust policy ownership. Userland chooses base membership.
  The broader publisher split in OR-02 remains a proposal.

To repeat the byte check, use a private temporary directory and call
`consumer_example(root)` from the linked test with a resolved Python Path.
Pass the resulting objects directory, mapping.json and the selection
digest above to the pinned inspector as its three arguments. Expect
`declared-closure-only`, with eligibility and base admission unevaluated.
The ordinary Origins tests check the pinned fixture offline without needing
a sibling checkout. Rerun both sides before changing the example.

The rehearsal compares local evidence copies. The consumer separately
traverses the object directory. Neither establishes that a live client
rechecked the same release, supported the SDK, verified time or durably
rejected a replay. A real shared contract would need those witnesses.

## Agreement for offline rehearsals

On 2026-12-17 Cam approved this exact example for pkg-mgr, userland
and Aether-standards. See [the component dispositions](https://github.com/gonz0w/Aether/issues/375#issuecomment-7822469225)
and ADP-07 at standards revision `25bc8b1bd92541a20606e3d7e3b6a50c717a6207`.
The inspector and userland references remained unchanged through Aether
`7ebb9e5fd9333af0c98446384e94219d8df786c5`.

Origins can use the pinned example above to rehearse withdrawal and
recovery. Userland retains the explicit mapping for each package and
dependency. pkg-mgr retains independent policy, trusted time, replay
protection and installation authority. The decision stays on hold.
No base replacement, shared format, live approval or pin change follows.

## Before a live handoff

Extend the [OR-02 review packet](OR-02-REVIEW.md) with these questions.
The pkg-mgr OC-H3 experiment describes a declared selection, release,
profile, SDK and synthetic evidence. Its evidence object cannot convey
human authority or fresh eligibility. Leave those formats unchanged.

- Can pkg-mgr bind the complete proposed selection and its scoped decision
  to one authenticated release, enforce separate policy and durable state,
  and reject an old decision after a selection or policy change? Demonstrate
  the same positive and negative cases against agreed bytes.
- Can userland bind the exact namespace, provider, target and mapping
  without allowing an overlay to replace a base or toolchain member?
- Will Aether-standards accept the ownership split and versioned evidence
  handoff? Record owner dispositions and exact reviewed revisions before
  defining a shared interface. Cam retains thresholds, signer custody,
  timing and exception policy. The offline agreement does not resolve these live questions.
