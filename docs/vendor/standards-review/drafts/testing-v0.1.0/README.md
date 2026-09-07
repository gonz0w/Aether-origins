# Testing and Quality v0.1.0 — unreleased review draft

Status: maintainer-approved on 2026-09-05; unreleased. The maintainer approved
all current drafts in this task. See the [approval record](../../docs/APPROVALS.md)
for the exact content inventory and scope. Implementation evidence, independent
verification, release assembly and consumer adoption remain separate obligations.
Original work is BSD-2-Clause under the [licensing policy](../../docs/LICENSING.md).

| Document | Scope |
| --- | --- |
| [Development testing](DEVELOPMENT.md) | Change risk, local/merge/scheduled/candidate checks |
| [Test families and coverage](COVERAGE.md) | Required techniques, subsystem inventory and target claims |
| [Harness and evidence](EVIDENCE.md) | Oracles, isolation, reproducibility, failures and exceptions |
| [Aether-dist release gates](AETHER-DIST.md) | Exact assembled candidate, ten gates and publication decision |
| [Records and templates](templates/README.md) | Test plan, results, exceptions and review outlines |
| [Owner handoffs](HANDOFF.md) | Adoption work to perform in each owning repository's task |
| [Synthetic examples](examples/README.md) | Offline gate evaluator and counterexamples |
| [Validation](VALIDATION.md) | Demonstrated checks and remaining work |
| [Sources](SOURCES.md) | Existing contracts and informative external references |

MUST is a requirement of this approved profile; SHOULD permits a documented scoped exception;
MAY is optional. A test plan states applicability and risk before selecting tests.
This profile extends [Foundations evidence](../../foundations/v0.1.0/EVIDENCE.md)
and the [Distribution release policy](../../distribution/v0.1.0/RELEASE.md).
It does not change published bytes, existing exit contracts, smoke markers,
cryptographic formats, domain-owned ABIs or consumer pins. Current licensing is
recorded outside the immutable release in the shared licensing policy.

Aether-dist denotes the proposed distribution assembly/release owner in this draft.
Its current implementation, repository layout and CI were not inspected. Formal
ownership and adoption remain pending; no task is created or messaged by this work.

Run from this repository root:

```sh
python3 tools/check.py
python3 drafts/testing-v0.1.0/conformance/check.py
```

These checks run offline without sibling checkouts. Python is optional reference
tooling, not a prescribed runtime language. The checker evaluates synthetic evidence
records; it cannot authenticate evidence, establish completeness of the real test
inventory or authorize publication. A reviewed complete standards release, immutable
manifest and explicit owner-task adoption are still required.
