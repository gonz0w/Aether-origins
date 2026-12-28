# libestr 0.1.11 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libestr
python3 -B tools/package_choices.py base/libestr --profile lean
```

Configure a fresh private out-of-tree static build using the shipped
configure script and Makefile templates. The owner supplies pinned build
shell, Make, target CC, AR and RANLIB wrappers, explicit CFLAGS, CPPFLAGS
and LDFLAGS, distinct build and host triples and reviewed configure probe
answers. Bind CONFIG_SHELL to the build wrapper and set CONFIG_SITE to
/dev/null. Clear ambient LIBS, MAKEFLAGS and MFLAGS. Require empty LIBS
and rt_libs in the configured src/Makefile. No external target library is
selected by this draft.

Disable the upstream testbench and build only the serialized src
libestr.la target. Preserve ordinary upstream compiler and debug defaults.
The release probes the build host with uname and has an AIX branch that
replaces compiler flags and libraries. The owner must inspect host identity,
configured tool choices and actual compiler inputs. The empty-library check
rejects the branch's additional provider. It cannot authenticate tools or
establish isolation.

Stage build/src/.libs/libestr.a as usr/lib/libestr.a and the release
include/libestr.h as usr/include/libestr.h. Keep config.h private. Both
profiles retain the complete COPYING notice under usr/share/licenses/libestr.
The default also stages the release README at usr/share/doc/libestr/README.
That upstream file currently contains only a placeholder. Lean omits it.
All payload files use mode 0644. Shared libraries, pkg-config metadata,
test programs and generated documentation are outside this payload.
Preserve the LGPL terms and review static consumer distribution obligations
before publication.

The shipped config.sub does not recognize Aether. Preserve the actual
target identity and resolve that gap before a native build. Verify integer
and length types, allocation and string conversion behavior, public header
compatibility and complete static runtime closure against the target SDK.
The rsyslog consumer selection remains separate. Source admission, native
support and real consumer linkage remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic recording tools and execute no upstream code.
