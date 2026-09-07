# OR-02 validation plan

2026-09-06. Documentation-only contract proposal. No parser/runtime behavior changes,
new dependencies or sibling mutations are selected. Author review is not independent
review. Run `sh tests/check.sh` with existing Python, POSIX shell and ShellCheck,
within the documented five-minute budget. Missing tools fail. Retain raw output,
exit status, exact dirty input hashes and tool/environment identities for every run.
No unrelated native/build tests are applicable to this documentation-only change.

Documentation oracle: required local links/inventory and immutable pins pass the
existing checker; prose distinguishes requirements from implementation, ownership
proposal from acceptance, and byte identity from signer authority. Manual author
review checks field closure, bounds, failure effects and milestone routing. A passing
checker cannot validate those semantic claims or approve these contracts.

## Selected future implementation cases (not run)

| Boundary | Positive oracle | Negative oracle and forbidden effects |
| --- | --- | --- |
| Records | Canonical bounded record yields exact fields/digest without executing code | Duplicate/unknown keys, alternative encoding, bad types, path escape and each bound+1 reject specifically; no hooks, fetch or state writes |
| Closure | One pinned acyclic closure resolves identical bytes offline | Missing/conflicting nodes, cycle, unsupported feature/profile, missing SDK closure and budget exhaustion reject; no solver fallback |
| Object store (OR-03) | Put/get preserves exact bytes; identical put is idempotent | Wrong size/digest, symlink/special file, changed existing bytes, full storage and interrupted/concurrent write preserve prior objects and never expose partial admission |
| Fresh trust (OR-05) | Real authorized signatures plus valid time/closure produce eligibility for exact policy | Unauthorized signer, low threshold, missing verifier, rollback, freeze, mixed snapshots, expiry and unknown time reject by named reason; accepted floors never decrease |
| Recovery (OR-05) | Authorized rotation and restart preserve version/time floors | Interrupted state write or stale backup cannot reset history or claim durability; ambiguity blocks eligibility |
| Handoff (OR-04) | Owner-selected candidate consumes exact private-cache bytes | Changed bytes/policy after validation, unsupported target and helper exit-zero/tool-unavailable cannot authorize execution |
| Overlay (OR-07) | Explicit pinned replacement matches expected base and reviewed closure | Stale base, undeclared transitive/helper/SDK replacement, conflicting provider and weakened global policy reject without changing selection |

For runtime work, refine these into fixtures with independent expected observations
before implementation; test exact maximum and maximum+1, not only generic malformed
inputs. Separate semantic failure from timeout/infra-error; preserve all attempts.
No planned case in this table is current runtime evidence.
