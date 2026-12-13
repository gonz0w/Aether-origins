# Package-manager compatibility plan

## Development image

[Aether c63814e](https://github.com/gonz0w/Aether/blob/c63814e5da2108587d0a0360ee35cda9b638ade1/sys-init/docs/DEVELOPMENT-IMAGE.md)
supports two local bundles. Use `pkg import` for bytecount, `pkg import wc`
for wc, then `pkg list`, `pkg verify` and `pkg verify wc`. Each program reads a
redirected home file. The allowed commands are `/pkg/bytecount --decimal` and
`/pkg/wc -l`. This image does not fetch packages or accept general compiler
commands. [Developer-tool sources](../packages/BUILD-TOOLS.md) are a separate
Origins workstream.

The [script import trial](https://github.com/gonz0w/Aether/blob/31c58e0b79f7969680620d04fd85778c89141d67/sys-init/docs/PACKAGE-IMPORT-FIT.md)
uses Zsh, mawk and Toybox to run package scripts with its own 19 inputs.
Origins can [prepare the five upstream archives](../packages/README.md#prepare-the-native-import-sources)
used to build these tools. The interactive bundle and the trial's staged
package records have different layouts. Neither accepts source archives at
the guest prompt.

### Development pair under evaluation

The [Toybox grep and cut build](../packages/base/toybox-dev/0.8.14/README.md#aether-build-and-private-stage)
passed the Aether loader and a private Origins stage. The image has no
record or execution rights for this pair. A single stripped copy exceeds
the current combined intake. A host fault control also showed that cut
can exit successfully with only the first manifest path. Require a
nonzero status and rejection of partial output before relying on cut.

### Second command, standalone wc

Cam selected [standalone Toybox wc](../packages/base/wc/0.8.14/README.md)
as the second development candidate. The initial interface is `/pkg/wc -l`. It adds line counting using the same
redirected input as bytecount and needs no arbitrary path argument. The
[existing standalone configuration](https://github.com/gonz0w/Aether/blob/31c58e0b79f7969680620d04fd85778c89141d67/userland/experiments/toybox-reference/miniconfig-wc)
has SHA-256 `9bf90c55c72b9db6b0c048c5aabb6fc768bff889f8ba14a4f875e4483fa78eac`.
It uses the same [upstream archive](../packages/base/toybox/0.8.14/source.kv).
Neither the six-applet draft nor the 19-applet package tool should replace it.

The [system results](https://github.com/gonz0w/Aether/issues/222#issuecomment-7680742710)
report a 97,472-byte stripped wc executable and 100,178-byte wc bundle.
The pair used 139,465 bytes with one shared execution buffer. Development
caps are 48 KiB for bytecount, 100 KiB for wc and 148 KiB combined. First
and cold boots on the same disk verified both and produced 6 bytes, 2 lines,
0 lines and 6 bytes without reinstalling on cold boot. The [merge record](https://github.com/gonz0w/Aether/issues/222)
distinguishes those pre-rebase guest runs from hosted checks. The system
builder did not consume the Origins draft recipe.

Keep the following acceptance cases for any future Origins-built replacement.
Expect `2` followed by LF for `one\ntwo\ntail` and `0` followed by LF for empty input. Verify
the 12-byte sample independently with bytecount. Do not infer coverage of
every case from the development boot.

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
failure disk and independent bytecount controls.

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
