# Compare evidence from two offline builds

SPDX-License-Identifier: BSD-2-Clause

[Issue 12](https://github.com/gonz0w/Aether-origins/issues/12) prepares a
single batch with one selection and two independent runs. Origins reviews
evidence. pkg-mgr owns execution and isolation. The
[offline agreement](DECISION-DRAFT.md) covers the fictional example only.

## Run the rehearsal

From the checkout run `python3 -B tests/test_build_evidence.py`.
The [cases](../../tests/test_build_evidence.py) create two disposable
directories of inert bytes. They exercise the
[comparison](../../tests/build_evidence.py) without invoking a recipe,
compiler, package manager or network service.

1. Start with the same reviewed selection used for withdrawal. Recheck
   the fictional decision, its dates and evidence, the pinned mapping
   and all 12 referenced objects before planning and again at comparison.
   Keep the local policy and review outside the worker input set.
2. Pin the plan separately from both receipts. It contains the release,
   selection, review, target, SDK, recipe, exact input digests, effective
   options and ordered patches. The fixed example keeps manuals, uses
   `-O2` and has no patches. Never derive expected choices by voting
   between workers.
3. Compare each worker's copy of the inputs with the plan. Require the
   exact filenames and SHA-256 digests, including the dependency source
   and compiler. Separately check the declared observations and execution
   result. Missing isolation evidence, network access or attempted fetches,
   credentials, elevated execution, shared caches or failure block a match.
4. Check the two declared outputs, `fixture-tool` and `manual`, against
   the files and the pinned receipts. Require private, stable directories
   and single-link regular files of 1 through 4,096 bytes. A missing or
   unexpected file blocks comparison even if both workers agree.
5. Preserve the plan, receipt pins, original receipts, measured output
   sizes and digests, gaps and per-file differences. Each differing pair
   lists alpha first and bravo second. A mismatch requires investigation.
   Keep the original evidence and start a new reviewed attempt after a
   correction. Never silently select one output or normalize away a difference.

The plan's example software bill of materials (SBOM) distinguishes the
selected tool, its target library and the build-only compiler by digest.
The two source entries retain versions and declared licenses. The simulated
compiler has only a name and digest. These are in-memory examples with
synthetic claims about observed use, worker identities and isolation.
No actual build, audited SDK, authenticated receipt or standardized SBOM
is produced. Every comparison reports `decision=hold`, even on a match.

## Plan the first real batch

Stop before execution unless all of these conditions are met.

- Cam selects and authorizes one exact, admitted source and target.
  The [Dash case](https://github.com/gonz0w/Aether-origins/issues/15) is
  parked. Another qualifying source can proceed independently. The
  [zlib review](../evidence/zlib-review/RESULTS.md) is parked. The
  [Python and LLVM screen](../evidence/build-source/RESULTS.md) found
  no qualifying independent pair of signed revision mappings. The
  [CPython derivation](../evidence/cpython-reconstruction/RESULTS.md)
  resolves the expanded tar comparison only. The [attestation search](../evidence/cpython-attestations/RESULTS.md)
  found no qualifying independent revision statement.
  The [bin-writer comparison](../evidence/zlib-followup/RESULTS.md#batch-boundary)
  records the different archive pins in the catalog and guest. The
  development installation cannot count as a worker for this batch.
  Verify the [admission route](SOURCE-CONFIDENCE.md),
  authority of each relied-on signer, source revision,
  license, dated coverage, exclusions, review expiry and withdrawal
  history. The catalog's deferred sources cannot be used.
- Userland confirms the package and provider mapping. pkg-mgr confirms
  the execution contract, complete offline dependency and bootstrap
  closure, SDK and tool audit, target profile and resource limits. Pin
  recipes, helpers, every ordered patch, options, environment, build
  commands, expected output paths and metadata before either run.
- Record the authorized executor, two fresh workers, independent evidence
  collection, time and storage budgets and retention rules. Verify
  isolation outside the build process. Deny external network, credentials,
  elevated privileges, host fallback and shared writable inputs or caches.
  Prove an undeclared access is denied before using a real source.

For each run retain the worker image and tools, input and output manifests,
start and finish times, exit status, isolation observations and logs.
Compare actual use with the reviewed graph. Record versions, licenses,
digests and dependency relationships for tools, generators, test inputs
and shipped components including static libraries. Record the exact flags,
locale, time settings, paths and cache policy. Compare all output bytes,
paths, file types, modes and other required metadata across workers.
Preserve each run's evidence independently of the output it describes.

Stop on the first unexpected result. Trace discrepancies to the affected
inputs and consumers using the [withdrawal procedure](WITHDRAWAL.md).
Recheck current policy and eligibility before any separate publication
decision. Identical output alone cannot establish that a source is safe.
