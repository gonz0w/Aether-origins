# Offline C build on Aether

SPDX-License-Identifier: BSD-2-Clause.

On 2026-12-18, [Origins #24](https://github.com/gonz0w/Aether-origins/issues/24)
used the [two-file example](../../../packages/BUILD-TOOLS.md#first-c-build)
from Origins `dcf332d718f43598d5f731a856925454070bfe66`. The host prepared
the development image offline. All four build commands below ran in Aether.
The guest received source text over the serial console. We compared the
contents read back in the guest with the fixture, including tabs and newlines.

## Direct build

| Step in a fresh /home | Exit | Observation |
| --- | ---: | --- |
| `/bin/cc -c main.c answer.h -o miss.o` before saving the header | 2 | No miss.o |
| `/bin/cc -c main.c -o skip.o` with the header present | 2 | TinyCC reported answer.h missing. No skip.o |
| `/bin/cc -c main.c answer.h -o main.o` | 0 | Compiled the caller |
| `/bin/cc -c answer.c answer.h -o answer.o` | 0 | Compiled the implementation |
| `/bin/cc -ar answer.o -o libanswer.a` | 0 | Created an unindexed archive |
| `/bin/cc main.o -o broken` | 2 | Withheld the definition of answer. No broken program |
| `/bin/cc main.o libanswer.a -o program` | 0 | Linked the same main.o with the library |
| `aether-run program` | 42 | No program output |

The failed commands used distinct output names. The shell checked that each
was absent. The runner received only the successful link. No package import
was needed for this boot.

## GNU Make build

On a second fresh pool, `pkg import make` installed GNU Make 4.4.1 and
`pkg verify make` verified it. Both returned 0. We saved
[Makefile.cc](../../../tests/fixtures/developer-build/Makefile.cc) as
`/home/Makefile` and ran `/pkg/make -f/home/Makefile program` four times.

| Input | Make exit | Direct compiler calls | Result |
| --- | ---: | ---: | --- |
| Original fixture | 0 | 4 | Both objects, archive, link. Silent exit 42 |
| Unchanged | 0 | 0 | Only Make ran. It reported `'program' is up to date.` |
| BUILD_ANSWER changed to 43 | 0 | 4 | Both objects, archive, link. Silent exit 43 |
| Invalid main.c | 2 | 1 | Compiler returned 2. No link or run |

For both full builds the four commands matched the direct sequence.
Each command and Make itself had a separate successful child exit.
There were no extra recipe shell launches. We checked
`[[ answer.h -nt main.o && answer.h -nt answer.o ]]` before rebuilding.
The runner and Zsh agreed on both program statuses.

For the failure control we moved main.c, main.o and program aside in the
disposable guest, then wrote `int main( {` to main.c. TinyCC reported
`identifier expected`. Make stopped at line 7. The shell confirmed that
neither main.o nor program existed.

## Shutdown evidence

| Boot | Seconds to prompt | Session seconds | Serial input bytes | Owner requests | Descendants |
| --- | ---: | ---: | ---: | ---: | ---: |
| Direct | 22.66 | 77.35 | 1,144 | 540 | 8 |
| Make | 23.47 | 302.44 | 1,841 | 2,065 | 15 |

Each guest reported zero root, pipe and mode cleanup statuses, halted
and emitted `AETHER NATIVE BLOCK PASS`. The launcher confirmed complete
capture, terminal restoration and absence of the QEMU process group.
Both stopped disk hashes matched their respective exports. The serial
hashes below cover the complete host terminal captures.

## Image and isolation

The [development image](https://github.com/gonz0w/Aether/blob/90f17834b4574804fe4f9ee63ebf7a1ee7514cb7/sys-init/docs/DEVELOPMENT-IMAGE.md#build-and-run-native-c)
came from an independent clean checkout of Aether
`90f17834b4574804fe4f9ee63ebf7a1ee7514cb7`. The compiler contract and
implementation were unchanged from the revision examined in #23.
We used the existing `--with-cc` profile, AENFS018. We checked the linked
compiler, runner and Make bytes against the image's boot data. Both
upstream patch lists were empty. Aether supplies the driver, runner and
platform integration. The [source review limits](../../../packages/BUILD-TOOLS.md#which-sources-are-missing)
still apply.

The [manual launcher](https://github.com/gonz0w/Aether/blob/90f17834b4574804fe4f9ee63ebf7a1ee7514cb7/sys-init/scripts/run-development.py)
ran QEMU 11.1.1 with TCG, one CPU, 256 MiB, no NIC and no shared mounts.
Each session started from a fresh copy of the same pool seed. Limits were
60 seconds to the first prompt, 900 for the session and 930 in total.
The host waited for each prompt and checked the shell status and child
exit records before proceeding.

### SHA-256 identities

| Item | SHA-256 |
| --- | --- |
| Makefile.cc | `fc83c18a4473ddf82f8b229884b8fca958e79a39881b30283aea911257d652db` |
| answer.c | `febc365007a50702dd98616fc9dbed111298b9a6027ff43855d0ec676935506e` |
| answer.h | `4175ab3c4f560f1e128b52b8bfef94961581511a6c850b20172b78f4158cb15e` |
| main.c | `ecf6a08a4389d1b2b370ee0543c06c0f01a5cc87f463cc56ae269b16ce91b7db` |
| TinyCC 0.9.27-62c30a4a archive | `d63c113bcdd657f51c8ee197a0b0a24203603313e19a52b5f678d40ab7f5df35` |
| GNU Make 4.4.1 archive | `dd16fb1d67bfab79a72f5e8390735c49e3e8e70b4945a15ab1f81ddb78658fb3` |
| Compiler ELF | `6231c16fbcecd325e6d0b39d08e7d497de9e3367cb0101823880e8e698feebce` |
| Runner ELF | `0e7926185cf89ccbde4a36367e18f19e525bb80cb24ad6e20152f84c329d647f` |
| Make ELF | `268b7d1f70d3b4027425757c5e0040332a5c9f1093df1722e5ca1111f5421e34` |
| Boot artifact lock | `c8726850a8cb4f3727b6909cc9f843385384c001b42fffc5e42e197a305e9c9f` |
| Kernel | `f3deb9b1e112311d22bf7dc2c893d6114477dc290e877a245d495e3e2be99d31` |
| Development ISO | `dfbc8a66b9f78bfcf48a80423e8a7a2e45b8668f9922a334d859c7032bfe5faf` |
| QEMU | `25afcb2986e4a0f2c567de17273f55de3c99792b78a07c99e923bb62024c088f` |
| Initial pool | `51d81033f4f9f411f80049a4a3c90f4648c36708fdfc7845fb83763c5234f5d2` |
| Direct serial capture | `8000ae3bab626a42966bfee2e4e87e146c19e6927ecf63e85b9a814f2f33998a` |
| Direct stopped pool | `715bd110347800a9d242bd31e966701c5f12652d4e90a2e9cc83ee10a52588f4` |
| Make serial capture | `34dd72f7c868900d57c3c5fe66c3df1f678885afb8ae722ef517f31885ad06ad` |
| Make stopped pool | `d9b4dd3ab0541cac42f62e8062ce1c0b2ac622cda8bc4f8abe9a03d7f41f37d9` |

## Preparation and limits of the result

The host used Aether's offline build tools. Two filesystem preparation
attempts stopped when the host denied temporary files for Apple's patch
utility. A corrected temporary-file rule allowed that step to finish.
We resumed with the stock filesystem builder, owner builder and assembly
function in the isolated checkout. The host compiler builder tests ran
8 cases and skipped 15 requiring a separate host compiler. Launcher tests
ran 12 and skipped one requiring an explicit zlib archive. The development
engine controls passed, including mixed-profile denials.

An earlier QEMU process failed to allocate shared memory in the host sandbox
before boot. It received no input. We confirmed the process group was gone
and the pool and firmware variables were unchanged before switching to the
approved host executor and a fresh session. The failed attempt is excluded
from the guest results.

These observations cover one reviewed fixture on one development image.
They do not qualify a general LLVM SDK, untrusted source builds, persistence
across boots, package admission or release. The installer was outside the
trial. No new source package or runtime dependency was needed in Origins.
