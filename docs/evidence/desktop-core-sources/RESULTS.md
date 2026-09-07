# Core source research results and validation

2026-09-07. SPDX-License-Identifier: BSD-2-Clause.

The [dossiers](../../research/DESKTOP-CORE-SOURCES.md) record observed release anchors,
actual upstream feature controls, source/authentication gaps and five sampled patch
dispositions. Findings are author research, not owner/independent acceptance.
No package archives/builds, applied patches, native witnesses, pin updates or sibling
writes occurred. Existing 58-candidate metadata remains unchanged.

The [reference index](references.json) and each retrieval directory's receipts record
URLs, times, HTTP status, compressed/decoded hashes and failed requests. Attempt 01
failed DNS in the sandbox for all eight public metadata requests. Authorized network
retry succeeded in attempt 02. Attempt 04's guessed Gentoo LICENSE URL returned 404;
attempt 05 retrieved the actual GPL-2 text. These are retrieval outcomes, not package
build failures. An early one-off text-display command had an unmatched parenthesis
and returned SyntaxError/exit 1; it was corrected and rerun, with no file effects.
The exact retrieval helper is retained as inert [fetch-script.txt](fetch-script.txt).
No archive URLs in the release listings were fetched.

Attempt 06 retained Mozilla's complete license reference and supplemental build
text. API/service values in two donor texts were explicitly redacted as described
in [THIRD-PARTY](THIRD-PARTY.md); hashes distinguish original and derived responses.
All other retained compressed payloads decode to exact fetched bytes.

Actual validation command outcomes/tool identities are in
[validation-01/validation.json](validation-01/validation.json), binding
[dirty input identities](validation-01/inputs.json). The evidence output directory
is excluded from its own inputs. Logs and their hashes are listed in the receipt.
Checks cover compressed/decoded reference integrity, existing story/source mapping,
protected historical files, ordinary repository checks, matrix freshness and
whitespace. Expected injected disk-full diagnostics in source-store negative tests
do not describe candidate package failures. Native tests: **NOT RUN**.

D02/D03/D04 remain partial. Next local work is selected dependency-source expansion
and a concrete inert feature-contract handoff. All candidate builds still wait for
accepted NVIDIA evidence and remaining source/native-owner gates.
