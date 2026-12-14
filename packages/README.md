# Source package authoring tree

SPDX-License-Identifier: BSD-2-Clause.

Start with the [local v1 contract](../docs/contracts/PACKAGE-TREE.md).
Origins tracks 19 upstream archives. GNU Make, dash and Toybox supply five **unintegrated recipe drafts**.
All 19 still need Origins package admission.
Repository checks never download, build or install an upstream package.

See [headless tools](HEADLESS.md) for the development pair, proposed
disk and process diagnostics and isolated library discovery tests.

## Developer tools

The [native build plan](BUILD-TOOLS.md) starts with a small C program, then
a Makefile. The [LLVM 21.1.8 source review](LLVM.md) covers ten
compiler, linker and runtime inputs including LLVM core and Clang. Developer sources stay separate from the five
inputs to the script trial below.

- [GNU Make 4.4.1](base/make/4.4.1/source.kv) for the package workflow
- [pkgconf 3.0.11](base/pkgconf/3.0.11/source.kv) for library discovery
- [Ninja 1.13.2](base/ninja/1.13.2/source.kv) for generated build graphs

## Prepare the native import sources

Use this host procedure to collect the upstream inputs for the
[native package script trial](../docs/PKG-MGR.md#development-image).
The output contains exactly five unchanged archives. The [system build guide](https://github.com/gonz0w/Aether/blob/31c58e0b79f7969680620d04fd85778c89141d67/sys-init/docs/PACKAGE-IMPORT-FIT.md)
owns compilation, SDK, tool locks, patches and execution. The output alone
cannot build the full image or install a program.

| Original file and source record | Role at Aether revision 31c58e0 | Upstream notice to retain |
| --- | --- | --- |
| [musl-1.2.6.tar.gz](base/musl/1.2.6/source.kv) | Guarded static C runtime, headers and startup objects | COPYRIGHT |
| [ncurses-6.6.tar.gz](base/ncurses/6.6/source.kv) | Static libtinfo for Zsh, separate terminal data | COPYING |
| [zsh-5.9.2.tar.xz](base/zsh/5.9.2/source.kv) | Shell running the package scripts | LICENCE |
| [toybox-0.8.14.tar.gz](base/toybox/0.8.14/source.kv) | Fixed multicall utility set for the import | LICENSE and separate kconfig terms |
| [mawk-1.3.4-20260302.tgz](base/mawk/1.3.4-20260302/source.kv) | Record validation and package views | COPYING |

1. On a Python 3.10+ host, put the first four files under their exact names
   in one offline directory. Supply the mawk archive separately. Obtain inputs
   through reviewed channels and retain signature evidence. A source URI is
   provenance only. This helper checks byte identity only.
2. From the Origins root, set the first two paths below to your copies.
   Use stable physical absolute paths without symlinks, dot components or
   trailing slashes. Use a private parent you own with mode 0700. For the
   system builder, keep the output path to letters, digits and `_./+@-`.

   ```sh
   inputs=/absolute/offline
   mawk=/absolute/mawk-1.3.4-20260302.tgz
   parent=$(mktemp -d /private/tmp/origins-import.XXXXXXXX)
   python3 tools/prepare_import_sources.py "$inputs" "$mawk" "$parent"
   ```

3. Require exit 0 and use the printed `import-…/sources` directory for
   inspection. The [recorded run](../docs/evidence/import-sources/observations.json)
   compared all five files with the system locks and ran the frozen pkg-mgr
   `verify-source` operation. It rejected a same-size mawk mutation. Separate
   offline GnuPG checks matched Zsh and ncurses primary fingerprints. Origins
   has enrolled no signer. Complete signature, license, adaptation and SDK
   reviews remain required before package admission.

The helper requires the exact five pinned records before reading their
digest and size fields. It reads single-link regular files through the
[store's path and byte checks](../docs/contracts/LOCAL-STORE.md) with the
80 MiB per-object cap. It creates a fresh 0700 child, copies into 0600
files in `pending`, then renames that directory to `sources` after all five
copies verify and close. Allow 13 MiB per attempt. It never runs recipes,
unpacks, downloads or removes data. Assume stable ancestors and no competing
writer with the same user ID. Power-loss recovery is unqualified.

Usage exits 64, record or byte-policy rejection 2, I/O errors including
missing files 1, and interruption 130. Preserve the diagnostic and any
partial output. A late error can leave a renamed directory. Inspect it
before retrying with corrected inputs. Each retry gets a fresh child.

### Match the Aether build

The following paths are relative to `userland/experiments/` in the
[pinned system tree](https://github.com/gonz0w/Aether/tree/31c58e0b79f7969680620d04fd85778c89141d67/userland/experiments).
Use the original archives for every derivation. The system applies its
native changes in its own build trees.

- `native-c/build.py --io --source-build` takes musl via `--musl-archive`.
  Its syscall and I/O bindings, allocator protection and error handling
  remain required for the guarded SDK.
- `filesystem-service/r1-zsh-source.py --import-only` reads musl, ncurses
  and Zsh from `--sources`. It adapts the terminfo directory reader and
  Zsh execution, stack and wait handling for this profile.
- `awk-reference/build-native.py --import` takes mawk via `--archive`.
  It preserves the released parser, builds generators for the host and
  links the target against Aether's import providers.
- `package-hash-fit/build.py --profile state-import` takes Toybox via
  `--archive`. Its `miniconfig-state-import` selects basename, cat, chmod,
  cmp, cp, dirname, find, id, ls, mkdir, mktemp, mv, rm, sed, sha256sum,
  sort, stat, tr and wc. The builder applies `sha256-read-error.patch`
  to prevent digest success on failed reads and `id-numeric-uid.patch`
  to allow numeric effective UID without a passwd lookup. Keep both
  separate from the six-applet draft below.

## Recipe drafts

Do not execute package.mk.in or phases.sh.in by hand. The .in suffix marks pending
owner integration; no text-substitution engine exists.

- [base/make 4.4.1](base/make/4.4.1/README.md) bootstraps via the release shell script and stages an optional manual.
- [base/dash 0.5.13.5](base/dash/0.5.13.5/README.md): small shell, explicit configure
  arguments and manual payload choice.
- [base/toybox 0.8.14](base/toybox/0.8.14/README.md): six selected applets plus bracket
  alias, concrete miniconfig and regular-file multicall stage proposal.
- [base/toybox-dev 0.8.14](base/toybox-dev/0.8.14/README.md) selects grep and cut
  for generated headers and package manifests using the same archive.
  The [development build](base/toybox-dev/0.8.14/README.md#development-build-inputs)
  takes one explicit correctness patch. The default stays vanilla.
- [base/wc 0.8.14](base/wc/0.8.14/README.md) uses the same upstream Toybox
  archive with a standalone applet check. Aether built it separately. The Origins draft stops before linking.

Inspect metadata as text; never source it or invoke Make to read it. Ordinary
`sh tests/check.sh` applies ShellCheck and sh -n to the recipe text without executing
it. Separate synthetic phase controls execute first-party drafts with recording
tools and private test payloads only. Source authority, extraction, native test/SDK
closure and consumer integration
remain required; test/extract phases currently fail explicitly. No desktop build
gate, source/standards pin or sibling implementation is changed by this tree.
