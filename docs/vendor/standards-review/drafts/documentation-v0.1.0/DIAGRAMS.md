# Mermaid diagrams

## DG-01 — Purpose and source

Diagrams MUST answer a named question and have one canonical text source. Prefer
flowcharts for decisions, sequence diagrams for interactions, state diagrams for
lifecycles and dependency diagrams for structure. Authors SHOULD use a small stable
Mermaid subset. Keep source in a .mmd file; Markdown links to that source and any
published rendered artifact. A fenced block MAY be canonical instead if the build
extracts it deterministically; do not maintain both forms manually.

## DG-02 — Meaning and accessibility

Each diagram MUST have an accessible title and description (accTitle and accDescr
for supported Mermaid diagram types), plus nearby prose that conveys its essential
meaning. Label arrows and boundaries where their meaning is ambiguous. Use shared
terms; distinguish proposals from observed behavior. Do not imply success, durability
or authorization from an unlabeled arrow. Essential distinctions MUST have text or
shape cues as well as color. Keep graphs small enough to read at normal zoom.

## DG-03 — Deterministic offline rendering

Published docs MUST ship rendered diagrams usable without a CDN or online renderer.
Pin Mermaid CLI, its renderer/browser and fonts in the owning documentation build's
lock or tool manifest. Record exact versions, input revision and build command.
The checker MUST NOT install dependencies or fetch diagrams. Tool provisioning is
a separate documented step; the build runs offline after provisioning. Renderer
success verifies syntax, not the truth of a graph. Git hosting preview is a convenience,
not the release rendering authority. Generated artifacts MUST be traceable to source.

## DG-04 — Visual and terminal review

Before distribution, render every in-scope graph and inspect labels, clipping, edge
ambiguity, zoom and light/dark presentation. Validate chosen theme contrast against
Experience's applicable theme/accessibility requirements. The neutral default used
in a draft is not evidence of a reviewed Aether theme. Record the review and renderer
versions. Manuals MUST explain behavior in text; diagrams supplement HTML documents.
