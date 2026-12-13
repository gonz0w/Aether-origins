# Headless tools for development and administration

SPDX-License-Identifier: BSD-2-Clause

Start with narrow operations that can give an accurate answer on Aether.
The [grep and cut draft](base/toybox-dev/0.8.14/README.md) covers two
build consumers. For administration, try file mode and apparent size
first. **Allocated disk usage is blocked** on the inspected provider.

## Disk and process diagnostics

The [inspection](../docs/evidence/headless-fit/observations.json) records
seven applet declarations from [Toybox 0.8.14](base/toybox/0.8.14/source.kv).
Only stat appears in the [system import selection](https://github.com/gonz0w/Aether/blob/b46c1bb921b07675b62d8b12ed5a258eb3650151/userland/experiments/package-hash-fit/miniconfig-state-import).
That experiment has its own patches. No additional command is enabled here.

The [provider build](https://github.com/gonz0w/Aether/blob/b46c1bb921b07675b62d8b12ed5a258eb3650151/userland/experiments/filesystem-service/r1-zsh-source.py)
includes [fd-hash-native.c](https://github.com/gonz0w/Aether/blob/b46c1bb921b07675b62d8b12ed5a258eb3650151/userland/experiments/filesystem-service/fd-hash-native.c#L183-L319).
Its metadata routine initializes the structure to zero and fills mode,
size, inode, link count, device and timestamps for ordinary files.
It leaves st_blocks and st_blksize zero. A successful command can
therefore report zero allocation for a nonempty, allocated file.
This finding is specific to the inspected provider and revision.

| Candidate | Smallest useful test | Remaining owner evidence |
| --- | --- | --- |
| stat | On a private regular file with three bytes and mode 0600, expect `stat -c '%a %s'` to print `600 3`. Verify `%a` on a 0700 directory for [pkg-mgr](https://github.com/gonz0w/Aether/blob/b46c1bb921b07675b62d8b12ed5a258eb3650151/pkg-mgr/docs/NATIVE-PACKAGE-PREREQUISITES.md#L54). | Check symlink versus referent, denial and missing paths. Default output includes allocation. Require truthful %b and %o, identity lookup and filesystem statistics before general use. |
| du | For the same file, `du -b` should print 3, a tab, the operand and a newline. This measures apparent bytes. | Default totals use st_blocks in 512-byte units. Compare sparse and fully allocated files with equal logical size. Exercise hard-link deduplication, symlink loops, missing children and interrupted directory reads. |
| df | Compare visible filesystem totals, free blocks, available blocks and inode counts against owner measurements. | Bind authorized mount enumeration and statvfs. The generic xgetmountlist path reads /proc/mounts and can leave statistics zero after errors. Never infer free space from du. |
| free | Check memory units, total, free, buffers and swap against a known resource snapshot. | Define the visible resource scope. The applet uses sysinfo without checking the return. Reject unavailable measurements instead of printing invented totals. |
| uptime | Compare elapsed time and boot time across a wall-clock adjustment. | Requires reliable sysinfo, local time and load averages. Default output also reads utmpx sessions. Check denial and unavailable accounting, including the unchecked sysinfo result. |
| ps | Check a permitted child before and after exit. Omit processes outside the caller's authority. | The shared ps.c reads Linux process records, task trees, ticks and terminal data. Identify an owner-approved native source before selecting the applet. |
| top | After ps, check two bounded batch samples and terminal restoration on cancellation. | The same source reads /proc/stat and /proc/meminfo for resource displays. Check changing counters, process exit between samples and denied views. Keep iotop and process-control commands outside this selection. |

The du walker in lib/dirtree.c needs directory-relative metadata, open,
readlink and iteration. Its readdir loop can terminate without checking
a final read error. A partial tree must never be presented as complete.
The narrow stat and du tests are proposed witnesses. They do not restrict
the options of the upstream binaries. Do not expose a partly working
binary under its full command name. Prefer an existing native provider
for a genuine interface gap over adding a compatibility filesystem.

## Library discovery

The [pkgconf 3.0.11 archive](base/pkgconf/3.0.11/source.kv) includes a
release configure script. After the C runtime, Make and shell tools are
qualified, test the following upstream controls in an isolated build.
Use explicit build and host identities. Keep build-machine programs and
target package searches separate.

| Input | First choice |
| --- | --- |
| Library linkage | --enable-static --disable-shared --disable-dependency-tracking. Verify actual linked dependencies. A static libpkgconf alone cannot establish a fully static program. |
| Target paths | --prefix=/usr --with-pkg-config-dir=/usr/lib/pkgconfig:/usr/share/pkgconfig --with-system-libdir=/usr/lib --with-system-includedir=/usr/include |
| Personality | --with-personality-dir=/usr/share/pkgconfig/personality.d. Require an isolated target tree and no ambient user or host configuration. |
| Build and payload | Request only the pkgconf make target, which depends on libpkgconf.la. Inspect the actual executable before staging. Retain COPYING and AUTHORS. Omit bomtool, spdxtool, pccritic, development files and automatic pkg-config aliases. |

The release configure.ac warns that Autotools support is scheduled for
removal in 3.1. Revisit the bootstrap order before changing versions.
Keep the current pin. Source authority, bundled licenses, extraction,
target builds and compatibility still require review.

### Offline search checks

[origins-answer.pc](../tests/fixtures/developer-build/pkgconf/origins-answer.pc)
requires [origins-detail.pc](../tests/fixtures/developer-build/pkgconf/origins-detail.pc)
privately. These are synthetic metadata files. The flags are expected
tokens only. Never evaluate them as shell input.

The host reference was **3.0.7**. A conflicting PKG_CONFIG_PATH returned
99.0.0 even with PKG_CONFIG_LIBDIR set. In the pinned 3.0.11 source,
libpkgconf/client.c adds PKG_CONFIG_PATH first. Start from a clean
environment with PKG_CONFIG_LIBDIR restricted to the private target
directory. Repeat these checks on native pkgconf before offering a
pkg-config command mapping.

| Query for origins-answer | Expected result with isolated search |
| --- | --- |
| --modversion | 1.4.0 |
| --exists with >= 1.4.0, then >= 1.4.1 | Exit 0, then 1 |
| --cflags | -I/target/include/answer |
| --libs | -L/target/lib -lanswer |
| --static --libs | -L/target/lib -lanswer -ldetail |
| --static --exists with only the public file present | Exit 1, even when a private dependency exists outside the selected directory |

Reproduce the [inspection and reference queries](../docs/evidence/headless-fit/observe.py.txt)
from the checkout with retained archives, the recorded host executable
and library, a private work/or04-headless-fit directory and an Aether
checkout containing the recorded commit. The script reads Git objects
without running the system build. It retains query results in a fresh
private subdirectory. The ordinary gate checks the recorded inputs offline.

```sh
python3 -B docs/evidence/headless-fit/observe.py.txt ../Aether/.deps/hash-leaf-work
```
