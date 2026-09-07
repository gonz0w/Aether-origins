# Comfortable TTY experience

TX-01. Extend the immutable Experience v0.1.0 presentation contract: Hearth dark
and light, plain ASCII alternative, no mandatory special font, keyboard access,
textual status and unchanged machine streams/exit codes. This document adds
interaction requirements without changing palette tokens or upstream CLI behavior.

TX-02. First-run/help explains the next useful action, help access, recovery and
experimental limits without decorative delay. Interactive shell startup must not
fetch plugins, run package operations or contact network services by default.
Keep system/recovery shell configuration independent of interactive customization.
Provide documented reset-to-default configuration without deleting user data.

TX-03. Bracketed paste, where supported, is edited input rather than implicitly
submitted multiline commands. Embedded control bytes cannot trigger hidden actions.
When terminal capability is unknown, use a conservative line-editing fallback and
clearly describe limitations. Never silently rewrite pasted command semantics.
Test multiline paste and escape sequences using a pseudo-terminal before claiming
safe-paste support; a prose example cannot establish it.

TX-04. Specify locale/encoding and width handling. Test combining characters,
double-width characters, invalid UTF-8 and narrow terminals. Preserve raw filename
identity while escaping unsafe controls for display. Avoid truncating actionable
paths; offer full plain output. No critical state depends on glyph width or color.

TX-05. Capture terminal modes when entering an interactive view; restore on normal
exit and handled signals, and document recovery for uncatchable termination.
Ctrl-C follows operation cancellation, Ctrl-Z/fg preserve terminal state under
job control. Leaving a monitor does not stop its service. Destructive actions
remain explicit named operations, never an ambiguous single key.

Acceptance: real 40/80-column PTY sessions, redirected output, TERM=dumb, NO_COLOR,
plain mode, keyboard-only help/navigation, paste controls, interruption, suspend/
resume and shell reset. Adopt upstream-supported themes before cosmetic forks.
No graphical desktop or native GPU terminal is required by the initial TTY tier.
