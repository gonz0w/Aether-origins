# Hearth palette

Hearth uses warm neutral backgrounds, soft off-white main text, ochre-brown accents, wheat yellow and sage green. Red is reserved for errors/failures. See palette.json for exact sRGB tokens and examples/gallery.html for dark, light and monochrome previews.

Token semantics: text = main content; muted = secondary detail; accent = identity/section headings and RUN; highlight = focus/selected emphasis; success = OK; warning = WARN/BLOCKED; error = FAILED; neutral text/muted = SKIPPED/CANCELLED/UNKNOWN, with explicit labels. Cancellation is not automatically an error. Brown is an accent, not the primary body text. Do not use yellow for every line.

CLI defaults preserve the user's terminal background and base foreground. In auto mode use ANSI semantic roles with terminal-default text, rather than assuming the terminal has a dark background. Explicit Hearth dark/light themes or an owned framebuffer/dashboard may apply the full RGB palette. Never silently rewrite a user's terminal palette. User configuration may select the known theme; no global configuration subsystem is required by this release.

Fallback: truecolor when explicitly selected and supported; 256-color nearest sRGB cube/grayscale match for explicitly themed output; ANSI 16-color semantic fallback; monochrome if color unavailable. ANSI SGR roles: default text=39, accent=33, highlight/warning=33 (bold optional), success=32, error=31. Accent and warning may share a hue; their labels and roles remain distinct. Avoid faint/SGR 2 as a substitute for readable muted text. Monochrome preserves labels and hierarchy.

Auto color is off when the emitting stream is not a TTY, TERM=dumb, or NO_COLOR is present and nonempty. Explicit --color=always may override NO_COLOR/auto; --plain overrides all decoration and conflicting explicit flags are rejected. Reset styles after each colored span. No blinking; no forced background for ordinary CLI output.

The checker measures the full RGB theme only. ANSI/256 terminal colors and user-selected backgrounds cannot be guaranteed by those measurements; --plain remains the reliable fallback.
