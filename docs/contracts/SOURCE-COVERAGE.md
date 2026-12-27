# Source coverage and consumers

SPDX-License-Identifier: BSD-2-Clause

[Issue 8](https://github.com/gonz0w/Aether-origins/issues/8) separates a
private catalog index from a fictional review exercise. Both are read-only
host reports and always return a hold decision. Neither loads vulnerability
databases, executes recipes, fetches data or authorizes a package.

## Trace a pinned input

Run `python3 -B tools/source_coverage.py` in a stable checkout. Keep the
`origins-consumers-v1` JSON private. Use the same
[snapshot checks](../DEVELOPMENT.md#offline-source-inventory) as the inventory.
The report retains the catalog, receipt and index digests. An input with
no reviewed evidence remains unresolved. No advisory checks have run.

- Look up a base package by exact namespace, name and version in `sources`.
  `archives` groups original SHA-256 digests across package names. For
  example, the same Toybox archive feeds three distinct candidates. This
  relationship alone cannot transfer an exclusion between recipes.
  The `build-library` role marks [system library candidates](../../packages/inputs/README.md#system-library-options).
  It records a possible use without selecting a provider or establishing
  which version a build links. The `administration-input` role groups
  [optional libraries, tools and data](../../packages/HEADLESS-CATALOG.md#administration-inputs)
  including the [network candidates](../../packages/HEADLESS-CATALOG.md#network-administration)
  and the [storage source](../../packages/HEADLESS-CATALOG.md#storage-administration).
  It creates no consumer edge and enables no feature or service.
- Look up `crates` and `modules` by case-sensitive name and exact version.
  Keep each lock label and direct or indirect requirement. `consumers`
  resolves labels to full source IDs, including multiple Rust locks for
  the same source. Keep every Go .info, .mod and .zip identity. Only
  `checksum_history` contains the additional go.sum entries. They document
  observations and never create build dependencies.
- `grammars` keeps each repository, revision, download location, archive
  hash, grammar name and subdirectory. The selected names exclude the
  upstream default exceptions. All names remain available for review.
- `toolchains` lists possible shared tool users by manifest family. It
  cannot prove the actual compiler, build profile or use of an input.
  The cataloged Rust candidate differs from the requested Helix toolchain.
  Keep the [LLVM build inputs](../../packages/LLVM.md), including its
  optional third-party archive, separate from the [Rust LLVM fork](../../packages/inputs/README.md#compiler-bootstrap-sources).
  In `embedded`, follow the fork's `record` to its original archive in
  `sources`. Its revision comes from the Rust Git candidate. The observation
  date for the four earlier indexes does not date subsequent source additions.
  Native build edges, additional vendored contents, bootstrap tools and
  target-specific selection remain unknown. An absent edge never proves
  that an input is unused.

## Exercise a dated review

Use the [synthetic snapshots](ADVISORY-SNAPSHOTS.md) with a separately
pinned `review.json`. This exercise uses only fictional identities. It
does not read the real index. See the [worked cases](../../tests/test_source_coverage.py).

```sh
python3 -B tools/source_coverage.py fixture "$directory" "$review_sha256" "$as_of"
```

Use the same path, time, hash and JSON rules as the snapshot fixture.
The review is at most 64 KiB with exactly `schema` equal to
`origins-coverage-fixture-v1`, `manifest_sha256`, `aliases`, `inputs`,
`observations` and `exclusions`. Each collection is an object of up to
128 token keys. Require at least one input. A token matches the existing
lowercase name grammar of 1 through 64 characters. All fields are required.

- Aliases map alternate notice IDs directly to one canonical ID.
  Chains, cycles and self references reject. Multiple reports retain
  provider, original ID and status under the canonical ID.
- Each input has a fictional `name` starting with fixture-, `ecosystem`
  (native, rust, go or git), `version` (token or full 40-digit lowercase
  hex revision for Git, or unknown), `sha256`, `scope` (variant token)
  and `consumers` (1 through 32 distinct tokens). A missing revision
  cannot support a negative result. Repeat entries with the same name,
  ecosystem, version and scope reject, even under different IDs.
- Each observation maps one input ID to an explicit reviewed outcome for
  every canonical notice, using affected, outside or unknown. The reviewer
  records exact version boundaries individually. No ordering is inferred
  for opaque versions or commits. Missing rows or notice decisions stay
  unresolved. Keep orphan rows, unseen notices and unused aliases visible.
- Each exclusion names an `input`, canonical `notice`, exact `sha256`,
  `scope`, `reviewer` token, `expires` and `evidence_sha256`. Also require
  `subject_sha256` over the full input object, including consumers, using
  sorted compact ASCII JSON and one final LF. The review
  pin binds identities, consumer set, manifest and decisions together.
  Evidence is a separately supplied, nonempty, pinned, inert file named
  EXCLUSION_ID.txt of at most 4096 bytes. Do not reuse it beyond expiry
  or after drift. Never dismiss an active malicious-package notice.
  Synthetic reviewer names exercise the record shape only.

The `origins-coverage-report-v1` output retains the pinned review, dated
provider evidence, grouped reports, per-input status and every gap.
Missing coverage, conflicting or withdrawn evidence precludes negative
conclusions. Keep positive reports visible even when other evidence is
incomplete. A supported exclusion is confined to its reviewed variant.
No known match means every observed notice was explicitly assessed outside
the selected identity with complete fixture evidence. It cannot establish
safety. Status never authorizes a build, update, trust change or publication.

Exit 0 indicates a completed index or a consistent fixture report. Exit 2
indicates blocked evidence or invalid inputs. An incomplete review may
produce a diagnostic report. A malformed review or manifest produces none.
Exit 1 indicates an I/O failure, 64 invalid arguments and 130 Ctrl-C.
Discard interrupted output and investigate conflicting inputs against the
retained pins before retrying.
