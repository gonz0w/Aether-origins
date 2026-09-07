# Boot artifact transport profile

B-01. Profile `aether-m4-five-v1` selects x86_64, ELF64 little-endian kernel,
and four ordered modules: protection.bin, display.bin, lifecycle.bin,
smp-supervisor.bin. A receipt MUST bind the SHA-256 and length of all five inputs,
profile name and build/source identity supplied by the producer. A digest of the
whole receipt pins the selection. Synthetic fixtures cannot claim same-build
provenance; real consumption requires a recorded matching build.

B-02. Protection, display and SMP supervisor each occupy 1–4096 immutable bytes.
Lifecycle uses the existing little-endian 32-byte `<8sIIQII` envelope: `AELIFE01`,
ABI 1, role 1, entry 0x400000, code length 1–4096, reserved 0, followed by exactly
that many bytes. The kernel retains enforcement; a host guard proves only format.
No Linux ELF or arbitrary service launch follows from this transport.

B-03. Stage into a fresh private root, verify copied bytes, reject missing/extra
files, malformed headers, unknown profiles, links and changed pins, then publish
one bundle. Failed publication preserves existing accepted bundles. Never fill
missing modules from a sibling tree or cache. Legacy kernel/protection handoff v1
keeps its existing commands, bytes and exit contract; use an explicitly new
multi-module adapter/format for this profile.

B-04. Consumer order is kernel, protection, display, lifecycle, SMP supervisor.
The image builder and smoke expectation MUST be bound to the tested source
snapshot. Current inspected Aether requires `AETHER FAULT RECOVERY PASS` plus
pixel validation; the marker remains kernel-owned and may change with a new
fixture. Record it in integration evidence, not as a permanent distribution ABI.

Acceptance: current producer stages all five real matching files; consumer builds
an image from those exact bytes and passes its unchanged smoke oracle. Missing,
swapped and changed-payload cases fail before successful acceptance. This does
not establish source authenticity, native package installation or durable updates.
