# Nettle 4.0 with GnuTLS and chrony

Both held consumers account for the Nettle 4.0 digest API. Keep the
existing pins for further build work. A target build still needs evidence
that the headers, libraries and selected features agree.

| Consumer | Source finding | Remaining check |
| --- | --- | --- |
| [GnuTLS 3.8.14](source.kv) | Explicit 4.0 support and matching digest calls | Resolve both Nettle libraries, external GMP and libtasn1 together |
| [chrony 4.9](../../chrony/4.9/source.kv) | Matching hash and CMAC calls | Verify which provider and Network Time Security (NTS) features survived configuration |

All three release archives matched their recorded sizes and SHA-256 hashes.
References below use release-relative paths and line numbers. This review
compared source text only. It establishes neither source authenticity nor
target ABI compatibility.

## The interface that changed

[Nettle 4.0](../../nettle/4.0/source.kv) changed context layouts and both
shared library major versions. Its hash digest callback now takes only
the context and destination. The AES-CMAC digest functions also drop the
length argument. See NEWS lines 3–34, nettle-types.h line 113,
nettle-meta.h lines 109–126 and cmac.h lines 204–218. Reject any mixture
of 3.x and 4.0 headers and libraries, including stale objects built against
the older context layouts.

GnuTLS NEWS lines 294–297 announce support. In lib/nettle/mac.c lines
896–902 and 964–977 the major-version guard selects the two-argument
calls. The latter path also requires the expected output size.

chrony NEWS line 18 records the update. In hash_nettle.c lines 105–121
and cmac_nettle.c lines 101–122 only the pre-4 branches pass a length.
Both files include nettle/version.h at line 33. Each path writes to a
local buffer before copying the requested output.

## GnuTLS needs both libraries

GnuTLS m4/hooks.m4 lines 71–108 and configure lines 14536–14846 require
both nettle and hogweed at 3.10 or newer. The same release requires
external libtasn1 at 4.9 or newer. NEWS lines 121–128 record removal of
the mini-GMP option and the bundled ASN.1 library. Use the held
[GMP 6.3.0](../../gmp/6.3.0/README.md) and
[libtasn1 4.21.0](../../libtasn1/4.21.0/README.md) drafts as inputs to
check. Neither stage supplies a complete metadata environment.

* Nettle configure.ac lines 245–273 can **warn and disable public-key
  support** when the external GMP check for `__gmpn_zero_p` fails.
  Makefile.in lines 30–31 and 46 make the Hogweed library and metadata
  conditional. Require both archives, both metadata files and the matching
  generated GMP header and limb size for this static build.
* GnuTLS checks `__gmpz_cmp` only when GMP_LIBS is empty. Explicit flag
  pairs can bypass the corresponding pkg-config version queries. Require
  independent version and target checks when supplying flags directly.
* Inspect the generated metadata and actual static link map. Nettle
  hogweed.pc.in lines 13–17 switch the Nettle and library dependencies
  between public and private fields by build mode. GnuTLS lib/gnutls.pc.in
  lines 20–24 carries private requirements and libraries. Verify that the
  final consumer resolves the complete target dependency set, including
  any enabled optional features. The [librelp draft](../../librelp/1.15.0/README.md)
  keeps those libraries separate.

## chrony can change providers

A failed pkg-config tool check disables both candidates in chrony configure
lines 576–584. Lines 915–998 try Nettle for hashing, probe CMAC separately
and allow other hash providers. A successful hash probe alone says nothing
about NTS.

Lines 1000–1058 check GnuTLS TLS 1.3 interfaces and try AES-SIV-CMAC
through Nettle, with a GnuTLS fallback. The Nettle SIV probe uses the
existing library flags. Check the selected objects and link inputs even
when both packages were discovered. For a requested Nettle hash and SIV
profile require hash_nettle.o and siv_nettle.o. For NTS also require
HAVE_SIV, FEAT_NTS, tls_gnutls.o and the NTS objects. Reject an unexpected
fallback or a missing requested feature.

Before accepting either consumer, isolate target metadata, trace the actual
headers and verify target compile and link results. No provider, trust
roots, clock policy, network service or native qualification is selected.
