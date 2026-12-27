# Package-manager compatibility plan

## Development image

The [Aether development build](https://github.com/gonz0w/Aether/issues/253#issuecomment-7683879521)
has three local packages and four fixed commands. Aether builds these
from pinned inputs. It does not run the Origins draft recipes or fetch
packages at the prompt.

1. On a fresh disposable disk import bytecount with `pkg import` and
   wc with `pkg import wc`. Exit cleanly and wait for the stopped export.
2. Reopen that disk with the same ISO. Run `pkg import toybox-dev` early
   in this session. All three imports together exceed the 80 mutation
   attempts available per boot.
3. Use `pkg list`, `pkg verify`, `pkg verify wc` and
   `pkg verify toybox-dev`. After another clean restart, repeat the
   checks without importing again.

The two new commands accept these exact forms on readable home files.
The example uses the rows and conf files from the system check.

```sh
/pkg/cut -f3 < /home/rows
/pkg/grep 'GENERATE_STDIO_H_FALSE"]=""' < /home/conf
```

The existing commands remain `/pkg/bytecount --decimal` and `/pkg/wc -l`
with redirected input. These checks establish neither general search
nor access to build directories. The
[package inputs](../packages/base/toybox-dev/0.8.14/README.md#development-build-inputs)
record the exact read correction. The Make bootstrap still treats a grep
error as a miss. The real manifest writer must reject partial output.

The [script import trial](https://github.com/gonz0w/Aether/blob/31c58e0b79f7969680620d04fd85778c89141d67/sys-init/docs/PACKAGE-IMPORT-FIT.md)
uses Zsh, mawk and Toybox to run package scripts with its own 19 inputs.
Origins can [prepare the five upstream archives](../packages/README.md#prepare-the-native-import-sources)
used to build these tools. The interactive bundle and the trial's staged
package records have different layouts. Neither accepts source archives at
the guest prompt.

### Capacity for two commands in one package

The [development fit](evidence/dev-handoff/inputs.json) has one
177,152-byte stripped executable in a 198,803-byte record. The three
records total 338,268 bytes. Cam approved development limits of
196 KiB for toybox-dev, 344 KiB combined and a single 176 KiB execution
buffer. Bytecount and wc retain their 48 and 100 KiB limits. The
[system check](https://github.com/gonz0w/Aether/issues/253#issuecomment-7683879521)
used 167 of 208 Owner pages and kept the 64 MiB pool.

The package has one identity, one installed object and two exact launch
names. The [Origins draft](../packages/base/toybox-dev/0.8.14/README.md)
keeps its two regular files. A future packer consuming this stage must
check both are identical in digest, mode and bytes before representing
them once. Bind both logical paths, modes, program digest, source,
recipe, patch selection, tools, config, both notices and permitted entry
points in the pinned record. No links, core tool replacement or public
toybox entry point.

#### Original sizing comparison

The original [system pair](#second-command-standalone-wc) left 12,087
bytes of combined intake. The [measurements](evidence/dev-compare/observations.json)
use the local Aether experiment at `4d48bc54e4efabaffc7f9c4d65e0dfe103f6d94c`.
Use stripped ELF lengths only for this estimate. Retain both 666 and
17,986 byte notices and reserve one 4,096 byte page per new record for
all framing, modes, evidence and dispatch metadata, including a 64-byte
header. For comparison wc uses 2,040 bytes for framing and records.
These estimates predate serialization. The measured sizes above
govern the tested development build.

| Design | ELF copies | Estimated new bytes | With existing 139,465 | Reference pages | Install mutations |
| --- | ---: | ---: | ---: | ---: | ---: |
| Vanilla shared | 1 | 199,644 | 339,109 | 83 | 51 |
| Corrected shared | 1 | 199,900 | 339,365 | 83 | 51 |
| Vanilla duplicated | 2 | 376,540 | 516,005 | 126 | 94 |
| Corrected duplicated | 2 | 377,052 | 516,517 | 127 | 95 |

The [offline calculation](evidence/dev-compare/capacity.py.txt) and
[results](evidence/dev-compare/focused.log) use 4 KiB pages. The new
record is appended once. Duplicated cases still count the notices only
once. The simple two-copy representation exceeds even an entire boot's
mutation budget. One package avoids another independently mutable copy
and another installation transaction. It couples both commands for
update, verify, recovery and eventual removal. No new repository service
or general alias mechanism is needed.

#### Development constraints and remaining checks

* **Bytes.** Keep 48 and 100 KiB caps. Allow 196 KiB for the new
  record (804 bytes above the corrected estimate), 344 KiB combined
  and a single 176 KiB execution buffer. A separate development format
  must preserve the existing ordered pair, reject old/new confusion
  and carry explicit offsets and lengths. Require checked arithmetic,
  exact end, no overlaps, missing/extra entries, duplicate names,
  swapped programs, stale pins, wrong patch IDs or altered notices.
  Regenerate the full immutable pin. Do not raise the shared import
  profile's 72-page ceiling. Isolate the development parser and outer
  size calculation in the kernel and sys-init.
* **Memory.** The [Aether sizing review](https://github.com/gonz0w/Aether/issues/250#issuecomment-7683126909)
  uses a maximum 33 pages for Owner code, 4 stack, 8 runtime, 1
  workspace, 86 read-only reference and 44 reusable writable NX scratch.
  That is 176 of 208 Owner pages. The 67 child backing pages include
  its own stack and are separate. Preserve guard pages and the 64 MiB
  pool. Clear the buffer before each load, require installed readback,
  exact digest, address and selected length. Repeat the assembled
  loader, stack, heap, pool and deadline checks with all three packages.
* **Storage.** Charge one create, one mutation per 4 KiB write of the
  installed bytes excluding the header, then one non-replacing rename.
  A shared package takes 49 writes in ten groups of at most five.
  The measured pair already needs 39 mutations, so all three need at
  least 90 before startup, cleanup or user activity. Keep the limit of
  80. Install the pair first and toybox-dev on a later clean boot.
  Check remaining attempts, leases, requests and time before creating a
  private candidate. Never interpret progress as success. Check occupied
  names, cross-publication, interrupted staging, failed final readback,
  cold verification and recovery without replacing a good object.
* **Commands.** Bind an explicit package and applet at the Owner,
  then supply the approved argv[0]. Allow only the exact
  header-pattern query and cut -f3 against bounded caller-provided
  input. No arbitrary pathname, options, aliases or dispatcher access.
  Define how the actual callers hand over config.status and validated
  hash rows. Home redirection alone cannot grant build-root access.
  Prove truthful statuses, output failure, EOF, denied operands,
  partial publication refusal and unchanged bytecount/wc behavior
  before inviting interactive use.

Aether owns these decisions and tests. The local calculation checks
bounds and failed controls. It cannot authorize a package, change the
installer or establish guest behavior.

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
The pair used 139,465 bytes with one shared execution buffer. The original
caps were 48 KiB for bytecount, 100 KiB for wc and 148 KiB combined. First
and cold boots on the same disk verified both and produced 6 bytes, 2 lines,
0 lines and 6 bytes without reinstalling on cold boot. The [merge record](https://github.com/gonz0w/Aether/issues/222)
distinguishes those pre-rebase guest runs from hosted checks. The system
builder did not consume the Origins draft recipe.

The [selected producer comparison](../packages/base/wc/0.8.14/README.md#selected-producer-contracts)
at public Aether 61e74f0 records the current three-package reference,
100 KiB wc frame, exact notice, restricted invocation and opt-in installed
identity reader. It also records the remaining Origins phase and prefix
bindings. The numbers above retain the earlier system trial identity.

Keep the following acceptance cases for any future Origins-built replacement.
Expect `2` followed by LF for `one\ntwo\ntail` and `0` followed by LF for empty input. Verify
the 12-byte sample independently with bytecount. Do not infer coverage of
every case from the development boot.

| Future development image check | Required observation |
| --- | --- |
| Import into a disposable system with bytecount already installed | Both records list and verify independently. Existing bytecount bytes and identity stay unchanged. |
| Redirect an unterminated line, then 4,096 LF bytes in separate files | Exactly `0\n` and `4096\n` with success. Count LF bytes only. |
| Omit `-l`, use `-w`, append a file, or request another path | Issue no tool ticket and execute no package. Fully reclaim any shell child created before refusal. Grant only the declared descriptors. |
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
