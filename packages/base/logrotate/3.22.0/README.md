# logrotate 3.22.0

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held release](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/logrotate
python3 -B tools/package_choices.py base/logrotate --profile lean
```

Both profiles stage `usr/sbin/logrotate`, its GPLv2 license and the popt
and libiconv notices. The default adds the generated logrotate.8 manual
and the shipped logrotate.conf.5 reference to it. Lean omits both.
No live configuration, state directory, scheduler or service is installed.

## Private build inputs

Bind POPT_PREFIX and ICONV_PREFIX to the private target `usr` trees from
[popt](../../popt/1.19/README.md) and [libiconv](../../libiconv/1.19.1/README.md).
Use matching SDK and dependency receipts. Provide only the reviewed static
libraries and headers. Isolate all compiler and linker searches from host
paths and other providers. Configure probes with `-lpopt` and the absolute
iconv archive. Make links the two absolute archives in that order.

Provide a fresh WRKDIR, pinned BUILD_SHELL, CC and MAKE wrappers, explicit
CFLAGS, empty CPPFLAGS and LDFLAGS, and distinct BUILD_TRIPLE and HOST_TRIPLE.
Keep tool and dependency paths free of spaces and shell metacharacters.
The recipe supplies the include and library paths. Use reviewed probe
answers and verify the generated configuration and final link map.
The shipped config.sub has no explicit Aether entry. Require a supported
target identity before a real build. Never substitute a different OS.

## Runtime limits

The draft disables optional ACL and SELinux detection. Do not use it to
rotate protected logs. Review ownership, permissions, locking, state writes,
scripts, mail and compression helpers before any runtime use. The upstream
defaults for /var/lib/logrotate.status, /bin/mail, /bin/gzip and /bin/gunzip
grant no access or provider selection. Recheck these defaults, generated
manuals, build rules and license terms on updates. Only synthetic recording
tools exercise this draft. Source admission and native acceptance remain open.
