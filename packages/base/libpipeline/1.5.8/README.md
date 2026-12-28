# libpipeline 1.5.8 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libpipeline
python3 -B tools/package_choices.py base/libpipeline --profile lean
```

Configure a fresh private out-of-tree build with static libraries enabled.
The owner supplies pinned build shell, Make, target CC, AR and RANLIB
wrappers, explicit CFLAGS, CPPFLAGS and LDFLAGS, distinct build and host
triples and reviewed configure probe answers. Clear ambient LIBS,
MAKEFLAGS and MFLAGS. Set PKG_CONFIG=false to keep the optional Check test
framework out of host discovery. No target test execution is selected.

The release's configure script uses SHELL for both host operations and the
configured C definition. Pass the literal configure argument SHELL=/bin/sh
and require config.h to contain that exact target path. Keep CONFIG_SHELL
bound to the pinned build wrapper. The owner must also bind and permit
/bin/sh inside the isolated build environment, because configure can use
that path for host operations. Each Make invocation explicitly selects the
build wrapper as its recipe shell. These checks do not establish confinement
or authenticate the shell provider. Resolve both host tool identity and the
native /bin/sh provider before an execution trial.

Build gl/lib all first to generate the bundled gnulib headers and private
libgnu.la convenience library. Require gl/lib/libgnu.la and
gl/lib/.libs/libgnu.a before building the direct lib libpipeline.la target.
Upstream links that convenience library into libpipeline. Keep the helper
outputs through staging for owner inspection and verify the final archive's
complete target runtime closure. Freshness checks reject preexisting helper
or final output directories. Retain failed outputs for review.

Stage build/lib/.libs/libpipeline.a as usr/lib/libpipeline.a and the shipped
lib/pipeline.h as usr/include/pipeline.h. The configured config.h and gnulib
headers remain private. Both profiles retain COPYING under
usr/share/licenses/libpipeline. The default also stages README.md at
usr/share/doc/libpipeline/README.md. Lean omits only that overview. All
payload files use mode 0644. Shared libraries, pkg-config metadata, manuals
and test programs are outside this payload. Preserve the GPL terms and
review the selected static consumer's distribution obligations separately.

The release requires working fork. Native qualification must cover process
creation, execution, pipes, descriptors, signals, waiting, environment and
error propagation against the Aether contracts. The shipped config.sub does
not recognize Aether. Preserve the actual target identity and resolve that
gap before a native build. Source admission, configured gnulib replacements
and real consumer linkage remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic recording tools and execute no upstream build
code.
