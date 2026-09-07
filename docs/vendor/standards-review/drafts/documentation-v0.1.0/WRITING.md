# Writing profile

This is an original Aether profile inspired by ASD-STE100, not a reproduction of
its dictionary or a claim of full ASD-STE100 compliance. External references are
listed in [Sources](SOURCES.md). The profile is written for users, administrators
and contributors, including readers who use English as an additional language.

## DW-01 — Reader and purpose

Each guide MUST identify its intended reader, goal, supported version/status and
prerequisites. Define unfamiliar terms on first use. Put the useful result or answer
near the beginning. Use descriptive headings and meaningful link text. Reference
pages MAY express these through their title, synopsis and scope instead of metadata.

## DW-02 — Procedures

Procedures MUST put conditions, required authority and consequential warnings before
the affected action. Use numbered steps, with one main action per step. State the
expected observable result and a recovery or diagnostic route. Distinguish commands
to type from output. Explain placeholders and the working directory. Do not hide
required steps in notes or depend on unexplained shell prompts.

## DW-03 — Precise language

Use active voice and name the actor when it matters. Prefer short sentences and
familiar words; 25 words is a review prompt, not a hard failure or STE rule claim.
Preserve necessary technical detail. Avoid ambiguous pronouns, vague promises and
unsupported claims such as secure, instant, atomic or fully POSIX-compatible.
Explain the scope and evidence behind such properties. Architectural explanation
MAY use longer sentences when splitting them would obscure the relationship.

## DW-04 — Vocabulary and literal interfaces

Authors MUST preserve the Experience meanings of install, enable, start, ready,
verify, prepare and retained. Domain vocabularies MAY add terms but MUST NOT give
shared terms conflicting meanings. A glossary entry includes term, definition,
context, confusable terms and owner. Use one term per concept within a context.
Exact identifiers, paths, flags, APIs, protocol values, output and diagnostics MUST
remain literal, even when they do not follow prose preferences. Style changes MUST
NOT change machine protocols, exit contracts or emergency/smoke diagnostics.

## DW-05 — Respectful and accessible presentation

Use a calm, direct tone. Explain failures without blame or jokes. Expand acronyms
on first use unless defined in the page's stated prerequisite knowledge. Use real
headings, list structure, text equivalents for images and accessible link labels.
Do not encode essential information only in color, position or typography.

## DW-06 — Review and automated advice

Technical review and reader testing MUST remain separate from prose lint success.
A reviewer checks accuracy and completeness; a representative reader attempts the
documented task without author coaching. Record obstacles and revisions. Automated
sentence or vocabulary findings SHOULD begin as advice; promote a rule to an error
only after testing useful and misleading examples. Code and literal interface
text MUST be excluded from prose substitutions. Exceptions need a reason and scope.
