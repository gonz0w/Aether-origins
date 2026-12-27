# Base-system selection and source preparation

## Selected headless base — maintainer Q&A, 2026-10-04

**2026-12-18 amendment.** Cam parked Dash. Keep the scripting and recovery
capability and interactive Zsh role. The [provider review](evidence/shell-providers/RESULTS.md)
defines the minimum contract. No replacement has been admitted.

**Development selection.** [Aether userland](https://github.com/gonz0w/Aether/blob/2d3381a94bfa9ca4158e076414bd2c9f7e71081f/userland/docs/research/BASE-PROGRAMS.md)
selected Zsh for interactive use and Zsh invoked as `sh` for scripts and
rescue. See the [command map](../packages/SHELL-CORE.md#command-map)
for the 18 external Toybox names, package helpers and individual GNU
and mawk choices. Source admission and native qualification remain open.

The maintainer selected this as the intended **general-purpose, non-desktop bootable
base system**, with an included source-build toolchain and a smaller live/rescue
image. This is the current product selection until deliberately revised; it is not
a released install manifest, complete dependency closure or native package admission.
Userland still owns implementation/admission and exact provider mapping; pkg-mgr
owns build, client trust, local state and update enforcement; sys-init owns lifecycle;
Aether owns native facilities; the installer owns setup UX. No sibling acceptance
is inferred from this local maintainer decision.

The defaults should work after guided setup with no manual assembly of an ordinary
headless workstation/server. Smaller embedded configurations may omit optional
features/docs/translations through explicit supported build/payload choices. Origins
keeps upstream sources vanilla with only necessary reviewed patches; user additions
are exact-base patch overlays under the existing contract.

| Role | Selected package or capability | Normal bootable base | Live/rescue / qualification notes |
| --- | --- | --- | --- |
| System and interactive shells | Zsh invoked as sh for scripts and as zsh for interactive use | Predictable scripts and interactive completion | Shell/utility subset retained as recovery needs; exact reduced payload still to qualify |
| Core utilities | Selected Toybox applets, individual gap providers | Complete required command set; not every Toybox applet or a second full utility suite | [32 rescue names from eight sources](../packages/SHELL-CORE.md#rescue-source-inventory). Qualify the complete recovery workflow before reducing the payload |
| Editor | Helix | Works offline out of the box for basic editing; no plugin or language-server download required | Usable editor required; reduced recovery/editor dependency choice still to qualify |
| Modern interactive tools | ripgrep, fd, fzf, bat | Included; their presence does not make them pkg-mgr dependencies | Include only where recovery workflows justify the space; not implicitly all four |
| Pager, manuals and completion | Capability selected, providers pending | Included, with modern alternatives acceptable | Essential help/terminal data available offline; normal docs may be stripped only in explicit custom profiles |
| Source/remote access | curl and SSH client | Included with required TLS/trust data | Included for network-assisted recovery |
| SSH server | Key-only remote login | Included; password authentication disabled, enabled/opened explicitly during setup | Available with explicit setup/keys; no credentials or network access granted by booting rescue |
| Local accounts and elevation | Regular administrator + doas | Local password login; password required for doas | Recovery authentication/grants need native owner agreement; no implicit unrestricted authority |
| Native boot/runtime/lifecycle/package support | Aether/userland runtime, sys-init and pkg-mgr | Required roles, exact payloads and contracts pending | Required boot/inspect/recovery subset; installing/starting services remains separate authority |
| C/C++ toolchain | LLVM/Clang, linker and required target development inputs | Included to build packages locally; select compatible headers, runtime and SDK closure | Compilers/development toolchain excluded from rescue |
| Rust toolchain | Rust/Cargo | Included to rebuild selected Rust packages | Compiler/Cargo excluded from rescue; needed application runtime/data stays |
| Build systems/tools | GNU Make, CMake, Meson, Ninja, pkg-config and Python | Included, plus actual package-workflow prerequisites after audit | Build tools omitted unless a specific recovery operation requires one |
| Additional recipe tools | Declared build dependencies, including Git only when actually required | pkg-mgr offers installation with approval; Git is not a default base tool | Extra tools not bundled speculatively; recovery stays functional without source builds |
| Archive/compression handling | tar, gzip, xz, zstd, ZIP extraction and ZIP creation | Capabilities included; upstream implementations still to choose | Formats needed by local recovery/retained packages; exact tool subset pending |
| Diagnostics | Process/resource, disk usage, network and hardware inspection | Included. See [seven diagnostic candidates](../packages/HEADLESS.md#disk-and-process-diagnostics) for provider gaps. | Recovery diagnostics included; packet capture is an optional add-on |
| Storage | Persistent writable installation plus live/rescue image | Disk encryption required immediately with easy setup/unlock | Encrypted-disk unlock/repair/recovery tools included; filesystem/encryption providers and key/recovery format still to choose |
| Disk unlock roadmap | Hardware-assisted automatic unlock | Later; not a prerequisite for initial encrypted installation | Initial passphrase/offline recovery material is the proposed flow; exact UX still to review |
| Networking | Ethernet, Wi-Fi and IPv6, automatic and static configuration | Intended base capabilities; arrive with kernel/runtime support | Networking included when supported; an earlier development image must state what is unavailable |
| Secure DNS | Encrypted resolver selection | No silent plaintext fallback; installer offers modern secure providers excluding Google | Resolver/bootstrap/offline failure behavior needs qualification; no provider selected by this record |
| Firewall | Default inbound deny | SSH opened explicitly during setup; ordinary outbound traffic allowed | Same explicit ingress policy for enabled recovery networking |
| Time synchronization | Modern secure time service | Included, installer-assisted configuration and secure defaults | Authenticated/trustworthy time and DNS/TLS bootstrap need owner-qualified behavior |
| Logging | Local persistent, rotated logs with secret redaction | Included; secure remote forwarding optional | Logs in memory; redaction scope and forwarding trust still need implementation evidence |
| Scheduling | Cron-style schedules and catch-up timers | Included; jobs run as owning user, elevated jobs explicitly configured | Long-running scheduled services need not be active in rescue; provider pending |
| Update policy | Automatic security updates; other updates require approval | Notify for both; no automatic reboot | Trust validation, source builds, interrupted updates and offline recovery remain pkg-mgr-owned gates |
| Offline recovery | Known-good kernel/base and sufficient local package/recovery data | Retained through updates so recovery does not require networking | Compatible retained payloads, local verification and encrypted recovery must be witnessed; no automatic rollback promise |

Dependencies are part of the selected role's eventual closure, not carte blanche to
add a whole unrelated suite. For example, additional language compilers required
by an actual recipe fall under the approved dependency-install prompt rather than
being silently added to every image. Source packages remain independently pinned,
licensed and authenticated before their recipe/code is consumed.

Modern tools may have interactive aliases where useful. Preserve script command
semantics and upstream options: aliases must not silently replace grep/find/cat/vi
behavior in non-interactive scripts. Resolve pager/manual/diagnostic implementations
by comparing actual native requirements, footprint and upstream maintenance.
The selected editor is Helix; a separate Vi/Vim implementation was not selected.

AI tooling, further cryptographic features and modern mesh networking are future
base direction, not initial package dependencies. Cryptography already required
for SSH, TLS, encryption and package trust belongs to the initial capabilities.
Hardware automatic disk unlock, packet capture, desktop/X/browser stacks and general
Git usage are outside the default first base. Git can enter only through an actual
approved build dependency or later explicit selection. Desktop research remains
separate and its NVIDIA build gate is unchanged.

**Usable-image acceptance:** install persistently with encryption, boot and recover;
log in locally and elevate; edit/view files and use required commands; build a selected
package with local tools; use qualified Ethernet/Wi-Fi/IPv6, secure DNS/time and
key-only SSH; apply the firewall; inspect logs/diagnostics and schedules; classify
updates under the selected approval policy; recover the known-good system offline.
Each needs owner-integrated positive/rejection and interruption evidence, not just
an installed package. Development images may precede network support, but cannot be
called the complete usable selected base while required capabilities are missing.
Automatic security updates are a product policy selection, not authorization to
activate a host updater now or bypass trust, configuration/recovery or reboot policy.

This table settles the current membership/capability choices. Provider/version,
full closure, native readiness, independent review and actual image release are
subsequent work, tracked in the existing roadmap. No source archives were fetched
or packages built by this Q&A record.

## Earlier provider research and admission inputs

Scope is the Aether-userland-defined tools and later explicitly selected basics.
The earlier reviewed userland inventory below remains provisional implementation
research; the current maintainer selections above take precedence for product intent.
Neither is an admitted install set.
See the exact [input receipt](evidence/setup/input-identities.json). Navigation to
[sibling package research](../../Aether/userland/docs/research/PACKAGES.md) is for
review only; builds will not read a moving sibling checkout.

| Source package/provider | Initial role and status |
| --- | --- |
| dash | Parked in quarantine. Retain the userland 0.5.13.5 experiment for comparison only. |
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
pager, login or other basics remain open. Bytecount now also ships in the
[development image](PKG-MGR.md#development-image). Its inclusion there and
the zlib/zpipe host fixtures leave base admission open. The
[import trial](../packages/README.md#prepare-the-native-import-sources)
uses mawk and a separate Toybox profile including tr for package scripts.
The [development selection](../packages/SHELL-CORE.md#provider-boundaries)
uses mawk and GNU tr and stty. No import profile is promoted.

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

The [first-handoff worksheet](contracts/FIRST-HANDOFF.md) preserves Dash
research. The [zlib 1.4 review](evidence/zlib-review/RESULTS.md) exercises
the same source requirements independently. Neither source is admitted.
Further base preparation includes the selected Toybox applet configuration, musl/SDK binding and the
ncurses/terminfo host-tool/data split against userland's actual requirements. Clang/LLD
starts as SDK input; it is not automatically part of an embedded target image.
Shell, utility, editor and pager bindings require explicit owner selection.

Now: source/authentication/license dossiers, real option mappings, two concrete
payload/compiler configurations and an inert derived-patch example for owner review.
Later: pkg-mgr-consumed private builds and native admission with exact SDK/profile
and positive/rejection evidence. This preparation does not authorize package builds
or lift the existing desktop NVIDIA gate. Base selection remains userland-owned.

## First package definitions — 2026-10-19

The [authoring tree](../packages/README.md) now contains real dash/Toybox source pins,
explicit configurations and unexecuted recipes under the [local v1 contract](contracts/PACKAGE-TREE.md).
These are current preparation inputs, not admitted packages or a change to selected
membership. Exact SDK/runtime/bootstrap providers and owner-native qualification
still precede local source builds and broader recipe expansion.
