# Dash 0.5.13.6 advisory and provenance decision

2026-12-18 UTC, host observation only. SPDX-License-Identifier: BSD-2-Clause.

**Hold vanilla 0.5.13.6.** The two published advisories have different
remediation paths. Neither has a verified disposition for an Aether build.
The creator checksum matches a third archive copy, but zero of the two
required independently authenticated archive-to-revision statements were
established. Keep [0.5.13.5 deferred](../../../packages/base/dash/0.5.13.5/source.kv).
No active selection, flag, patch, trust root or execution permission changed.

## What would resolve the two holds?

**[CVE-2026-102473](https://access.redhat.com/security/cve/CVE-2026-102473)**
has a documented configuration mitigation. Red Hat recommends libc fnmatch.
The [draft](../../../packages/base/dash/0.5.13.5/README.md) selects the
internal matcher. Carrying that choice forward would miss the mitigation.
For a future 0.5.13.6 profile, propose `--enable-fnmatch --disable-glob`.
This keeps the archive vanilla and changes only the relevant library choice.
[Gentoo](https://github.com/gentoo/gentoo/blob/993ef141d25cd987f34f6d4ff12a5a7404683b2f/app-shells/dash/dash-0.5.13.6.ebuild)
enables fnmatch without requesting libc glob. openSUSE requests both.

The release's configure input probes for fnmatch even when requested.
Before crediting mitigation, require evidence from the selected target libc
and the exact configuration output that the check succeeded and the build
uses libc fnmatch. Confirm wildcard, quoting and locale behavior under the
[handoff](../../contracts/FIRST-HANDOFF.md). Hold an unavailable or silent
fallback. This is a recommendation only. The current draft remains unchanged.

**[CVE-2026-102474](https://www.suse.com/security/cve/CVE-2026-102474.html)**
has a distinct downstream fix. [openSUSE Factory revision 35](https://api.opensuse.org/public/source/openSUSE:Factory/dash/dash.spec?rev=35)
selects 0.5.13.6, declares `CVE-2026-102474.patch` and uses `%autosetup -p1`.
The [changelog](https://api.opensuse.org/public/source/openSUSE:Factory/dash/dash.changes?rev=35)
records the patch before the version bump. The original sides of both
changes in that 416-byte patch match the vanilla `src/bltin/printf.c`
exactly once each at the recorded positions after accounting for the
0.5.13.5 directory prefix. Its SHA-256 is
`bfbb522d51d81daac3de57ba989dc20b00eb9b98b6b3e2e9ffe7211bcfb946a4`.
No patch was applied or vendored. Matching context establishes a review
candidate. It cannot establish patch correctness, applicability to a built
binary, redistribution rights or safety.

Prefer an authenticated vanilla revision with a documented resolution.
If an earlier downstream fix is needed, review the patch's provenance,
terms and effectiveness separately and obtain Cam's approval for an explicit
selection with its own evidence. An optional overlay cannot clear the
unpatched package. Neither path authorizes execution here.

### Why distribution status differs

[Fedora's update](https://bodhi.fedoraproject.org/updates/FEDORA-2026-864af60e88)
links seven bugs, five of which cover these two CVEs. All five closed
as errata and list `dash-0.5.13.6-1.fc45` in the fixed package field.
Their scope ends at distribution builds. The [previous comparison](../dash-versions/RESULTS.md) established
that the only non-version change in the release archive was in
`src/expand.c`. Neither that change nor the Fedora labels establish a
vanilla fix. SUSE's Tumbleweed threshold also belongs to its own packaging.

The two Ubuntu pages record deferred fixes. Red Hat's product records
describe an out-of-support RHEL 6 scope. Both NVD snapshots await analysis
and lack version configurations. These are disposition checks of two known
records, not a complete advisory scan. Treat mirrored notices and records
derived from the same advisory as one lineage. Full dated coverage, dependency
review and exact native selection remain required.

## Who binds the archive to the revision?

The [report](report.json) covers `dash-0.5.13.6.tar.gz`, 261553 bytes,
SHA-256 `26aac476f476cef391c600cb064417d82a5465d8fc7c4fd56158c276e86538c1`.
The observed Git tag and branch still point to
`0a896bfccbefdd5e79ae8ef6061f7e17e20c03f4`. The replay rechecks the previous
Git comparison and the unchanged kernel keyring observation.

| Evidence | What it establishes | Missing for provenance |
| --- | --- | --- |
| Creator's clear-signed SHA-512 message | Exact name, size and digest. GnuPG 2.5.21 accepts the signature under defaults with undefined trust using each of two copies of the same key. | The message lacks a revision. Neither copy passes the separate SHA-1 rejection control. |
| [Buildroot commit](https://github.com/buildroot/buildroot/commit/c43e09bcb7040daed1c78743f91d94cc1956d42c) | A changelog link contains the exact revision. The recipe digest matches. | The commit metadata reports unsigned. No independent mapping check is attested. |
| [OpenEmbedded](https://github.com/openembedded/meta-openembedded/commit/2b801d780439335c934cbb4dd85fe0a22eb0dafc) and Gentoo | The recipe digest and the pinned Gentoo manifest agree. GitHub labels the two inspected packaging commits verified. | The two commit messages lack the upstream revision. Platform verification of packaging commits grants no Origins authority. |
| openSUSE and Nixpkgs | The Factory archive equals the Gentoo and Buildroot copies. Nixpkgs records the same SHA-256. | The recipes refer back to the same release origin. No independent signed derivation was established. |

The creator HTTPS endpoint was unavailable. Preserve the HTTP transport
limitation. The exact signed message, checked offline, reports signer
`9F9D45FE50AE361530983792C7271D0A49B18BA7`. Kernel and Ubuntu copies
supply one identity. The checksum uses SHA-512. The stricter result concerns
the [legacy certificate binding](../dash-anchors/RESULTS.md). It supplies
no evidence of archive tampering. No weaker verifier setting was used.

Under the [policy](../../contracts/SOURCE-CONFIDENCE.md), wait for independently
authenticated statements covering both identifiers with independent derivation,
scope, valid authority, trusted time and revocation evidence. Two distribution
statements also require a creator-gap review. Further copies of a checksum
cannot fill that gap. No outreach is needed or authorized. Other source gates
and Cam's admission decision remain separate.

## Replay with retained inputs

Use the physical checkout at this revision, the [input manifest](inputs.json)
and its private originals under `work/dash-disposition-15`. Keep the earlier
`dash-versions-15`, `dash-refresh-15` and `dash-anchors-15` inputs. The replay
uses Python 3.10+, Git and the pinned Homebrew GnuPG binary. It creates fresh
private verification directories, compares fixed metadata and original patch
context in memory, and runs no package code. From the checkout root run

```sh
set -eu
umask 077
e=docs/evidence/dash-disposition
out=$(mktemp -d "$PWD/work/dash-disposition-15/recheck.XXXXXXXX")
printf '%s  %s\n' 19190d277cb154d16a1628aa12eda99373ef6b9a7fa59d817e0d767e367ec6df /usr/bin/git |
    shasum -a 256 -c -
python3 -B "$e/replay.py.txt" "$PWD/work" "$out/verification" >"$out/report" 2>"$out/log"
cmp "$out/report" "$e/report.json"
```

Keep original failures and stop on drift. The initial sandbox DNS lookup
failed. Gentoo's unpinned recipe and the Fedora commit endpoint returned
404. The pinned Gentoo revision succeeded. Alpine timed out and Software
Heritage returned 403. FreeBSD's observed recipe selected 0.5.13.5. No
unavailable response or different release received credit.
