# Headless base Q&A selection

2026-10-04. SPDX-License-Identifier: BSD-2-Clause.

[BASE-PACKAGES](../../BASE-PACKAGES.md) now records the agreed current headless base
and smaller live/rescue image, named packages, conditional tools and service/update
policies. PROJECT records intent; ROADMAP is the sole work backlog; STATE records
selection versus outstanding source/provider/native qualification. DOC-25 stays
draft for independent/owner documentation review even though the maintainer's local
product choices are recorded. Selection is not a source pin or package admission.

## Decision basis from the current task

The maintainer chose general-purpose headless, included LLVM/Clang and source-build
tools, dash/Zsh, Toybox, Helix working out of the box, modern rg/fd/fzf/bat,
pager/manual/completion support, curl and SSH, Git only if actually required by
pkg-mgr/build workflows. The conditional phrasing for rg/fd/fzf was discussed as a
proposed interactive toolset; their inclusion is recorded without inventing a
pkg-mgr dependency. A later explicit correction can revise this selection.

Both SSH client/server and doas were requested. SSH passwords are disallowed; local
password login and password for doas are selected. Encryption is immediate and easy
to use; persistent and live/rescue images are both selected. Hardware-assisted
automatic disk unlock is later; the assistant's proposed initial passphrase/offline
recovery flow is labelled a proposal until exact setup/key UX is selected. Rescue
includes network, SSH and encrypted-disk recovery without compilers/Rust.

The maintainer accepted secure DNS (excluding Google, no silent plaintext fallback),
explicit inbound-deny firewall/SSH setup with ordinary outbound traffic, rotated local
logs with secret redaction/optional remote forwarding and rescue memory logs, secure
time, per-user cron schedules plus catch-up timers. Ethernet/Wi-Fi/IPv6 are intended
base facilities, with acknowledged native readiness gaps. Installer-assisted secure
defaults are required, not proved by this documentation.

Updates were clarified explicitly: security automatically, ordinary updates with
approval, no automatic reboot. The final answers accepted archive support including
ZIP creation, diagnostics with optional packet capture, approved installation offers
for actual missing build dependencies, and retained known-good offline recovery.
AI/advanced crypto/mesh direction is future scope; required SSH/TLS/encryption/trust
cryptography stays within initial capabilities. No concrete external provider or
implementation is selected without research.

## Simplicity assessment

1. **Simpler alternative:** extend the existing base document with a role/provider
   table and use current planning records for intent, work and state.
2. **Why choose it:** the current requirement is to settle product selection through
   Q&A. An executable image manifest, profile DSL or second package catalog would
   require source/provider/native choices that are not yet made. Borrow modern
   package/feature ideas selectively; defer unrelated desktop, AI/mesh services and
   speculative tool bundling.
3. **Complexity removed:** none from runtime now. The reduced rescue profile avoids
   requiring a second complete build environment; conditional Git/tool acquisition
   avoids broad default dependency bundles. Real savings require later closure/size
   evidence, not an invented measurement.

Responsibility remains origins source preservation, userland selection/qualification,
pkg-mgr builds/trust/update state, sys-init service lifecycle, Aether native mechanisms
and installer UX. Control flow is selected role → provider/source/closure research →
owner qualification → exact image witness. State is one existing selection document
plus existing planning/evidence. Failures remain missing-provider/source or native
qualification gaps; they cannot silently weaken encryption/DNS/trust/update policies
or turn a partial image into complete-base acceptance. No new daemon/database, parser,
solver, implicit service activation or cache authority is introduced.

## Validation scope

[validation.json](validation.json) records the ordinary repository gate and whitespace
check commands, tools, statuses and log hashes; [inputs.json](inputs.json) binds exact
dirty inputs, excluding generated validation artifacts. Protected previously committed
runtime/tests/vendor/pins/evidence/research bytes are compared with starting HEAD.
The ordinary gate includes the 16 host store tests; injected I/O failure diagnostics
are expected negative cases. No runtime behavior changed, so no additional behavioral
suite or new test harness is needed. Native/image tests remain NOT RUN.

No source archive, package recipe, sibling file, published pin or service was changed.
The next action is the existing dash source dossier followed by exact selected provider
and build-environment closure; platform owners must qualify encryption/network/service
and offline recovery behavior. No additional membership-approval round is necessary.
