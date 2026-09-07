# Authoring, evidence and release workflow

## DP-01 — Inventory and coverage

Each adopting project MUST maintain a coverage inventory using the fields and states
in [the templates](templates/README.md). Inventory every supported public command,
configuration format, API, protocol, user/recovery workflow and contributor-facing
subsystem. Bound private implementation coverage by subsystem, not source-line count.
Identify excluded or upstream-owned surfaces explicitly with a reason and owner.
An empty inventory or missing entries cannot establish complete coverage.

## DP-02 — Changes and review

Changes affecting documented behavior MUST update the relevant reference, examples,
guides and inventory, or record a justified no-documentation-impact decision. Review
must check implementation accuracy and language/accessibility separately. For critical
install, upgrade, recovery and contributor-onboarding guides, record an independent
reader walkthrough without author coaching. Record the implementation revision,
commands, environment, observed result, reviewer and unresolved problems in evidence.
Do not turn a planned review or synthetic record into approval evidence.

## DP-03 — Tooling and local checks

The repository-local check MUST run without sibling checkouts or network access.
Use mandoc for manuals and Mermaid CLI for diagrams, or reviewed equivalent tools.
Vale MAY check selected prose rules and a project glossary; Markdown/spelling linters
MAY provide additional advice. Do not make an untested external style bundle normative.
Pin build tools before release. Separate optional external-link checking from offline
local-link checks; report skipped checks explicitly. A missing required renderer
MUST fail a release verification run rather than silently pass.

The draft checker covers a fictional command, structural coverage-record constraints,
man rendering when installed, and diagram rendering when installed. It does not check
all prose, Markdown anchors, all mdoc semantics, theme contrast or target installation.
Its self-contained scope is intentionally smaller than the publication gates below.

## DP-04 — Publication gates

Before releasing documentation, the owning task MUST supply:

1. A reviewed complete surface inventory with no unexplained omissions. Every entry
   is verified or explicitly excluded with reviewed rationale; blocked/draft entries
   cannot count as complete. Release-critical functionality cannot be exempted merely
   because writing is unfinished; resolve scope with the release owner.
2. Evidence that options, defaults, configuration precedence, errors and exit statuses
   match the exact implementation revision. Include positive and negative examples.
3. Passing local links/anchors, manual lint/rendering and diagram rendering. Resolve
   warnings, record tool versions and review diagram accessibility/theme contrast.
4. Technical review and required reader walkthroughs, with findings resolved or
   recorded as release-owner-approved scope exclusions.
5. Packaged offline documentation/manual lookup checks on the target, matching the
   software release. Check cross-references and license/attribution distribution.
6. Source/artifact manifests and checksums, version navigation and migration notes.

The standards release itself uses the shared immutable-release process. Its pilot is
fictional: it can demonstrate tooling but cannot satisfy a real project's release
coverage or target tests. Neither a checker nor an inventory authenticates reviewers.

## DP-05 — Ownership and handoff

Aether-standards owns this profile, templates and synthetic checks. The owning tasks
implement adoption and maintain actual documentation:

| Owner | Initial inventory to prepare in its own task |
| --- | --- |
| Aether | Native interfaces, boot/debug/recovery, kernel architecture and invariants |
| Aether-userland | Base commands, library interfaces, build/onboarding and supported POSIX scope |
| sys-init | Service configuration, lifecycle, supervision and recovery |
| pkg-mgr | Package commands/formats, trust, transactions, installation and recovery |
| Aether-standards | Shared contracts, authoring/release process and standards navigation |

Each handoff names the selected released profile/pin, implementation revision, scope,
coverage backlog, reviewers, toolchain, evidence and exclusions. No sibling changes
are authorized from this standards task. Adoption is pending until the owning task
records it. Existing consumer pins and published release bytes remain unchanged.

## Pilot review still pending

Review the five [pilot documents](examples/README.md) for readability and mdoc authoring
effort; choose mdoc or an explicitly evaluated alternative. Obtain affected-owner
feedback on inventory scope and release gates. Complete the release tool/font manifest and theme contrast review; the pilot now
has a locked renderer and inspected preview. Run an independent reader
walkthrough. These remain pending even if all available offline checks pass.
