# Commands

New first-party CLIs MUST provide --help (stdout, exit 0) and --version (stdout, exit 0); invalid usage goes to stderr. Help order: purpose, usage, commands/arguments, options, examples, relevant limitations or recovery reference. Show required versus optional arguments and meaningful defaults. Avoid jargon from internal implementation unless needed for a decision.

Common controls when relevant: --quiet, --verbose, --color=auto|always|never, --progress=auto|always|never, --plain, --format=human|tsv. JSON is optional when a real consumer needs it; never advertise an unsupported format. --plain forces no ANSI styling, ASCII glyphs and no animation, and conflicts with explicit always-color/always-progress: reject conflicting options. Conflicting duplicate values SHOULD be rejected rather than silently chosen. --color=always enables only color; it does not enable cursor animation. --progress=always can request static progress in logs, but cannot override a non-terminal animation prohibition.

New exit contracts: 0 = documented success, 1 = operational failure, 2 = blocked/precondition outcome, 64 = invalid usage. Cancellation conventions must be documented per platform; do not fabricate success on interruption. Existing upstream and internal contracts MUST be preserved or explicitly versioned; do not globally recode old exit values.

Mutation commands MUST show the target/scope and obey their owning project's authorization model. A read-only plan does not authorize apply. Noninteractive operation MUST NOT wait on a prompt; missing required input must fail clearly. If confirmations exist, use explicit action/object wording, default to the safe choice, and never allow --yes to bypass verification or authority checks. Read-only commands must not ask for approval.

Interactive monitors SHOULD support arrows, Tab/Shift-Tab, Enter, Esc (back), ? (help), and q (leave monitor). Exiting a view must not stop a service. Destructive actions require a distinct workflow; no hidden single-key deletion. Optional vim navigation must not displace documented default keys.
