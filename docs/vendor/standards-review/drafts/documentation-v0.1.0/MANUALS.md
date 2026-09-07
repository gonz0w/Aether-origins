# Manual pages

## DM-01 — Format and ownership

New first-party manuals SHOULD use the semantic mdoc format. Markdown is the narrative
format. An owner MAY propose AsciiDoc-generated manuals with an explicit exception
and equivalent terminal, HTML and contract checks. A manual MUST have one canonical
authoring source. Target systems need only the shipped manual and an appropriate
reader; authoring tools are development dependencies.

Use section 1 for user commands, 2 for implemented system calls, 3 for library APIs,
4 for devices, 5 for file/configuration formats, 7 for concepts/protocols, and 8 for
administration commands. This is the proposed Aether numbering convention, not a
claim that all platforms classify every page identically. Cross-references include
both name and section. Do not allocate fictional Aether APIs by writing manuals.

## DM-02 — Required information

Every manual MUST include NAME, DESCRIPTION and SEE ALSO (with useful references).
Command/API pages require SYNOPSIS. Command pages require EXIT STATUS and EXAMPLES;
options and operands MUST be covered, usually in DESCRIPTION or OPTIONS. Add
ENVIRONMENT, FILES, DIAGNOSTICS and SECURITY CONSIDERATIONS when applicable. Omit
empty headings; explain meaningful absence such as no environment-based configuration.
Keep normal invocation and common operations easy to find. Include release/version
identity in publication metadata and an accurate source date.

Configuration pages MUST specify syntax, types, units, ranges, defaults, required
keys, precedence, duplicate/unknown-key handling, access permissions, reload timing
and invalid-input behavior. API pages MUST cover errors, resource ownership, lifetime
and concurrency as applicable. Existing interface contracts take precedence over
new-command conventions in Experience; document actual exit statuses faithfully.

## DM-03 — Examples and consequences

Examples MUST identify prerequisites, working directory, placeholders and expected
results. Mark root-required commands and destructive effects before the example.
Provide isolated fixtures or disposable environments for executable examples. Do not
execute arbitrary code blocks automatically. Sensitive examples use invented data.
An external website or diagram MUST NOT be the only source of essential operational
or recovery instructions. Manuals MUST remain usable in a plain offline terminal.

## DM-04 — Rendering and packaging

Release evidence MUST include mandoc lint (or reviewed equivalent), terminal and HTML
rendering, and inspection at ordinary and narrow terminal widths. Review escaping,
minus signs, wrapping, synopsis alignment, references and copyable commands. Record
tool versions and resolve warnings or record justified exceptions. Check all manuals
in release scope, not only a sample. Verify installation paths, section lookup and
cross-references on the owning project's packaged target. Build success on a host
does not prove that the target image includes working manuals.
