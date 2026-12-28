# libidn2 2.3.8 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libidn2
python3 -B tools/package_choices.py base/libidn2 --profile lean
```

Configure a fresh private out-of-tree static build. Disable NLS and
upstream documentation generation. Bind ICONV_PREFIX and
UNISTRING_PREFIX to the target dependency stages' usr directories. They
must contain the selected static archives and public headers. The generated
lib/Makefile must select those exact archives, report external libunistring
support and leave LTLIBINTL empty. The owner must verify both provider
receipts, their common SDK and the actual compiler and linker inputs.

Bind the build shell, GNU Make, target CC, AR and RANLIB wrappers, explicit
CFLAGS, CPPFLAGS and LDFLAGS, distinct build and host triples and reviewed
configure probe answers. Start with empty LIBS so configure can identify
the external iconv provider. Accept the selected libunistring archive alone
or followed by the selected iconv archive on upstream's retry. Each Make call
also receives the explicit static archives as LTLIBICONV and LTLIBUNISTRING.
Keep other host tools and dependency searches confined by the owner.

The release includes lib/data.c and lib/tr46map_data.c with the Unicode
inputs Idna2008.txt, IdnaMappingTable.txt and DerivedNormalizationProps.txt.
Require all five files as physical, nonempty release inputs. Copy the two
C tables to the fresh build/lib directory and require byte identity before
and after each Make call. Preserve the original source bytes.

Build gl all and unistring all separately for their private convenience
libraries. Then build only lib libidn2.la with GNU Make's -o data.c and
-o tr46map_data.c. These options suppress the upstream table rules even
when their prerequisites have newer timestamps. The table generators use
the target compiler and run the resulting executables. Missing Unicode
data can also activate upstream download rules. Keep the release tables
selected and enforce the owner's network-disabled execution boundary.
This draft does not authorize target generators, table regeneration or data
fetches. Helper libraries remain private.

Configure generates build/lib/idn2.h, while quoted includes can select the
source release header. Require these two copies to match before continuing
and keep that configured header with build/lib/.libs/libidn2.a.

Stage usr/lib/libidn2.a and usr/include/idn2.h. Both profiles retain COPYING,
COPYINGv2, COPYING.LESSERv3 and COPYING.unicode under
usr/share/licenses/libidn2. The default also stages README at
usr/share/doc/libidn2/README. Lean omits only that overview. All payload
files use mode 0644. The command, shared library and convenience libraries
are outside this payload.

The shipped config.sub does not recognize Aether. Preserve the actual
target identity and resolve that compatibility gap through owner review
before a native build. Verify ABI, locale and conversion behavior, Unicode
and dependency versions, runtime closure and consumer requirements. Source
admission, native support and real offline execution remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary checks use synthetic recording tools.
