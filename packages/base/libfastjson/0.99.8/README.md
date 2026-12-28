# libfastjson 0.99.8 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [Git archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libfastjson
python3 -B tools/package_choices.py base/libfastjson --profile lean
```

The held archive has no configure script or generated Makefiles. The
configure phase copies the owner-materialized source into a fresh private
WRKDIR/prepared directory. It runs the pinned AUTORECONF wrapper there with
-v --install, matching the preparation in upstream autogen.sh. The draft
invokes autoreconf directly and then configures a separate WRKDIR/build.
The source directory remains unchanged. Keep failed preparation and build
outputs for inspection and start any retry in new work directories.

Bind AUTORECONF and its complete offline host closure, including Autoconf,
Automake, Perl, M4, Libtool and libtoolize, to reviewed identities. Review
installed macros, PATH tools, environment and generated helper scripts.
Deny network access independently. The wrapper alone cannot prove this
closure or confinement. Require both shipped atomic-operation macro files
and compare the copied bootstrap inputs and seven public headers with the
source before later phases. Check the generated configure, config.h.in,
Makefile.in and tests/Makefile.in before configuring. The empty upstream
README is allowed during preparation. Optional staged documentation uses
README.md.

The owner supplies pinned build shell, Make, target CC, AR and RANLIB
wrappers, explicit CFLAGS, CPPFLAGS and LDFLAGS, distinct build and host
triples and reviewed configure probe answers. Clear ambient LIBS,
MAKEFLAGS and MFLAGS. Keep the upstream static configuration and ordinary
feature detection, including its default RDRAND and linker behavior.
The release can append the target math library. Require the configured
LIBS to be empty or that single -lm entry. Review any other runtime input.
Its configure script also checks the host uname for AIX, so record host
identity and effective tool selections before use.

Build the direct serialized libfastjson.la target. Upstream links its
private libfastjson-internal.la convenience library into the result.
Require that descriptor and its archive alongside .libs/libfastjson.a.
Keep those helper outputs private through staging and verify the final
archive's symbols and complete runtime closure before consumer linkage.

Stage .libs/libfastjson.a as usr/lib/libfastjson.a and the seven headers
listed by upstream Makefile.am under usr/include/libfastjson. Preserve
atomic.h and json_object_private.h because upstream installs them. Keep
config.h private. Consumers of these headers need review of configured
atomic macros, compiler builtins, pthread fallback, integer widths and
thread behavior. Header presence does not establish a usable consumer ABI.
The 0.99.8 API predates upstream's stated stable API boundary. Verify the
selected rsyslog consumer against this exact version.

Both profiles retain the complete COPYING under usr/share/licenses/libfastjson.
The public atomic.h preserves its Apache-2.0 notice and reference to
COPYING.ASL20. That full license file is absent from the archive, so
publication remains on hold for notice review and completion. The default
also stages README.md at usr/share/doc/libfastjson/README.md. Lean omits
only that overview. Every payload file uses mode 0644. Shared libraries,
commands, tests, pkg-config metadata and bootstrap tools are outside the
payload.

The generated host tools supply config.sub. Verify its actual Aether
recognition and retain its identity with the generated configuration.
Source admission, native target support, parser behavior and resource
bounds, consumer linkage and distribution notice completion remain open.
Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic recording tools and execute no upstream code.
