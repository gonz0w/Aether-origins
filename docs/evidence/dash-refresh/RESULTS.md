# Dash 0.5.13.5 independent checks

2026-12-17 Denver, host observation only. SPDX-License-Identifier: BSD-2-Clause.

**Hold for [#15](https://github.com/gonz0w/Aether-origins/issues/15).**
Two separately signed records agree on the 261540-byte archive with SHA-256
`40090101a2a491f13e901d3d48e90414f26634628b9bfff35ff540363c227a7d`.
The [previous pass](../dash-quarantine/RESULTS.md) left the src subtree open.
This pass accounts for the full observed tree. Neither signed record binds
that Git revision. No signer has been enrolled.

## Which bytes do the signatures cover?

- The retained creator message verifies against the refreshed certificate
  for Herbert Xu, primary and signer
  `9F9D45FE50AE361530983792C7271D0A49B18BA7`. The plaintext exactly matches
  SHA-512 of the pinned archive, its size, name and final LF. The signature
  reports 2026-07-17. The [original retrieval](../dash-intake/retrieval-01/references.json)
  was over HTTP. Preserve the signed bytes and the transport limitation.
- The [Debian descriptor](https://deb.debian.org/debian/pool/main/d/dash/dash_0.5.13.5-1.dsc)
  matches the [October observation](../dash-dossier/references.json). Its
  September 23 signature verifies with Andrej Shadura's certificate observed
  at [Debian's keyserver](https://keyring.debian.org/), primary and signer
  `83DCD17F44B22CC83656EDA1E8446B4AC8C77261`. Both SHA-256 entries match
  the downloaded files, including sizes. The original source is byte-identical
  to the retained archive. Debian's packaging delta stayed separate.
  This corroborates distribution of those bytes. Debian may have used the
  same upstream download. It supplies no independent assertion that Xu owns
  this release key or that Debian rebuilt the release from Git.

## What changed in the keyring?

The [observed keyring commit](https://kernel.googlesource.com/pub/scm/docs/kernel/pgpkeys/+/af808274cc6b33787ed6d0fdaf0beddbabdb3975)
has a verifiable detached commit signature after removing the Git signature
header. Recomputing both Git tree IDs and the six selected certificate blob
IDs connects the inspected keys to this snapshot. This is one keyring.
A signed snapshot containing its own verifier cannot establish its own trust.

| Person | Observed primary fingerprint | Evidence checked |
| --- | --- | --- |
| Greg Kroah-Hartman | `647F28654894E3BD457199BE38DBBDC86092693E` | Shared starting point, unapproved |
| Stephen Rothwell | `D41CA3ED5B30275CF5A01B055AD24211C060D1C8` | Greg certified Stephen, Stephen certified Xu |
| Jonathan Corbet | `50EBED48216A2F163FEE9C778DCE35563022E57A` | Greg certified Jonathan, Jonathan certified Xu |
| Theodore Ts'o | `3AB057B7E78D945C8C5591FBD36F769BC11804F0` | Greg certified Theodore, Theodore certified Konstantin |
| Konstantin Ryabitsev | `DE0E66E32F1FDD0902666B96E63EDCA9329DD07E` | Commit signing subkey `76BE5DB25271E1481E678C35B6C41CE35664996C` |

GnuPG checked the six selected certifications. These observations describe
individual signatures without assigning ownertrust or transitive authority.
The [kernel keyring guidance](https://korg.docs.kernel.org/pgpkeys.html)
requires an independently trusted starting point. Its example using Linus
Torvalds does not establish one for Origins.

The only change to Xu's binary certificate was a 566-byte certification at
offset 5011 from Stephen Rothwell, dated October 16, **after** the release.
Removing that packet recovers the entire earlier certificate byte for byte.
The primary, user ID and encryption subkey stayed the same. The observed
certificate shows no primary expiry or revocation. The keyserver copy from
keys.openpgp.org lacked a usable identity and failed verification. Debian's
keyserver returned no match for Xu. Neither supplied independent confirmation.

The keyring commit check emitted two KEYEXPIRED observations alongside
VALIDSIG. Expirations 1446574742 and 1525881230 map to older signing subkeys
3660699C99E05557 and 34BAB80AF9F247B8 in the isolated key listing. Neither
is the observed commit signer. Both warnings remain recorded. No time,
non-revocation, continuity or authority decision follows from gpgv's exit.

## Where do the files come from?

The [Dash ref](https://kernel.googlesource.com/pub/scm/utils/dash/dash/+refs/tags/v0.5.13.5?format=JSON)
again points directly to unsigned commit
`037bbdfd330017c368caf6242f977974123239b5`. No signed tag object was observed.
The [export](https://kernel.googlesource.com/pub/scm/utils/dash/dash/+archive/037bbdfd330017c368caf6242f977974123239b5.tar.gz)
and four listings reconstruct tree `a4c44c673810492f94904a8ac0ed3aab97eb385c`
from 85 files. Git object IDs check object relationships. SHA-256 compares
the actual bytes. The [file report](comparison.json) records Git modes
including type, release permissions and missing sides by absent fields.

- All 69 shared files match in bytes and permissions, including 65 under src.
  No submodules, links or unaccounted Git entries appeared. Both archives
  include src and src/bltin with mode 0755. Only Git contains src/funcs.
- The 16 Git-only paths comprise two ignore files, ChangeLog.O, autogen.sh,
  src/TOUR, three manual pages and eight src/funcs files. They are absent
  from the release. The src build list and EXTRA_DIST in src/Makefile.am
  omit these manuals, functions and TOUR.
- Five release-only files match lib/ files in the
  [Automake 1.16.3 original](https://deb.debian.org/debian/pool/main/a/automake-1.16/).
  INSTALL is 0644. compile, depcomp, install-sh and missing are 0755.
  Only install-sh also matched 1.16.5. None matched the
  [1.17 archive](https://mirrors.kernel.org/gnu/automake/automake-1.17.tar.xz).
  These comparisons establish byte overlap only. The Automake inputs are
  unauthenticated comparison material.
- The five remaining release-only files need independent reproduction or
  review. Makefile.in, src/Makefile.in and aclocal.m4 report 1.17.
  config.h.in names autoheader. These four have mode 0644. configure reports
  Autoconf 2.72 and has mode 0744. Headers cannot establish which tools ran.

## How to check this record

Use the [fixed offline replay](replay.py.txt) and [input digests](inputs.json)
from this revision. The retained private parent is work/dash-refresh-15.
It holds the original responses, retrieval commands, diagnostics, tool hashes
and the earlier replay inputs under replay/. Gitiles TEXT inputs use decoded
bytes, listings retain the response prefix and debsigner.gpg is the dearmored
public certificate. A newly generated export can differ in container bytes.
Do not repin in place. Use a stable, private physical absolute parent and a
new child on the observed Python 3.14.7, Git 2.54.0 and GnuPG 2.5.21 host.

```sh
umask 077
evidence=docs/evidence/dash-refresh
inputs="$PWD/work/dash-refresh-15"
out=$(mktemp -d "$inputs/check.XXXXXXXX") || exit 1
python3 -B "$evidence/replay.py.txt" "$inputs" "$out/home" >"$out/result" 2>"$out/log" &&
    cmp "$out/result" "$evidence/comparison.json"
```

The replay only reproduces this observation. It requires even the two specific
expiry warnings for the commit. It has no acceptance path. No network, checkout,
source execution or global keyring is needed. Never use these inputs as a
general verifier or a release gate.

The earlier negative controls passed again. Injecting ref, commit, listing,
export membership, file byte, permission, archive or expected signer changes
into the comparison functions stopped replay. All 79 release file hashes and
owner executable bits agree with the historical report.

Preserved failures include the initial network restriction, an unneeded
truncated graph listing, an unfollowed log redirect, missing-key verification
and mirror timeouts. The comparison used Debian originals after the timeouts.
A GnuPG .part output and rejection of the standard NUL regular-file type
stopped the first two replays. Separate plaintext and status descriptors and
the existing intake type rules resolved them. Repacking a negative fixture
stripped Git type bits, so the missing-file control instead omitted a member
in memory after parsing.

## What would unblock trust?

1. Cam needs an out-of-band record binding the full fingerprint to Dash
   release signing, including reviewer, channel, date and scope. An already
   trusted anchor needs a reviewed path and project-specific authorization.
   Recheck control changes, revocation and expiry with an accepted clock and
   verifier. No permanent delegation to future releases is implied.
2. Obtain separately authenticated evidence binding this release to the exact
   commit. Recheck the tree, omissions and generated files against that binding.
   If unavailable, keep the source on hold.
3. Record the explicit owner decision under the [intake contract](../../contracts/DASH-INTAKE.md).
   License, advisory and execution reviews remain separate. This work changes
   no package metadata, release pin, client, installer or trust store.
