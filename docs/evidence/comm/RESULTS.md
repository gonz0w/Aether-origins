# Building and installing Toybox comm inside Aether

SPDX-License-Identifier: BSD-2-Clause.

On 2026-12-18, [Origins #25](https://github.com/gonz0w/Aether-origins/issues/25)
built and installed `comm` inside Aether with GNU Make and TinyCC. After a
cold boot, the guest verified and ran the installed copy with the working
executable removed. This was a private development trial on a disposable pool.

Origins prepared the [explicit comm overlay](../../../packages/overlays/aether-comm/README.md)
from the 3,618,474-byte Toybox archive. The host never compiled `comm`.
The unchanged baseline preview before and after preparation selected
no patches. The package source remains on hold.

## Input and output identities

| Item | SHA-256 |
| --- | --- |
| Toybox archive | `827e4cdfd69f5da973e00e2a59b30b3c9857fb7fae74c362fd0b4f96be7929b0` |
| Original toys/posix/comm.c | `9eee7c0964bfe5f73276bf33be0af53622756c466bc74fa894192770b9b191d5` |
| Vanilla selection | `a6990ad3a12f7ad5b945df2ea99ba8a5dd8e096c6c2db9c5e6fb70d0bcd86f18` |
| Overlay selection | `d09bba483bd51fbb2527a59e0f86cb94a28f2c03051bc0875a8c16d85af1d60e` |
| /usr/bin/patch | `66cbc7f30b7bd9469e1b7297c8423e78d3e2af7ca81e6a9bfc1bd65e4cbd9ce7` |
| comm.c (3,053 bytes) | `e96acf87d6187b8c29dbf7708723ff7437f4a56f338cde59ac868db72a8e435f` |
| Makefile (71 bytes) | `26e793ee51535b017b87dd6b71c60543cc0945838ccb5d01a0a09a0cb4389a59` |
| LICENSE (666 bytes) | `948039f91e7e23916019047a035c69214447323c5fc272aefc0fd21e505bf41d` |

## Host preparation checks

Python 3.14.7 prepared two fresh private sets using the same host patch
tool with `-p3 -F 0 -f`. Both matched all three tracked files in the
independent Aether checkout at `450a49d3e496268c7bdafe16ec2dd2ad25f9a354`.
We copied the prepared files to the disposable checkout and confirmed
that Git still reported no source differences. No existing checkout
or installer was changed.

Aether's `pkg-mgr/tests/comm_test.py` provenance case passed with the
pinned archive. We excluded the host compilation case. All 13 cases in
`sys-init/tests/test_development_cc.py` passed with the local zlib fixture.
The transfer test reassembled the three serial input stages, compared the
result with each file and rejected altered source bytes. These are host
checks. They do not demonstrate guest execution or package admission.

## Isolated development trial

The approved trial used Origins `36f7e32dc5bb66caa969056b4b562a833d866591`
and the Aether revision above. The host built the development image from
offline inputs. We checked the compiler, runner and Make bytes in its boot
data against the linked binaries. The ISO matched the
[earlier C fixture image](../offline-c/RESULTS.md#image-and-isolation).
The compiler and Make used empty upstream patch lists. Only the selected
`comm` source used the explicit standalone overlay.

The [Aether launcher](https://github.com/gonz0w/Aether/blob/450a49d3e496268c7bdafe16ec2dd2ad25f9a354/sys-init/scripts/run-development.py)
used `--with-cc` and the six `--check` stages below. Each launch used
QEMU 11.1.1, x86-64 TCG, one CPU, 256 MiB, no NIC and no shared mounts.
The first boot alone received a pool seed. The operator checked the prior
export, disk identity and digest before each subsequent boot. Time limits
were 60 seconds to the first prompt, 330 for the session and 360 overall.

The first tool check stopped before the build because it rejected the
Clang symlink. Checking the resolved tools against all 14 locked digests
passed. The development engine controls passed. Eight compiler tests
passed and 15 requiring a separate host compiler control were skipped.
The linked TinyCC 0.9.27-62c30a4a, runner and Make fit their limits.
The ISO SHA-256 was
`dfbc8a66b9f78bfcf48a80423e8a7a2e45b8668f9922a334d859c7032bfe5faf`.

### Source transfer

The launcher imported embedded GNU Make 4.4.1 once. It sent the Makefile
and the first 1,180 bytes of comm.c, appended 1,280 bytes on the next
boot, then appended the last 593 bytes and wrote the license. All five
writes reported success and the expected lengths. The host checked the
source and the planned serial bytes. The guest reported write counts,
without a separate digest of the resulting source files.

The guest created two sorted text inputs, one item per line. The left
file contained `ant bee bee fox yak` and the right contained
`bee cat fox hen`. The duplicate on the left makes one `bee` common
and leaves one unique to the left.

### Build and cold boot

| Guest operation | Exit | Observation |
| --- | ---: | --- |
| `/pkg/make -f/home/Makefile comm` | 0 | Ran `/bin/cc comm.c -o comm` once |
| Same command again | 0 | Make reported the target up to date |
| `/bin/run --read=a,b --create=d/l,d/r,d/c comm a b d/l d/r d/c` | 0 | Wrote the three expected columns |
| `pkg install comm` | 0 | `installed comm local` |
| `rm comm` | 0 | Removed the working executable before shutdown |
| `[[ ! -e comm ]]` after cold boot | 0 | Working executable still absent |
| `pkg verify comm` | 0 | `verified comm local` |
| `pkg run --read=a,b --create=x,y,z comm a b x y z` | 0 | Reproduced all three saved columns in fresh files |
| `pkg run --read=a,b comm -12 a b > same` | 0 | Printed only the common lines, `bee` and `fox` |

Four more installed runs each returned 1. The program refused to read
undeclared `b`, read missing `lost`, create undeclared `q` or overwrite
existing `x`. The guest confirmed `q`, `m` and `n` were absent. Reading
the new outputs after those failures gave the same lines, in order, as
the saved files read back after reboot.

| Column | Saved | Fresh | Lines in order |
| --- | --- | --- | --- |
| Left only | `d/l` | `x` | ant, bee, yak |
| Right only | `d/r` | `y` | cat, hen |
| Common | `d/c` | `z` | bee, fox |

### Boot receipts

Each stage ran once. All six reached halt with complete captures, zero
root and cleanup statuses, confirmed host stops and no remaining QEMU
process group. The stopped pool became the next stage's input.

| Stage | Prompt (s) | Session (s) | Input bytes | Owner requests | Descendants |
| --- | ---: | ---: | ---: | ---: | ---: |
| `comm-seed` | 24.41 | 204.38 | 86 | 315 | 0 |
| `comm-first` | 18.90 | 68.87 | 1690 | 105 | 0 |
| `comm-next` | 19.54 | 62.61 | 1653 | 92 | 0 |
| `comm-last` | 20.14 | 78.27 | 1776 | 122 | 0 |
| `comm-build` | 21.10 | 76.80 | 369 | 419 | 4 |
| `comm-cold` | 18.64 | 57.36 | 678 | 289 | 6 |

The initial pool SHA-256 was
`51d81033f4f9f411f80049a4a3c90f4648c36708fdfc7845fb83763c5234f5d2`.

| Stage | Stopped pool SHA-256 | Serial capture SHA-256 |
| --- | --- | --- |
| `comm-seed` | `b67e1da285a1677f44d0b9a7426c96a35e813a31e0cf9cc95ac789d6bdb49bab` | `2489597661535a891654298abdbfd8916dd07c8f7871a1e18adedd1fe1506c35` |
| `comm-first` | `b056dd695fe0ea9a7308ba7e478a6e336d709c530047a0e3947309628afc0440` | `c6912fba9909aa8e64cb5fb975bc49fcfbcb969f53b6368068ad75102cc92371` |
| `comm-next` | `ccbc371a3a8fa5f8c4dad0cd6f7374e53eca810fd653fd54421d3584d4388aba` | `ff5c3d3385ea710209c9deebafd58c016660a57ccb6169ed9c5a13478b183a6b` |
| `comm-last` | `debab45726d46519b439b11da546fc8465d639d5a903880297fe1657fe3a502d` | `04ee166a2fe24032167afde3e9400462d24da33717d4f0849fa2fabdeac38610` |
| `comm-build` | `34c00faf02327c2f99eb6166d2bef689095a0e440599585a9885fadfe13e2bce` | `bee37dc571dc342e3bbf747e480df431d8ccd441ab5a4ebdcd448963ab62dac9` |
| `comm-cold` | `2b0da042279af4bdf6edc1b87ad1de9ce8ee8071c3e2773161f0e1ae3daacd76` | `d1166f64b93e414757489f7eeed1506201a4a365b61c871b5724594413ed40a7` |

This exercise used the existing local recipe and serial transfer path.
It did not fetch from a catalog, admit Toybox, change the installer or
qualify a release. The development exception covered this trial only.
