# Project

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

ROADMAP contains work and acceptance; STATE contains current results and next action.
Cross-project standards belong in Aether-standards. Exact origins implementation
contracts belong here and require matching pkg-mgr consumer review.
