# Documentation v0.1.0 — unreleased review draft

Status: maintainer-approved on 2026-09-05; unreleased. The maintainer approved
all current drafts in this task. See the [approval record](../../docs/APPROVALS.md)
for the exact content inventory and scope. Implementation evidence, independent
verification, release assembly and consumer adoption remain separate obligations.
Original work is BSD-2-Clause under the [licensing policy](../../docs/LICENSING.md).

The approved authoring choice is Markdown for narrative documents, mdoc for
first-party manuals, and Mermaid source for diagrams. AsciiDoc remains an explicitly reviewed alternative under DM-01;
it does not displace the approved default.

| Document | Purpose |
| --- | --- |
| [Writing](WRITING.md) | STE-inspired language, terminology and reader review |
| [Structure](STRUCTURE.md) | Diátaxis, architecture and authoritative sources |
| [Manuals](MANUALS.md) | mdoc structure, interface coverage and offline delivery |
| [Diagrams](DIAGRAMS.md) | Mermaid source, accessibility and rendering |
| [Workflow](WORKFLOW.md) | Inventory, evidence, release gates and owner handoffs |
| [Templates](templates/README.md) | Authoring outlines and coverage records |
| [Pilot](examples/README.md) | Runnable fictional command and five sample documents |
| [Tooling](TOOLING.md) | Locked optional renderer and reproduction instructions |
| [Validation](VALIDATION.md) | Actual pilot results and remaining reviews |
| [Sources](SOURCES.md) | External references and adoption boundaries |

MUST identifies a requirement of this approved profile. SHOULD permits a recorded
exception with a reason, owner, scope and review milestone. MAY is optional.
Requirements apply to new or revised first-party documentation after explicit
adoption. Existing and third-party documentation requires an inventory and migration
plan; original notices, released bytes and interface contracts remain intact.

This profile extends [Experience language](../../experience/v0.1.0/LANGUAGE.md)
and [command contracts](../../experience/v0.1.0/COMMANDS.md). Exact domain-owned
interfaces and existing exit statuses take precedence over illustrative examples.
Normative requirements are identified DW, DS, DM, DG and DP in their respective
files. Neither external guides nor optional tools silently add requirements.

From the repository root:

```sh
python3 tools/check.py
python3 drafts/documentation-v0.1.0/conformance/check.py --render-required
```

The normal offline check exercises the pilot, coverage validation and available
renderers. It reports unavailable renderers as NOT RUN. The second command requires
both mandoc and Mermaid CLI and fails if either is missing. Even that command does
not prove visual quality, technical correctness of real projects, or owner review.
Tool installation is separate from checking; checks never download dependencies.

Before publication, complete the human and rendering gates in [Workflow](WORKFLOW.md),
retain the approved authoring choice, and create an immutable documentation release through
[the shared release process](../../CONTRIBUTING.md). No release pin is created here.
