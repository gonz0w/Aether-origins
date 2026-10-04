# Headless base selection record plan

2026-10-04. SPDX-License-Identifier: BSD-2-Clause.

Finish the maintainer's package Q&A by recording the agreed general-purpose headless
base and smaller live/rescue image in existing BASE-PACKAGES, PROJECT, ROADMAP and
STATE. Preserve named selections, conditional tools, service requirements, future
scope and unresolved providers explicitly. No source-version selection, runtime,
service activation, package admission, native acceptance or sibling change.

Oracle: named packages and policies match the conversation; Git stays conditional,
packet capture optional, the normal image includes the toolchain while rescue omits
compilers. SSH password authentication is disabled; local password/doas is distinct.
Encryption is an immediate usable-image requirement; hardware-assisted unlock and
AI/mesh expansion stay later. Security updates are automatic only under the selected
policy, ordinary updates need approval and reboots stay explicit. All required native
capabilities must qualify before claiming the complete usable base.

Reuse ordinary checks and existing snapshot evidence; retain dirty input identities,
tool identities, command logs and failures. Compare protected runtime/test/vendor/pin/
prior evidence bytes. No new validator or generated backlog. Record the scoped
simplicity assessment in the same adoption evidence. No external provider claims or
new source acquisition are needed to capture the user's choices.
