# Traditional Unix releases and the Origins admission rule

2026-12-18 UTC, observed host date only. SPDX-License-Identifier: BSD-2-Clause.

**Recommendation for [#15](https://github.com/gonz0w/Aether-origins/issues/15) · keep the current rule in force.**
Consider a second path for projects that publish release archives separately
from revision history. It would require independently authenticated archive
and revision records plus two independent comparisons. Cam has not adopted
that path. No release qualifies through this document.

## Why the distinction matters

The [current policy](../../contracts/SOURCE-CONFIDENCE.md) expects two
independently authenticated statements that each connect both identifiers.
Keep it for releases that provide those statements. A checksum signature
often covers only the archive. A signed source package may identify the
packager's revision instead of the upstream commit.

[Debian's uscan](https://manpages.debian.org/trixie/devscripts/uscan.1.en.html)
can check upstream archive signatures. [Debian source control fields](https://www.debian.org/doc/debian-policy/ch-controlfields.html)
separately bind source files to checksums. In the [Dash 0.5.13.5 case](../dash-refresh/RESULTS.md)
the creator checksum and Debian source descriptor agreed on the archive.
Neither authenticated its upstream revision. A distribution package revision,
a release tag fetched over HTTPS and a local tree match answer different
questions. Origins can keep those distinctions without adopting another
distribution's package format, verifier or build service.

## Proposed alternative for a named release

**Only consider this route when evidence is split across records.** Never
fall back automatically after a failed signature, authority change, conflict,
retag, withdrawal or unavailable verifier. Apply the same stop conditions,
freshness, scope, time and revocation checks as the current rule.

1. **Authenticate the archive.** Require a verified creator release statement
   over package, version, exact filename, size and strong digest. Also require
   an independently authenticated distribution source record for those same
   original bytes, with a documented independent intake and review. A digest
   copied from upstream, an unsigned manifest or two keys held by one operator
   cannot count twice. A repack needs its own review.
2. **Authenticate the revision separately.** Require a verified release
   tag or equivalent independently anchored statement naming the same project,
   version and exact commit. Check the signing scope for revision history.
   Verify the commit and complete tree, including modes, links, nested inputs
   and omissions. An unsigned Git ref cannot bootstrap this step.
3. **Bind the two through independent comparison.** Require two separately
   accountable reviewers under disjoint control, at least one independent
   of Origins. Each must obtain the originals independently, reconstruct the
   reference, and authenticate a retained report binding both digests, the
   commit, version, release authority, policy, verifier and dated comparison.
   Each accounts for every difference, including reproducing generated files
   or completing a documented independent provenance and content review.
   Archive and tree agreement alone leaves the authority question open.
4. **Check independence across the whole record.** Record who controls the
   signers, acquisition, comparison inputs, tools and execution. The two
   reports necessarily examine the same subject. Reusing another reviewer's
   extracted tree, report, signing service or comparison job gives one
   derivation. Shared release control between creator and distribution,
   linked control between reviewers or missing information stops this path.
   Preserve all contradictory records, including ones outside a proposed pair.
5. **Limit the result.** At most recommend provenance review for this exact
   release. Keep the existing license, support, ownership, closure, advisory,
   withdrawal, selection and [human decision](../../contracts/DECISION-DRAFT.md)
   requirements. An explicitly selected patch needs a separate review and
   derived identity. Build authorization, isolated builds, publication and
   installation remain separate.

This changes who may attest the comparison. Independent reviewers could
supply the missing mapping where publishers only sign separate records.
It moves responsibility for detecting differences to reviewers and creates
a risk of correlated mistakes. Record the two methods and common dependencies.
Reject shared decisive inputs beyond the agreed originals. Until Cam approves
a scoped policy revision and its verifier requirements, **never put split
evidence into a verified row** of the current calculation.

| Evidence available | Current rule | Proposed path |
| --- | --- | --- |
| Two independently authenticated full mappings from eligible authorities | Existing route, subject to all gates | Use the existing route |
| Authenticated archive pair and revision plus two qualifying independent comparison reports | Reviewer reports alone do not supply the required publisher roles | Candidate for provenance review only |
| Same records but one reviewer replays the other's work | Hold | Hold |
| Creator cert unusable, with only multiple copies of a digest | Hold | Hold |
| Legitimately unsigned release with two independently trusted distributions each attesting the full mapping | Existing distribution route requires explicit creator-gap review | No automatic fallback |
| No authenticated source revision or no revision history at all | Hold | Hold, no invented commit or digest substitution |
| Withdrawn authority, conflicting bytes, unknown time or unsupported signature verification | Hold | Hold |

A mirror threshold would be simpler, but a substituted original can propagate
to every mirror. Dropping revision authentication would also leave a
compromised archive and an unsigned replacement tree able to agree. The
proposal retains those checks. It needs no scoring, new signing protocol or
live service for this assessment. Use the current route whenever possible.

## Applying both rules to Dash 0.5.13.6

The [fixed disposition](../dash-disposition/RESULTS.md) identifies the exact
archive, revision and open advisories. It records three matching copies and
a checksum signature under one legacy identity. Two certificate sources do
not create a second signer. No current authority, trusted time, qualifying
archive pair, authenticated release revision or independent comparison pair
was established. Under either rule the highest support is **corroborated
bytes**. The [offline calculation](report.json) records the legacy gap and
all remaining holds. No creator-gap waiver is implied.

**Keep vanilla quarantined.** The proposed libc fnmatch choice still needs
the target configuration and behavior witnesses. The openSUSE security
change is a candidate for a separately identified selection. The
[Factory 34 submission](https://api.opensuse.org/public/request/1382147)
and [Factory 35 submission](https://api.opensuse.org/public/request/1398984)
belong to the same distribution. Continuity of a downstream fix adds no
independent authority for the upstream release.

Keep a distinct patch digest, origin, license basis, ordering, strip rule,
base digest, effective flags, target and resulting identity under the
[overlay contract](../../contracts/TRUST-OVERLAYS.md). Require the original
notices and a verified redistribution basis for the contribution. A package
license field and a review status alone are insufficient. An optional
security patch cannot make the unpatched selection eligible. Withhold
both until the relevant evidence and decisions exist. A new base or
withdrawn patch invalidates the derived selection. Never silently select
the unpatched base as a recovery action.

## Verify the current boundary

From the checkout root with Python 3.10+ run

```sh
set -eu
umask 077
e=docs/evidence/traditional-sources
out=$(mktemp -d "$PWD/work/dash-policy-15/check.XXXXXXXX")
python3 -B "$e/replay.py.txt" >"$out/report" 2>"$out/log"
cmp "$out/report" "$e/report.json"
python3 -B tests/test_source_confidence.py
```

Use a pre-existing private `work/dash-policy-15` directory. The replay pins
the earlier reports and reuses the existing calculation. It checks how
reviewed observations are classified, without reauthenticating inputs or
implementing the proposal. Replay the earlier records separately for their
underlying evidence. Synthetic positive cases demonstrate the existing
routes only. Every calculation returns hold.
