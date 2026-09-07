# Output and diagnostics

stdout is command data/results (including human lists, requested status, help and version). stderr is operational progress, warnings and errors. Explicit machine formats MUST have a documented/versioned schema, deterministic field definitions and no decorative output. Do not parse human sentences in automation. Preserve existing TSV records and Aether test markers during migration.

CLI status rows use a left-aligned textual label in brackets followed by one space and the message. Continuation detail is indented; avoid right-edge statuses that wrap unpredictably. Titles and completion summaries are optional for multistep mutations, not required for every small query. No decorative banners in machine mode. Wrap descriptive text at terminal width; fall back to 80 columns. Never silently truncate an actionable path, command or identifier; provide full detail.

Diagnostics SHOULD expose a stable namespaced identifier when recovery/documentation needs one, e.g. PKG-STATE-CHANGED. IDs are separate from prose, severity and exit status. Messages may include component, operation and target; logs may additionally include sequence, monotonic time, CPU and correlation ID where actually available. This is a shared conceptual vocabulary, not a required JSON format or kernel serialization ABI.

Sanitize untrusted names/paths for display: escape control characters (especially ESC, CR and LF) so payload metadata cannot inject terminal commands or fake rows. Machine encoding must preserve original data according to its schema. Never print secrets or capability tokens. Log files must remain append-only presentation records without cursor rewrites or ANSI decoration by default.

Failure example:
[BLOCKED] Configuration has local changes
          /etc/example.conf
Nothing changed.
Review the differences before continuing.

Use the final two lines only when the operation can establish those facts and a review command/workflow actually exists.
