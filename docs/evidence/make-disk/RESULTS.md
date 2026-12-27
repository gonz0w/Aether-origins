# GNU Make 4.4.1 development disk

On 2026-12-15, Aether's [four-boot trial](https://github.com/gonz0w/Aether/issues/293#issuecomment-7746111066)
used the [Origins record](../../../packages/base/make/4.4.1/source.kv)
from `2d8d11d` with a separately supplied offline archive. The host
verified the private stage and packed a 651-sector read-only disk.
The guarded build applied no Make patch. Source verification remains
deferred under the [original signature and license findings](../make-bootstrap/RESULTS.md#source-and-license-scope).

| Input or result | SHA-256 |
| --- | --- |
| Entire source.kv | `3e7e05c44a6db49858474c536f9c3403157ff9d02d62c2e07a4ebe7f414bd3f3` |
| make-4.4.1.tar.gz | `dd16fb1d67bfab79a72f5e8390735c49e3e8e70b4945a15ab1f81ddb78658fb3` |
| Stripped Aether ELF | `83845b9083275bd7759da60cb49263dddbb0935eca86875a462f508e6074d82f` |
| Package disk | `5866d45b24ed2f49f25a1991eb0bfcb32679ee6acf5cd95a23edddf716585ed5` |
| AENFS016 ISO | `d4b4e867e9266286d478be3a60c2ae6b5ac7449440f4828cb3a33ff8f5659777` |
| Four-boot receipt | `197e2f25a78b87458b7ae39b1a26a8937a73353dea9e4dd73e179e89b84ab193` |

## Consumer evidence

The guest used Aether `50f2505`, one ISO without Make, no NIC and one
disposable pool. Each boot reopened the preceding clean export after
the first. Only boot 3 had the separate package disk attached.

| Boot | Observed result |
| --- | --- |
| 1 | Imported and verified bytecount and wc. Saved a home file. |
| 2 | Read the saved file, imported toybox-dev and exercised grep and cut. |
| 3 | Make was absent. One import succeeded, duplicate import failed, and verification passed. Disallowed flags failed. |
| 4 | No import. Verified all four packages, read the saved file and ran bytecount. |

On boots 3 and 4, `/pkg/make --version` printed GNU Make 4.4.1 and
exited 0 with permission warnings for TMPDIR and getcwd. The
[launcher](https://github.com/gonz0w/Aether/blob/0db712c96a3f726d98aaa31740103b2f022efd18/userland/experiments/filesystem-service/fd-hash-env.c#L47-L51)
restricts Make arguments. This trial covered no Makefile, compiler,
general working directory or build shell. The [C build](../../../packages/BUILD-TOOLS.md#first-c-build)
still needs those facilities and target tools.

After the trial, two engine profiles passed host checks against the
installer update. [PR #296](https://github.com/gonz0w/Aether/pull/296)
merged as `0db712c` with the reviewed `6fff560` tree. Both
[PR checks](https://github.com/gonz0w/Aether/actions/runs/49682228966)
and [main checks](https://github.com/gonz0w/Aether/actions/runs/49682482794)
passed. The later revisions had no additional guest trial.

## Guarded SDK

The [musl 1.2.6 record](../../../packages/base/musl/1.2.6/source.kv)
matches the source digest in the SDK and service receipts. The SDK's
231 member hashes, including 217 paths under `include/`, agree with
the service manifest. Reconstructing the [builder's manifest](https://github.com/gonz0w/Aether/blob/0db712c96a3f726d98aaa31740103b2f022efd18/sys-init/scripts/build-development-make.py#L41-L46)
from those entries gives the same SHA-256 as the Make fit,
`42d77bdc51cad2eb2f05a5cc39d63f675d5897681d688c37c623024658ff0e14`.
Omitting any one of `crt1.o`, `crti.o`, `crtn.o` or `libc.a` changed
that digest. This comparison used retained receipts after cleanup.

The [Make link](https://github.com/gonz0w/Aether/blob/0db712c96a3f726d98aaa31740103b2f022efd18/sys-init/scripts/build-development-make.py#L65-L75)
used the SDK's startup objects and libc with workload-specific
[providers and wrappers](https://github.com/gonz0w/Aether/blob/0db712c96a3f726d98aaa31740103b2f022efd18/userland/experiments/filesystem-service/r1-zsh-source.py#L400-L455).
The manifest lists no compiler-rt builtins archive. The
[compiler-rt source record](../../../packages/base/compiler-rt/21.1.8/source.kv)
is still deferred. A native toolchain needs its own reviewed runtime
selection. The successful Make probe cannot qualify arbitrary C programs.

## Origins check

The [consumer](https://github.com/gonz0w/Aether/blob/0db712c96a3f726d98aaa31740103b2f022efd18/pkg-mgr/origins_make.py#L47-L63)
checks the entire record before parsing it. Use the reviewed digest from
the trial when comparing a checkout. A digest calculated only from the
incoming record cannot establish approval.

Run `python3 -B tests/test_make_intake.py` from the Origins root.
The [archive tests](../make-bootstrap/intake-green.log) still cover
the separate intake path. In a disposable copy, swapping the first two
lines preserved all fields but changed the record digest to
`fdf84d4896b760497bbae37df115979dbab0e79eea7feb790f35b487feedf1df`.
The previous field checks accepted that copy. The added digest assertion
rejected it and both tests passed on the unchanged record. No upstream
code or installer ran in this check.
