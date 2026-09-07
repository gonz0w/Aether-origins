# Progress and cancellation

Show the current action promptly. For work lasting about one second or longer, SHOULD show elapsed time and real completed/total counts when available. Percentages require a measured denominator; unknown-length work gets a spinner or a static RUN line, never a simulated percentage.

Animation is permitted only on an interactive output stream with cursor control, absent plain mode, TERM=dumb, or a CI environment indicating noninteractive execution. Check the stream being written, not just stdout. Auto mode SHOULD prefer static lines when capabilities are uncertain. NO_COLOR removes color, not animation; --plain or --progress=never removes animation explicitly.

Default spinner: ASCII | / - \ at at most 8 frames/second. Optional Unicode dots may be used only in a proven UTF-8/wide-character environment; no emoji or special font dependency. Dashboards SHOULD default to 2 updates/second; allow slower/no-motion presentation. Do not spawn a renderer process merely to decorate a short command.

Replace transient progress with a durable final status. Prevent concurrent workers from interleaving partial lines: aggregate presentation in userland or emit complete independent lines. Do not hide errors above a spinner. Restore cursor/terminal state on normal exit and handled signals where possible.

Ctrl-C must follow the operation's domain cancellation contract. Say CANCELLED only when cancellation is confirmed; if a transaction remains pending, report that and an exact supported recovery step. Never interpret interruption as rollback. Quiet mode suppresses nonessential progress/success chatter, never errors or required recovery instructions.
