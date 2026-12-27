# Package choice checks

SPDX-License-Identifier: BSD-2-Clause.

On 2026-12-15 the [host checks](../../../tests/test_choices.py) exercised
the five drafts with ambient overrides set. The default patch lists stayed
empty. Both manual choices reached the existing synthetic stage fixtures
for dash and Make. Required notices remained. The suite checks explicit
overrides, pin drift, missing, malformed, duplicate and reordered entries,
links, size limits and no implicit combination. A separate pin is required
even when the series uses the same bytes as a named correction.

## Patch comparison

The [offline comparison](compare.py.txt) reads the selections and reuses
the [Make reference](../make-bootstrap/RESULTS.md#header-decision) and
[Toybox receipt](../dev-stage/review/compare.json). It copies only the
three pinned upstream files into disposable trees. The two Make choices
produce different selection digests and the same corrected build.sh bytes.
The Toybox selection produces both expected files. All three invocations
of the pinned host patch tool used -p1 -F 0 -f and reported no offsets or
fuzz. Original files retained their recorded digests. See the
[before and after hashes](compare.json).

Repeat with the exact retained source paths and tool from the comparison
script. From the checkout root, run the following in a private workspace.

```sh
umask 077
mkdir -p work/origins-choices
python3 -B docs/evidence/choices/compare.py.txt > work/origins-choices/replay.json &&
    cmp docs/evidence/choices/compare.json work/origins-choices/replay.json
```

This separate comparison accepts no user inputs and runs no upstream
code. Failed private roots stay available for inspection. The ordinary
suite needs neither the retained source copies nor patch. No consumer,
build, cache, license, native execution or installation acceptance follows.
