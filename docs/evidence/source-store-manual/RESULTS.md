# Source-store manual evidence

SPDX-License-Identifier: BSD-2-Clause

Canonical source: docs/man/man1/source-store.1, host fixture 0.1.0. DM-01–04 and
DW-01–06 are applied without changing candidate status, release pins or runtime.
Attempt 01 retained its source and two mandoc section-order warnings; the manual
now uses conventional ordering with recovery/security under CAVEATS.

Validation results and exact inputs are recorded in numbered attempt directories.
Author inspection and host lookup do not constitute independent reader review or
packaged Aether acceptance. Those remain pending under OR-08. Earlier rc1 review
records remain historical evidence; this work closes the absent-manual gap only
for the existing host command, not all documentation/release requirements.

Attempt 02 passed lint, both terminal renders, HTML, host section/reference lookup,
the positive and negative examples, ShellCheck and the project gate. The attempt
failed because Apple's mandoc does not implement -V; its usage/error is retained.
Tool identity now uses its exact executable hash and the macOS build receipt,
with the unavailable upstream version stated explicitly. Narrow inspection also
found roff consuming shell continuation backslashes; these use mdoc literal escapes
now, and examples use a left offset with shorter setup lines.

Attempt 03 passed all selected checks. Author inspection covered the complete
80- and 60-column terminal output: section order, aligned synopsis, literal minus
signs, recovery text and copyable continuation lines. HTML markup inspection
confirmed semantic headings, escaped quotes/redirection, intact literal examples
and named section references. HTML man/sh references are readable labels without
URLs; host section lookup for both succeeds. No browser-layout or packaged-target
claim is made. The example compared all three exported bytes, rejected the wrong
identity with exit 2, checked absence of that object and reverified the original.
The ordinary project gate passed all 16 source-store tests and offline checks.

Final scope receipt records exact final dirty inputs and rechecks project links
and whitespace after this inspection note. Runtime, prior evidence, vendor bytes
and release pins are unchanged. The optional TUF suite is unaffected and was not
rerun. No dependency installation, real-prefix mutation or sibling edit occurred.
