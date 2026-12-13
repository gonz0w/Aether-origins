# Package-manager compatibility plan

## Development image

At [Aether 31c58e0](https://github.com/gonz0w/Aether/blob/31c58e0b79f7969680620d04fd85778c89141d67/sys-init/docs/DEVELOPMENT-IMAGE.md),
the serial development image accepts one bundled `bytecount` program. In a fresh
disposable guest, `pkg import`, `pkg list` and `pkg verify` operate on that bundle.
The external command is fixed to `/pkg/bytecount --decimal` with home input
redirection. The launcher runs without networking. The separate private QEMU
TCP exercise does not supply package fetching to this image.

The [script import trial](https://github.com/gonz0w/Aether/blob/31c58e0b79f7969680620d04fd85778c89141d67/sys-init/docs/PACKAGE-IMPORT-FIT.md)
uses Zsh, mawk and Toybox to run package scripts with its own 19 inputs.
Origins can [prepare the five upstream archives](../packages/README.md#prepare-the-native-import-sources)
used to build these tools. The interactive bundle and the trial's staged
package records have different layouts. Neither accepts source archives at
the guest prompt.

For a second program, the system owners need to select its source and native
provider bindings, admit a distinct bundle and command with limited arguments
and descriptors, and verify import, denied access, corruption rejection and
execution after a clean reboot. Preserve bytecount and its installed record.
The current [host comparison](evidence/import-sources/observations.json)
covers only source bytes.

### Second command, standalone wc

Cam selected [standalone Toybox wc](../packages/base/wc/0.8.14/README.md)
as the second development candidate. The initial interface is `/pkg/wc -l`. It adds line counting using the same
redirected input as bytecount and needs no arbitrary path argument. The
[existing standalone configuration](https://github.com/gonz0w/Aether/blob/31c58e0b79f7969680620d04fd85778c89141d67/userland/experiments/toybox-reference/miniconfig-wc)
has SHA-256 `9bf90c55c72b9db6b0c048c5aabb6fc768bff889f8ba14a4f875e4483fa78eac`.
It uses the same [upstream archive](../packages/base/toybox/0.8.14/source.kv).
Neither the six-applet draft nor the 19-applet package tool should replace it.

At [Aether 7e10276](https://github.com/gonz0w/Aether/blob/7e1027638d7d82fafde63b9ccf60a156f2592ee8/sys-init/docs/DEVELOPMENT-IMAGE.md)
the interactive image still binds one bundle. Measure the native ELF with
its notices and records. The
[development packer](https://github.com/gonz0w/Aether/blob/31c58e0b79f7969680620d04fd85778c89141d67/pkg-mgr/development_bundle.py)
limits the **entire bundle** to 49,152 bytes and fixes the bytecount identity,
license and paths. A second package needs its own records and owner selection
even if it fits. Do not relabel a binary or raise limits on this evidence.

For a future guest test, redirect `one\ntwo\ntail` (two LF bytes and an
unterminated final line) into `/pkg/wc -l`. Expect exactly `2` and LF, then
repeat after a clean reboot. Empty input must yield `0` and LF. Reject
extra operands and undeclared options before launch. Read or output errors
must fail the command. Verify bytecount still counts all 12 bytes. These
commands require new system support and have not run here.

| Future development image check | Required observation |
| --- | --- |
| Import into a disposable system with bytecount already installed | Both records list and verify independently. Existing bytecount bytes and identity stay unchanged. |
| Redirect an unterminated line, then 4,096 LF bytes in separate files | Exactly `0\n` and `4096\n` with success. Count LF bytes only. |
| Omit `-l`, use `-w`, append a file, or request another path | Reject before spawning. Grant only the declared descriptors. |
| Force a short read followed by an error or fail the final output flush | Require failure even if a partial count was printed. |
| Corrupt wc payload or metadata, or interrupt its import | No execution of incomplete or changed bytes. Preserve evidence and the independent bytecount installation. |
| Clean shutdown and cold boot from the same disk | Repeat list, verify and both redirected commands without reimport. |

Extend the system's development bundle test, engine checks and first,
cold and failure boot checks with these cases. Preserve the separate
failure disk and the current single-command controls.

## Origins adapter

Design target, not a working origins adapter. pkg-mgr remains the implementation
owner. The [input receipt](evidence/setup/input-identities.json) identifies reviewed
local contracts; sibling links are navigation, not build dependencies.

| pkg-mgr surface | Origins responsibility and acceptance |
| --- | --- |
| Shell/Make recipes and ordered phases | Supply pinned recipe/source/patch/helper inputs compatible with mk/pkg.mk and mk/phase.sh; no replacement build engine |
| Source verification and distfiles | Deliver exact verified bytes to an explicit private cache; no hidden build-time fetch or executing metadata |
| Host/target, options and dependency evidence | Bind complete build inputs and required features; reject mismatched/unsupported targets, do not relabel host binaries |
| Staging, manifests, permissions and package records | Preserve owner formats and evidence; pkg-mgr generates records after its build/stage validation |
| world, dependencies, reverse dependencies and orphan reports | Repository metadata provides inputs; local selection/state authority stays with pkg-mgr |
| Update preflight and retained private-root replacement | Exact old/new recipe/release identities; stale inputs fail; no repository-triggered mutation or cleanup |
| Import/recovery and existing binary formats | Preserve existing owner interfaces; binary publication is deferred here |
| Configuration preservation, pending transactions and uncertainty | Distribution cannot bypass local guards, claim completion or overwrite local intent |
| Future native install, deletion, generations/rollback/GC | Track as owner-planned capabilities, not implemented origins support; versioned integration and explicit scope required |
| Boot/service handoff | Preserve current owner protocols; source admission does not authorize boot selection, service start or capabilities |
| CLI inspection and future metadata website | Inert bounded records; Hearth for first-party output; preserve machine contracts |

Current references: [architecture](../../Aether/pkg-mgr/docs/ARCHITECTURE.md),
[CLI](../../Aether/pkg-mgr/docs/CLI.md), [state](../../Aether/pkg-mgr/docs/PACKAGE-STATE.md),
[replacement](../../Aether/pkg-mgr/docs/REPLACEMENT-POLICY.md),
[distribution](../../Aether/pkg-mgr/docs/DISTRIBUTION.md).

Before each handoff: identify producer/consumer revisions and required capabilities,
freeze input hashes, define positive/semantic rejection oracles and preserve old
formats. Run origins checks plus affected pkg-mgr fixtures in its owning work.
Unknown required features fail explicitly. Repository manifests must not duplicate
the installed-state database or claim authenticity from descriptive hash metadata.


The desktop [source/options proposal](contracts/DESKTOP-SOURCE-OPTIONS.md) and
[OR-08 stories](../.planning/ROADMAP.md) separate existing recipe/state foundations
from owner-planned generalized feature resolution. The current origins resolved
option pairs are not a USE-style option definition or solver, and current pkg-mgr
advisory evidence must not be described as complete feature-variant binding.
