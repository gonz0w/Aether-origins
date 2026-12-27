# System shell and core command choices

SPDX-License-Identifier: BSD-2-Clause

[Aether userland][bp] selected Zsh, Toybox, mawk and individual GNU
programs for development in [Aether #447](https://github.com/gonz0w/Aether/pull/447).
This updates the [Origins proposal](https://github.com/gonz0w/Aether-origins/issues/40).
Dash stays parked. All eight upstream sources remain on hold. The
selection changes no recipes or installed commands. Target behavior
remains **proposed** under [PX-01–04](../docs/vendor/aether-distribution/v0.1.0/POSIX.md).

## Shell entry points

Use [Zsh 5.9.2](base/zsh/5.9.2/source.kv) for all three evaluations.
A single archive need not mean a single binary or permission set.

| Role | Development invocation | Required boundary |
| --- | --- | --- |
| System scripts | Resolve both `/bin/sh` and bare `sh` with `sh` as the basename of `argv[0]` at process startup. Non-login, noninteractive, no privilege transition. | Support shebangs, script operands, redirected stdin and `-c`. Pin PATH, clear ENV and CDPATH, and preserve positional arguments. |
| Normal interactive shell | Invoke as `zsh` with separately reviewed startup files, terminal data and completion paths. | Qualify line editing, interrupts, job control, disconnect and terminal restoration independently. Never source interactive settings from package scripts. |
| Live and rescue | Start an interactive, non-login `sh` on the granted console with ENV unset. | Require no home, plugins, network, writable configuration or installed package store. Measure closure and cold boot fit. Test EOF, interrupt, restart and recovery with optional terminal data absent. |

Invocation matters. In the pinned archive, Src/init.c:1737–1767 and
Src/options.c:534–553 choose emulation from the invocation name.
Src/init.c:1300–1328 separates login profiles, interactive ENV and
privileged startup from ordinary scripts. The privileged branch can read
/etc/suid_profile. Exclude it from these profiles. Do not use an alias,
a startup-file switch or a later `emulate sh` command. Plain Zsh gives
`status` a read-only meaning and ties `path` to PATH. Startup in sh mode
omits those bindings (Src/params.c:388–459, 798–807). Both names are
ordinary variables in the [package scripts](#consumer-checks).

Check `SH_WORD_SPLIT`, unmatched globs and single-destination redirects
against the sh defaults in Doc/Zsh/compat.yo:44–81 and Src/options.c.
The upstream manual limits emulation guarantees. Where its ENV summary
is broader than the interactive check in Src/init.c, require a separate
startup sentinel for each entry point.

For scripts, pin LC_ALL=C, a private TMPDIR, HOME outside the package
root and the initial umask and descriptors. Provide /dev/null and a
scoped stderr path for awk. Rescue must still start without these
package-specific inputs. Do not start package operations until they exist.

Keep the [system shell contract](../docs/evidence/shell-providers/RESULTS.md#minimum-contract)
and its dedicated FreeBSD sh fallback for comparison if compatibility or
rescue fit fails. The [import experiment](README.md#prepare-the-native-import-sources)
used Aether-specific changes. It cannot qualify vanilla Zsh. Pin Make's
BUILD_SHELL, generated config.status and recipe interpreter separately.
[Bash stays a Toybox build-host input](README.md#toybox-build-host).

## Command map

The [userland matrix][bp] at Aether `2d3381a94bfa9ca4158e076414bd2c9f7e71081f`
defines the 39 BP groups and their acceptance cases. The 41 names below
include both spellings of test and both constant statuses. For BP-02–06,
test both the Zsh builtin and the external provider shown below.
**Rescue** marks the initial console and file-repair subset of 32 names.
A dash means no separate
requirement for rescue. Builtins remain part of the shell. The
[complete rescue requirements](../docs/BASE-PACKAGES.md) also need an
editor, unlock, verification and offline recovery tools outside this table.

| Group | Command | Development provider | Rescue | Required distinction |
| --- | --- | --- | --- | --- |
| BP-01 | sh | Zsh | yes | Script entry and console entry qualify separately |
| BP-02 | printf | Toybox | yes | Also shell builtin. Preserve empty arguments, escapes and output errors |
| BP-03 | test, `[` | Toybox | yes | Also shell builtins. Reject missing closing bracket separately from false |
| BP-04 | true, false | Toybox | yes | Also shell builtins. External status 0 and 1 respectively |
| BP-05 | echo | Toybox | yes | Also shell builtin. Use printf for escapes and option-like text |
| BP-06 | pwd | Toybox | yes | Also shell builtin. Check physical cwd and failed lookup |
| BP-07 | cat | Toybox | yes | Empty and binary files, late read and output errors |
| BP-08 | wc | Toybox | yes | Bytes, lines and missing final newline. Verify file size metadata |
| BP-09 | head | Toybox | yes | Byte and line limits, early reader exit |
| BP-10 | tail | Coreutils | yes | Last lines on a pipe, read errors. Defer follow mode |
| BP-11 | grep | GNU grep | yes | Distinguish match, miss and error |
| BP-12 | sed | GNU sed | yes | Script files, substitutions and failed reads |
| BP-13 | sort | Coreutils | yes | C-locale tab keys and temporary-space failure |
| BP-14 | ls | Coreutils | yes | Numeric ownership, ACL indication and denied traversal |
| BP-15 | cp | Coreutils | yes | Recursive copy, partial failure and link boundaries |
| BP-16 | mv | Coreutils | yes | Require same-filesystem rename for publication |
| BP-17 | rm | Coreutils | yes | Recursive cleanup must report incomplete traversal |
| BP-18 | mkdir | Toybox | yes | Parents, explicit mode 0700 and denied creation |
| BP-19 | rmdir | Toybox | yes | Preserve nonempty directories |
| BP-20 | chmod | Coreutils | yes | Ordinary bits, umask and failed subtree traversal |
| BP-21 | ln | Toybox | yes | Existing destination and link confinement |
| BP-22 | env | Toybox | — | Clean environment and failed external execution |
| BP-23 | find | Findutils | yes | Dot entries, hard links, failed traversal and batched execution |
| BP-24 | awk | mawk | yes | Tab fields, arrays, regexes, ENVIRON and stderr |
| BP-25 | stty | Coreutils | yes | Save modes, deny stale access and recover partial changes |
| BP-26 | tr | Coreutils | yes | Byte operations under LC_ALL=C only |
| BP-27 | basename | Toybox | yes | Suffix removal, root and trailing slashes |
| BP-28 | dirname | Toybox | yes | Lexical parent without filesystem lookup |
| BP-29 | cmp | Diffutils | yes | Equality, difference and input errors must be distinct |
| BP-30 | cut | Coreutils | — | Manifest field 3 and no publication on failed input |
| BP-31 | uniq | Coreutils | — | Adjacent duplicates, counts and input errors |
| BP-32 | tee | Coreutils | — | Write-only destination and one failing output |
| BP-33 | touch | Toybox | — | Timestamp and creation permissions |
| BP-34 | mktemp | Toybox | yes | Exclusive file and directory creation, never name-only mode |
| BP-35 | sha256sum | Coreutils | yes | Read failure must invalidate the result |
| BP-36 | ps | Deferred | — | Requires an authorized process view. No assumed procfs |
| BP-37 | kill | Zsh builtin | — | Require delivery and denial evidence. External command deferred |
| BP-38 | expr | Coreutils | — | Conditional on a script requiring it |
| BP-39 | diff | Diffutils | — | Development only. Equal, different and error statuses |

For package workflows, add only the helpers their checks require.
Keep these outside the 32 initial rescue names. The [closed bytecount
import][pkg] has its own providers and does not require host detection.
The id function in mk/binary.sh validates names. It cannot supply
external `id -u` to the separately launched mk/check-root.sh.

| Consumer | Command | Development provider | Required distinction |
| --- | --- | --- | --- |
| check-root.sh | id | Coreutils | Numeric effective UID without a passwd database |
| file-mode.sh | stat | Toybox | Use `stat -c '%a'` directly on the closed native path |
| binary.sh | uname | Coreutils | Real system and machine identity on the non-SDK path |

No further packages for shell state. Check cd, read, getopts, command,
exec, export, readonly, set, unset, shift, trap, wait and umask inside the
shell (Zsh Src/builtin.c:44–131). Run external forms of BP-02–06 by
explicit path as well. Do not let a builtin satisfy that test.

## Rescue source inventory

For console access and file repair, count each name marked **yes** once,
including `[`. The 30 groups use all eight archives linked in the
[provider notes](#provider-boundaries). Each private original matched
the size and SHA-256 in its source record.

| Vanilla source | Rescue names | Archive bytes |
| --- | ---: | ---: |
| Zsh 5.9.2 | 1 | 3,439,480 |
| Toybox 0.8.14 | 16 | 3,618,474 |
| GNU coreutils 9.12 | 10 | 6,704,996 |
| GNU grep 3.12 | 1 | 1,918,448 |
| GNU sed 4.10 | 1 | 1,732,800 |
| GNU findutils 4.11.0 | 1 | 2,451,424 |
| GNU diffutils 3.12 | 1 | 1,938,800 |
| mawk 1.3.4-20260302 | 1 | 438,318 |
| **Total** | **32** | **22,242,740** |

The rescue subset still needs every source in the table. To estimate
image space, measure linked programs, shared libraries and terminal
data together. A workflow can need more commands from the same archives.
For example, [manifest generation][phase] adds Coreutils `cut` (BP-30).
Check every retained script and its error paths before enabling it.
The count excludes build tools, transitive dependencies and the separate
editor, storage unlock and offline recovery requirements.

## Provider boundaries

Of the 33 names previously mapped to Toybox, userland retained 18 and
selected other sources for 15. Add stat for pkg-mgr. This uses existing
archives and avoids maintaining a base patch set. Revisit each exception if a vanilla
Toybox release passes the same failure cases. Recheck binary and data
sizes before committing to a rescue image.

- [Toybox 0.8.14](base/toybox/0.8.14/source.kv) supplies the
  external names marked Toybox, including stat. Start from allnoconfig.
  Request only their uppercase symbols, with `[` supplied by TEST_GLUE
  through TEST. This gives 18 BP names plus stat.
  Retain the [draft's help, float and privilege limits](base/toybox/0.8.14/README.md).
  Validate the generated inventory before staging. TRUE also declares
  `:` with NOFORK (toys/posix/true.c:8, main.c:271). Do not expose it as
  an external command. Exclude `[[`, egrep, fgrep, pending applets, shell,
  login, init and setuid entry points. Bind each launch name to its own
  grants. The existing draft stages only the multiplexer. Reject collisions
  with standalone wc or development packages. The six-applet draft plus
  bracket covers just seven names. The separate [grep and cut draft](base/toybox-dev/0.8.14/README.md)
  remains available for comparison. Keep its read-error patch opt-in.
- [GNU coreutils 9.12](base/coreutils/9.12/source.kv) supplies individual
  commands. Stage only reviewed names, never the entire suite.
  [mawk 1.3.4-20260302](base/mawk/1.3.4-20260302/source.kv) supplies
  awk. The [owner comparison][compare] covered **9.11** for tr and stty.
  Repeat its checks on 9.12, including explicit terminal recovery. A saved
  mode string cannot establish session identity or restore window size.
- Use [GNU grep 3.12](base/grep/3.12/source.kv),
  [GNU sed 4.10](base/sed/4.10/source.kv),
  [Findutils 4.11.0](base/findutils/4.11.0/source.kv) and
  [Diffutils 3.12](base/diffutils/3.12/source.kv) for the named gaps only.
  Require closure, licensing, resource and target evidence for every choice.

## Why split the 33 Toybox names?

The [earlier map](../docs/evidence/base-closure/toybox-command-map.json)
establishes that the commands exist. These source observations change
the evaluation order for consumers that cannot accept partial results.
Locations below refer to the unmodified archives linked above. This review did
not build or run a candidate.

| Consumer risk | Source comparison and decision |
| --- | --- |
| An input error can look like the end of a manifest | Toybox lib/lib.c:1424–1442 stops on a nonpositive getdelim result. cut.c:246, sed.c:681 and sort.c:305 in toys/posix use that reader directly or through loopfiles_lines. Compare Coreutils src/cut.c:1278–1289 and src/sort.c:2060–2061 plus GNU sed sed/utils.c:251–259, which check stream errors. |
| A false match or miss changes a generated header | Retain the [failed grep and cut controls](base/toybox-dev/0.8.14/README.md#failed-read-controls). GNU grep src/grep.c:3035 checks errseen. Still block the [Make bootstrap](base/make/4.4.1/README.md#bootstrap-utilities) where the caller treats an error as a miss. Neither existing experimental patch is selected. |
| Two failed reads could compare equal, or an incomplete file could get a digest | Toybox lib/lib.c:111–122 can return a negative length. toys/posix/cmp.c:51–79 compares lengths without a separate error branch. Both loops in lib/hash.c:49–53 and 359–362 stop on a nonpositive read. Compare Diffutils src/cmp.c:490–499 and Coreutils lib/sha256-stream.c:101 with src/cksum.c:1233–1245. Verify the actual linked hash implementation. |
| Directory enumeration may silently stop | Toybox lib/dirtree.c:181–207 does not distinguish a final readdir error. This affects find, ls, recursive cp, rm, chmod and cross-device mv. Compare Findutils find/ftsfind.c:521–527 and Coreutils src/ls.c:3024–3029, copy.c:384–390, remove.c:620–625 and chmod.c:402–409. Never rely on a copy fallback for atomic publication. |
| A result may omit data or demand excess access | Toybox toys/posix/uniq.c:71–106 and the forward-read path in tail.c:273–275 can stop on error. tee.c:55–57 opens output read/write. Compare Coreutils src/uniq.c:485, tail.c:501–505 and tee.c:240–262. Require write-only output to work without granting read access. |
| Identity and permissions must be trustworthy | Toybox toys/posix/id.c:99 looks up a passwd entry even for numeric output. ls.c:490–500 prints ordinary mode bits without the ACL marker needed by check-root.sh. uname.c:45 does not check the system call result. Compare Coreutils src/id.c:294–300 and 333–350, ls.c:4293–4300 and uname.c:337–349. Reject unknown ownership, ACL state or platform identity. |

## Consumer checks

Use the pinned [pkg-mgr scripts][mk] and [CLI][cli] on a disposable
target with an explicit environment and no host fallback. These are
future acceptance cases. Record exact stdout, stderr, files, status,
selected executable and cleanup for each. Preserve failures.

1. Run the same script as `/bin/sh script`, through its shebang, via
   `sh -s` with redirected input and via `sh -c` with an explicit `$0`
   operand. Verify quoting, empty arguments, dot loading, functions,
   substitution, globbing, signals and pipes. In a sentinel directory,
   ensure no startup hook runs. Verify plain text ENOEXEC fallback reaches
   the mapped /bin/sh (Src/exec.c:549–588), missing command returns 127,
   denied execution returns 126 and failed redirection leaks no descriptor.
2. Run the [variable check](#shell-variable-example) below. Confirm
   mk/state.sh:130 and mk/binary.sh:212 leave PATH intact when reading
   into path. Exercise the snapshot failure branch at
   mk/verify-metadata.sh:343 separately. It must return the saved
   failure status.
3. Run check-root.sh against an owned 0700 directory, wrong owner,
   symlink and extended ACL. Require rejection before writing for the
   latter three. Verify `set -C` preserves an existing marker. Confirm
   [file-mode.sh][mode] returns `0600` plus LF for a 0600 regular file.
   With `PATH=/pm/bin`, require exactly one `stat -c '%a' FILE` call.
   Reject a failed query, malformed output or special bits without retry.
   Reject links and directories before calling stat. Keep a literal
   `%Lp` entry in the working directory to catch the old BSD probe.
   Toybox `-f` requests filesystem data (toys/other/stat.c:161–198).
   Only the host path probes `-c` on `.` and falls back to BSD syntax
   if that probe fails.
4. Exercise phase.sh manifest with tab fields and space-containing paths.
   Include a missing final newline, denied subtree, failed batched
   `find -exec ... {} +`, short read, full output and interruption.
   Require complete sorted rows or failure without publication. Check
   awk diagnostics on /dev/stderr, C-locale whitespace deletion and
   rejection of a failed first-choice hash tool without fallback.
   For example, an input file containing two bytes `a` and `b` must
   yield byte count 2. A directory read error after the first of two
   files must leave an existing manifest byte-for-byte unchanged.
5. Run the CLI with plain and TSV output. Verify helper exit status,
   separate diagnostics, retained evidence after interrupted delivery and
   cleanup. Test failed exec without leaked children, a reader that
   exits early, descriptor 10 and above and signals during wait.
   For rescue, run offline from a cold boot, including console
   restoration after a failed stty operation. Require the same controls
   for every retained package operation.

### Shell variable example

Give this script two arguments, `a b` and the empty string. Require
output `7|a b|2|<>` followed by LF, empty stderr and exit 0. With
`wrong` as the first argument require exit 1 and no output. Repeat
the variable check in a function and a subshell.

```sh
set -eu
saved=$PATH
status=7
IFS= read -r path <<'END'
a b
END
test "$PATH" = "$saved" && test "$path" = "$1" || exit 1
printf '%s|%s|%s|<%s>\n' "$status" "$path" "$#" "$2"
```

## Integration limits

For the historical import profile, compare the [19 old names](../docs/evidence/llvm-core/inspection.json)
by **name**. Only basename, cat, dirname, mkdir, mktemp,
stat and wc overlap the development Toybox set. Keep the historical tr
choice and [import-only adaptations](README.md#prepare-the-native-import-sources)
separate. The corrected 519-byte mode helper fits the existing script
envelope. Its bytes changed, so repeat the matched seed, installation,
list, files, verification and execution checks. Repeat the last four
after a cold boot on the same disk before claiming persistence.

Userland owns command binding and native tests. pkg-mgr owns recipe interpreter
selection, collision rejection and package state. sys-init owns recovery entry.
Aether owns process, identity, filesystem and TTY capabilities. No initial
binding until the owners accept the requested interfaces, closure, source
trust, notices and tests.

[bp]: https://github.com/gonz0w/Aether/blob/2d3381a94bfa9ca4158e076414bd2c9f7e71081f/userland/docs/research/BASE-PROGRAMS.md
[pkg]: https://github.com/gonz0w/Aether/blob/2d3381a94bfa9ca4158e076414bd2c9f7e71081f/pkg-mgr/docs/NATIVE-PACKAGE-PREREQUISITES.md
[compare]: https://github.com/gonz0w/Aether/blob/2d3381a94bfa9ca4158e076414bd2c9f7e71081f/userland/docs/quality/PROVIDER-REVIEW.md
[mk]: https://github.com/gonz0w/Aether/tree/2d3381a94bfa9ca4158e076414bd2c9f7e71081f/pkg-mgr/mk
[cli]: https://github.com/gonz0w/Aether/blob/2d3381a94bfa9ca4158e076414bd2c9f7e71081f/pkg-mgr/bin/pkg-mgr
[mode]: https://github.com/gonz0w/Aether/blob/2d3381a94bfa9ca4158e076414bd2c9f7e71081f/pkg-mgr/mk/file-mode.sh
[phase]: https://github.com/gonz0w/Aether/blob/2d3381a94bfa9ca4158e076414bd2c9f7e71081f/pkg-mgr/mk/phase.sh
