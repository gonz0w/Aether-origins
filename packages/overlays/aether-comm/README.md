# Standalone comm for the Aether compiler image

SPDX-License-Identifier: BSD-2-Clause.

For package authors working offline. This opt-in development overlay turns
the [Toybox 0.8.14 source](../../base/toybox/0.8.14/source.kv) into three
inputs for Aether's local `comm` package. The default Toybox draft stays
vanilla. The source is deferred. Preparing these files grants no authority
to build, install or distribute them.

## Why a separate selection?

Upstream `toys/posix/comm.c` uses the multicall dispatcher, generated flags,
`toys.h` and shared file helpers. The [patch](comm.patch) preserves the
sorted-line comparison loop. It supplies a standalone entry point, parses
column flags, checks stream errors and adds three exclusive output files.
This last form is an Aether extension. Files created before an error can
remain. Use sorted text inputs and fresh destinations.

The [series](series.json) binds the change to the exact vanilla base.
The [guest Makefile](Makefile.cc) is pinned separately. It runs one
`/bin/cc comm.c -o comm` inside Aether. Do not run the multicall build with
this patch or infer a replacement for any installed provider.

## Inspect and prepare offline

Use an existing local copy of the pinned archive, Python 3.10 or later
and the [reviewed patch tool](../../../docs/evidence/comm/RESULTS.md).
Run from the Origins root with physical absolute paths. Use a stable
private workspace without other writers. The helper checks ownership
and mode 0700. It does not isolate a malicious process running as you.

```sh
python3 -B tools/package_choices.py base/toybox
python3 -B tools/package_choices.py base/toybox --overlay \
    "$PWD/packages/overlays/aether-comm/series.json" \
    42b390f7b71c0987c21a820ace6982eb0fb23ee710192508668dce4c3077f5ac
```

To select this specific port, set `archive` to the absolute archive path.

```sh
umask 077
parent=$(mktemp -d /private/tmp/origins-comm.XXXXXXXX) &&
python3 -B tools/prepare_comm.py "$archive" "$parent"
```

The [helper](../../../tools/prepare_comm.py) checks the source record,
overlay, recipe and notices, then uses the bounded Toybox archive reader.
It patches a private copy of one file. Success prints a directory with
only `comm.c`, `Makefile` and `LICENSE`. On failure keep any reported
partial directory for inspection. Never supply partial output to a guest.
Omit the overlay and use the original Toybox draft to return to vanilla.

## Consumer and notices

Compare all three files with the [pinned Aether recipe](https://github.com/gonz0w/Aether/tree/450a49d3e496268c7bdafe16ec2dd2ad25f9a354/pkg-mgr/recipes/comm).
Only in an authorized disposable clone, use the matching prepared files
at that recipe path. Aether's [launcher](https://github.com/gonz0w/Aether/blob/450a49d3e496268c7bdafe16ec2dd2ad25f9a354/sys-init/scripts/run-development.py)
checks those bytes independently. It does not parse the Origins overlay.
Aether owns the runner, local installation and persistent state.

The [trial results](../../../docs/evidence/comm/RESULTS.md#isolated-development-trial)
record the six launcher stages, checks and disk hashes. Repeating the trial
requires separate authorization. Use the same isolated `--with-cc` image
and a fresh disposable pool. Follow the recorded `--check` order, seed
only on the first boot and check each stopped pool before continuing.

The patch derives from that port and Toybox. Keep the Toybox copyright
and 0BSD notice from the archive, the [Aether notice](LICENSE.aether)
and the Makefile's BSD-2-Clause identifier. The series label describes the
applet license. Review all terms again before distribution. Origins owns
this selection. Recheck the source, port and consumer together on any
change. Retire the patch when an upstream standalone build meets the
consumer contract or this Aether port is retired.
