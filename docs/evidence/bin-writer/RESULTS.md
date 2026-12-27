# Vanilla bin-writer on Aether

SPDX-License-Identifier: BSD-2-Clause.

**The installed copy passed a cold boot on 2026-12-21.** GNU Make and
TinyCC built the unmodified source inside Aether. After a timeout in the
[first attempt](#first-boot-stopped-during-make-import), a separately
approved [four-boot trial](#guest-build-and-cold-boot) used a new disk
and the same compiler image. This was a local development installation.

## Package inputs

For [Origins #28](https://github.com/gonz0w/Aether-origins/issues/28)
we compared the [bin-writer selection](../../../packages/base/zlib/1.4/README.md#vanilla-bin-writer)
from Origins zlib 1.4 with the source used by Aether at
`450a49d3e496268c7bdafe16ec2dd2ad25f9a354`. The stock
[launcher](https://github.com/gonz0w/Aether/blob/450a49d3e496268c7bdafe16ec2dd2ad25f9a354/sys-init/scripts/run-development.py)
takes zlib 1.3.2. Both [archive pins](../puff/RESULTS.md#offline-source-comparison)
were checked separately. The original C file, puff.h, README and
top-level LICENSE matched byte for byte across these releases.
The [source hold](../zlib-review/RESULTS.md) remains in effect.

| Guest file | Bytes | SHA-256 |
| --- | ---: | --- |
| src/bin-writer.c | 748 | `3e425db304213f97b268a5372b606224e3ea72f3728d277e640bdc1ec5315cd8` |
| Makefile | 87 | `2a606db9ed8dffd299c427abd6a73c31f568f7b3acead83285a981e2c3cb5efe` |

The [offline checker](../../../tools/check_puff.py) uses the existing
bounded archive reader. The [host tests](../../../tests/test_puff.py)
cover selection, changed sources and notices, incorrect recipes, archive
and path refusals, and the original puff default. We separately decoded
the launcher’s quoted input and compared both files with the selected
bytes before launch. The archives stayed on the host.

## Isolated compiler image

The host prepared one plain `--with-cc` image offline. Its SHA-256
matched the [comm trial](../comm/RESULTS.md#isolated-development-trial)
at `dfbc8a66b9f78bfcf48a80423e8a7a2e45b8668f9922a334d859c7032bfe5faf`.
We checked the linked TinyCC 0.9.27-62c30a4a, runner and GNU Make
4.4.1 against the boot data. The ISO contained no bin-writer source.
The host did not compile a bin-writer executable.

The filesystem controls and 13 compiler image tests passed, including
the source transfer, archive selection and altered evidence checks.
Eight compiler builder tests passed. The other 15 required a separate
host compiler control and were skipped.

The reviewed plan used QEMU 11.1.1 with x86-64 TCG, one CPU, 256 MiB,
no network adapter and no shared mounts. Each stage allowed 60 seconds
to the first prompt, 330 for the session and 360 overall. The first stage
received a pool seed. The second stage would have supplied the zlib
archive to the host launcher.

## First boot stopped during Make import

After separate preflight review, the launcher ran `writer-seed` once.
The first prompt arrived after 48.09 seconds. The capture includes the
echo of `pkg import make` and its status request. The launcher recorded
33 accepted input bytes. It received no install message, status, second
prompt or guest time sample.

The [serial controller](https://github.com/gonz0w/Aether/blob/450a49d3e496268c7bdafe16ec2dd2ad25f9a354/sys-init/scripts/persistent_zsh_serial.py)
reserves nine seconds of the session budget for shutdown. It reported
`serial session deadline` and stopped QEMU after 321.03 seconds on the
monotonic clock. The host UTC interval spanned 1,769 seconds. This
difference does not establish the cause of the delay. The host confirmed
complete capture, end of both streams and process group exit. QEMU’s
zero exit status followed a host stop signal. It cannot establish
guest success.

There was no guest halt or confirmed filesystem export. The stopped
disk differs from the seed. Its contents are uncertain. Do not resume
this disk or infer a successful Make import. The first trial ended
before source transfer. We retained the failed session for diagnosis.

| Retained identity | SHA-256 |
| --- | --- |
| Initial pool | `51d81033f4f9f411f80049a4a3c90f4648c36708fdfc7845fb83763c5234f5d2` |
| Stopped disk without export | `043b85e565ffe0273da3eb2a0dc120c60edc51300ab5b2031434d7582904f366` |
| Serial capture | `e4ba4e936c6865c1e4c548437370bfbaf7b1a44d966a89efd8b644fc02651526` |
| Launcher result | `698b3a99b04935503bf76a33be01bb0fc9a953ccd0b11cf40e7dced56655ba2a` |

## Guest build and cold boot

We rechecked both archives, the transfer bytes, the linked compiler,
runner and Make, and the unchanged ISO. After separate preflight review
we started from the initial pool on a different disk. The host checked
AC power and requested idle and system sleep prevention with
`caffeinate -is` for each boot. The original time limits applied.

1. The guest installed GNU Make 4.4.1 and created the source directory.
2. The launcher sent the 87-byte Makefile and 748-byte C file. The
   guest reported both lengths and verified the installed Make.
3. We ran `/pkg/make -f/home/Makefile bin-writer` twice. The first call
   ran `/bin/cc src/bin-writer.c -o bin-writer` once. The second reported
   the target up to date. The working executable converted the hex input
   to `Aether` followed by a newline. Both `pkg install bin-writer` and
   `rm bin-writer` returned zero.
4. After a cold boot the working executable was absent. The command
   `pkg verify bin-writer` reported `verified bin-writer local`. We used
   `pkg run bin-writer` for all three cases without rebuilding or
   reinstalling.

| Standard input | Result after reboot |
| --- | --- |
| `41 65 74 68 65 72 0a` plus newline | `Aether` plus newline |
| `41,00,7A,21` | Four bytes `41 00 7a 21` |
| Empty file | Output file existed and had zero length |

The binary check read `A` up to the NUL, then `z!` up to end of file.
The second read returned the expected status 1 at EOF. All three package
runs returned zero. These results cover clean shutdown and restart on a
disposable disk. Power loss, repository delivery and source admission
remain outside this trial.

## Fresh trial receipts

Each stage ran once. All four halted with complete serial captures,
zero root and cleanup statuses and confirmed QEMU process group exit.
We checked the stopped disk against each export. Each subsequent boot
used the same disk identity and the previous export digest.

| Stage | Prompt (s) | Session (s) | Input bytes | Owner requests | Descendants |
| --- | ---: | ---: | ---: | ---: | ---: |
| `writer-seed` | 24.85 | 193.99 | 88 | 315 | 0 |
| `writer-source` | 20.21 | 76.90 | 1197 | 178 | 0 |
| `writer-build` | 19.99 | 70.66 | 341 | 371 | 4 |
| `writer-cold` | 19.17 | 54.10 | 636 | 157 | 3 |

| Stage | Stopped pool SHA-256 | Serial capture SHA-256 |
| --- | --- | --- |
| `writer-seed` | `6954fddaf0aabe9323eba42154d5a61bf3e85d1747858a7ce0fbfa8a4b12df51` | `f830e3a76ce4aabfb6128b8df544adbea20ce87dfbe6092cae4f440d83214b90` |
| `writer-source` | `4f9d681a129cfa3c7617b7ee4f479af437dd1b2c55ac80012dfb1c99f4bd3ceb` | `f7a39b8f444724447b20d3e0b8ca439f85539bc1ead1101897adfe60c814e8a8` |
| `writer-build` | `02e72acf51c3204140f7b7c142c7224d22c3a540cb94190dc1d07ac36b4c8393` | `96d8c008b447496cb69429757db70499ec7a65d2c7825b612204dd411a6ecbd8` |
| `writer-cold` | `427a7d0bba83aa3771699663d686ed7fab98dec96dc15b15305908a26778281b` | `4d60509c478c88a2745b58545053f8a08aec9f49607757651479e8e2ae3b9d27` |
