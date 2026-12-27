# Offline advisory snapshots

SPDX-License-Identifier: BSD-2-Clause

[Issue 7](https://github.com/gonz0w/Aether-origins/issues/7) exercises the
evidence needed before package matching. This local fixture reads only
synthetic summaries. It cannot answer whether a package is affected,
authorize a provider or approve a source. It sends no inventory anywhere.

## Proposed evidence by ecosystem

Every row requires upstream notices plus a distinct malicious-package
review. An unavailable or unsupported source leaves an explicit gap.
These are review inputs, not assertions that a provider covers every project.

| Inputs | Additional evidence to require |
| --- | --- |
| Native sources and tools | [Distribution tracking](https://security-tracker.debian.org/tracker/) and OSV where mapped. Review distro-specific patches and upstream branches separately. |
| Rust registry and build dependencies | [RustSec](https://rustsec.org/) and OSV. RustSec exports to OSV, so repeated reports are one observation. |
| Go modules and toolchain | [Go vulnerability database](https://go.dev/doc/security/vuln/database) and OSV. Use the published database interface. Preserve the toolchain as a separate input. |
| Git revisions and grammars | Upstream revision history and supported OSV records. Commit coverage remains unresolved until checked independently. |

Track [OpenSSF malicious-package reports](https://github.com/ossf/malicious-packages)
separately from vulnerability notices. Preserve withdrawals and their prior
evidence. Follow the [OSV schema](https://ossf.github.io/osv-schema/) when
evaluating record adapters. A withdrawal triggers review of any past
decision. It cannot erase conflicting evidence from another publisher.

## Tool and hosting decision

Keep the initial exercise on the existing Python host tools. Evaluate
[OSV-Scanner offline mode](https://google.github.io/osv-scanner/usage/offline-mode/)
first for supported registries. Its offline database cannot establish
commit-level coverage. Database-only offline settings can leave other
network features available. Require network isolation for analysis and
test it before real use. A service or model adds no coverage to these
checks.

Before adoption, review tool source, release provenance, license,
transitive dependencies, reproducible offline bootstrap, update and
removal paths. Test imported data against retained upstream examples
and rejected or omitted records. A separate mirror can fetch approved
whole snapshots on a provider schedule without knowing which packages
are installed. Keep the original bytes, verification evidence and
conversion logs. Never let the mirror set approval policy, refresh a
producer timestamp or send the private inventory to a query endpoint.
Cam retains provider selection, acceptable ages, trusted time and
authenticity decisions. No scanner or daemon is installed here.

## Exercise the fixture

Use a stable private directory and a separately supplied manifest hash.
See the [test inputs](../../tests/test_advisory_snapshots.py) for examples.

```sh
python3 -B tools/advisory_snapshots.py "$directory" "$manifest_sha256" "$as_of"
```

Use physical absolute paths with the [store's](LOCAL-STORE.md) no-link
constraints. Each input is an ASCII JSON object. Reject duplicate or extra
keys, invalid types or fields and empty files. All times are integer Unix
seconds from 1 through 9999999999. AS_OF is simulated local time.

- `manifest.json` (16 KiB) contains `schema` equal to
  `origins-feed-set-fixture-v1` and `providers`. Exactly six entries are
  required, named upstream, distribution, osv, rustsec, go and malicious.
  Each names `sha256`, `retrieved`, `previous_published`,
  `previous_sha256` and `max_age` in seconds (1 through 604800). Digests
  are lowercase SHA-256. Prior watermarks are externally supplied fixture
  history. A digest change at the same publication time is a conflict.
- Each PROVIDER.json (64 KiB) contains `provider`, `published`, `expires`,
  `coverage`, `complete` and `notices`. Coverage is a unique list from
  native, rust, go and git. Require native for distribution, rust for rustsec,
  go for go and all four for each remaining provider. A missing scope
  blocks review even when the boolean completeness flag is true.
- Notices map up to 256 synthetic stable identifiers to active or withdrawn.
  Use lowercase tokens of up to 64 characters. Keep statuses by provider,
  including disagreements. No live OSV parser, alias normalization, target
  matching or severity decision occurs here.

The `origins-feed-report-v1` JSON on stdout binds the manifest digest,
assessment time, each expected digest, prior watermark and retrieval time,
and every validated snapshot. Status is always hold. Gap reasons include
missing, changed or invalid files, provider mismatch, incomplete coverage,
future or disordered times, expiry, stale publication, rollback, conflicting
watermarks or status, and withdrawals. Expiry and maximum age are exclusive.
A successful download of an old snapshot never resets age. Investigate
each gap, preserve the original evidence and retry only with reviewed inputs.

Exit 0 means the synthetic evidence set was internally consistent. Exit 2
means blocked. A blocked provider produces a diagnostic report, while an
invalid manifest prevents any report. Exit 1 indicates an operational error,
64 invalid usage and 130 Ctrl-C. Discard partial output. Never infer a clean
package or actionable approval from a successful command.
