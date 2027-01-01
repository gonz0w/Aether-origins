# Developer and administration sources

SPDX-License-Identifier: BSD-2-Clause.

This [Origins catalog](README.md#headless-source-candidates) lists 99 vanilla
source candidates. Select a record to see the upstream URL, byte count
and SHA-256. The [first 79 archives](../docs/evidence/catalog-02/observations.json)
matched checksums from Homebrew or Void. The [13 administration inputs](../docs/evidence/admin-inputs/observations.json)
and [six network sources](../docs/evidence/network-inputs/observations.json)
matched Homebrew or Alpine checksums. The [storage source](#storage-administration)
matched Aether's research pin. The [xxhsum draft](base/xxhash/0.8.4/README.md) uses the recorded
source unchanged. No binaries are included. Signatures, licensing, offline inputs,
builds and native behavior remain to be reviewed.

[Developer dependencies](#developer-dependencies) ·
[Shell utilities](#shell-utilities) · [Diagnostics](#diagnostics) ·
[System administration](#system-administration) · [Administration inputs](#administration-inputs) ·
[Network administration](#network-administration) · [Storage administration](#storage-administration)

- Select build dependencies per recipe. Keep host generators separate from
  target programs. Language packages still need their own offline inputs.
- Alternative commands do not replace Toybox, mawk or shell builtins.
  Completions and directory hooks require explicit configuration.
- Check [native diagnostic limits](HEADLESS.md#disk-and-process-diagnostics)
  before relying on process counters, disk usage or device data.
  Linux-specific interfaces may need another provider on Aether.
- Administration candidates grant no device access or privileges.
  No scheduled jobs, DNS, time or logging services are enabled.

## Developer dependencies

| Source record | Purpose |
| --- | --- |
| [autoconf 2.73](base/autoconf/2.73/source.kv) | Generate configure scripts |
| [automake 1.20](base/automake/1.20/source.kv) | Generate Makefile templates |
| [libtool 2.6.2](base/libtool/2.6.2/source.kv) | Library build support |
| [m4 1.4.21](base/m4/1.4.21/source.kv) | Macro processor for Autoconf |
| [perl 5.44.0](base/perl/5.44.0/source.kv) | Script interpreter for build and generation tools |
| [bison 3.8.2](base/bison/3.8.2/source.kv) | Parser generator |
| [flex 2.7.22](base/flex/2.7.22/source.kv) | Scanner generator |
| [re2c 4.6](base/re2c/4.6/source.kv) | Generate lexers |
| [gperf 3.3](base/gperf/3.3/source.kv) | Generate perfect hash tables |
| [swig 4.5.1](base/swig/4.5.1/source.kv) | Generate language bindings |
| [texinfo 7.3](base/texinfo/7.3/source.kv) | Build GNU documentation |
| [gmp 6.3.0](base/gmp/6.3.0/source.kv) | Multiple-precision integers |
| [mpfr 4.2.2](base/mpfr/4.2.2/source.kv) | Multiple-precision floating point |
| [libmpc 1.4.1](base/libmpc/1.4.1/source.kv) | GNU MPC complex arithmetic |
| [libxml2 2.15.4](base/libxml2/2.15.4/source.kv) | XML parsing |
| [libxslt 1.1.45](base/libxslt/1.1.45/source.kv) | XSLT processing |
| [libyaml 0.2.7](base/libyaml/0.2.7/source.kv) | YAML parsing |
| [utf8proc 2.12.0](base/utf8proc/2.12.0/source.kv) | Unicode normalization and character properties |
| [libunistring 1.5](base/libunistring/1.5/source.kv) | Unicode string operations |
| [libuv 1.53.0](base/libuv/1.53.0/source.kv) | Asynchronous I/O for tools such as CMake |
| [libevent 2.1.13](base/libevent/2.1.13/source.kv) | Event loop for tmux and other programs |
| [oniguruma 6.9.10](base/oniguruma/6.9.10/source.kv) | Regular expressions for jq |
| [libidn2 2.3.8](base/libidn2/2.3.8/source.kv) | Internationalized domain names |
| [libpsl 0.23.3](base/libpsl/0.23.3/source.kv) | Public suffix handling |
| [nghttp3 1.19.0](base/nghttp3/1.19.0/source.kv) | HTTP/3 library |
| [popt 1.19](base/popt/1.19/source.kv) | Command-line option parsing |
| [xxhash 0.8.4](base/xxhash/0.8.4/source.kv) | Fast non-cryptographic checksums |
| [libb2 0.98.1](base/libb2/0.98.1/source.kv) | BLAKE2 library |
| [libusb 1.0.30](base/libusb/1.0.30/source.kv) | USB device library |
| [libbsd 0.12.2](base/libbsd/0.12.2/source.kv) | BSD utility interfaces |
| [libmd 1.3.0](base/libmd/1.3.0/source.kv) | Message digest interfaces |
| [libpipeline 1.5.8](base/libpipeline/1.5.8/source.kv) | Subprocess pipelines for man-db |
| [libestr 0.1.11](base/libestr/0.1.11/source.kv) | String handling for rsyslog |
| [libfastjson 0.99.8](base/libfastjson/0.99.8/source.kv) | JSON support for rsyslog |

## Shell utilities

| Source record | Purpose |
| --- | --- |
| [sed 4.10](base/sed/4.10/source.kv) | GNU stream editor |
| [grep 3.12](base/grep/3.12/source.kv) | GNU text search |
| [gawk 5.4.2](base/gawk/5.4.2/source.kv) | GNU awk interpreter |
| [findutils 4.11.0](base/findutils/4.11.0/source.kv) | GNU find, xargs and related commands |
| [diffutils 3.12](base/diffutils/3.12/source.kv) | GNU diff, cmp and related commands |
| [jq 1.8.2](base/jq/1.8.2/source.kv) | Query and transform JSON |
| [yq 4.55.1](base/yq/4.55.1/source.kv) | Query YAML and other structured formats |
| [which 2.23](base/which/2.23/source.kv) | Look up commands on the search path |
| [tree 2.3.2](base/tree/2.3.2/source.kv) | Print directory hierarchies |
| [eza 0.23.5](base/eza/0.23.5/source.kv) | Interactive directory listings |
| [bc 1.08.2](base/bc/1.08.2/source.kv) | Arbitrary-precision calculator |
| [parallel 20261122](base/parallel/20261122/source.kv) | Run independent jobs concurrently |
| [shellcheck 0.12.0](base/shellcheck/0.12.0/source.kv) | Shell script diagnostics |
| [shfmt 3.15.0](base/shfmt/3.15.0/source.kv) | Format shell scripts |
| [zsh-completions 0.36.0](base/zsh-completions/0.36.0/source.kv) | Additional completion definitions for Zsh |
| [tmux 3.8a](base/tmux/3.8a/source.kv) | Terminal multiplexer |
| [direnv 2.38.2](base/direnv/2.38.2/source.kv) | Per-directory environment management |

## Diagnostics

| Source record | Purpose |
| --- | --- |
| [htop 3.5.3](base/htop/3.5.3/source.kv) | Interactive process viewer |
| [btop 1.4.8](base/btop/1.4.8/source.kv) | Resource monitor |
| [bottom 0.15.0](base/bottom/0.15.0/source.kv) | Terminal system monitor (btm) |
| [procs 0.14.12](base/procs/0.14.12/source.kv) | Process listings |
| [lsof 4.99.7](base/lsof/4.99.7/source.kv) | List open files |
| [sysstat 12.8.1](base/sysstat/12.8.1/source.kv) | System activity counters |
| [ncdu 2.9.2](base/ncdu/2.9.2/source.kv) | Interactive disk usage |
| [dust 1.2.8](base/dust/1.2.8/source.kv) | Directory size summaries |
| [duf 0.9.1](base/duf/0.9.1/source.kv) | Filesystem space summaries |
| [time 1.10](base/time/1.10/source.kv) | GNU command timing and resource use |
| [hyperfine 2.0.0](base/hyperfine/2.0.0/source.kv) | Compare command runtimes |
| [hwloc 2.16.0](base/hwloc/2.16.0/source.kv) | Hardware topology |
| [pciutils 3.15.0](base/pciutils/3.15.0/source.kv) | PCI device information |
| [usbutils 020](base/usbutils/020/source.kv) | USB device information |
| [lm-sensors 3.6.2](base/lm-sensors/3.6.2/source.kv) | Hardware sensor readings |
| [smartmontools 7.5](base/smartmontools/7.5/source.kv) | Storage device health |

## System administration

| Source record | Purpose |
| --- | --- |
| [mandoc 1.14.6](base/mandoc/1.14.6/source.kv) | Read and format manuals |
| [man-db 2.13.3](base/man-db/2.13.3/source.kv) | Index and search manuals |
| [rsync 3.5.2](base/rsync/3.5.2/source.kv) | Synchronize file trees |
| [rclone 1.76.1](base/rclone/1.76.1/source.kv) | File synchronization and remote storage clients |
| [attr 2.6.0](base/attr/2.6.0/source.kv) | Extended file attribute tools |
| [acl 2.4.0](base/acl/2.4.0/source.kv) | File access control list tools |
| [logrotate 3.22.0](base/logrotate/3.22.0/source.kv) | Rotate logs |
| [rsyslog 8.2412.0](base/rsyslog/8.2412.0/source.kv) | Log collection and forwarding |
| [cronie 1.7.2](base/cronie/1.7.2/source.kv) | Scheduled jobs |
| [chrony 4.9](base/chrony/4.9/source.kv) | Time synchronization |
| [unbound 1.26.3](base/unbound/1.26.3/source.kv) | Validating DNS resolver |
| [dnsmasq 2.93](base/dnsmasq/2.93/source.kv) | DNS forwarding and DHCP service |

## Administration inputs

These are possible inputs for the [base capabilities](../docs/BASE-PACKAGES.md).
No recipe selects them. The [comparison record](../docs/evidence/admin-inputs/observations.json)
preserves the observed digest and a license lead for each source.
Review the actual notices before redistribution.

| Source | Use and selection boundary |
| --- | --- |
| [GnuTLS 3.8.14](base/gnutls/3.8.14/source.kv) | chrony 4.9 lists GnuTLS and Nettle for Network Time Security in INSTALL. Trust roots, PKCS #11 support and clock policy remain open. |
| [Nettle 4.0](base/nettle/4.0/source.kv) | [GnuTLS and chrony](base/gnutls/3.8.14/COMPATIBILITY.md) account for the 4.0 digest API. Target linking remains open. |
| [libtasn1 4.21.0](base/libtasn1/4.21.0/source.kv) | GnuTLS 3.8.14 requires external libtasn1 4.9 or newer. The bundled copy was removed. |
| [tzcode 2026f](base/tzcode/2026f/source.kv) | IANA time zone tools including zic. Keep the compiler separate from installed rules. |
| [tzdata 2026f](base/tzdata/2026f/source.kv) | Matching civil time rules for schedules and log timestamps. No default zone. |
| [Libgcrypt 1.12.5](base/libgcrypt/1.12.5/source.kv) | rsyslog 8.2412.0 offers log file encryption in configure.ac. This does not select disk encryption. |
| [libgpg-error 1.62](base/libgpg-error/1.62/source.kv) | [Libgcrypt discovery](base/libgcrypt/1.12.5/DISCOVERY.md) also requires a build-host helper. The current stage lacks it. |
| [librelp 1.15.0](base/librelp/1.15.0/source.kv) | [rsyslog discovery](base/rsyslog/8.2412.0/DISCOVERY.md) requires relp 1.2.14 or later and separate client and server link checks. No forwarding configured. |
| [libfido2 1.17.0](base/libfido2/1.17.0/source.kv) | OpenSSH INSTALL lists optional USB security keys. Aether device access and a working backend remain open. |
| [libcbor 0.15.2](base/libcbor/0.15.2/source.kv) | CBOR encoding for libfido2. Its CMake configuration also checks compression and crypto libraries. |
| [GDBM 1.26](base/gdbm/1.26/source.kv) | One database option for man-db 2.13.3 indexes. Manual viewing does not select a database. |
| [libzip 1.12.1](base/libzip/1.12.1/source.kv) | ZIP handling and ziptool. CMake requires zlib, still parked for admission. No zip or unzip command alias. |
| [hwdata 0.414](base/hwdata/0.414/source.kv) | Includes pci.ids and usb.ids for device names. Database paths and hardware enumeration require separate checks. |

The two time zone archives have common top-level names and no enclosing
release directory. Keep them separate until a recipe specifies how to
handle collisions. Both contain a version file marked 2026f. See LICENSE
in each for public domain and file-specific terms.

## Network administration

These six sources cover [base networking and diagnostics](../docs/BASE-PACKAGES.md).
They share the administration input role. No driver, resolver, trust store,
service, key or interface is selected. See the [comparison checksums and license leads](../docs/evidence/network-inputs/observations.json).

| Source | Potential use | Open decision |
| --- | --- | --- |
| [dhcpcd 10.5.3](base/dhcpcd/10.5.3/source.kv) | DHCPv4, DHCPv6 and IPv6 router advertisements | Aether must expose link, address and route operations. Keep DNS changes and network hooks separate. |
| [wpa_supplicant 2.12.2](base/wpa_supplicant/2.12.2/source.kv) | Wi-Fi authentication and association | Its README lists platform driver backends. Aether needs its own supported driver interface and credential handling. |
| [iperf3 3.22.2](base/iperf3/3.22.2/source.kv) | Throughput measurement between cooperating endpoints | Requires explicit test traffic and a peer. No listener or traffic is enabled. |
| [ldns 1.9.2](base/ldns/1.9.2/source.kv) | Includes drill for DNS diagnostics. OpenSSH 10.6p2 offers optional DNSSEC support via ldns. | Qualify resolver behavior and encrypted transport separately. |
| [ngtcp2 1.27.0](base/ngtcp2/1.27.0/source.kv) | QUIC for curl 8.24.0 with nghttp3 | Check TLS backend and API compatibility before selecting this HTTP/3 path. |
| [p11-kit 0.26.6](base/p11-kit/0.26.6/source.kv) | Optional PKCS #11 support in GnuTLS | Review module discovery, provider access and trust policy separately. |

The selected sources are whole upstream archives. A role describes why
Origins retains an archive. It does not authorize every included tool,
daemon, hook or example in a system image.

## Storage administration

[OpenZFS 2.4.4](base/openzfs/2.4.4/source.kv) preserves the upstream
commit archive for [Aether's storage investigation](https://github.com/gonz0w/Aether/blob/18ffb671f44d9c2e036c1f535d21ae4ca1af10cb/docs/OPENZFS-FEASIBILITY.md#L1578-L1598).
It includes the zfs and zpool command sources and the libzpool engine.
The engine's Makefile.am lists in-tree libraries including libzstd,
plus zlib, math and thread dependencies. The standalone zlib admission
remains parked. Keep upstream notices, including COPYRIGHT, NOTICE,
LICENSE and file-specific exceptions to the CDDL.

The [original matched offline](../docs/evidence/base-originals/RESULTS.md#storage-source).
Origins imported no Aether adapters. This entry selects no kernel module,
administration command, disk format, encryption scheme or recovery policy.
Storage authority and native integration remain with Aether.
