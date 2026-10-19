# Package tree v1 authoring plan

2026-10-19. SPDX-License-Identifier: BSD-2-Clause.

Requirement: finish the local source-only package-authoring design and create
reviewable dash/Toybox package definitions and unexecuted phase recipes. Preserve
origins-source-v1, owner implementation, released pins and historical evidence.
Use existing source.kv fields, literal Make definitions and shell; no new metadata
language, resolver, publisher or execution engine. Record the exact owner interfaces
read before designing the draft adapter seam.

Oracle: two selected candidates with existing exact source identities, explicit
zero-patch proposal, actual upstream options, declared bootstrap/target/test inputs,
license payloads and owner gates. Inspection must never invoke Make, source shell,
extract archives, execute recipes or fetch. Use ShellCheck and sh -n only for recipe
text. Initial extract/test phases fail explicitly because intake/native oracles are
not bound; no fake success or host execution of target binaries. No native build.

Positive checks: exact candidate identities against retained archive receipts;
package paths/files and miniconfig allowlist; recipe static/syntax checks; ordinary
repository gate. Negative controls: malformed shell must fail syntax inspection;
command-looking text must remain inert under syntax inspection. Test checks must
not execute candidate code to inspect metadata. Declared options remain a narrow
fixed selection; unsupported future choices have no executable implementation.

Record input/tool/command/log hashes and all failures. Update inventory/planning.
No source trust enrollment, owner acceptance, admission, installation, service,
sibling write, remote push or deployment. This work prepares the real handoff,
without inventing the still-missing SDK/reviewer/authorization records.
