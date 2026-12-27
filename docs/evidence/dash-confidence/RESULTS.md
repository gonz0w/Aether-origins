# Dash 0.5.13.5 confidence assessment

2026-12-17 Denver, observed host date only. SPDX-License-Identifier: BSD-2-Clause.

**Corroborated bytes. Source admission stays on hold.** The
[Origins policy](../../contracts/SOURCE-CONFIDENCE.md) permits review without
contacting upstream. This [report](report.json) applies it to
`base/dash/0.5.13.5`, archive SHA-256
`40090101a2a491f13e901d3d48e90414f26634628b9bfff35ff540363c227a7d`,
261540 bytes, observed revision `037bbdfd330017c368caf6242f977974123239b5`.
No package metadata, approvals or trust settings changed.

## What agrees?

| Custodian | Observation | Limit |
| --- | --- | --- |
| Debian | Retained orig archive and [signed descriptor](https://deb.debian.org/debian/pool/main/d/dash/dash_0.5.13.5-1.dsc) match | The uploader signature was observed under an unenrolled key. The descriptor covers the source archive and Debian delta. |
| Alpine | [Edge archive](https://distfiles.alpinelinux.org/distfiles/edge/dash-0.5.13.5.tar.gz) and SHA-512 in the [packaging record](https://raw.githubusercontent.com/alpinelinux/aports/master/main/dash/APKBUILD) match | The record points back to the creator's download. |
| Buildroot | [Archive](https://sources.buildroot.net/dash/dash-0.5.13.5.tar.gz) and [July proposal](https://lists.busybox.net/pipermail/buildroot/2026-July/806363.html) match | The proposal links to this revision for history and refers to the creator checksum. It supplies no independently verified mapping. |

These three copies are byte-identical to the quarantined archive. Treat
them as distinct distribution custody observations of **one upstream
archive**. The subject revision in each report row is the comparison
target. A bytes-only observation makes no claim about that revision.
The observed hosts and packaging records give no proof of independent
signing control or an independent source reconstruction.

The pinned [Gentoo Manifest](https://raw.githubusercontent.com/gentoo/gentoo/599ff1a80520909183d8ec1bf8c09187355cfdf8/app-shells/dash/Manifest)
matches size, BLAKE2b and SHA-512. The retained [pkgsrc record](https://raw.githubusercontent.com/NetBSD/pkgsrc/1d0b4bfd1560971538e8ab1f3cb4648c43960c32/shells/dash/distinfo)
matches size, BLAKE2s and SHA-512. Neither adds a measured archive copy.
The two records share a hosting platform. A shared hash algorithm, a mirror
and two copies of one signature provide no extra signing authority.

## How much changed since 0.5.13.4?

The [previous Buildroot archive](https://sources.buildroot.net/dash/dash-0.5.13.4.tar.gz)
matches the previous SHA-512 in the July proposal. Both archives have the
same 79 regular-file paths and modes. Of these, 68 files are identical.
The [file list](report.json) identifies all 11 changes.

- Four previously unresolved generated files match exactly across the two
  releases. They are Makefile.in, src/Makefile.in, aclocal.m4 and config.h.in.
  Replacing exactly ten occurrences of 0.5.13.4 in the old configure with
  0.5.13.5 reproduces the new configure byte for byte. The same operation
  changes one occurrence in configure.ac.
- The five Automake helpers or documents previously matched to 1.16.3
  are also unchanged. All ten release-only paths now have a historical
  comparison. A shared generator or a problem present in both releases
  could still give this result. Neither archive is an approved baseline.
- The remaining nine changes are under src. They and configure.ac belong to
  the [69 matching Git files](../dash-refresh/RESULTS.md). The 16 Git-only
  omissions still need review against an authenticated reference.

## Why admission stops

The [certificate checks](../dash-anchors/RESULTS.md) distinguish a valid
SHA-512 checksum observation from the legacy SHA-1 self-certification rejected
in the stricter run. No creator key was enrolled. The revision is unsigned.
No two authenticated, independently derived statements establish the
archive-to-revision mapping. A signed downstream digest alone cannot do it.
Neither trust route qualifies. No authoritative clock or creator-gap
disposition was supplied. Never relax the verifier or seek a maintainer reply.

A false gate in the report means the required review is incomplete. The tree
and generated-file comparisons above still need independent provenance.
Ownership continuity, support, combined [license and generator terms](../dash-dossier/RESULTS.md),
the actual dependency and SDK closure, dated advisory coverage, withdrawal
history and a bound selection remain open. No assertion about current CVEs
or reproducibility follows. [Build review](../../contracts/BUILD-EVIDENCE.md)
comes after source admission and separate execution authorization.

Useful next evidence would be authenticated distribution attestations or
independent reconstruction records covering the exact mapping, under
previously approved and independent authority. Recheck control, scope,
time and revocation, then review all remaining source gates before Cam's
decision. Neither an extra mirror nor a vote can satisfy this requirement.

## Reproduce the checks

Use [the replay](replay.py.txt) from this revision with Python 3.10 or later,
the retained private inputs and a stable physical checkout. It rechecks
pinned local records, archives and member bytes. The earlier signature and
Git checks have their own replays. This command never fetches, builds or
runs package code. Run it from the checkout root.

```sh
umask 077
out=$(mktemp -d "$PWD/work/dash-confidence-15/check.XXXXXXXX") || exit 1
evidence=docs/evidence/dash-confidence
python3 -B "$evidence/replay.py.txt" "$PWD/work" >"$out/report" 2>"$out/log" &&
    cmp "$out/report" "$evidence/report.json"
```

Keep command logs and failed inputs privately. Initial sandbox DNS failed.
The selected NetBSD archive location and Alpine previous release location
returned 404. Neither counted. A changed record, missing file or different
report stops replay. Investigate drift without updating the original pins.
