# libffi 3.8.3 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libffi
python3 -B tools/package_choices.py base/libffi --profile lean
```

Build only the upstream libffi.la target with shared libraries disabled.
Stage build/.libs/libffi.a as usr/lib/libffi.a and the configured physical
include/ffi.h and include/ffitarget.h files as usr/include/ffi.h and
usr/include/ffitarget.h. Configure generates ffi.h and copies the selected
architecture's ffitarget.h into the build directory. No pkg-config metadata,
Libtool archive, tests or shared library enters the payload.

Use a pinned build shell and Make, target compiler, archiver, ranlib, SDK,
explicit flags, build and host triples, and reviewed configure probe answers.
Set CXX=false and bind CXXFLAGS explicitly, possibly empty, for the unused
C++ probes to prevent ambient compiler selection.
Configure and build use a fresh private out-of-tree build directory and one
Make job. The fixed /usr/lib path disables upstream compiler-based library
directory selection. Upstream documentation generation is disabled in both
profiles. Keep effective compiler and linker flags in the owner receipt,
including flags added by upstream configure.

The shipped config.sub does not recognize an Aether OS identity. Preserve
the actual target identity and resolve that compatibility gap through owner
review before a native build. The architecture selected by configure.host
still needs Aether calling-convention, data-layout, unwinding and static
runtime validation. Closure support also requires reviewed executable-memory
and trampoline behavior. This draft preserves upstream trampoline defaults
and grants no executable-memory capability. CPython ctypes linkage and its
callback behavior require a separate consumer review and target oracle.

Both profiles retain LICENSE at usr/share/licenses/libffi/license.txt.
The default docs=yes also stages README.md at
usr/share/doc/libffi/README.md. Lean omits only that overview. Library,
headers and notice files use mode 0644.

Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
The source remains held. Native ABI, SDK, runtime closure, source admission
and CPython integration remain open. Ordinary checks use synthetic recording
tools and execute no upstream build code.
