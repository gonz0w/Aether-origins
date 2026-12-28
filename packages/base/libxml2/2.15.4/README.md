# libxml2 2.15.4 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libxml2
python3 -B tools/package_choices.py base/libxml2 --profile lean
```

Build only the LibXml2 target. Stage usr/lib/libxml2.a and the 45 public
headers listed by upstream CMake under usr/include/libxml2/libxml. Pair
those source headers with the generated build/libxml/xmlversion.h. Keep
config.h private. No pkg-config metadata, CMake exports or xml2-config
script is staged.

This draft disables programs, tests, Python bindings, dynamic modules,
thread support, iconv, ICU, zlib, readline and history. Legacy APIs and the
removed HTTP compatibility support stay disabled. Core parsing, HTML,
serialization, XPath and schema features keep their upstream defaults.
The resulting library has no thread support. Consumers must verify this
selection before using it with libxslt or other libraries.

Bind pinned host CMake and Ninja and an owner CMAKE_TOOLCHAIN_FILE for the
target C compiler, archiver, ranlib, flags, SDK and probe answers. Use
single-configuration Ninja, fresh build and stage directories and the
fixed build/out archive output. CMAKE_BUILD_TYPE=None keeps the owner's
optimization selection while upstream warning and PIC settings still apply.
Disable host pkg-config discovery with an empty PKG_CONFIG_EXECUTABLE.
Consumers supply LIBXML_STATIC, the include path and target runtime and
math libraries explicitly and verify the final link.

Retain Copyright at usr/share/licenses/libxml2/copyright.txt and the first
license comments from dict.c and list.c as dict-notice.txt and list-notice.txt
in that directory. Lean keeps all three notices and omits only the upstream
README.md at usr/share/doc/libxml2/README.md.

Follow the [owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
The source remains held. Upstream README.md cautions about processing
untrusted XML. Source admission and any application handling untrusted data
need separate review. Native ABI, encoding, parser behavior and consumer
integration remain open. Ordinary checks use synthetic recording tools and
execute no upstream build code.
