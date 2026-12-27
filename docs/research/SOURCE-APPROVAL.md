# Which sources should Origins approve?

2026-12-17. Research proposal for OR-02, OR-05 and OR-06. No policy
adoption, package clearance, vulnerability scan or deployment.
SPDX-License-Identifier: BSD-2-Clause.

**Collect freely within the existing intake limits. Approve narrowly.**
An upstream release is a candidate. Only an Origins decision about
specific bytes, consumers and build choices can recommend it for use.
Keep a separate decision about publication and a way to withdraw that
recommendation. A download host, scanner or model gets no signing role.

The target is **zero known applicable unresolved vulnerabilities and no
unexplained coverage gaps for the selected inputs at the review date**.
Even that cannot exclude undisclosed defects or malicious upstream code.
The [XZ maintainer's account](https://tukaani.org/xz-backdoor/) describes
two compromised release archives signed by the person who created them.
An authentic signature would have passed an identity check.

## Starting point

At Origins `ed93012`, all 140 top-level records defer authenticity.
They describe 138 distinct archives. Of the 140 source URLs, 67 use
github.com or codeload.github.com. There are 233 GitHub archive URLs
among the 243 [Helix grammar sources](../../packages/inputs/helix-grammars.json).
Counting mirrors that repeat one release as independent votes would
overstate the evidence.

The [third intake](../evidence/catalog-03/observations.json) retained
3,158 private objects. That count includes metadata and shared bytes.
It does not describe 3,158 installed packages or prove every earlier
source is cached. The [source store](../contracts/LOCAL-STORE.md) checks
bytes. It cannot authorize a signer. Eight top-level archives exceed the
16 MiB signed target limit in the [experimental TUF profile](../contracts/TUF-TOP-LEVEL-PROFILE.md).
Keep that publication constraint visible even when local storage succeeds.
The [GitHub archive documentation](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives)
also warns that compression can change. Keep the original bytes, investigate
any digest change and compare trees before considering a new pin. Never
silently refresh a digest, even for a known commit.

## Practices worth borrowing

These examples cover different parts of the problem. None is an
endorsement of a particular upstream release or a universal distro rule.

| Project | Practice | Origins application |
| --- | --- | --- |
| Gentoo | [Manifests](https://devmanual.gentoo.org/general-concepts/manifest/index.html) distinguish distfile changes. [verify-sig](https://devmanual.gentoo.org/eclass-reference/verify-sig.eclass/index.html) supports checking upstream signatures against packaged keys. | Keep hashes and signer permissions separate. Stop on same-version byte changes. Users may disable docs, never required trust checks. |
| Debian | The [security tracker](https://security-team.debian.org/security_tracker.html) and [triage guidance](https://security-team.debian.org/triage.html) record fixes and decisions by package and release. | Track affected and fixed versions by Origins profile, with reasons for exclusions. |
| Ubuntu | [Security updates](https://documentation.ubuntu.com/security/security-updates/) often backport fixes. | Never assume a vanilla archive includes a distro's fix. Record a reviewed backport as a distinct derivation. |
| Fedora | [Updates testing and Bodhi](https://fedoraproject.org/wiki/Updates-testing) collect feedback before stable updates. | Separate incoming, review and release channels. Only the last should be visible to ordinary clients. |
| Alpine | [APKBUILD security fix history](https://raw.githubusercontent.com/alpinelinux/aports/master/main/nginx/APKBUILD) and [release security databases](https://secdb.alpinelinux.org/) connect package revisions with fixes. | Publish machine-readable affected and fixed identities for our own revisions later. |
| Arch | The [security tracker](https://security.archlinux.org/) lists affected and fixed versions. [Rebuilderd](https://wiki.archlinux.org/index.php/Rebuilderd) compares independently rebuilt packages. | Keep advisory triage separate from reproducibility evidence. |
| openSUSE | [Tumbleweed snapshots](https://doc.opensuse.org/documentation/tumbleweed/updating_upgrading_reverting/) undergo integrated openQA checks. | Qualify a coherent base snapshot in the future combined job. A single successful package cannot clear a whole image. |
| GNU Guix | [Channel authentication](https://arxiv.org/abs/2206.14606) addresses who may introduce changes to distribution history. | Protect recipe and approval history as carefully as downloaded sources. |
| FreeBSD Ports | [VuXML](https://docs.freebsd.org/en/books/porters-handbook/security/) associates affected ports with vulnerability records. | Support looking up consumers of a newly affected version after publication. |

## Selecting a version

1. Maintain a reviewed project identity for each package. Record canonical
   upstream repositories, release channels, expected release keys or
   workflow identities, supported branches, update owner and a second
   channel for key changes. First enrollment and identity changes need
   human verification outside the account distributing the archive.
2. Compare the last accepted version, supported maintenance updates and
   current stable release. Exclude prereleases, unsupported branches,
   withdrawn releases and changed bytes under an existing pin from
   automatic recommendations. If nothing qualifies, return **hold**.
   Never fall back to an older affected release.
3. Prefer the smallest supported vanilla update that fixes all applicable
   issues, then the newest compatible stable patch within that line.
   Propose a major change separately. For first enrollment, start with a
   supported stable line that fits the target and its dependencies.
   A possible pilot default is seven days of observation from the first
   reliable sighting for routine updates. This buys time for reports.
   It cannot establish safety. An urgent security fix may bypass the
   wait after explicit review, while all evidence requirements still apply.
4. Show the options side by side with changed trust identities, source
   differences, dependencies, fixes, unresolved findings and affected
   consumers. Never average a failed requirement into a passing score.
   Automatic security updates on a client would consume only an already
   approved release under [base policy](../BASE-PACKAGES.md).

## Proposed factory

| Step | Evidence to keep | Reason to stop |
| --- | --- | --- |
| Discover and quarantine | Record release, immutable revision, origin, redirect chain, time, size, digest and first observation. Keep the original archive, signature and provenance separately. Bound all input and expansion. | Missing inputs, changed pin, unsafe archive structure, missing isolation or exceeded limits. Preserve conflicts for investigation. |
| Verify who produced it | Verify detached signatures against enrolled keys or check the expected [Sigstore identity and issuer](https://docs.sigstore.dev/cosign/verifying/verify/). For [SLSA provenance](https://slsa.dev/spec/v1.2/verifying-artifacts), compare subject digest, source, builder identity and build parameters with prior policy. | A valid signature from an unexpected party, changed workflow, missing required proof or revoked authority. A key downloaded beside the archive cannot enroll itself. |
| Compare independent evidence | Compare release contents with a separately authenticated revision, the prior approved source and historical observations. Account for generated configure scripts, vendored code, binary blobs, new dependencies and changes to release automation. | Unexplained differences, ownership transfer, unexpected generated files or network-dependent build steps. A second mirror copying the same bytes offers preservation only. |
| Identify inputs | Bind the recipe, upstream files, ordered patches, helpers, build tools, generators, SDK, features, target, transitive versions and licenses. Distinguish build, test and target use. | Missing identities, undeclared downloads, unreviewed patches or uncertain dependency selection. |
| Assess advisories | Use dated local data and record coverage, affected ranges, aliases, dispositions and evidence per selected input. Include known malicious packages separately. | Known affected, malicious, disputed or unmapped selected input, stale required data, failed check or unresolved applicability. |
| Review | Produce a human-readable report with the exact input digests, policy revision, reviewer identity, evidence, unresolved actions and next review date. | No authorized decision, changed inputs or expired approval. Intake can propose, never approve. |
| Qualify and publish later | Independently authorize an isolated build. Review the actual output inventory, compare builds and qualify the complete snapshot before scoped publication. | Missing native evidence, unexplained output differences, untrusted time or incomplete release. Keep the previous eligible snapshot available. |

**Two decisions matter before users see a package.** Permission to run a
particular source set inside a disposable, network-denied build guest is
limited to that experiment. Production release requires a separate decision
covering actual results. Nobody should have to execute an unknown recipe to
learn whether it has already been approved. Avoid evaluating shell, Make,
project hooks or build scripts during metadata collection.

When upstream offers no acceptable signature, preserve the candidate and
show the missing proof. For low-impact inputs, Cam could later define an
alternative evidence route with a separately verified source history,
independent review and an explicit expiry. Until approved, leave it on
hold. For compilers, libc, package tools, remote access, crypto and signing
dependencies, propose a second independent human or organization before
production approval. A solo operator can run a private pilot. Two agents
or two keys on one host cannot supply independent human custody.

**Vanilla by default.** If no upstream release is suitable, wait, omit
the component or propose a narrowly reviewed security patch with a
removal condition. Keep the original bytes and findings. A mandatory
fix for one approved build cannot become a removable preference on that
same identity. Disabling it or adding a user overlay creates a separate
selection. Recheck affected inputs and dependents under the existing
[overlay rules](../contracts/TRUST-OVERLAYS.md).

## What a vulnerability result means

Maintain two inventories. The complete source inventory supports monitoring
before builds. A later per-build bill of materials records what actually
ran or shipped, including statically linked components. Keep the graph
from source to affected selections so one new notice can reopen all
consumers. Build-only dependencies can affect the result even when absent
from the finished image.

| Input | Suggested coverage | Important limitation |
| --- | --- | --- |
| [Rust crates](../../packages/inputs/crates.json) | Exact crate and version, Cargo checksum, [RustSec](https://rustsec.org/), [OSV](https://osv.dev/) and relevant [OpenSSF malicious package reports](https://openssf.org/projects/malicious-packages/). Consider [Cargo Vet](https://mozilla.github.io/cargo-vet/audit-criteria.html) review evidence. | A lockfile may include unselected platforms. Build scripts and procedural macros still matter. An imported audit needs trusted reviewers and matching criteria. |
| [Go modules](../../packages/inputs/modules.json) | Full module path and version, content and archive hashes, [Go vulnerability reports](https://go.dev/doc/security/vuln/database) and OSV. Check compiler and standard library separately. | Keep [checksum history](../../packages/inputs/go-sums.json) separate from actual requirements. A go.sum entry alone does not prove use. |
| C, C++ and other native projects | Curated name, aliases, upstream branch, version scheme, commit, vendor advisories and checked mappings to vulnerability records. Use distro notices as leads. | Name matches can be ambiguous. A fixed distro revision might include a patch absent from our source. |
| Git revisions, generators and grammars | Map the exact commit to upstream history, advisories, changes since review and generated parser inputs. Preserve subpaths and mirror evidence. | [Offline OSV-Scanner](https://google.github.io/osv-scanner/usage/offline-mode/) does not support commit-level scanning. Zero results cannot clear an unrecognized revision. |

Deduplicate CVE, GHSA, RUSTSEC and GO aliases without dropping conflicting
evidence. Two tools using one feed are one line of evidence. Keep the
database digest, retrieval time, producer watermark, tool version, query
identity and failures. Use the [CISA KEV mirror](https://github.com/cisagov/kev-data)
to escalate known exploitation. [EPSS](https://www.first.org/epss/) can
order investigation. Neither a low probability nor a missing KEV entry
clears an affected component.

For each finding distinguish **affected**, **under investigation**,
**not affected** and **fixed**. The last two require reviewable evidence
for this exact variant and reconsideration on relevant change. A
[VEX statement](https://github.com/openvex/spec) can express applicability.
An upstream assertion or a disabled flag alone is insufficient. Keep
unknown coverage separate from zero matches. No risk exception should
be labeled clean. A rejected hash, compromised issuer or known malicious
artifact cannot be cleared by a model or a severity threshold.

For example, an advisory against a feature disabled in a minimal profile
can still affect a build helper or the default profile. Record a scoped
exclusion only after proving the vulnerable component is absent or
unaffected in the relevant paths. Reopen it if the flag, recipe,
target, dependency set or advisory changes. A finding against a grammar
excluded by default must follow that grammar if a user later enables it.

## Private hosting and cost

Start with files, scheduled jobs and human review on the existing
[Proxmox plan](../HOMELAB.md). These are sizing suggestions to measure,
not purchased capacity or permission to provision anything.

| Role | Initial proposal | Boundary |
| --- | --- | --- |
| Intake | Small disposable Linux VM, 2 vCPU, 4 GiB RAM, bounded scratch | Outbound fetches to reviewed endpoints. Write only quarantine. No repo write token, signing keys, shared home or hypervisor socket. |
| Assessment | Separate Linux VM, 4 vCPU, 8 GiB RAM initially | Read-only source and feed snapshots, no public network, bounded parsers and reports only. Pin the review tools and their dependencies. |
| Review and release | Local Git and Markdown first. Private Forgejo when convenient. Separate publisher later. | Human-reviewed decisions bind evidence. Offline root keys stay outside application guests. Review and publisher credentials never enter intake. |
| Storage | Existing digest store, separately protected backup, restore drills before reliance | Prevent overwrite and deletion by intake. Preserve originals and evidence. A single hypervisor remains a common failure domain. |

Mirror feeds independently of package requests so no private inventory
goes to public APIs. Evaluate [OSV-Scanner's local databases](https://google.github.io/osv-scanner/usage/offline-mode/)
first with explicit input coverage. Our custom indexes are not standard
scanner inputs. Use the original lockfiles or a reviewed conversion to
supported identities and account for every omitted record. If human
triage across releases becomes costly, evaluate [Dependency-Track](https://docs.dependencytrack.org/)
with CycloneDX inventories, a private database and external analyzers
disabled unless individually authorized. Its [deployment guidance](https://docs.dependencytrack.org/getting-started/deploy-docker/)
recommends 4 cores and 8 GB RAM for the API server alone. No permanent
dashboard, Kubernetes installation or GPU is necessary for the first report.

An optional local model could summarize a release diff and cite the exact
files a reviewer should inspect. Compare its summaries against prior human
reviews before relying on them. Treat all repository text as hostile
[indirect prompt input](https://genai.owasp.org/llmrisk2023-24/llm01-24-prompt-injection/).
Give it no tools, credentials, network, signing authority or ability to
alter findings. Record its model revision. Never block an emergency update
because the model is unavailable.

## After review

- Refresh feeds on a schedule, on an urgent notice and before promotion.
  A possible pilot budget is daily refresh with a 24-hour maximum age for
  required daily feeds. Define validity per provider. A successful download
  of old data cannot reset freshness. Stale or missing data pauses new approvals.
- On new evidence, mark the affected selection and its dependent releases
  for review. Suspend new promotion, preserve evidence, notify owners and
  publish an advisory or withdrawal through the authenticated channel.
  If a build tool was compromised, include outputs produced during its
  exposure window. Restore from independently verified inputs.
- Use [TUF](https://theupdateframework.io/docs/security/) for authenticated
  distribution after the existing [evaluation](../contracts/TUF-EVALUATION.md)
  and owner gates. Issue fresh signed metadata for a reviewed recovery
  selection. Never reset client version history. A withdrawal cannot
  undo an installation on an offline device.
- Origins owns review evidence and release decisions. pkg-mgr owns client
  enforcement, installation and recovery. The [security contact](../../SECURITY.md),
  root custody, trusted time and consumer agreement remain prerequisites.

## First useful deliverable

Produce **one read-only report** for the current catalog, before adding
any service or signing key. Count all candidate inputs by evidence status,
show unmatched identities and failed lookups, and list consumers for every
finding. Compare versions without changing pins. Start detailed review
with these three cases.

| Candidate | What the first report must show |
| --- | --- |
| [fzf](../../packages/base/fzf/0.74.3/source.kv) | Eleven module requirements, version-specific matches and separate checksum history. Include the Go toolchain as a distinct input. |
| [Helix](../../packages/base/helix/25.07.1/source.kv) | 308 registry entries, 247 grammar names, 245 selected by default and the exact alternate gotmpl source. Flag commit coverage gaps. |
| [dash](../../packages/base/dash/0.5.13.5/source.kv) | A small native package with an [open authentication question](../contracts/FIRST-HANDOFF.md). Distinguish a checksum match from authority to use it. |

An illustrative Helix report today would read **hold, authenticity
deferred, advisory assessment not run, commit coverage unresolved**.
This says nothing about whether a particular CVE affects Helix.
The pilot succeeds if it exposes these gaps without executing package
code, exporting the inventory or authorizing any build. Decide signer
enrollment, approval thresholds, urgency rules and review expiry separately
before enabling any promotion.
