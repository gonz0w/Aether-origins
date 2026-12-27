# Dash 0.5.13.5 and 0.5.13.6 release review

2026-12-18 UTC, observed host date only. SPDX-License-Identifier: BSD-2-Clause.

**Keep both on hold.** Preserve the [0.5.13.5 pin](../../../packages/base/dash/0.5.13.5/source.kv)
for research. Prioritize **0.5.13.6** for the next evidence review. It contains
the intervening source change also identified in Debian's patch series.
Neither candidate has established support, provenance or advisory clearance
for Origins. No recipe, overlay, trust or release decision changed.

## What the records establish

The [previous assessment](../dash-confidence/RESULTS.md) identifies 0.5.13.5.
For 0.5.13.6, Gentoo and Buildroot served identical 261553-byte archives with
SHA-256 `26aac476f476cef391c600cb064417d82a5465d8fc7c4fd56158c276e86538c1`.
Gentoo and pkgsrc sizes and digests agree, as does Fedora's SHA-512.
The [Buildroot proposal](https://lists.busybox.net/pipermail/buildroot/2026-November/816709.html)
lists the digest and links the revision. The two copies support custody.
The release and checksum can share one origin. A link supplies no independent
attestation of how the archive was derived. The [report](report.json) groups
these observations accordingly. The revision in each row identifies the
subject under review. Only bytes receive credit. Arch's observed 0.5.13.5 Git
snapshot recipe selects another artifact and contributes no archive vote.

The [Git listing](https://kernel.googlesource.com/pub/scm/utils/dash/dash/+refs)
points the two release tags directly at commits without embedded signatures.
The 0.5.13.6 revision `0a896bfccbefdd5e79ae8ef6061f7e17e20c03f4` has one
parent, `a0a277974f168817cf38c44e88d407262eb74437`, itself one commit
after the observed 0.5.13.5 revision. Git object IDs check internal consistency.
No independently authenticated revision binding or creator checksum for
0.5.13.6 was established here. The earlier creator evidence stays scoped to
0.5.13.5.

- All 79 release files retain their paths and modes. 76 are byte-identical.
  Changing just the version accounts for one replacement in `configure.ac`
  and ten in `configure`. Only `src/expand.c` changes otherwise.
- All 69 shared files match the 0.5.13.6 Git export in bytes and mode.
  Hashing all 85 Git files reconstructs the release tree. Restoring the old
  `configure.ac` and then the old `src/expand.c` reconstructs the parent
  and 0.5.13.5 trees in order. The report names the 16 Git-only and ten
  archive-only files. Nine archive-only files are unchanged. This comparison
  cannot independently reproduce the generator inputs or justify omissions.
- Debian's 0.5.13.5-2 descriptor binds the pinned original and a separate
  42052-byte packaging delta. The observed signature checks against the
  previously retained, unenrolled key. The Debian changelog labels this
  revision experimental. Its series names an expansion backport plus seven
  other patches. No patch was applied or credited as part of vanilla.
  A Debian packaging revision cannot authenticate an upstream revision.

## Published advisory coverage

| Public record | Relevance to the proposed selection | Disposition |
| --- | --- | --- |
| [CVE-2026-102473](https://www.cve.org/CVERecord?id=CVE-2026-102473) | The record names builds without libc fnmatch. The [draft](../../../packages/base/dash/0.5.13.5/phases.sh.in) requests `--disable-fnmatch`. | Keep open. Verify the actual selected configuration and version-specific disposition before approval. |
| [CVE-2026-102474](https://www.cve.org/CVERecord?id=CVE-2026-102474) | The record names the printf builtin. Its source file is unchanged across these two archives. | Keep open. File continuity alone cannot settle applicability or mitigation. |

The [first](https://osv.dev/vulnerability/DEBIAN-CVE-2026-102473) and
[second](https://osv.dev/vulnerability/DEBIAN-CVE-2026-102474) Debian OSV
snapshots each list 0.5.13.5-1 and -2 in Debian 12, 13 and 14 ranges.
They record no fixed event there. These lists do not establish deployment in
those suites. Treat the tracker and its OSV conversion as one lineage.
Absence of an explicit 0.5.13.6 entry gives no clearance.
[Fedora's stable security update](https://bodhi.fedoraproject.org/updates/FEDORA-2026-864af60e88)
links both IDs to `dash-0.5.13.6-1.fc45`. That disposition is specific to
Fedora. Neither the update nor the intervening Git change proves a fix for
either record on vanilla Aether. This is a targeted comparison of published
records. Full dated advisory coverage and dependency mapping remain open.

Under the [policy](../../contracts/SOURCE-CONFIDENCE.md), require two
independently derived and authenticated archive-to-revision statements.
Verify authority, time, revocation and any creator gap before relying on them.
Resolve the two records for the exact profile, generated files, omissions,
ownership, maintenance status, license, dependency closure, withdrawal and
selection before Cam's decision. No outreach, package execution or admission.

## Offline replay

Use this revision, the [input manifest](inputs.json) and retained private
work roots. The manifest records original URLs, sizes and SHA-256 values.
`deb-plain` and `deb-status` are local verification outputs. The replay checks
their hashes and descriptor bindings. Recheck the signature separately as
below. Prior inputs are `debsrc`, `commit1.raw` and `debsigner.gpg` from
[the refresh](../dash-refresh/RESULTS.md). Use Python 3.10+, Git and the same
gpgv and key bytes as that check. From the physical checkout root run

```sh
set -eu
umask 077
p="$PWD/work/dash-versions-15"
e=docs/evidence/dash-versions
out=$(mktemp -d "$p/check.XXXXXXXX")
key="$PWD/work/dash-refresh-15/debsigner.gpg"
printf '%s  %s\n' \
    2f9fbe678a6c4cf52e02af538b26cfa212cc0c56e346cd80ad926091e7003657 "$key" \
    d9eb7bc783a1a0f1f39bb1f12ff0c94d7c2aac3b25aac2a7909a647d60be7bd4 /opt/homebrew/bin/gpgv \
    19190d277cb154d16a1628aa12eda99373ef6b9a7fa59d817e0d767e367ec6df /usr/bin/git |
    shasum -a 256 -c -
python3 -B "$e/replay.py.txt" "$PWD/work" >"$out/report" 2>"$out/log"
cmp "$out/report" "$e/report.json"
/opt/homebrew/bin/gpgv --homedir "$out" --keyring "$key" --status-fd 3 \
    --output - "$p/dsc2" >"$out/plain" 3>"$out/status" 2>"$out/error"
cmp "$p/deb-plain" "$out/plain"
cmp "$p/deb-status" "$out/status"
```

Keep failed inputs and logs. Initial sandbox DNS failed. Alpine and MacPorts
archive paths returned 404. Two requests for the older 0.5.13.4 tag object
returned 400 and the JSON view resolved to the commit. Its signature status
remains unknown. None count as evidence for either release. Stop on missing
inputs or drift. Never substitute today's responses for these observations.
