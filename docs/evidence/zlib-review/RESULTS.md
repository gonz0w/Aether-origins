# zlib 1.4 source approval review

2026-12-18 UTC, observed host date only. SPDX-License-Identifier: BSD-2-Clause.

**Corroborated bytes. Hold admission and execution.** This
[#17](https://github.com/gonz0w/Aether-origins/issues/17) review uses the existing
[base/zlib 1.4 pin](../../../packages/base/zlib/1.4/source.kv). It is a bounded
C library with a public release signature, a separate tag and distribution
records. It exercises the approval factory independently of parked Dash.
Earlier pkg-mgr library fixtures give no credit to this version. No package
source, record, trust setting or release pin changed.

## Exact subject and custody

| Input | Observed identity |
| --- | --- |
| zlib-1.4.tar.gz | 1507140 bytes, SHA-256 `02dd159783677a749c04adbdd02b55b8a2bcc7e054f51b76b549199a916ad584` |
| [Tag v1.4](https://api.github.com/repos/madler/zlib/git/tags/dd9d5c2d62b52e8acb0e678de5768087eedce914) | `dd9d5c2d62b52e8acb0e678de5768087eedce914` |
| [Commit](https://github.com/madler/zlib/commit/99623ef7097352da7993ba614161fd6a311e046e) | `99623ef7097352da7993ba614161fd6a311e046e`, tree `778b4470793b6c13300545c8b8ef1ab7ce5986a0` |
| Observed primary and signer | `5ED46A6721D365587791E2AA783FCD8E58BCAFBA`, no enrollment |

The [creator download](https://zlib.net/) matches the [Alpine copy](https://distfiles.alpinelinux.org/distfiles/edge/zlib-1.4.tar.gz)
exactly. Alpine's recorded SHA-512, Homebrew's SHA-256, Nixpkgs' encoded
hash and the [release asset digest](https://github.com/madler/zlib/releases/tag/v1.4)
agree. The [input manifest](inputs.json) records the original URLs and digests.
These observations share release origin.
The xz archive selected by several distributions has a different digest.
The replay compares its full member inventory with gzip and gives no extra
custody vote for a different compressed artifact.

## What stops admission

1. **Authority and independent provenance.** The gzip and xz detached
   signatures and annotated tag all use DSA with SHA-1. The observed GnuPG
   2.5.21 defaults report mathematically valid signatures with undefined
   trust using each of the creator, Arch and Ubuntu key copies. In separate
   processes rejecting SHA-1, all nine checks fail. These are signatures
   on the actual reviewed inputs. [OpenPGP hash guidance](https://www.rfc-editor.org/rfc/rfc9580.html#section-9.5)
   gives no basis to grandfather these new signatures. No settings were
   weakened. The [GitHub status](https://docs.github.com/en/rest/git/tags)
   is `bad_email` on this tag. The tagger address differs from the observed
   identity. Resolve that attribution discrepancy before relying on the key.
   Preserve the strict failure. No evidence of an archive substitution was
   established. One signer across multiple copies remains one signer.
   Neither signature by itself binds both identifiers. No independently
   authenticated distribution mapping was found. No gap exception, trusted
   clock, revocation, rotation or current ownership approval is available.
2. **Reference tree.** Git reproduces the tag, commit and tree IDs. Every
   one of the 271 Git file objects is checked. All 263 release files match
   in bytes and executable state. The Git archive carries an extra group
   write bit compared with the release. The [report](report.json) records
   all eight omitted files, the two omitted Git directories and two empty
   test directories unique to both release archives. No extra release
   file is accepted. Cross-format agreement cannot establish independent
   derivation or authenticate generated files. Review omissions and
   release preparation under independently verified authority.
3. **Published advisories.** The [creator's release notes](https://zlib.net/)
   describe CVE-2026-85091 and CVE-2026-4738 among the changes in 1.4.
   The [CNA record](https://www.cve.org/CVERecord?id=CVE-2026-85091)
   lists an affected range ending at 1.3.2. Keep the separate contrib
   scope visible. The [Debian tracker](https://security-tracker.debian.org/tracker/source-package/zlib)
   lists CVE-2023-45853 as open. Review bundled MiniZip separately even
   if excluded from a proposed core build. Debian package dispositions
   for CVE-2026-22184 and CVE-2026-27171 cannot clear the vanilla archive.
   Empty GitHub query results and a zero-match NVD CPE query are incomplete
   coverage. No full, fresh advisory or malicious-package feed decision,
   supported exclusion, withdrawal review or support horizon was established.
4. **License and dependencies.** Preserve the zlib LICENSE, acknowledge origin,
   mark any altered versions and retain the notice. The original archive also
   contains separate dotzlib and MiniZip terms. A core-only payload does not
   remove obligations for a distributed source archive. Review every bundled
   component and generator. The observed Makefile.in defaults include static
   and shared builds and example programs. Propose the core library and
   headers only for further review. Bind the build shell, configure inputs,
   make, compiler, archiver, linker, headers, target libc, generated headers,
   options and consumers before approval. No recipe or target was selected.
5. **Owner and batch gates.** The private offline coverage index reports one
   source ID for this digest, unclassified role, unknown vendoring and
   coverage, and deferred verification. It does not resolve reverse
   dependencies or scan feeds. Require all [source gates](../../contracts/SOURCE-CONFIDENCE.md)
   and an exact [human decision](../../contracts/DECISION-DRAFT.md).
   [Build evidence](../../contracts/BUILD-EVIDENCE.md) comes later. No
   emergency deployment, implicit shell, build or signing authority follows.

## Offline replay

The [fixed replay](replay.py.txt) checks the 33 zlib and 37
[shell inputs](../shell-providers/inputs.json) in private storage. It uses
the preserved checkout, Python 3.10+, pinned Git and GnuPG binaries and a
fresh private output directory. It never executes source or extracts paths.
From the physical checkout root run

```sh
set -eu
umask 077
p="$PWD/work/base-review-16"
e=docs/evidence/zlib-review
out=$(mktemp -d "$p/recheck.XXXXXXXX")
python3 -B "$e/replay.py.txt" "$p" "$out/verify" >"$out/report" 2>"$out/log"
cmp "$out/report" "$e/report.json"
python3 -B tools/source_coverage.py >"$out/consumers.json"
```

Retain original failures, including initial sandbox DNS, missing pkgsrc,
FreeBSD port, MacPorts, Gentoo gzip and attestation endpoints. A failed
lookup earns no credit. The first full comparison assumed identical
directory membership. It stopped at an empty release test directory. The
revised check enumerates both exact exceptions and rejects contents.
Keep verification logs private. Missing or changed inputs stop replay.
