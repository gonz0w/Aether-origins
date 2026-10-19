# Synthetic recipe phase controls

2026-10-19. SPDX-License-Identifier: BSD-2-Clause.

Requirement: exercise the maintained dash/Toybox phase drafts' own argument,
environment, payload and failure behavior before owner integration. No source
archive is extracted and no upstream configure, generator, compiler, Make, Bash
build script or target executable is invoked. Separate these synthetic execution
tests from metadata inspection (which remains sh -n/ShellCheck only).

Use private fixtures with a recording tool in place of compiler/configure/build
commands, synthetic non-executable payload/notices, a minimal explicit environment
and a child-owned process group with a ten-second deadline. Success roots may be
removed by their owner; unexpected failure/timeout roots and logs must be retained.
Missing tools fail; no dependency install, sibling execution, service or real-prefix
write. Inherited parent secrets and command environment are not fixture inputs.

Positive oracles: preserve exact argv/environment with spaces and command-looking
data; correct docs install target selection and notices; selected Toybox command
wiring, explicit prefix clearing/parallel bounds/unstripped intent; private regular
payload stage with exact bytes/mode and no automatic links. Negative oracles:
extract/test stay blocked with no effects; bad phase/arity/work/stage/docs/parallel
inputs reject before tool effects; missing bindings reject; tool exit37 stays a
failure and later stage steps do not run. Retain synthetic partial state on failure.
No passing recorder result may be called a native package build or source eligibility.

Add affected host tests to the ordinary gate and coverage inventory, update local
contract/recipe status language and current planning. Run affected tests and ordinary
sh tests/check.sh, syntax/lint and git diff --check. Record exact dirty inputs, tool
identities, logs/failures and untouched historical/vendor/pin/source identities.
Do not change consumer formats or remove native/trust/extraction gates to pass tests.

Oracle control: run the bad-docs test against an isolated copy with only the docs
validation guard removed. It must fail its status/effect oracle; the maintained
recipe stays unchanged and the intentionally failing control is recorded separately.
