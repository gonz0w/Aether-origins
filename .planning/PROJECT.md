# Project

Repository method and action authority live in [PROJECT.md](../PROJECT.md).
This document retains product intent; it is not a second work tracker.

## Objective

Build an auditable source-package collection and secure distribution system for
Aether. Forgejo holds reviewable Git history; immutable source objects preserve
exact inputs; signed release metadata governs publication. Users build using
pkg-mgr. Initial hosting is the maintainer's Proxmox homelab.

## Accepted scope from the maintainer — 2026-09-06

- Source packages only initially. No binary repository implementation.
- Start with userland-defined base tools; further basics require later selection.
- Establish project/process and deployment design before importing packages.
- Forgejo is the Git host. S3-compatible or other open-source storage is available
  if needed, but no storage product is selected yet.
- A descriptive metadata/options website is optional and not a startup dependency.
- Preserve compatibility with current and planned pkg-mgr capabilities; future
  support requires versioned producer/consumer evidence, not an unchecked promise.

## Design direction

Git recipes plus immutable source storage and TUF-based publication, explicit scoped
overlays, complete pinned build inputs, offline builds and reviewable provenance.
See architecture and decision 0001. Formats, TUF library, thresholds and homelab
products remain implementation decisions. Do not treat the proposal as deployed.

## Non-goals

A new package manager, build engine, custom VCS/crypto, public community marketplace,
website requirement, native Aether storage implementation, automatic service
activation or broad package selection. Existing pkg-mgr binary evidence is preserved
in its owner repo; it does not open binary distribution here.

## Tracking

[GitHub Issues](https://github.com/gonz0w/Aether-origins/issues) owns scope, acceptance, priority,
dependencies, progress and continuation. [ROADMAP](ROADMAP.md) and [STATE](STATE.md)
preserve historical decisions and evidence.
Cross-project standards belong in Aether-standards. Exact origins implementation
contracts belong here and require matching pkg-mgr consumer review.

## Native desktop POC research — 2026-09-07

The maintainer authorized feasibility/source-reference preparation for a native
Wayland desktop, functional terminal, browser and common modern terminal tools.
No initial X11/Xwayland, content-creation suite or Linux-hosted substitute. Xwayland
is only a possible later option for an identified must-have legacy application.
All candidate package builds wait for working native NVIDIA drivers and remaining
owner/source gates. This is research under OR-08, not admission into the current
base queue or a new prerequisite for existing R1 milestones. See
[the scope and matrix](../docs/research/DESKTOP-POC.md). No builds, installs or service
activation are authorized by the research records.


## Upstream-first package preparation — 2026-09-07

The maintainer requested comprehensive roadmap stories for the accepted desktop
candidate pool, creator-published vanilla sources, minimal reviewed patches and
Portage/Ports-inspired user choices for optional functionality and dependencies.
See [OR-08 child stories](ROADMAP.md) and the
[source/options proposal](../docs/contracts/DESKTOP-SOURCE-OPTIONS.md).
Reuse pkg-mgr's existing build/state/preflight foundations; general feature resolution
and evidence extensions require its owner's review. Source research may proceed now;
all candidate builds remain NVIDIA-gated. No sibling changes, release-pin changes,
new base admission or automatic installation/removal are included.

## Vanilla base and explicit customization — 2026-10-04

Origins defaults to upstream source with minimal justified native/correctness/security
patches. User feature patches belong in explicitly selected, maintained overlays
bound to the exact base; Origins may accept necessary exceptions with evidence.
Prepare embedded payload choices (docs/i18n/data), compiler/performance settings and
optional caches as separate controls, using actual upstream capabilities. pkg-mgr
owns their execution/state/cache enforcement. Preserve the parked Dash dossier as
research. Review the system shell capability separately from interactive Zsh.
The source approval exercise can use other existing base packages. Keep
all admission and package-build gates. See docs/BASE-PACKAGES.md and OR-04/07.


## Headless bootable base selected — 2026-10-04

The maintainer completed package/capability Q&A for a modern general-purpose
non-desktop base with system and recovery sh (Dash parked on 2026-12-18),
interactive Zsh, selected Toybox, offline-ready Helix, rg/fd/fzf/bat,
pager/manual/completion support, curl, key-only SSH client/server, doas and local
password authentication. LLVM/Clang, Rust/Cargo and GNU Make/CMake/Meson/Ninja/
pkg-config/Python are included for local source builds. Git stays conditional on
actual approved build dependencies; missing recipe tools are offered for installation.

The [base selection](../docs/BASE-PACKAGES.md) records encrypted persistent and
smaller live/rescue images, intended Ethernet/Wi-Fi/IPv6, secure DNS excluding Google,
inbound-deny firewall, secure time/logging/scheduling, archive/diagnostic tools,
automatic security updates versus approval for other updates, explicit reboots and
known-good offline recovery. Rescue omits compilers/Rust. Hardware disk unlock,
AI/mesh extensions, packet capture and desktop work are later/optional. Required
native services/provider choices and image qualification remain open; this is local
product selection, not owner admission or a release. Existing pins/gates stay intact.
