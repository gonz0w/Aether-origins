# Bash 5.3 for the private Toybox build host

Preview with `python3 -B tools/package_choices.py base/bash`. The default
profile stages `usr/bin/bash`, `usr/share/licenses/bash/COPYING` and
`usr/share/man/man1/bash.1` under `ROOT/stage/bash`. Add `--profile lean`
to omit the manual. Neither profile creates a sh alias or changes PATH.

This [Toybox input](../../../README.md#toybox-build-host) remains on hold.
The original archive declares patch level 0. Review upstream fixes and
the GPL-3.0-or-later and bundled component obligations before use.
Keep the stage separate from the target image and the live host.

## Private build inputs

The owner supplies a verified pristine WRKDIR/source, stable private
ancestors, isolated offline helper path, host SDK, BUILD_SHELL and MAKE.
Bind CC_FOR_BUILD, AR_FOR_BUILD and RANLIB_FOR_BUILD to absolute host
tools through staging. Use simple paths without spaces or metacharacters.
Set CFLAGS_FOR_BUILD, CPPFLAGS_FOR_BUILD and LDFLAGS_FOR_BUILD explicitly.
The draft uses these values for the shell and its generators. BUILD_TRIPLE
selects both build and host, independently of the Toybox target.

Configure in a fresh WRKDIR/build with Readline, history, programmable
completion, translations and Bash malloc disabled. Request only the bash
target. Its bashversion and mkbuiltins helpers require permission to run
build-host code during a real build. Preserve failed roots and start fresh
after a failure.

## Before use

The tests use recording tools. They leave upstream code, helper execution,
actual linking and script behavior unverified. Extraction and target tests
stay blocked. Before binding BASH_FOR_BUILD, qualify the exact host tools
and exercise scripts/genconfig.sh and scripts/make.sh in isolation with
success and failure cases. The existing shell selections remain unchanged.
