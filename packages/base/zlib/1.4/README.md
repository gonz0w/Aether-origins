# Vanilla puff from zlib 1.4

SPDX-License-Identifier: BSD-2-Clause.

For package authors preparing an offline Aether development image.
`puff` expands **raw DEFLATE** streams. It does not unpack ZIP archives
or read gzip headers. The applet uses its own decoder and needs no
separately installed zlib library. The [source record](source.kv)
remains [on hold](../../../../docs/evidence/zlib-review/RESULTS.md).

## Compare the two inputs

Origins selects three unmodified files from zlib 1.4. The pinned
[Aether image builder](https://github.com/gonz0w/Aether/blob/450a49d3e496268c7bdafe16ec2dd2ad25f9a354/sys-init/scripts/build-development.py)
requires the complete zlib **1.3.2** archive. Keep the archives separate.
Do not rename one to satisfy the other pin. The [comparison](../../../../docs/evidence/puff/RESULTS.md)
covers the three selected files and their notices only.

Use Python 3.10 or later from the Origins root. Set `origins_archive`
and `aether_archive` to physical absolute paths to the two local gzip
archives, in that order. Set `system` to an isolated Aether checkout at
`450a49d3e496268c7bdafe16ec2dd2ad25f9a354`. Use stable inputs without
concurrent writers. The checker reads the named files and does not
validate Git history or the rest of the checkout.

```sh
python3 -B tools/check_puff.py "$origins_archive" "$aether_archive" "$system"
```

The [checker](../../../../tools/check_puff.py) checks both source records
and archive pins, inspects the archives in memory and compares the
selected bytes. It checks the guest recipe, Aether notice and copy helper.
Success prints the SHA-256 of the ordered 44,300-byte source payload.
Exit 64 indicates incorrect usage and 2 indicates a failed check.
Keep failed inputs for review. Recheck the pins, licenses and consumer
together before changing versions. No package code runs during inspection.

## Guest recipe

The [Makefile](puff/Makefile.cc) is a verbatim copy of the
[Aether recipe](https://github.com/gonz0w/Aether/blob/450a49d3e496268c7bdafe16ec2dd2ad25f9a354/pkg-mgr/recipes/puff/Makefile).
Keep the [Aether license](puff/LICENSE.aether), upstream LICENSE,
contrib/puff/README and embedded notices including the license in puff.h.
No overlay, configuration step or optional build flags are needed.
The compiler image supplies TinyCC and the guest imports GNU Make.
The guest compiles pufftest.c and puff.c separately with puff.h and
links the two objects into puff. Never run this recipe on the host.

The [five-boot trial](../../../../docs/evidence/puff/RESULTS.md#guest-build-and-cold-boot)
verified the installed utility after removing the working executable.
The installed command `pkg run --read data/in puff -w data/in > cold`
grants access to one input file for that invocation. The second
`data/in` names the input for puff.

Only for a separately authorized trial, follow the
[development image procedure](https://github.com/gonz0w/Aether/blob/450a49d3e496268c7bdafe16ec2dd2ad25f9a354/sys-init/docs/DEVELOPMENT-IMAGE.md#build-and-install-puff).
Compare the boot data suffix with the selected bytes before launch.
Use a disposable pool and small trusted inputs. The program reads the
whole stream and `-w` allocates the expanded output. Check the output
bytes because this example does not check write errors. Aether owns
the image, serial transfer, install and persistent state. This handoff
grants no execution, admission or publication authority.

## Vanilla bin-writer

`bin-writer` converts hexadecimal pairs on standard input to bytes on
standard output. Use two digits per byte with one separator between
pairs. The last separator is optional. Redirect output to a file and
verify the result. Upstream skips a separator without validating it,
accepts malformed input and does not check each write.

Use the same two pinned archives and isolated checkout described
[above](#compare-the-two-inputs). From the Origins root run

```sh
python3 -B tools/check_puff.py --bin-writer "$origins_archive" "$aether_archive" "$system"
```

This selection compares the original `contrib/puff/bin-writer.c` and
the accompanying puff.h, README and top-level LICENSE. It also checks
the [guest Makefile](bin-writer/Makefile.cc) against the
[pinned recipe](https://github.com/gonz0w/Aether/blob/450a49d3e496268c7bdafe16ec2dd2ad25f9a354/pkg-mgr/recipes/bin-writer/Makefile).
Keep the [Aether license](puff/LICENSE.aether) with that recipe and
preserve all upstream notices. Only the 748-byte C file contributes
to the printed source digest. Without the option the checker still
selects puff.

For a separately authorized run, use Aether's
[bin-writer procedure](https://github.com/gonz0w/Aether/blob/450a49d3e496268c7bdafe16ec2dd2ad25f9a354/sys-init/docs/DEVELOPMENT-IMAGE.md#build-and-install-bin-writer)
with the plain `--with-cc` image. The host launcher reads its pinned
1.3.2 archive only at the source transfer stage. It sends the Makefile
and C file over the serial console. No puff binary, additional library
or overlay is needed. In a guest with the local package installed, try

```sh
print '41 65 74 68 65 72 0a' > hex
pkg run bin-writer < hex > copy
cat copy
```

Expect `Aether` followed by a newline. Use fresh output names.
See the [trial record](../../../../docs/evidence/bin-writer/RESULTS.md)
for the exact selection and checks. A fresh development guest built and
installed the utility after an earlier import timeout. The installed copy
passed text, binary and empty output checks after a cold boot. Both archive
holds still apply.
