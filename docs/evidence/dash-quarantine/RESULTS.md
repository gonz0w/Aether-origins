# Dash 0.5.13.5 signed checksum replay

2026-12-17. SPDX-License-Identifier: BSD-2-Clause.

**Hold.** Cam selected this evidence path in [issue 15](https://github.com/gonz0w/Aether-origins/issues/15).
No key was enrolled. The [source record](../../../packages/base/dash/0.5.13.5/source.kv)
remains deferred. The [observations](observation.json) identify the exact
inputs and tool results. This isolated replay uses historical evidence.
It is separate from the [synthetic fixture](../../contracts/QUARANTINE.md).

## What matched

The [October 4 certificate](../base-closure/retrieval-07/references.json)
and [October 19 certificate](../dash-intake/retrieval-02/references.json)
decoded to identical bytes. Their two revisions match the corresponding
[earlier](../base-closure/retrieval-06/references.json) and
[later](../dash-intake/retrieval-01/references.json) retained keyring heads.
Both observations come from the same kernel developer keyring. They count
as one source of key evidence.

The observed primary and signing fingerprint was
`9F9D45FE50AE361530983792C7271D0A49B18BA7`. The signed message from
the [upstream checksum retrieval](../dash-intake/retrieval-01/references.json)
verified under that certificate. The verifier's entire plaintext matched
the SHA-512 computed over the independently SHA-256-pinned archive, its
261540-byte size, filename and final LF. We rechecked all four retained
store objects by digest. No archive contents were unpacked or run.

## How much of the release can we compare?

The retained [Gitiles observations](../dash-dossier/references.json)
point from v0.5.13.5 to commit `037bbdfd330017c368caf6242f977974123239b5`.
They supply a root tree listing and no signed tag object. The
[comparison](tree.json) covers all 79 archive files by SHA-256 and
owner executable state. It uses Git object IDs only to compare the four
common top-level files with that historical listing.

- COPYING, ChangeLog, Makefile.am and configure.ac match by blob ID and
  owner executable bit.
- Nine files only appear in the release root. Review INSTALL, Makefile.in,
  aclocal.m4, compile, config.h.in, configure, depcomp, install-sh and
  missing. Their presence alone establishes neither tampering nor safety.
- The Git listing alone has .gitignore, ChangeLog.O and autogen.sh.
- The src subtree listing is missing. All 66 archive files under src
  remain unassessed against Git, including src/Makefile.in.

The [comparison script](compare.py.txt) takes the same absolute archive
path as the replay. Run it with Python 3.10+ from this checkout and compare
stdout to tree.json. It uses the existing bounded reader in memory and
`git hash-object --stdin` without writing objects. This comparison cannot
authenticate a revision or explain the generated files.

## Controls and limits

| Case | Observed result |
| --- | --- |
| Original message | Exit 0, one GOODSIG and one VALIDSIG for the observed primary |
| Changed checksum | Exit 1, BADSIG |
| Empty explicit keyring | Exit 2, NO_PUBKEY |
| Unsigned checksum | Exit 2, NODATA |
| Altered fingerprint, duplicate status sequence, expired or revoked status, extra payload or nonzero exit | Rejected by the replay predicate using synthetic changes to the successful result |
| Missing gpgv | Injected missing executable stopped the replay before any verifier command |

GnuPG's [gpgv documentation](https://www.gnupg.org/documentation/manuals/gnupg/gpgv.html)
explains the trust assumptions for its supplied keyring. Rejecting an
expiry or revocation warning cannot establish current key validity.
The [kernel keyring procedure](https://korg.docs.kernel.org/pgpkeys.html)
also requires a trust decision. A separate peer review can reproduce this
comparison. It cannot establish the human signer's identity. The two
observations give no fresh revocation information, trusted time, independently
authenticated bootstrap or signed Git tag. No release-to-tag comparison,
license disposition or advisory clearance occurred.

## Reproduce the observation

The [replay script](replay.py.txt) is a host evidence artifact scoped to the
recorded GnuPG binaries and retained inputs. Use a new directory under a
stable private parent, the recorded checkout and a physical absolute path to
the pinned archive. No automatic installation or dependency on the original
archive location is part of the ordinary checks.

```sh
python3 -B docs/evidence/dash-quarantine/replay.py.txt "$archive" "$new_root"
```

Require exit 0 and the final hold record. Inspect retained files on any
failure. The script creates its own private store and GnuPG home, passes
the explicit public keyring, disables agent startup for dearmoring and
uses no user keyring. The first attempt found a .part output file despite
the verifier's successful exit. The corrected replay separated signed
plaintext, status and diagnostics on different descriptors. Both attempts
and the separate missing-tool control remain in private local evidence.

Before any change to trust, independently confirm the full primary
fingerprint, source scope, current revocation evidence and trusted time.
Record the reviewer, channel and date. Obtain separately authenticated
revision evidence for tree comparison or leave the gap open. The
[existing dash decision](../../contracts/DASH-INTAKE.md#source-trust-decision-ready-for-review)
still requires explicit owner action.
