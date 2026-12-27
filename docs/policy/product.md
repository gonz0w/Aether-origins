# Aether-origins product and source decisions

Canonical policy routed by [PROJECT](../../PROJECT.md). This policy has the same owner,
scope and change authority as the original sections. It grants no new admission,
execution, publication, or native qualification authority. Read the sections governing
the affected action, including current owner decisions and existing contract prerequisites.

## Product, technology and support boundaries

On 2026-12-17 Cam selected [confidence-based source review](../../docs/contracts/SOURCE-CONFIDENCE.md)
for [#15](https://github.com/gonz0w/Aether-origins/issues/15).
Use multiple independent evidence sources. Do not contact upstream maintainers.
Cam retains individual anchor and source decisions. The review alone cannot
authorize a build, publication or installation.

Cam parked Dash in [#15](https://github.com/gonz0w/Aether-origins/issues/15)
on 2026-12-18. Keep its existing evidence and quarantine. Review the
[system shell role](../../docs/evidence/shell-providers/RESULTS.md) separately
from interactive Zsh. An existing base candidate can enter review for
[#12](https://github.com/gonz0w/Aether-origins/issues/12) independently of
Dash. All source gates still apply. No alternative provider was selected.

Cam prioritized a usable build system in
[#22](https://github.com/gonz0w/Aether-origins/issues/22). Before spending
more effort on a held source, name the selected base role or concrete build
that needs it. Retire unneeded candidates with unresolved gates from the
active catalog and preserve their evidence. Missing dependency information
alone cannot establish that a package is unused. A required source still
needs the same checks and owner decision.

Origins owns source collection, preservation and publisher/distribution policy.
pkg-mgr owns execution, local state, trust enforcement and installation;
userland owns base selection, sys-init lifecycle and Aether native mechanisms.
Their components now live under the [Aether system repository](../../../Aether/docs/REPOSITORY.md).
The source ownership split still needs the OR-02 shared/consumer agreement.
Method adoption cannot claim that agreement or native acceptance.

Keep POSIX shell, make and inert plain metadata; host tools use Python 3.10+
and its existing dependencies. Inspect recipe metadata without executing Make
(including `make -n`), shell phases or package code. Recipes are trusted
executable code, not inert metadata. The existing synthetic phase tests use
recording tools and private payloads and have their own explicit test scope.
Do not add custom cryptography, a resolver, VCS, mandatory daemon/database,
website or binary distribution to the initial scope.

Host fixtures do not establish authenticated production distribution, native
package support or power-loss durability. Preserve source-signing, license,
SDK/generator, consumer and native gates in OR-04; NVIDIA-gated desktop research
does not authorize builds. Use owned disposable roots and prove cleanup without
modifying real prefixes, host devices, other owners' artifacts or sibling code.

## Source object budget

On 2026-12-21 Cam approved 1 GiB (1,073,741,824 bytes inclusive) per original
archive in private storage and package records (#31), replacing the 80 MiB
limit of 2026-12-13 (OR-04-B05-02). Collection of needed base sources resumes
with deferred authenticity. In [#45](https://github.com/gonz0w/Aether-origins/issues/45)
Cam approved the same inclusive ceiling per signed target in the offline
TUF profile. Metadata, admission and extraction retain separate rules. See [local store](../../docs/contracts/LOCAL-STORE.md).

## Offline verifier selection

Cam selected Python-TUF 7.0.0 for the offline host reference in
[#56](https://github.com/gonz0w/Aether-origins/issues/56). Require
consistent snapshots, no delegations or automatic retries, at most seven
metadata requests including four root probes and 6 MiB reserved in total.
Limit timestamp to 16 KiB, other roles to 1 MiB each and one payload to
1 GiB. See the [profile](../../docs/contracts/TUF-TOP-LEVEL-PROFILE.md).
Native verifier selection and pkg-mgr limits remain separate decisions.

## Offline trust policy

Cam selected the first Origins profile in [#55](https://github.com/gonz0w/Aether-origins/issues/55)
under #13. Defer trust advances until independently recorded, including
by offline media. Require two of three independent recovery custodians
separate from publication for signed checkpoints. New trust decisions and
signed repairs require independently protected TPM 2.0, trusted boot and
authenticated time with bounded uncertainty. Otherwise inspect only.
See [recovery](../../docs/contracts/ROLLBACK-RECOVERY.md). This sets Origins
requirements without enrolling authorities or changing pkg-mgr.

## System source organization — 2026-10-22

The maintainer consolidated kernel, userland, sys-init and pkg-mgr into the
[Aether system repository](../../../Aether/docs/REPOSITORY.md). Kernel sources remain
at its root; the other components are `userland/`, `sys-init/` and `pkg-mgr/`.
Use these paths for new work; the original sibling checkouts may be removed.
Component names and backlog IDs still identify responsibilities, not repositories.
All four components target Aether only; other-OS product support and portability
qualification campaigns are retired. Host tools/tests and POSIX conventions remain
useful development inputs. Preserve capability boundaries, exact native contracts,
release pins, upstream source and historical evidence. This organizational change
is not native acceptance or release qualification.

## Integration and local engineering constraints

Before integration consult the affected owner contracts; do not rewrite sibling
implementation or claim owner acceptance. The Origins ownership split is a local
proposal for shared catalog coordination, not a silent revision to Foundations.
Only base candidates enter the base collection queue; separately authorized work
does not admit any package. Experimental success does not admit a package to the
base. All recipes remain trusted executable code. Scope overlays explicitly;
adding a repository must not implicitly replace a base/toolchain package.
Never claim production security, native readiness or immutability from documentation.
Reuse established cryptographic protocols and evaluate an established TUF
implementation before dependency selection.

Build the smallest understandable system that satisfies the current requirement
securely and correctly. Borrow proven ideas deliberately, justify whole-system
complexity and remove obsolete paths only through scoped compatibility-aware work.
Apply the locally adopted SE-01–SE-05 snapshot linked from [Standards](../../docs/STANDARDS.md)
to new/changed first-party design, code, tooling and process. Substantial changes
answer the three simplicity questions in the existing change description
([CONTRIBUTING](../../CONTRIBUTING.md)); routine fixes need no extra form. Simplicity
never removes authority checks, bounds, required failure evidence or vetted
cryptography. Backlog ideas alone do not justify new frameworks, options, services
or compatibility paths in the current milestone.
