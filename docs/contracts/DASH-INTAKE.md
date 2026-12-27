# Dash research intake and SDK handoff

2026-10-19. SPDX-License-Identifier: BSD-2-Clause.

The host helper [prepare_dash.py](../../tools/prepare_dash.py) safely prepares the
one existing pinned dash source under the bounded policy below. It does not enroll
signers, create source eligibility, install packages or execute package code. The
recipe extract/test gates remain closed pending owner integration. The
[evidence](../evidence/dash-intake/RESULTS.md) includes an actual source extraction,
signature controls and a sealed SDK inspection.

The [shared implementation](../../tools/research_intake.py) also supports
the separate [Toybox inspection command](../../packages/base/wc/0.8.14/README.md#private-source-inspection).
The dash entry point still selects only dash and rejects all links and PAX
members. The [compatibility check](../evidence/wc-intake/dash.json) compares
the actual receipt to the earlier run.

## Host use and policy

With the existing Python 3.10+ host tools, choose a new private parent and use a
physical absolute input path without links:

```sh
parent=$(mktemp -d /private/tmp/origins-dash-research.XXXXXXXX)
python3 tools/prepare_dash.py /absolute/path/dash-0.5.13.5.tar.gz "$parent"
```

The parent must already be caller-owned mode 0700. The helper creates a random
nonexistent dash-intake child containing source/ and receipt.json. It accepts only
261540 bytes with SHA256
`40090101a2a491f13e901d3d48e90414f26634628b9bfff35ff540363c227a7d`.
No URL fetch or metadata execution occurs. Snapshot the exact compressed bytes
through a no-follow single-link regular descriptor and verify before parsing.

Python stdlib gzip/tarfile parse formats; existing source-store descriptor helpers
validate physical paths and owned private directories. Expansion is at most 16MiB;
at most 1024 members, each at most 1 MiB, total content at most 16MiB, names at most 240
printable ASCII bytes, components at most 64 bytes and depth at most 16. Exact root
is dash-0.5.13.5. The initial profile admits only explicit directories and regular
files; reject links, devices/FIFOs, sparse/PAX entries, special permission bits,
absolute/dot/empty/backslash/control paths, duplicates/case collisions and missing
or file ancestors. Nonzero unconsumed tar data rejects. No generic extraction
library/API or arbitrary archive option is offered; lower-level functions are
implementation/test details, not an admitted caller interface.

Validate all members/content before output. Create a new private root; write only
through held directory descriptors and exclusive no-follow file creation. Do not
restore archive ownership, timestamps or extended metadata. Directories are 0700;
files are 0600, or 0700 when the original owner executable bit is set. Original file
bytes and archive remain unchanged; this is private materialization, not a promise
to preserve package install modes. No tar extractall, source hook or helper runs.

Only after all files close successfully is a pending receipt renamed to receipt.json
inside the fresh owned root. Receipt schema origins-dash-research-intake-v1 is
**observational**, always research-only / source_authority=not-enrolled / sdk=unbound.
It is not origins-source-v1, authenticated evidence or an execution bearer grant.
Do not import it as a final pkg-mgr record. A valid receipt alone cannot establish
source trust, native support, license approval or completeness of an SDK.

Help/version exit 0. Usage exits 64, archive/policy rejection exits 2 and operational
I/O failure exits 1. Interrupt exits 130. Success prints one ASCII JSON result; failures
print escaped diagnostics on stderr and retain newly owned partial output. Output
or close failure can occur after receipt publication: require successful command
completion, inspect retained state, and never infer eligibility on retry. No cleanup,
overwrite, WORM, power-loss durability or hostile same-UID writer isolation is claimed.
All ancestors must be stable and caller-controlled. Budgets bound input work, not
OS-enforced RSS/CPU quotas; only the tested host profile is qualified.

## Source-trust decision ready for review

The refreshed upstream clear-signed SHA512 message names this exact archive hash,
size and filename. GnuPG verifies with Herbert Xu primary fingerprint:

`9F9D45FE50AE361530983792C7271D0A49B18BA7`

Current separately hosted kernel keyring revision:
`424de2ca199099bc72184ffee93bac717b20369f`.
The signature passes and a modified checksum fails. Current observed status has no
revoked/expired signature warning; that is not proof of complete revocation freshness.
Private temporary public-key rings were used; no user keyring or ownertrust changed.
The [kernel keyring procedure](https://korg.docs.kernel.org/pgpkeys.html) still depends
on selecting a trusted anchor; a downloaded certificate does not supply that decision.

**Proposed narrowly scoped enrollment:** independently confirm the full fingerprint,
record that bootstrap channel/actor/date and explicitly authorize it only for
base/dash creator release signatures. Initially bind this exact 0.5.13.5 archive and
checksum, with no automatic acceptance of future versions, keys or algorithms.
Require explicit reviewed rotation/revocation decisions; unknown/expired/revoked/
wrong-signer/bad signatures fail closed. Upstream release review/security-fix tracking
and combined redistribution disposition remain necessary for later admission.

This is a reviewable proposal, not an enrolled policy or an accepted lower-trust
fallback. Neither HTTPS key retrieval, keyring membership, GnuPG success nor this
instruction to work on trust is independent confirmation of the chosen anchor.
The existing source.kv keeps defer/source-authenticity-not-proven. No publication
TUF enrollment, freshness or client trust state is created by this research intake.

The [2026-12-17 evidence refresh](../evidence/dash-refresh/RESULTS.md) accounts
for the full observed Git tree and a second signed archive digest. The two
certification paths share an unapproved starting key. Independent identity,
trusted time, revocation status, authenticated revision and generated-file
review remain open. Keep the existing deferral.

The [anchor comparison and owner verification steps](../evidence/dash-anchors/RESULTS.md)
identify a direct witness outside the original keyring path. Both observed
signer certificates fail the SHA-1 rejection control. Require review of
updated certificate evidence before reconsidering the proposed enrollment.

The [Origins assessment](../evidence/dash-confidence/RESULTS.md) also considers
the [independent distribution route](SOURCE-CONFIDENCE.md) without enrolling
a creator. Use existing records only. Do not contact maintainers. The
historical anchor research is evidence, not an instruction to seek a reply.

The [0.5.13.6 comparison](../evidence/dash-versions/RESULTS.md) preserves
the 0.5.13.5 pin. Both releases remain on hold pending provenance and
advisory review for the actual configuration, including the fnmatch choice.

The [0.5.13.6 disposition](../evidence/dash-disposition/RESULTS.md) records a
candidate libc fnmatch mitigation and a separate downstream patch. Neither
clears vanilla. The signed checksum covers the archive without its revision.

## Exact SDK inspection and stopping point

The owner-delivered corrected session candidate at the Python 3.10 qualification
packet has archive SHA256
`910cdd8b4b99bce6589f2bebc6e57c06edd09c5b363be7dbd82f5da7ab49c34e`
and externally recorded SHA256SUMS seal
`7d8689e797181750b28b900e1d4b86541da876cdfe8fdc59984dc770ceb485a4`.
Its exact namespace and 571 file digests match, and eight referenced tool executables
match recorded hashes without being executed. Input evidence is inert; the SDK
archive was not extracted or its Python support imported/executed.

Source-rebuilt native musl work already exists in userland's native-c experiment;
this is not a claim that its sources or builder are absent. The missing handoff is
binding that source recipe, patches, host closure and native acceptance to this exact
package/SDK record. No sibling builder was run or silently copied to fill the gap.

The candidate is specifically AENMX008/ABI23. It compiles runtime/application,
memory and patched public fork/wait/rebind objects, but ships **prebuilt dash
objects, CRT and libc**. Its own README explicitly leaves full upstream source
rebuild and independent promotion separate. Parent/helper component maps and 14
command names are retained in sdk-inspection.json; none ran here. Newer ABI24 owner
work does not silently change this selected candidate seal/profile.

| Handoff input | Available now | Needed from the affected owner before a real dash build |
| --- | --- | --- |
| Source bytes | Exact signed-message observation and verified private extraction | Verified authority for the selected provenance route and license/admission disposition |
| Intake | Bounded host helper, byte/mode receipt and negative/failure controls | Agree the frozen helper/host closure, private source-tree mapping and invocation under pkg-mgr; receipt is not permission |
| Runtime SDK | Exact bounded sealed candidate with verified components/tool pins | Owner-bound source rebuild of CRT/libc/headers/adaptations and agreed profile, not prebuilt dash objects substituted for a vanilla source recipe |
| Dash adaptations | Owner native main/jobs/input/component work exists | Explicit source-level adaptation/patch disposition and reproducible recipe; identify required native exceptions honestly |
| Generators | Upstream four C helpers and script inputs known | Target-correct signal/type/header data plus agreed compiler/helper execution strategy |
| Execution | Existing bounded owner native witnesses | Admit exact newly built ELF/component/grant identity and real success/denial/cleanup oracles; no general TTY/filesystem claim |
| pkg-mgr consumption | Existing byte/inspection/synthetic closure fixtures | Real target/SDK/recipe/test/materialization contract and matching consumer witness, without editing sibling formats here |

**Blocked for execution/admission:** trusted enrollment is unconfirmed, and the
selected native delivery does not supply the source-buildable dash SDK/adapter seam
above. This is not a missing LLVM tool or failed extraction. Continue when the
independent authority evidence and affected-owner inputs are supplied. Do not synthesize a
complete source record, repurpose prebuilt ELF objects, weaken native gates, or
rewrite the owner's builder/runtime to keep going.
