# Aether-origins verification policy

Canonical sections extracted from [PROJECT](../../PROJECT.md). Local policy is
bound to the containing source revision; external pins retain their own identities.
Existing owner change authority and all applicable contracts remain in force.
Commands and literal repository paths below keep their original working directory;
only Markdown links were rebased for this file.

## Verification, documentation and preserved inputs

Follow [development](../../docs/DEVELOPMENT.md) and [testing](../../docs/TESTING.md).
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

Retain exact dirty-tree input hashes, executed source identities, tool/environment
details, commands, logs and failed attempts. Existing source revisions and evidence remain resolvable;
never refresh an old receipt to new bytes. Preserve `docs/vendor`, release locks,
review snapshots, approval receipts, package pins and historical evidence.
Update [the documentation inventory](../../docs/development-inventory.json) for affected
surfaces without promoting draft reviews to verified. Markdown, mdoc and Hearth
remain the local documentation/presentation choices. Keep the existing three
simplicity questions in [CONTRIBUTING](../../CONTRIBUTING.md); no new review framework.

Original work retains [BSD-2-Clause](../../LICENSE). Preserve upstream/package terms
and the method's BSD-3-Clause notice. New dependencies need pinned source,
license, bootstrap/offline/security cost and an update/removal path; use the
existing standards process rather than changing immutable releases locally.
