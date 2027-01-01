<!-- SPDX-License-Identifier: BSD-2-Clause -->
# librelp 1.15.0

This static development draft covers one optional rsyslog input. Keep the
[release pin](source.kv) unchanged. The shipped config.sub lacks Aether
support. Extraction, target execution and package admission remain blocked.

## Build contract

The owner supplies a clean, confined work tree, distinct build and host
triples, a build shell, make, target CC, AR and RANLIB, and reviewed CFLAGS.
Use empty CPPFLAGS and LDFLAGS. The compiler must support -pthread and provide
the target SDK and transitive link inputs needed by configure. Keep tool and
provider paths stable, with no host search paths or writable aliases.

Bind GNUTLS_PREFIX to [GnuTLS 3.8.14](../../gnutls/3.8.14/source.kv) and
OPENSSL_PREFIX to [OpenSSL 3.5.10](../../openssl/3.5.10/source.kv) under
ROOT. Supply complete target include trees and lib/libgnutls.a, lib/libssl.a
and lib/libcrypto.a in their respective prefixes. Explicit flags bypass
pkg-config discovery. Header version checks cannot establish archive identity
or target ABI. The owner must verify both.

Enable both upstream TLS paths explicitly. Configure can finish without
gnutls_certificate_set_verify_function, so require its macro alongside
WITH_TLS, ENABLE_TLS and ENABLE_TLS_OPENSSL. Check the generated tool and
provider substitutions and successful pthread_create, clock_gettime and
socket searches, including the libc case. Override the Makefile's -mt
fallback with -pthread. Build only src/librelp.la and clear librelp_la_LIBADD
and LIBS for that target to keep provider archives separate.

## Staging and limits

Both profiles stage usr/lib/librelp.a, usr/include/librelp.h and the original
COPYING, COPYING.ASL20 and LICENSES/Apache-2.0.txt under
usr/share/licenses/librelp, all mode 0644. The default also stages
usr/share/doc/librelp/README. Lean omits only that file.

The upstream relp.pc template omits private link inputs. Leave it and the
libtool file out of the stage. [rsyslog discovery](../../rsyslog/8.2412.0/DISCOVERY.md)
and the full static link
including TLS dependencies, threads and any required socket and clock
libraries remain open. Recording tools exercise the phase contract only.
No runtime backend, trust roots, authentication policy, service or forwarding
is selected. Real linking and certificate acceptance and rejection need
separate owner verification.
