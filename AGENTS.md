# Working on Aether-origins

Read README.md, .planning/PROJECT.md, .planning/ROADMAP.md, .planning/STATE.md,
docs/ARCHITECTURE.md, CONTRIBUTING.md and docs/DEVELOPMENT.md before major work.
Read docs/STANDARDS.md and applicable offline pinned profiles before interfaces,
build/evidence, trust or presentation changes. Aether-standards is canonical for
shared rules; never edit immutable vendor bytes to make a check pass.

Use PROJECT for intent, ARCHITECTURE for boundaries, ROADMAP for acceptance and
STATE for current evidence/next action. Do not introduce generated planning trees
or a parallel backlog. Preserve failed evidence and user work.

This project owns source package collection and distribution. pkg-mgr owns the
build engine, local state, installation and client enforcement; userland owns base
selection; sys-init owns lifecycle; Aether owns native mechanisms. Consult their
contracts before integration. Do not rewrite sibling implementation or claim
owner acceptance. The origins ownership split is a local proposal for shared
catalog coordination, not a silent revision to Foundations.

Start with POSIX shell, make and inert plain metadata. Do not execute package code
while inspecting metadata. Reuse established cryptographic protocols and evaluate
an established TUF implementation before dependency selection. No invented crypto,
new VCS, mandatory daemon/database, website or binary publishing in initial scope.
Only base candidates enter the current queue; experimental success does not admit
a package to the base. All recipes remain trusted executable code.

Build the smallest understandable system that satisfies the current requirement
securely and correctly. Borrow proven ideas deliberately, justify whole-system
complexity and remove obsolete paths only through scoped compatibility-aware work.
Apply the locally adopted SE-01–SE-05 snapshot linked from docs/STANDARDS.md to
new/changed first-party design, code, tooling and process. Substantial changes answer
the three simplicity questions in the existing change description (CONTRIBUTING.md);
routine fixes need no extra form. Simplicity never removes authority checks, bounds,
required failure evidence or vetted cryptography. Backlog ideas alone do not justify
new frameworks, options, services or compatibility paths in the current milestone.

Keep private scratch roots, no secrets in Git, no unrequested deployment, remote
push, service activation, real-prefix mutation or deletion. Scope overlays explicitly;
adding a repository must not implicitly replace a base/toolchain package. Never
claim production security, native readiness or immutability from documentation.

Before behavior changes record oracle, forbidden outcomes and selected positive /
negative tests. Run sh tests/check.sh and affected implementation tests. Retain
exact dirty-tree input hashes, commands, tool identities, logs and failures. Update
docs/development-inventory.json. Missing required tools fail; no fabricated reviews.
Use Markdown, future mdoc manuals and Hearth for first-party presentation; upstream
command behavior remains upstream-owned. Original work uses BSD-2-Clause with SPDX
headers where appropriate; preserve third-party licenses and immutable evidence.
