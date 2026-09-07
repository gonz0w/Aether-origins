# Boot and recovery

Early kernel and serial output MUST work as plain append-only ASCII without dynamic allocation for styling, a theme file, filesystem, network, userland renderer or terminal discovery. Essential failures and panic text remain visible. Do not animate spinners, clear screens or reposition cursors on serial/panic paths. Color may be an optional proven console capability, never a diagnostic prerequisite.

Suggested plain shape: [OK] kernel: Initialized memory regions. Component identifies the emitter. Display sequence/CPU/time only when available; never invent a wall clock or imply causal order between independent CPUs. Severity and domain event identifiers must remain separate.

The Rust display service may apply Hearth tokens and richer layout after its framebuffer grant and rendering prerequisites exist. Kernel authority and readiness are not inferred from presentation. Avoid a whole-system percentage unless boot dependencies supply a defensible denominator. Keep a bounded resource budget and emergency output path independent of normal rendering.

Existing AETHER ... PASS markers and panic-test protocols MUST retain exact bytes until their consuming tests are deliberately migrated. Separate stable protocol events from user-facing prose. Standard adoption is not authorization to rewrite boot markers, repaint kernel fixtures or change lifecycle contracts.
