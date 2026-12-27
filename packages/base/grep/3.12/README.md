# GNU grep 3.12 command

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched command from the repository root. The lean profile
omits its manual.

```sh
python3 -B tools/package_choices.py base/grep
python3 -B tools/package_choices.py base/grep --profile lean
```

The [archive pin](source.kv) identifies the creator release. ORIGINS_DOCS
accepts yes or no and defaults to yes. The stage contains usr/bin/grep,
mandatory COPYING at usr/share/licenses/grep/copying.txt and, when selected,
usr/share/man/man1/grep.1. No egrep or fgrep scripts or aliases are staged.
Choosing this package requires the consumer to resolve any existing grep
ownership explicitly.

The release configure script receives explicit build and host triples,
conservative cross-compilation guesses, disabled dependency tracking,
--disable-nls and --disable-perl-regexp. Translated messages and PCRE support
remain outside this draft. Serial Make calls build lib then src. With
manuals selected, a separate doc/grep.1 target substitutes the release
version into doc/grep.in.1 through upstream's build rule. No install or
check target runs.

Follow the [draft contract](../../../../docs/contracts/PACKAGE-TREE.md).
Supply absolute BUILD_SHELL and MAKE wrappers, explicit CC, AR and RANLIB
paths, triples and CFLAGS/CPPFLAGS/LDFLAGS, including empty values. The owner
binds every wrapper, host tool and SDK input, provides a confined PATH and
uses a fresh source tree and private stage for each selection. Configure
probes, generated gnulib files and optional library detection need review
against the selected SDK. Compiler wrappers own optimization, optional
caching and link policy.

The source remains deferred. GPL-3.0-or-later and bundled terms, source
obligations, safe extraction, target ABI, pattern and multibyte behavior,
exit statuses, malformed input and pkg-mgr integration remain open. Host
fixtures cannot establish a usable Aether command.
