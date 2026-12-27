# GNU sed 4.10 command

SPDX-License-Identifier: BSD-2-Clause.

Preview the command from the repository root. The second example omits the
manual and disables the upstream i18n option.

```sh
python3 -B tools/package_choices.py base/sed
python3 -B tools/package_choices.py base/sed --use=-docs,-i18n
```

| Flag | Default | Selection |
| --- | --- | --- |
| docs | yes | Stage doc/sed.1 as usr/share/man/man1/sed.1. |
| i18n | yes | Request upstream internationalization support. |

The [archive pin](source.kv) identifies the unpatched release. The draft
invokes its configure script with explicit build and host triples,
conservative cross-compilation guesses and disabled message translations.
The i18n option controls upstream --enable-i18n independently of translated
messages. Disabling it sets the wcscoll probe result to no.
The effect on multibyte handling still needs target tests.
It does not select or strip files from the target C library.

The owner's serial Make wrapper builds the sed/sed target. Upstream makes
each sed object depend on BUILT_SOURCES, including configured gnulib headers
and version sources. This target avoids documentation generation through
the newly built command. The stage contains usr/bin/sed, mandatory COPYING
as usr/share/licenses/sed/copying.txt and the selected manual. No aliases,
message catalogs, headers or linkable libraries are staged.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Supply absolute BUILD_SHELL and MAKE wrappers, explicit CC, AR and RANLIB
paths, triples and CFLAGS/CPPFLAGS/LDFLAGS, including empty values. The owner
must bind every wrapper and SDK input, provide a confined PATH and use a
fresh source tree for each selection. Configure probes and optional target
library detection require review against that SDK. Compiler wrappers own
optimization, optional caching and link policy.

The source remains deferred. GPL-3.0-or-later and bundled gnulib terms,
corresponding source, safe extraction, native script and multibyte behavior,
rejection of malformed scripts and pkg-mgr integration remain open. Host
fixtures cannot establish a usable Aether binary.
