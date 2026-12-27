# Building and installing vanilla puff inside Aether

SPDX-License-Identifier: BSD-2-Clause.

On 2026-12-21, the [Origins #27 trial](https://github.com/gonz0w/Aether-origins/issues/27)
built `puff` from two C files inside Aether using GNU Make and TinyCC.
The guest installed the binary locally, removed the working executable
and halted. After a cold boot, `pkg verify puff` passed and the installed
copy expanded the same raw DEFLATE stream correctly.

## Offline source comparison

We compared [the vanilla selection](../../../packages/base/zlib/1.4/README.md)
with [Aether's package reader](https://github.com/gonz0w/Aether/blob/450a49d3e496268c7bdafe16ec2dd2ad25f9a354/pkg-mgr/development_bundle.py).
The two zlib releases have different archive identities. The three
files used in the guest and both accompanying documents matched byte
for byte. Neither archive substitutes for the other.

| Input | Bytes | SHA-256 |
| --- | ---: | --- |
| zlib-1.4.tar.gz | 1507140 | `02dd159783677a749c04adbdd02b55b8a2bcc7e054f51b76b549199a916ad584` |
| zlib-1.3.2.tar.gz | 1502830 | `bb329a0a2cd0274d05519d61c667c062e06990d72e125ee2dfa8de64f0119d16` |
| contrib/puff/puff.c | 37891 | `4247d373526e74d9ec5ae7a81dee201133d0679f500db9726fe6e54963e7d5ae` |
| contrib/puff/puff.h | 1415 | `969b7be2a930db0cdcb19b0e5b29ae6741f5a8f663b6dba6d647e12ec60cfa8e` |
| contrib/puff/pufftest.c | 4994 | `69dc7d7d4b9c5e4b2149e37562a21c1c2622b7357b4d7bc6e3ab78e921b75367` |
| contrib/puff/README | 3077 | `c5b9852fb11e0d6b6e916e5134cf034524d901b95368972133e0381e480eb479` |
| LICENSE | 1002 | `e32ff4e00d9d94930537635291da39e7e612703334bf6fde8c7f1686fe8a45a2` |
| puff.c + puff.h + pufftest.c | 44300 | `c88ebc77d60094f6a1bf0f2a80dfb4e87cc12afa86a3b0822331524e6c92a550` |
| Guest Makefile | 176 | `74cf32d2e7acb288ff6732c753df6f77618c6fdd24cb4b13ecb83075ec15e9cc` |
| Aether copy.c | 597 | `1256bf5cd6f1308e65cf16f05395c8f91c4bcce94e89ae80490f445500384c9b` |

The strict reconstruction reader rejected the archive headers. The
existing bounded research intake reader handled both exact archives
without extraction. No parser rules changed. The checker compared both
source sets with the pinned member sizes and payload digest. A separate
host check compared the Origins bytes directly with the result of
`development_bundle.puff_sources` in the isolated Aether checkout.
Its validator rejected both a truncated payload and one changed byte.

Six [synthetic Origins tests](../../../tests/test_puff.py) cover the
selection order, duplicate and escaping paths, changed and linked inputs,
member boundaries, notices, recipe drift and command errors. In the isolated checkout,
six `PuffSourceTests` in `pkg-mgr/tests/development_bundle_test.py` and
`Compiler.test_puff_transfer` in `sys-init/tests/test_development_cc.py`
passed. These host checks do not establish guest execution, authenticity
or release eligibility. The [zlib review](../zlib-review/RESULTS.md)
still applies.

## Isolated development image

Cam authorized a single private trial with the unchanged Aether image
builder and its zlib 1.3.2 archive. We used the [Origins handoff](../../../packages/base/zlib/1.4/README.md)
at `e94b89d487a66137833b06e55b565c3e4210b190` and a disposable Aether
clone at `450a49d3e496268c7bdafe16ec2dd2ad25f9a354`. The first host
preflight supplied a path containing `..` to the checker. It refused
that path. The comparison passed with the physical path before building.

The host prepared the image offline with `--with-cc --with-puff`.
The first 913,618 bytes of boot data matched the
[previous compiler image](../comm/RESULTS.md#isolated-development-trial)
exactly, including TinyCC 0.9.27-62c30a4a, the runner and GNU Make
4.4.1. The three selected files added 44,300 bytes. We compared that
suffix directly with both pinned archives. The host did not compile a puff executable.

The first image check incorrectly expected the sources in the kernel
executable. The [image builder](https://github.com/gonz0w/Aether/blob/450a49d3e496268c7bdafe16ec2dd2ad25f9a354/scripts/image.py)
loads a separate `/boot/native-c.bin` module. On the same ISO we verified
the kernel, module, boot configuration entry and a single exact copy of
the source payload. The ISO SHA-256 was
`db72ca5d6d80805e0594283dce5c7531117817172f0228d723de9f008f543828`.

The engine controls, 13 compiler image tests and eight compiler builder
tests passed. Another 15 tests required a separate host compiler control
and were skipped.

## Guest build and cold boot

The [stock launcher](https://github.com/gonz0w/Aether/blob/450a49d3e496268c7bdafe16ec2dd2ad25f9a354/sys-init/scripts/run-development.py)
used `--with-cc` and the five `--check` stages below after separate
preflight review. Only the first boot received the pool seed. QEMU
11.1.1 used x86-64 TCG, one CPU, 256 MiB, no NIC and no shared mounts.
Each stage had 60 seconds to the first prompt, 330 for the session
and 360 overall.

1. The guest ran `pkg import make` once and created the data directory.
2. It received the Makefile and copy helper over the serial console.
   `/bin/cc copy.c -o copy` returned 0.
3. The helper copied the three files from the read-only `/src` directory
   to the guest home directory. It checked each length and returned 0.
   The host compared the full source bytes in the image. The guest did
   not independently hash the copies. The guest created a 12-byte raw
   DEFLATE stream and a one-byte truncated input.
4. The guest ran `/pkg/make -f/home/Makefile puff` twice. Both calls
   returned 0. Only the first invoked these commands.

```sh
/bin/cc -c pufftest.c puff.h -o pufftest.o
/bin/cc -c puff.c puff.h -o puff.o
/bin/cc pufftest.o puff.o -o puff
```

Make reported `'puff' is up to date.` on the second call. The guest
tested and installed the result before shutdown. The fifth boot used
the same ISO and disk without rebuilding or installing again.

| Guest command | Exit | Observation |
| --- | ---: | --- |
| `/bin/run --read data/in puff -w data/in > out` | 0 | Expanded 21 bytes |
| `pkg install puff` | 0 | `installed puff local` |
| `rm puff` | 0 | Removed the working executable |
| `[[ ! -e puff ]]` after reboot | 0 | Working executable absent |
| `pkg verify puff` | 0 | `verified puff local` |
| `pkg run --read data/in puff -w data/in > cold` | 0 | Expanded 21 bytes again |
| `pkg run puff data/in` | 3 | No read grant |
| `pkg run --read data/bad puff data/in` | 3 | Wrong file granted |
| `pkg run --read data/lost puff data/lost` | 3 | Granted file missing |
| `pkg run --read data/bad puff data/bad` | 2 | Truncated stream rejected |

The guest read back both outputs. Each printed `Aether Aether Aether`
followed by a newline. This demonstrates a clean reboot on a disposable
pool. It does not demonstrate recovery from power loss, a catalog fetch,
base inclusion or approval of either zlib release.

## Boot receipts

Each stage ran once. All five halted with complete serial captures,
zero root and cleanup statuses and confirmed QEMU process group exit.
We checked each stopped disk against its export before proceeding.
The next boot used the same disk identity and previous digest.

| Stage | Prompt (s) | Session (s) | Input bytes | Owner requests | Descendants |
| --- | ---: | ---: | ---: | ---: | ---: |
| `puff-seed` | 29.12 | 308.43 | 89 | 315 | 0 |
| `puff-prepare` | 30.82 | 87.62 | 1136 | 99 | 1 |
| `puff-source` | 34.74 | 125.81 | 344 | 101 | 3 |
| `puff-build` | 30.70 | 132.79 | 276 | 458 | 6 |
| `puff-cold` | 26.11 | 55.51 | 400 | 138 | 5 |

The initial pool SHA-256 was
`51d81033f4f9f411f80049a4a3c90f4648c36708fdfc7845fb83763c5234f5d2`.

| Stage | Stopped pool SHA-256 | Serial capture SHA-256 |
| --- | --- | --- |
| `puff-seed` | `365c240eb2fb887f31827f8fb7c0b12851ab48b3d21e3235a170cfadff4db52a` | `0c73537f1f4d3c04e4fae2a9cce27a85923373032ef8d740b0a9dae72fb905f9` |
| `puff-prepare` | `0faeb1525c75b954c7714c8f438e7fbdc6283a66c47156643822a1a799ee270d` | `66a499af88b20a0348766cfccbb78a9b07a1bdb78a72679cc98441824b38369f` |
| `puff-source` | `ab93a584bbcf92a226d7812e86a44405d2d1f648c3e361d5bc4af64aeb6c0722` | `b4caa292a5da5ffba3587d710e143040b8bd5f3f30640633ca9366d30d7d2a8d` |
| `puff-build` | `8d6ac4e833b4df43717652f357493aab3f103b1dc1922843054d9255a464017c` | `8fa3e035da3b99717103447292d956a9d4f84d8a4d57b5a7bd45997842378f8a` |
| `puff-cold` | `e350e59f342fe70ce03873ef60a59b9f5bc9afb5ca5291d8aa56cd8a114ceb9d` | `295e3656b8e294e3ac32e271743c5ec615f3a9bd7d3c986e6392a3756d8f337f` |
