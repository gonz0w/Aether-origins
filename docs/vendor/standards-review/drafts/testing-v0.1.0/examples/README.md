# Synthetic gate examples

These records describe invented observations. No Aether VM, hardware, service,
package operation, clean build, security review or release was executed by them.
All reviewer identities and evidence digests are explicitly synthetic. The fixtures
exercise record policy only; their twenty toy cases are not a complete product suite.

- [Plan](synthetic-plan.json): two illustrative oracles per gate, with target layers
  and a synthetic accepted review. The seven-day age is a fixture value, not policy.
- [Complete](synthetic-complete.json): internally consistent synthetic observations.
- [Blocked](synthetic-blocked.json): infrastructure failure cannot count as success.

From the repository root:

```sh
python3 drafts/testing-v0.1.0/conformance/check.py
python3 drafts/testing-v0.1.0/conformance/evaluate.py --plan drafts/testing-v0.1.0/examples/synthetic-plan.json --report drafts/testing-v0.1.0/examples/synthetic-complete.json --candidate-sha256 1111111111111111111111111111111111111111111111111111111111111111 --as-of 2026-09-05
```

The second command prints evidence-complete with publication_authorized false and
exits 0. Substitute synthetic-blocked.json to obtain blocked and exit 1. The date and
all-ones image digest are fixed fictional inputs; use a trusted current date and an
independently verified actual image identity for real candidate evaluation.

The checker includes semantic negatives for omissions, timeouts, retries, wrong image
or plan, wrong execution layer, oracle mismatch, cleanup failure, stale evidence,
unsafe exceptions and malformed records. It performs no network or sibling access.
