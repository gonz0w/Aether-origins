<!-- SPDX-License-Identifier: BSD-2-Clause -->
# Nettle 4.0 and Hogweed

The [held source](source.kv) supplies two static libraries. Keep them
together for the [GnuTLS and chrony compatibility checks](../../gnutls/3.8.14/COMPATIBILITY.md).
Both previews require external [GMP 6.3.0](../../gmp/6.3.0/README.md).
The default includes the upstream README. Lean omits only that file.

## Cross-build inputs

Use the [owner environment](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam)
with a fresh source tree, distinct build and target triples, a build shell,
GNU make and separate CC_FOR_BUILD and target CC, AR and RANLIB wrappers.
Bind GMP_PREFIX under ROOT to the same target's include/gmp.h and
lib/libgmp.a. Supply reviewed CFLAGS and empty CPPFLAGS and LDFLAGS.
The draft derives include and library search paths from that prefix.
The owner must exclude host paths and competing shared libraries, verify
the generated header and archive as a pair and retain the target link map.

Use the portable C sources with assembler and runtime CPU dispatch
disabled. Request only libnettle.a and libhogweed.a. The public-key
configure option alone is insufficient. A failed GMP probe can produce
a successful reduced configuration. Check HAVE_LIBGMP, WITH_HOGWEED,
64-bit limbs without nails, and NETTLE_USE_MINI_GMP set to zero.

The release Makefile.in lines 349–368 and 379–443 use build-host tools
for table generation. The eccdata tool has its own mini-gmp source
dependencies. That host tool does not replace target GMP. Its generated
tables must use the target NUMB_BITS. Preserve the release's shipped DES
tables and stamp in the source tree. Never reuse generated build outputs.

## Payload and outstanding checks

Stage these files under usr with mode 0644.

* lib/libnettle.a and lib/libhogweed.a
* include/nettle with the public headers from Makefile.in lines 245–264
  and the generated version.h
* lib/pkgconfig/nettle.pc and lib/pkgconfig/hogweed.pc for the static
  /usr layout, with the Nettle and GMP dependencies visible to consumers
* share/licenses/nettle with COPYINGv2, COPYINGv3 and COPYING.LESSERv3
* share/doc/nettle/README when documentation is selected

The shipped config.sub lacks Aether support. Extraction and native tests
stay blocked. Recording tools check the recipe only. Actual generator
execution, licenses for redistribution, archive symbols, ABI, metadata
resolution under a target sysroot and consumer links require separate
verification. No provider selection or package admission follows.
