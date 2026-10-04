# Initial base scope

Scope is the Aether-userland-defined tools and later explicitly selected basics.
The reviewed userland inventory is provisional: it is not an admitted install set.
See the exact [input receipt](evidence/setup/input-identities.json). Navigation to
[sibling package research](../../Aether-userland/docs/research/PACKAGES.md) is for
review only; builds will not read a moving sibling checkout.

| Source package/provider | Initial role and status |
| --- | --- |
| dash | System/recovery shell candidate; userland experiment pin 0.5.13.5; not admitted here |
| Toybox | Selected utility applets; userland 0.8.14 reference experiments; explicit allowlist, not all applets |
| musl | C runtime evaluation; target acceptance and exact release handoff required |
| Clang/LLD | Accepted development direction; distinguish host/bootstrap SDK from target base payload |
| Zsh | Interactive-shell destination; separate closure and native acceptance pending |
| ncurses/terminfo | Terminal support candidate; data/tool split and target needs pending |
| awk provider | One True Awk/mawk/gawk review pending; do not select automatically |
| tr/stty providers | GNU/BusyBox comparison; no automatic inclusion of whole suites |
| make/archive/patch/verification tools | Audit actual pkg-mgr workflows before provider/target selection |
| sys-init/pkg-mgr | First-party packages subject to their owner contracts; no implicit service activation |

Userland's BASE-PROGRAMS matrix owns exact commands and builtins versus external
utilities. Command names are not necessarily separate source packages. Toybox
awk/stty/tr are excluded from its first candidate selection. Additional editor,
pager, login or other basics remain open. Bytecount/zlib/zpipe are pkg-mgr host
fixtures, not implicitly admitted base members or the initial origins package list.

For each admission retain owner-selected role, exact source digest/revision,
license/redistribution review, recipe/patches, options/applet list, dependency/SDK
closure, host/target requirements, upstream tests, negative cases, maintenance
owner and review evidence. No package recipes are imported during project setup.

## Maintainer direction — 2026-10-04

Origins should supply creator-published upstream sources with ordinary, explicit
build configuration and the smallest necessary patch stack. “Vanilla” describes
source provenance, not a promise to use every upstream build default. Options may
reduce the payload without turning the package into a downstream feature fork.
Preserve the original archive unchanged; recipes and patches are separate inputs.

A base patch is an exception for a demonstrated native compatibility, correctness,
security or unavoidable build requirement. Record why an upstream switch/update is
insufficient, affected versions, patch origin/license/hash/order, tests, maintainer,
upstream submission and removal condition. Label a patched result honestly. Origins
retains discretion to accept necessary patches after review; feature customizations
normally belong to user-maintained overlays. Neither donor popularity nor a smaller
build justifies importing its whole patch set.

Users should be able to derive a package from the exact baseline plus their own
ordered patch stack, without copying the entire upstream package definition. The
[overlay contract](contracts/TRUST-OVERLAYS.md) records this as a proposed derived
package, with explicit selection and base replacement approval. It is not implemented
by the current object store. Recipe execution, option handling, build/cache operation
and installation remain pkg-mgr responsibilities.

## Four independent controls to prepare

These are desired capabilities and review requirements, not working pkg-mgr switches.
Translate only options actually supported by the chosen upstream version; avoid a
universal flag that silently has different effects or strips required functionality.

| Control | Intended use | Required evidence / limits |
| --- | --- | --- |
| Package features | Select Toybox applets, shell modules, optional libraries/backends | Declare supported values/defaults/constraints and exact upstream configuration; conditional dependencies reflect effective choices; unknown requests reject |
| Target payload | Omit optional manuals/examples/development files/translations; select locale and terminfo data for embedded images | Distinguish not building docs from not installing them. Keep required license/notices, runtime data, selected terminal behavior and applicable source obligations. Unicode correctness is not synonymous with translation support |
| Compiler/build policy | Explicit optimization-for-size or speed, CPU baseline, debug/strip policy, parallelism; optional LTO/PGO where supported | Bind compiler/linker/version and effective flags, host versus target settings and training inputs. Measure size/RAM/startup/runtime and correctness on the target. No default host CPU auto-selection, blanket unsafe optimization, or cross-target PGO execution |
| Optional acceleration | Source download cache, compiler cache and reuse of complete build outputs as distinct facilities | All optional, with a functional cache-off path. Owner chooses maintained implementation after evaluation. Keys/eligibility cover relevant sources, patches, options, SDK/target, flags and policy; stale or incompatible entries cannot substitute. Cache hit is not authenticity or reproducibility proof |

A minimal profile and a development profile can be two explicit selections for the
same upstream package. They need not introduce a profile language or solver now.
Compiler tuning is separate from USE-like application features. Changing an option
may require rebuilding dependents; it does not itself authorize deleting packages.
Cache credentials/remote services are outside this preparation, and build output
reuse does not open a binary-distribution milestone.

## First useful increment

Prepare **one complete dash source handoff** before broad recipe import. Its existing
unmodified reference makes it a bounded starting candidate, not an admitted package.
The [first-handoff worksheet](contracts/FIRST-HANDOFF.md) tracks exact remaining gaps.
Next, prepare the selected Toybox applet configuration, musl/SDK binding and the
ncurses/terminfo host-tool/data split against userland's actual requirements. Clang/LLD
starts as SDK input; it is not automatically part of an embedded target image.
Zsh and unresolved awk/tr/stty/editor/pager providers follow explicit owner selection.

Now: source/authentication/license dossiers, real option mappings, two concrete
payload/compiler configurations and an inert derived-patch example for owner review.
Later: pkg-mgr-consumed private builds and native admission with exact SDK/profile
and positive/rejection evidence. This preparation does not authorize package builds
or lift the existing desktop NVIDIA gate. Base selection remains userland-owned.
