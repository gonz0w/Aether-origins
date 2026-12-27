# Compare two fictional releases

SPDX-License-Identifier: BSD-2-Clause

[Issue 9](https://github.com/gonz0w/Aether-origins/issues/9) exercises a
review recommendation with inert evidence. No live policy, default waiting
period, exception, package selection, approval or change to a pin follows.

Use the [coverage fixture](SOURCE-COVERAGE.md) and add a separately
pinned `versions.json` in the same private directory. Run from the checkout.

```sh
python3 -B tools/version_review.py "$directory" "$versions_sha256" "$as_of"
```

The [tests](../../tests/test_version_review.py) show the exact inputs.
Use the same ASCII JSON, physical paths, tokens, hash and time rules as the
coverage fixture. Limit versions.json to 16 KiB. Reject unexpected fields,
duplicate keys and invalid types. All of these fields are required.

- `schema` is `origins-versions-fixture-v1`. `review_sha256` pins review.json.
  `authority` is the expected fictional owner token. `wait_seconds` is
  1 through 31536000. `urgent` is a boolean that only sets review priority.
- `pinned` and `candidate` each name an `input` in the coverage exercise,
  a `branch` token, `authority` token, `observed_sha256`, `first_seen`,
  and `supported_until` (exclusive). `stable`, `vanilla` and `provenance`
  are boolean observations. `sequence` is a reviewed positive integer up
  to 9999999999 within a branch, independent of the opaque version label.
  A re-observation of the same version must use the same input ID. A new
  digest for that version holds the comparison.
- Each side also lists `dependencies` as up to 32 distinct coverage input
  IDs and `closure_reviewed` as a boolean. These lists represent the full
  reviewed fictional closure, including build inputs. Missing evidence is
  never an empty dependency list. All inputs in the review must be accounted
  for. Scope, package name, ecosystem and consumers must agree across both
  selections. Use a separate review for branch changes.

The `origins-version-review-v1` report retains the full inputs, dated
coverage, dependency differences and reasons on each side. It always
holds authorization. Read the separate recommendation as follows.

- Propose a newer supported vanilla release in the same line for human
  review only if its evidence and dependencies qualify. An affected pin
  can be replaced by a reviewed proposal. Never recommend an affected
  release as a fallback.
- Retain a qualified pin when the alternative is premature, on another
  branch, older, unstable, unsupported or affected. Retain means leave the
  reviewed pin in place. It does not install, roll back or command a client.
- Hold both sides for an integrity or authority conflict, missing or stale
  coverage, inconsistent ordering or incomplete closure. Otherwise hold if
  neither side qualifies. Urgency never skips a hold or the observation
  period. Emergency policy requires a separate owner decision.

Exit 0 means a retain or propose report, 2 a hold or invalid evidence,
1 an I/O failure, 64 invalid usage and 130 Ctrl-C. On interruption discard
the output. Check the pinned inputs and documented gaps before retrying.
