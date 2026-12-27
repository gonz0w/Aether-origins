# CPython 3.14.11 attestation search

SPDX-License-Identifier: BSD-2-Clause

**Hold. Zero of two qualifying statements.** This
[#29](https://github.com/gonz0w/Aether-origins/issues/29) follow-up
reviews the [Meson interpreter](../build-source/RESULTS.md#cpython-for-meson).
It covers only `Python-3.14.11.tgz` (31,546,553 bytes), SHA-256
`f5ef0f2eee3292c1f4bc08318f5325fa1fbb050d1f1182ec44f261492281a1c4`
and Git commit `28de0e370c679378fe11ef1de8aecc6df1329e99`.
The [reconstruction](../cpython-reconstruction/RESULTS.md) reproduced
the expanded tar again. This result gives Origins its own content
comparison. It does not authenticate anyone else's derivation.

## What the signatures cover

On 2026-12-21 (host UTC, no trusted time claim), the release page,
[signing identities](https://www.python.org/downloads/metadata/sigstore/),
Sigstore bundle, SPDX file, Git ref, tag and commit matched the
[previous observations](../build-source/inputs.json) byte for byte.
The [release directory](https://www.python.org/ftp/python/3.14.11/)
offers the certificate, detached signature, bundle and SPDX file next
to this gzip. The detached signature and certificate are the same ones
inside the bundle. Offline verification succeeded for the exact archive,
`hugo@python.org` and issuer `https://github.com/login/oauth` under the
previous **unenrolled** root snapshot.

- Rekor's v1 digest query returned one ID. The [entry by index](https://rekor.sigstore.dev/api/v1/log/entries?logIndex=4299638053)
  and [entry by ID](https://rekor.sigstore.dev/api/v1/log/entries/108e9186e8c5677acf6b159db1344c96a2948128ba68a5f11a3d27eef55c52dcdaf0e9a24e6dcdd8)
  have the same log ID, index, integration time and signed body as the
  bundle. The signed entry timestamps differ in bytes. Both returned
  promises and their inclusion proofs verified separately. They witness
  one `hashedrekord` for the archive signature. It contains no revision.
- The SPDX CPython row names the gzip and its digest. The document lacks
  the full commit. The creator tool revision belongs to release-tools.
  The SPDX digest query returned an empty array. A separate signature
  URL returned HTTP 404. Neither observation establishes global absence.
- Both [tag](https://api.github.com/repos/python/cpython/git/tags/6420fbb94085c287032273048a8894732872529b)
  and [commit](https://api.github.com/repos/python/cpython/git/commits/28de0e370c679378fe11ef1de8aecc6df1329e99)
  are unsigned. The generic instructions in [PEP 101](https://peps.python.org/pep-0101/)
  discuss signed tags. The [observed tooling](https://github.com/python/release-tools/blob/f76cd4e261f8be20a906c4df0004cc2cfa6ae834/release.py#L846-L885)
  also permits an unsigned annotated tag. A procedure cannot establish
  a signature on a particular object.

## Downstream evidence

| Records reviewed | Why no credit |
| --- | --- |
| [Homebrew change](https://github.com/Homebrew/homebrew-core/commit/02369b4c7eb8173e3cbab1d950dd1a6df4a7686d) and [update](https://github.com/Homebrew/homebrew-core/pull/330601) | The formula pins this gzip. The automated bump provides no comparison with the CPython commit. Homebrew's reviewed attestation code checks bottles. |
| [pyenv change](https://github.com/pyenv/pyenv/commit/95ad98b5f4715b8aa99ab57d2cd21afe9b6417e3) and [update](https://github.com/pyenv/pyenv/pull/3698) | The fallback gzip hash matches. The preferred xz is another object. The Python 3.14 verification hook is a post-install check. |
| [Spack recipe](https://github.com/spack/spack-packages/blob/develop/repos/spack_repo/builtin/packages/python/package.py) and [history](https://github.com/spack/spack-packages/commit/fb9edcc5b6d58ff52640355c7fdaaa46a7a9592f) | The observed recipe pins the gzip. The update message cites fixes, including another Python commit. We did not bind the moving recipe to the historical tree. |
| Docker Official Images, MacPorts and Astral's standalone build | These records select SHA-256 `700b6544c39dab58dcde2d9358e77a3408995aa1bf9fa6eb51105432fe4e6335` for the xz. Wolfi checks out a different revision. |

We reconstructed the three packaging commit IDs from their signed payloads
and matched the Homebrew and pyenv recipe blob IDs to the API changes.
GitHub reports valid commit signatures. We did not independently
authenticate those signers or their trees. None of the reviewed payloads
binds the required CPython revision. pyenv and Spack list GitHub as
committer. Distinct recipe owners alone establish no independent authority.

## Lookup limits

The [input manifest](inputs.json) records 43 pinned responses and seven
unavailable requests from the three public acquisition passes. Separate
GitHub checks used the existing CLI. The anonymous organization lookup
returned 401 and the authenticated bulk lookup for Python returned 404.
GitHub CLI 2.98.0 then queried the selected gzip with
`gh attestation download --owner OWNER --limit 30`. Python, Homebrew,
pyenv, spack, astral-sh, conda-forge, actions, wolfi-dev and docker-library
all returned 404. These are unavailable results. [GitHub visibility](https://docs.github.com/en/rest/orgs/attestations)
depends on the caller's access. The search covers the named endpoints
only. No new access was requested.

As a positive control, the same CLI retrieved one LLVM CMake 21.1.8
bundle for its own digest (bundle SHA-256
`8d9c9b018109cad30fdd63c15dd77f4923d447c1dddae907e48aaff935d348ef`).
The [prior verification flags](../build-source/RESULTS.md#offline-replay)
with that bundle accepted the expected revision and rejected the 23.1.8
revision. This validates the control path only.

## Offline replay

Use the retained private responses on the original host. Run the
[content replay](../cpython-reconstruction/RESULTS.md#private-replay)
and [original signature controls](../build-source/RESULTS.md#offline-replay)
first. Then, from the checkout root, run the [scope checks](replay.py.txt)
and [receipt checks](verify.cjs.txt) separately with Python 3.14.7 and
the previously measured Node 26.8.1 and Sigstore verifier 3.1.1.

```sh
set -eu
review="$PWD/docs/evidence/cpython-attestations"
python3 -B "$review/replay.py.txt" "$PWD/work/cpython-attest-29"
cd work/cpython-attest-29
env -i PATH=/usr/bin:/bin /opt/homebrew/bin/node < "$review/verify.cjs.txt"
```

Require a hold, two verified reads of log entry 4299638053 at tree size
4225160524 and rejection of altered promises and incomplete inclusion
paths. Preserve the initial DNS refusal, unavailable responses and any
new failures. Stop on input drift. Review new evidence separately.
The ordinary gate needs no private receipts or network access.

## What can change the decision

Resume for original signed statements covering this exact selection
and showing how each authority compared the archive with the revision.
Require a verified creator plus an independent distribution, or two
independent trusted distributions with explicit review of the creator
gap. Check shared control, derivation, signing infrastructure, scope,
bootstrap, time, validity and revocation under [source confidence](../../contracts/SOURCE-CONFIDENCE.md).
No new signer, exception, policy or pin was adopted. Support, license,
closure, withdrawal, dated advisory coverage and Cam's decision remain
separate gates. [Batch execution](../../contracts/BUILD-EVIDENCE.md#plan-the-first-real-batch)
remains blocked in [#12](https://github.com/gonz0w/Aether-origins/issues/12).
