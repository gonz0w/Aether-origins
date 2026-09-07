# Documentation structure and authority

## DS-01 — Four reader needs

Use Diátaxis categories: tutorials teach through a guided experience; how-to guides
solve a specific task; reference describes exact behavior; explanations develop
understanding. Documents MUST have an identifiable primary purpose. Link supporting
material instead of interrupting procedures with long architectural digressions.
A small project MAY combine navigation in one README; do not create empty folders.

## DS-02 — Repository entry point

Every adopting repository MUST provide a README describing purpose, current maturity,
supported scope, build/test entry points, documentation navigation and contribution
instructions. Route security reporting to an actual maintained policy/contact; do
not invent one. Clearly label unavailable functionality and unverified instructions.
Readers MUST be able to find the reference for their installed/released version.

Suggested layout: README.md, CONTRIBUTING.md, docs/tutorials, docs/how-to,
docs/reference, docs/explanation, docs/decisions and man. Layout is advisory;
stable discoverable links and authoritative ownership are required.

## DS-03 — One authoritative source per fact

The coverage inventory MUST identify the canonical reference for each public
interface. Prefer rendering that reference into other formats over copying prose.
Guides link to reference pages. Generated text MUST identify its source and generation
command; edit the source, not the generated output. Help, examples and manuals MUST
agree with the supported implementation. Generating a manual from help alone does
not establish adequate coverage of failure, authority or configuration behavior.

## DS-04 — Contributor knowledge

Document build/test workflows, component responsibilities, important invariants,
interfaces, authority boundaries, failure paths and known limitations. Use short
architectural decision records for consequential choices: context, decision,
alternatives, consequences, status and superseding links. Comments explain local
invariants and reasoning; do not require a prose restatement of every source line.
Public APIs need parameter/result/error/lifetime/ownership and concurrency contracts
where applicable. Internal subsystems need enough explanation for safe modification.

## DS-05 — Version and status

Documentation MUST distinguish supported, experimental, proposed and removed behavior.
Inventory entries bind to an exact implementation revision and intended release.
Do not present examples or future design as implemented commands. Preserve old release
pages, provide migration guidance and label old versions. Upstream references and
manuals retain provenance and terms; do not rewrite them merely to satisfy house style.
