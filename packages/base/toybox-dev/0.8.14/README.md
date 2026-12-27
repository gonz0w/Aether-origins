# Toybox development commands 0.8.14

SPDX-License-Identifier: BSD-2-Clause

This draft supplies two proposed command paths for the offline package
workflow. It reuses the [Toybox archive](../../toybox/0.8.14/source.kv)
and upstream configuration controls. The default selects no patches. The separate name
keeps the six-applet recipe, [standalone wc](../../wc/0.8.14/README.md)
and the system import trial unchanged. Do not combine their configurations
or assume that a matching basename authorizes replacement.

| Path | First consumer | Required result |
| --- | --- | --- |
| /usr/bin/grep | [GNU Make bootstrap](../../make/4.4.1/README.md#bootstrap-utilities) | Match the disabled-header row in config.status with exit 0. An enabled row gives 1. A missing input gives 2 and a diagnostic. |
| /usr/bin/cut | [pkg-mgr manifest](https://github.com/gonz0w/Aether/blob/b46c1bb921b07675b62d8b12ed5a258eb3650151/pkg-mgr/mk/phase.sh) | With -f3, project tab-separated hash rows to exact newline-terminated paths, retaining spaces. Reject a missing or partially read input. |

The [actual Make probes](../../make/4.4.1/README.md#bootstrap-utilities)
need config.status by pathname and the alloca, fnmatch and glob decisions.
The native STDIO_H stdin fixture only checks a sample pattern.

## Selection and cost

Start [miniconfig](miniconfig) from allnoconfig with the pinned
scripts/genconfig.sh -n. Use explicit =n for hidden EGREP and FGREP,
which default on with GREP. The pinned scripts/kconfig.c reads assignment
lines directly. Do not assume that commented unset lines in an input
override those defaults. Keep grep -E and -F, embedded uncompressed help
and the multicall dispatcher. Disable setuid, compressed help, libcrypto
and libz. Expect LSM_NONE, UID defaults 100 and 500 and the non-FDPIC
FORK setting. These settings grant no authority. Check actual library
probes, link inputs, binary identity and reachable operations separately.

[Phases](phases.sh.in) require the effective .config before and after
building and again before staging. Preprocess the generated declarations
with the target CC wrapper. Require exactly toybox, cut and grep in that
order. Stage two mode 0555 regular copies of the same executable. Upstream
main.c dispatches on argv[0]. This costs two full payloads and avoids
links, wrappers and a public toybox path. Reject collisions and keep the two-file draft out of the
base image pending owner review. Always retain LICENSE (0BSD) and the
[GPL text](files/gpl-2.0.txt) for separate kconfig terms. Preserve
per-file notices and review source obligations before redistribution.

## Aether build and private stage

On 2026-12-13 the separate [Aether experiment](https://github.com/gonz0w/Aether/issues/250)
at local commit `b1701fd8f778699abb1f9154fcb027c678f5fe4c` used the
same vanilla source digest and byte-identical miniconfig. Its guarded
SDK produced the expected table. The kernel ELF and launch checks
accepted both forms with four segments and 67 backing pages. The system
builder used its own explicit compiler and provider bindings.

[Origins staging evidence](../../../../docs/evidence/dev-stage/observations.json)
covers just the first-party stage-install phase with the resulting
unstripped binary, upstream LICENSE, effective config and generated
headers copied into disposable scratch. The [comparison script](../../../../docs/evidence/dev-stage/stage.py.txt)
records the pre-cleanup procedure. Its exact inputs were local to that
run. Rebuild and review fresh identities before repeating. Only compact
receipts remain. A changed ELF and changed consumer failed comparison.
A repeat stage returned 64. No package was registered.

| Measurement | Bytes |
| --- | ---: |
| One unstripped executable | 209,784 |
| Both staged commands with both notices | 438,220 |
| One stripped executable | 176,896 |
| Two stripped copies before notices and packaging | 353,792 |

The original two-package image had a 148 KiB combined cap. The
[development image](../../../../docs/PKG-MGR.md#development-image)
now uses a single shared executable with two fixed launch names.
Keep the two regular files in this staging draft.

## Development build inputs

| Build | Ordered patch list | Scope |
| --- | --- | --- |
| Vanilla | Empty | Default recipe and comparison build |
| Aether development image | [line-read.patch](files/line-read.patch) | Only toybox-dev 0.8.14 with this [miniconfig](miniconfig) |

The correction makes late reads fail so a caller can discard partial
results. It changes a shared line reader. Never apply it implicitly to
wc, the six-applet package or an unrelated Toybox build. Keep the
[archive](source.kv) unchanged and distinguish the patched build in
the build record and cache key. The package patch SHA-256 is
`15a45881354a030f3a9b5b7fe9c28f5a6a54ce20453cc9b51e0bdc2971db2462`.

For the Aether fit, set `ORIGINS` to this checkout's absolute root.
Use `userland/experiments/package-hash-fit/build.py` in Aether with
`--profile development-grep-cut` and add
`--line-read-patch "$ORIGINS/packages/base/toybox-dev/0.8.14/files/line-read.patch"`
before configuration. Omit that argument for the vanilla comparison.
The development image builder selects its own identical copy. The Origins draft
does not execute the patch or install anything.

Check the [recorded inputs](../../../../docs/evidence/dev-handoff/inputs.json)
against a fresh source tree. Require both original hashes, the pinned
patch and tool, zero fuzz and both result hashes before regenerating
configuration and globals. Keep both notices. Check late reads, match,
miss, empty input and output errors on any replacement. Retire the
patch when an approved upstream version passes without it.

### Failed read controls

**Blocked for build and manifest use.** A macOS reference built from the
same source and generated headers gave the expected bytes and statuses
for both header decisions, both missing files and complete tab-separated
paths. The control then made the second getdelim return -1 with errno EIO.
It simulated the return and errno only, without setting the stream error
indicator. These are host observations, pending native confirmation.

| Late error | Observed | Required |
| --- | --- | --- |
| grep after a match | Diagnostic and exit 0 | Exit 2 and stop header generation |
| grep without a match | Diagnostic and exit 1 | Exit 2 and stop header generation |
| cut after one path | First path only and exit 0 | Fail and discard the partial manifest |

### Review-only correction

The [upstream comparison](../../../../docs/evidence/dev-stage/review/upstream.json)
at 6a0c0ef still shows [grep's final status assignment](https://github.com/landley/toybox/blob/6a0c0ef5eeb2c43e4feef9781398c1718b8bddcb/toys/posix/grep.c#L547)
and [cut's shared line reader](https://github.com/landley/toybox/blob/6a0c0ef5eeb2c43e4feef9781398c1718b8bddcb/lib/lib.c#L1430-L1447).
No switch in the inspected selection changes those paths.

The [original comparison](../../../../docs/evidence/dev-stage/review/line-read.patch)
predates the development selection. Its bytes match the package patch. Original changes use BSD-2-Clause. Preserve the upstream
0BSD terms and notices. The [comparison receipt](../../../../docs/evidence/dev-stage/review/compare.json)
binds the only patch, both original files and both proposed results.
The [check](../../../../docs/evidence/dev-stage/review/compare.py.txt)
applies it to scratch copies after exact identity checks and verifies
each complete result. It rejects changed inputs without trying to merge.
The first patch representation [failed to apply](../../../../docs/evidence/dev-stage/review/first.json).
Expressing the insertion around getdelim as a replacement succeeded
with zero fuzz and unchanged expected outputs.

The proposal checks stream errors and negative reads without EOF. It
keeps grep's read failure separate from its match result. It also
affects other users of do_lines if selected in a broader build. Do not
apply it across other profiles. Origins maintains the scoped correction.
No upstream submission has been made.

### Isolated comparison

Cam approved testing the single diff with no recipe change.
[Aether #250](https://github.com/gonz0w/Aether/issues/250#issuecomment-7683126909)
rebuilt vanilla, an opt-in variant and standalone wc on the same guarded
SDK. The [input and result record](../../../../docs/evidence/dev-compare/observations.json)
includes the two host runs. The vanilla ELF hashes repeated. The
corrected target grew from 209,784 to 210,152 bytes or from 176,896 to
177,152 stripped. Generated globals changed as intended. Apart from
the generated timestamp, config bytes agreed. The loader still measured
four segments and 67 backing pages. No Aether command ran in a guest.

Both macOS references covered empty and unterminated lines, paths with
spaces, missing inputs, quiet match and closed output pipes. For the
second read, one control returned EIO without setting the stream error
flag. The other forced a libc stream error with a write-only descriptor.
In each mode vanilla grep returned 0 after a match, 1 after a miss and
0 with a later matching operand. The corrected build returned 2 in all
three cases. Vanilla cut returned 0 and the actual disposable pkg-mgr
helper published only the first path. Corrected cut returned 1 and the
helper kept the previous manifest. Both tools can emit data before a
failure. The consumer must wait for successful completion.

The [Make decision](../../make/4.4.1/README.md#bootstrap-utilities)
remains unsafe even with the correction. The
[system checks](../../../../docs/PKG-MGR.md#development-image) cover
redirected home inputs. Keep both variants unavailable to the actual
build and manifest callers until their error paths are verified.

## Verification boundary

Use [owner bindings](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam),
a fresh confined work tree, stable checked ancestors, empty private stage,
C locale and a clean environment. Require pinned Bash, GNU-compatible sed,
host egrep for scripts/make.sh, the [bootstrap tools](../../toybox/0.8.14/README.md),
HOSTCC and explicit target SDK wrapper, flags and CPUS from 1 to 256.
Keep the unstripped build for inspection. Discard no failure evidence.
The consumer must bind the built bytes to the checked inputs and prevent
mutation between phases. Table checks alone cannot identify a binary.

The [host tests](../../../../tests/test_package_drafts.py) record simulated
phases, check grep decisions, the first sed substitutions on a miniature
header and cut output. The [Clang replay](../../../../docs/evidence/dev-tools/replay.json)
uses pinned wc fixture headers with synthetic settings and a no-op in place
of the build. From the checkout with retained import archive, wc replay
inputs, private work/or04-dev-tools and recorded compiler available, run
`python3 -B docs/evidence/dev-tools/replay.py.txt`. An extra alias must fail.
Neither check runs upstream code or proves a generated target configuration.

Source authentication, safe extraction, SDK and native tests remain open.
Extract and test deliberately return 2. Require native regex, getdelim,
file and stream handling, restricted path access and reliable exit codes.
Run upstream grep and cut tests plus both consumers offline, checking
actual headers and manifests byte for byte. Inject denial, late read
failure and output failure. In lib/lib.c, do_lines stops on nonpositive
getdelim results without distinguishing errors from EOF. In grep.c a
diagnostic can precede a final status based on matches. Make's conditional
also treats grep errors like non-matches. Require failures to prevent
publication of partial manifests or incorrect headers. Resolve any proven
gap before admission and review any necessary patch separately.
