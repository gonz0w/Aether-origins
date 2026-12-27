# Dash trust anchor candidates

2026-12-17 Denver, host observation. SPDX-License-Identifier: BSD-2-Clause.

**Hold. No enrolled keys.** For [#15](https://github.com/gonz0w/Aether-origins/issues/15)
we found a direct certification of the Dash signer predating this release by
almost fifteen years. Both available copies of the signer's certificate fail
when the verifier rejects SHA-1. The [previous comparison](../dash-refresh/RESULTS.md)
still describes the archive and the unsigned Git revision.

## Which identities can we check independently?

| Role for review only | Full primary fingerprint | Observed evidence |
| --- | --- | --- |
| Ben Hutchings, first choice for an identity witness | `AC2B29BD34A6AFDDB3F68F35E7BFC8EC95861109` | Direct SHA-256 certification of Xu's user ID dated 2011-10-25 |
| Greg Kroah-Hartman, corroborating witness | `647F28654894E3BD457199BE38DBBDC86092693E` | Certified Jonathan Corbet on 2026-05-11, who certified Xu on 2026-05-12 |
| Herbert Xu, proposed signer for this Dash release only | `9F9D45FE50AE361530983792C7271D0A49B18BA7` | Signed the exact checksum on 2026-07-17 |

We prefer checking Hutchings first because his certification is direct and
we can verify it without any certificate from the kernel keyring. We reproduced
it with the Debian copy of his key and the Ubuntu copy of Xu's. No transitive
or project-specific authority follows from a certification. Dates are signed
claims, without an independent clock or proof of historical custody.

- [Debian's 2021 Linux source descriptor](https://deb.debian.org/debian/pool/main/l/linux/linux_5.10.28-1.dsc)
  binds the SHA-256 and size of the [packaging archive](https://deb.debian.org/debian/pool/main/l/linux/linux_5.10.28-1.debian.tar.xz).
  Its signature verifies with subkey `4644409808C171E05531DDEE054CB8F31343CF44`
  of `04A4407CB9142C23030C17AE789D6F057FD863FE` using copies from
  [Debian](https://keyring.debian.org/) and keys.openpgp.org. GnuPG reports
  undefined trust. Two copies of one uploader key supply one signature.
- That archive's debian/upstream/signing-key.pgp contains both witness keys.
  Their primary packet bodies match the kernel copies and, respectively,
  [Debian's Hutchings key](https://keyring.debian.org/pks/lookup?op=get&search=0xAC2B29BD34A6AFDDB3F68F35E7BFC8EC95861109)
  and [Arch's Kroah-Hartman key](https://gitlab.archlinux.org/archlinux/packaging/packages/linux/-/raw/main/keys/pgp/647F28654894E3BD457199BE38DBBDC86092693E.asc).
  [Kernel.org](https://www.kernel.org/signature.html) lists the same Greg
  fingerprint. These are Linux packaging records. They establish neither
  Dash release scope nor current key validity.
- The kernel copy of Hutchings's certificate matches blob
  `c4307726bcfb56bb969d89a8473d85c1fcf63a53` in the previously checked
  [keyring snapshot](https://kernel.googlesource.com/pub/scm/docs/kernel/pgpkeys/+/af808274cc6b33787ed6d0fdaf0beddbabdb3975/keys/).
  The [Ubuntu keyserver](https://keyserver.ubuntu.com/pks/lookup?op=get&search=0x9F9D45FE50AE361530983792C7271D0A49B18BA7)
  and kernel copies of Xu's primary key match. Their certifications differ.
  Ubuntu's Corbet certification dates to 2011 and uses SHA-1. GnuPG rejected
  it. Only the kernel copy supplied the observed 2026 SHA-512 certification.
  The two copies were checked separately. We did not merge them or infer
  freshness from the newer signature.

## Why the stricter check stops

The creator's signed message uses SHA-512. With GnuPG 2.5.21 defaults, both
copies verify the exact retained plaintext with undefined trust. With
`--weak-digest SHA1` in a fresh isolated process, GnuPG rejected Xu's 2011
user ID self-certification and encryption subkey binding, marked the primary
invalid and returned exit 2 with ERRSIG and NO_PUBKEY for the checksum on
both copies. The encryption subkey did not sign the checksum. Hutchings's
third-party certification still checked successfully. It cannot replace
the signer's own binding. This observation gives no evidence of tampering.

The [OpenPGP hash guidance](https://www.rfc-editor.org/rfc/rfc9580.html#section-9.5)
limits reliance on old SHA-1 signatures. We lack continuous custody.
The strict check is a research control. It changes no global verifier policy.
The earlier [gpgv](https://www.gnupg.org/documentation/manuals/gnupg/gpgv.html)
result cannot decide expiry or revocation.

## How to establish an Origins anchor

1. Start outside this repository and the retrieved bundle. Prefer a live
   check with Xu over an independently established contact channel. Another
   route is a reviewer with a previously authenticated public key for Hutchings
   and evidence of how that identity was verified. Ask the contact to supply
   the full fingerprint independently before comparing it with the table.
   Record who verified whom, channel provenance, date, time source and scope
   privately. A fresh copy from the same directory adds no authority.
2. Obtain current public certificate material with a modern self-certification.
   Check the full fingerprint, user ID, signing permissions, issuer, validity,
   revocations and control changes at signing and at review with an accepted
   verifier and clock. Preserve both versions. Suspend on mismatch, unknown
   status or rotation. Recheck every link, including intermediates. Never
   silently adopt a replacement key or relax a digest check.
3. Obtain a signed statement from the confirmed creator explicitly binding
   Dash 0.5.13.5, archive SHA-256
   `40090101a2a491f13e901d3d48e90414f26634628b9bfff35ff540363c227a7d`
   and Git commit `037bbdfd330017c368caf6242f977974123239b5`, or equivalent
   independently authenticated revision evidence. Preserve the original
   statement and recheck the tree, omissions and generated files.
4. Cam records the explicit decision, evidence digests, authorized purpose,
   exact subject, limits, expiry and conditions for suspension or replacement.
   Keep a witness limited to confirming identity. Keep release signing limited
   to this archive. No authority extends to future versions, other packages,
   Origins publication roots or local installation. Recheck at use.

## Reproduce the observation

The [offline replay](replay.py.txt) takes the private work directory and a
new absolute output path under a stable, operator-controlled private parent.
Use the recorded Python 3.14.7 and GnuPG 2.5.21 host. The [input hashes](inputs.json)
cover the private dash-anchors-15 responses, including decoded ben.asc.
The [prior manifest](../dash-refresh/inputs.json) covers the dash-refresh-15
inputs. The [result](observation.json) records SHA-256 of each selected
525-byte public key packet body, excluding the three-byte framing. All packet
offsets are specific to the pinned bytes and were checked with GnuPG.
No keys are imported into personal stores. No archive member runs.

```sh
umask 077
evidence=docs/evidence/dash-anchors
out=$(mktemp -d "$PWD/work/dash-anchors-15/check.XXXXXXXX") || exit 1
python3 -B "$evidence/replay.py.txt" "$PWD/work" "$out/home" >"$out/result" 2>"$out/log" &&
    cmp "$out/result" "$evidence/observation.json"
```

Success requires reproducing both strict rejections and the hold. The
missing-input, changed certificate, wrong full fingerprint, wrong date,
older certification, wrong verifier key and altered packaging controls
all stopped. Keep failed runs. The first replay exposed the differing
Corbet certifications. An initial altered-archive control collided with
existing plaintext output and was isolated in a new directory. Other
retained failures include the initial network restriction, an early read
before download completion, a truncated uploader response, unavailable
upstream HTTPS and Web Key Directory endpoints and an empty Mailvelope
lookup. Absence of revocation information cannot clear the hold.
