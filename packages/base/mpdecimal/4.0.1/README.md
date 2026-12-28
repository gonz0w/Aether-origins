# mpdecimal 4.0.1 static C library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/mpdecimal
python3 -B tools/package_choices.py base/mpdecimal --profile lean
```

Build only libmpdec/libmpdec.a for CPython's decimal arithmetic. Configure
in a fresh private source tree with static C support and without shared
libraries, C++, pkg-config output or upstream documentation installation.
Use pinned shell, Make, CC, AR and RANLIB wrappers, distinct build and target
triples, and explicit CFLAGS, CPPFLAGS and LDFLAGS. The owner controls the SDK
and configure probe answers through the sanitized build environment.

The draft selects upstream MACHINE=ansi64 for the current 64-bit Aether
target. It uses portable C arithmetic instead of an assembly backend or a
profile-guided training run. This choice requires matching 64-bit size_t,
integer types and compiler ABI, including support for the upstream -m64
checks. Keep the generated mpdecimal.h tied to the archive and its target
configuration. The draft checks its MPD_CONFIG_64 selection before use.

The shipped config.sub does not recognize Aether. Keep the real target
identity and resolve that limitation through the owner before a native
build. Verify target libc, allocation, locale, math and error handling,
static runtime closure and CPython's actual consumer configuration.

Stage usr/lib/libmpdec.a, usr/include/mpdecimal.h and the mandatory
COPYRIGHT.txt at usr/share/licenses/mpdecimal/copyright.txt. The default
also stages README.txt at usr/share/doc/mpdecimal/README.txt. Lean omits
only that overview. The draft supplies no C++ library or pkg-config file.

Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
The source remains held. Native support, consumer integration and source
admission remain open. Ordinary checks use synthetic recording tools.
