# Standards rc1 / ADP-07 owner-side review

2026-09-06. Review recorded; release adoption and independent review remain pending.
Author: Codex in the origins owning task, at the maintainer's request. This is a
compatibility/applicability review, not independent technical or reader approval.
Original analysis: SPDX-License-Identifier: BSD-2-Clause.

The coordinated rc1 kit is suitable for continued scoped process review. Origins
has partial process adoption and useful host evidence, but cannot claim complete
candidate compliance, source-service readiness or production trust. No current
release pin, vendor byte, implementation, dependency or sibling repository changed.
No post-R1 feature was implemented or made a new R1 prerequisite.

## Exact review scope and identities

Reviewed the requested candidate README, all five composition/migration wrappers,
Documentation 0.1, Testing 0.1, Coding 0.1 and complete Distribution 0.2 composition,
including its unchanged 0.1 baseline and memory-review routing. ADOPTION's ADP-07
requires origins to map source/trust/storage, provenance, manuals, deployment and
outstanding owner review. The captured handoff is separate from candidate publication.

The retained [artifact record](evidence/standards-rc1-review/ARTIFACT.json) identifies
324 candidate source files and a 611,793-byte archive:

- Archive SHA-256: `aceb0dc660626f013df3574f6b75d8717e3400be4c481ca77e5f6f9b5202454c`.
- Internal manifest SHA-256: `6d6f095bf2ee0c1fa3ef405f86a7cdc4fa215b25c2463e87ee425926f6a3498f`.
- Candidate status: unpublished; publication_authorized=false.

The [complete archive](evidence/standards-rc1-review/candidate-bundle.tar.gz) is retained
as review evidence with its original licenses, notices and source manifest. It is
not a build dependency or replacement vendor release. The
[input receipt](evidence/standards-rc1-review/source-identities.json) binds the actual
sibling bytes read. Existing local draft comparison: 92 of 92 files match exactly;
new packaging/navigation does not silently rewrite the approved process text.

Current release pins remain Foundations v0.1.0 (`df2d7444…f2e5`), Experience v0.1.0
(`bcc1dd32…e86b`) and Distribution v0.1.0 (`768665a5…0330`). Full old/current records
are in [adoption.json](evidence/standards-rc1-review/adoption.json); to_release is null.
The starting local commit is `b1a35c3`; exact changed input bytes accompany validation.

## Clause-level disposition

The [clause table](evidence/standards-rc1-review/CLAUSES.md) and
[machine record](evidence/standards-rc1-review/clauses.json) account for 177 numbered
clauses/case rows across the four candidate profiles and Distribution baseline.
Each row records applicability/reason, local paths, available tests/evidence, gaps,
exception state, responsible project and existing OR work IDs. Partial rows must
not be interpreted as verification of every requirement in the cited family.

Documentation DS-01–05 and Distribution DS-01–05 are different requirements: records
qualify IDs by profile and source path. MR IDs route the existing memory proposal;
PFD IDs name cases. Neither allocates a native ABI. Foundations/Experience remain
unchanged inherited baselines; existing offline pin/reference checks cover their
integrity, not complete implementation adoption. No global language migration follows
from the candidate's fictional C/Rust/Zig example tool versions.

| Applicable area | Existing coverage | Missing work / existing owner milestone |
| --- | --- | --- |
| DW/DS/DP writing, authority, inventory and review | README, architecture, contributor guide, command references, draft coverage inventory | Canonical version-bound complete inventory, clearer historical/current navigation, independent technical/reader walkthroughs and publication gate evidence; OR-01/08 |
| DM manuals | Markdown source-store command/recovery reference | First-party mdoc command/manual coverage, mandoc lint, terminal/HTML/narrow render, packaged lookup and reader review; OR-08 |
| TD/TC/TE planning, tests and evidence | Plans before behavior, 16 store tests, 38 optional TUF cases, retained failures, semantic errors and private roots | Complete requirement-to-case inventory, bounded fuzz/stress/soak plan, evidence-age/triage policy and improved historical runner consistency; OR-03/05/08 |
| CE/CP/CS/CA engineering and languages | POSIX shell entry point; descriptor-relative Python store; ShellCheck; syntax and host tests; test-only TUF profile | Full lifetime/resource/code review, supported Python/shell/host matrix, migration findings; no inline suppressions found in current tools/tests; OR-03/05/08 |
| CD dependencies and PF resources | TUF alternatives review, six exact host wheels, HTTPS index hash match, license notices | Independent artifact authentication, complete source/build closure, advisory disposition and measured workload baselines; OR-05/08 |
| TR source analogue and EV evidence | Real synthetic signatures, scopes/thresholds, time-input tests, stale-cache and interruption characterization | Actual source profile/consumer agreement, authentic base/recipe/SDK closure, trusted-time provenance and durable recovery authority; OR-02/04/05 |
| Distribution DS storage and FS subset | No overwrite, exact bytes, bounded paths/types, concurrent identical puts and process-kill tests | Backend flush/power-loss/storage failure/restore evidence; no installed-state/native VFS claims; OR-03/06 |
| RL and RG component contribution | First-party BSD-2-Clause, retained host provenance, explicit candidate status | Monitored security channel, redistribution closure, real owner/independent review and release-set evidence; OR-08. Aether-dist owns assembled RG acceptance. |
| CT-05 host stream subset | Raw payload on stdout, escaped diagnostics on stderr | No native TTY/session/device acceptance; OR-03/06 |

## Compatibility findings

1. **Ownership is still unresolved (OR-02/04).** Released Foundations groups
   recipes/source identity/trust under pkg-mgr. Origins' publication/collection split
   remains a local proposal. ADP-07 routes this review but does not itself approve
   a shared source profile or transfer client enforcement. No sibling edit is needed
   to record the gap; eventual central coordination and matching consumer evidence are.
2. **Trust tests are not release eligibility (OR-05).** Binary TR requirements are
   not automatically a source wire format. The local restricted profile rejects
   delegations/reached root budgets, whereas the library's general API can return
   absent/partial results. Stale or corrupted cached history can accept older metadata.
   Caller-supplied time windows are not trusted-time provenance. These are release
   blockers for the relevant claim, not exceptions or completed protections.
3. **Source/consumer formats remain distinct (OR-02/04).** Proposed origins JSON
   records and a 16 MiB host object cap do not replace pkg-mgr's formats or imply
   support for every proposed 1 GiB object. Init-root semantics also differ. The dash
   archive round trip is candidate byte evidence; it is not base admission or closure.
4. **Manual/process migration is incomplete (OR-01/08).** Documentation says no manual
   exists and the coverage inventory is draft with null revisions/reviewers. The
   candidate's manual/publication obligations remain open. Its reference renderer or
   synthetic review checks cannot satisfy origins walkthroughs.
5. **Record identities need qualification.** Duplicate DS prefixes across profiles
   require the qualified clause key used here. Historical draft owner tables predate
   origins; current ADP-07 routing complements them without editing captured bytes.
6. **Host/tool scope stays fixed.** Python 3.14.7 and this macOS host are observed,
   not proof of the whole advertised Python 3.10+ range. C/Rust code inside third-party
   wheels is dependency provenance work, not first-party language adoption. No pilot
   compiler, renderer or formatter replaces local tooling during this review.

## Exceptions and exclusions

No approved exception, waiver or suppression receipt is created or asserted.
Existing deviations/missing evidence remain pending, owned by the maintainer for
origins work and revisited at the applicable OR milestone before release. The
[owner-review record](evidence/standards-rc1-review/owner-review.json) leaves independent
review and adoption acceptance pending. Earlier maintainer reviews retain their
original document scope and are not repurposed as rc1 or implementation sign-off.

Current justified scope exclusions: no first-party C/Rust/Zig runtime; no native
process/FD/memory, boot, login, TTY, service lifecycle or device implementation;
no first-party diagrams; no binary publishing, website or public deployment.
CT/PD ownership and EV evidence distinctions still apply at handoff, and CT-05 applies
to host streams. Reassess exclusions when their surface is introduced. RG target
execution belongs to the assembled release owner; origins contributes applicable
source/service evidence rather than fabricating image witnesses. Post-R1 networking,
graphics/audio and virtualization are outside this review, not new R1 dependencies.

## Checks and next action

The candidate archive and all source bytes were verified before copied reference
code ran in an isolated temporary tree. Candidate checks do not read/write sibling
implementations. Origins checks, optional TUF evidence refresh, syntax, full review
inventory validation and pin/vendor preservation results are retained in
[validation.json](evidence/standards-rc1-review/validation.json). Reference checks
remain separate from real host tests and independent acceptance. Strict all-language
and renderer qualification is not an origins claim; no manual/diagram was introduced.

ADP-07's local review record is now supplied. Actual migration stays with OR-02/04/05/06/08:
resolve ownership/consumer semantics; complete manuals/provenance/independent review;
qualify trust/recovery and the selected deployment before release. Wait for a published
immutable candidate successor and explicit owner adoption before changing any pin.
