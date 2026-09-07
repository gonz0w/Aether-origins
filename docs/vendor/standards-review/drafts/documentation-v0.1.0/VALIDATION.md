# Pilot validation — 2026-09-05

Scope: only this standards checkout and its fictional documentation pilot. No sibling
implementation, target installation, actual release coverage or reviewer approval
was tested or inferred. The workspace has no committed revision for these new files;
this is a draft work record, not an immutable release attestation.

## Completed checks

- The repository offline runner passed all three existing release manifests,
  existing examples, Hearth contrast checks and local Markdown file destinations.
- The pilot passed 26 command cases: success/help/version, usage and read failures,
  malformed/duplicate/unknown input, encoding and exact size/message boundaries.
- The coverage validator accepted its draft template and two synthetic complete
  record shapes, and rejected 12 malformed or incomplete records. Synthetic review
  fields are test data, not actual approval.
- Two mdoc manuals passed mandoc warning/error lint and rendered as HTML and terminal
  text at widths 60 and 80. The agent inspected 60-column text for wrapping, synopsis,
  examples and section order. Host style advisories about explicit OS identity and
  uninstalled fictional cross-references are outside the warning-level gate; actual
  target cross-reference lookup remains a publication requirement.
- Mermaid CLI 11.17.0 rendered the sequence after a semicolon in a label was corrected.
  The strict `--render-required` check passed with mandoc and Mermaid available.
  The agent inspected the PNG preview for legible labels, branches and clipping.
  The [SVG](examples/flow.svg) and [metadata](examples/flow-render.json) record the
  preview source/artifact hashes and tool identity.

The normal checkout check explicitly reports Mermaid NOT RUN when its temporary
tooling is absent from PATH. The [provisioning instructions](TOOLING.md) and npm lock
allow a separate strict render run. No browser sandbox bypass was added; the host
required permission to launch its browser outside the execution sandbox.

## Remaining reviews

- Independent reader walkthrough and assessment of mdoc authoring effort.
- Affected-owner review of scope, requirements and proposed adoption plan.
- Release font/tool environment, light/dark theme choice and contrast validation.
- Packaged manual lookup, cross-references, implementation accuracy and real coverage
  evidence in each owning repository's task.
- Release acceptance, immutable assembly and explicit consumer adoption.

No published release or consumer pin was changed. Existing Hearth contrast results
apply to the existing palette; they do not certify this default Mermaid preview.
