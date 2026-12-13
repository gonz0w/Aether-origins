# Toybox development commands 0.8.14

SPDX-License-Identifier: BSD-2-Clause

This draft supplies two proposed command paths for the offline package
workflow. It reuses the [Toybox archive](../../toybox/0.8.14/source.kv)
and upstream configuration controls, with no patches. The separate name
keeps the six-applet recipe, [standalone wc](../../wc/0.8.14/README.md)
and the system import trial unchanged. Do not combine their configurations
or assume that a matching basename authorizes replacement.

| Path | First consumer | Required result |
| --- | --- | --- |
| /usr/bin/grep | [GNU Make bootstrap](../../make/4.4.1/README.md#bootstrap-utilities) | Match the disabled-header row in config.status with exit 0. An enabled row gives 1. A missing input gives 2 and a diagnostic. |
| /usr/bin/cut | [pkg-mgr manifest](https://github.com/gonz0w/Aether/blob/b46c1bb921b07675b62d8b12ed5a258eb3650151/pkg-mgr/mk/phase.sh) | With -f3, project tab-separated hash rows to exact newline-terminated paths, retaining spaces. Reject a missing or partially read input. |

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
links, wrappers and a public toybox path. Verify the launch name on
Aether. Reject collisions and keep the package out of the boot image
pending owner review. Always retain LICENSE (0BSD) and the
[GPL text](files/gpl-2.0.txt) for separate kconfig terms. Preserve
per-file notices and review source obligations before redistribution.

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
