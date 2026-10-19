# Synthetic recipe boundary controls

2026-10-19. SPDX-License-Identifier: BSD-2-Clause.

The maintained [test module](../../../tests/test_package_drafts.py) now exercises
first-party dash/Toybox phase drafts in private host fixtures. Thirteen tests are
included in the ordinary gate and the existing coverage inventory. This is a
separate intentional execution test; metadata inspection remains sh -n/ShellCheck
only. No upstream configure/build script, compiler, generator, Make implementation
or target binary was invoked. Recording tools cannot qualify a real package.

## Demonstrated scope

- Blocked extract/target-test exits, unknown phase/arity, relative/root work path,
  root/stage mismatch, bad docs and invalid parallel requests reject before tool or
  stage effects. No missing-variable result is mistaken for native semantic denial.
- Literal argument/environment values survive spaces and command-looking content
  at the first-party recipe call boundary. Target and generator roles remain distinct;
  Toybox clears an inherited CROSS_COMPILE prefix and selects explicit config,
  parallel bounds and unstripped intent. This does not prove arbitrary untrusted
  compiler flags are safe when later interpreted by upstream build machinery.
- Synthetic dash staging requests install-exec with an explicit private DESTDIR;
  its default docs choice also requests install-data. Docs-off still copies both
  notice files. Synthetic Toybox staging copies exact binary bytes with mode 0555,
  both notices, and no automatic links or extra command paths.
- A recording tool's exit 37 remains failure. A partial synthetic install file and
  unrelated sentinel survive, and no later manual/license step runs after failure.
  No atomic stage rollback or hostile same-UID/path isolation is claimed.

[Mutation control](mutation-control.json) removes only the docs validation guard in
an isolated draft copy, then runs the maintained invalid-docs test. The test fails
on actual 0 versus expected 64; no harness/tool error occurs. The raw failure log and
mutant source are retained along with its private root. This is an expected rejected
mutant, not a failing maintained recipe or an upstream/native package failure.
Maintained recipes pass; their functional bodies are unchanged in this increment.

Each fixture uses an explicit minimal environment, private work/material/stage paths
(including spaces), synthetic data and a recording Python executable. No inherited
secret/config environment is logged. Success roots are removed; unexpected failure
roots retain command/environment/output files. Children own separate process groups
and have ten-second deadlines. No timeout/interruption or hostile-child containment
qualification is claimed from the ordinary fast recorder cases.

## Validation and owner context

[validation.json](validation.json) records affected/ordinary suites, tool identities,
logs and exact statuses. [inputs.json](inputs.json) binds dirty source/evidence inputs.
Historical committed evidence/vendor/source pins and unchanged runtime bytes were
compared with starting HEAD. No dependency installation, sibling execution/write,
source extraction, service activation or live-prefix mutation was performed.

[Owner observations](owner-inputs.json) identify the current read-only contracts:
pkg-mgr's closure profile remains a synthetic inspection boundary; userland has
bounded SDK/lab work with pending promotion. These do not supply new Origins source
trust, extraction, native SDK/test or consumer approval. No message or acceptance
was fabricated and no released standard/profile changed.

## Simplicity assessment

1. **Simpler alternative:** use stdlib unittest and one small recording executable
   inside owned fixtures to test the existing two recipe bodies directly.
2. **Why choose it:** static syntax cannot expose argument loss, an omitted guard,
   unexpected payload/link writes or continuation after a failed step. Controlled
   execution can test those current requirements without a compiler, network, new
   build engine, generic mocking framework or target runner.
3. **Complexity removed:** none from runtime. The recipes need no new execution
   switch, test bypass or shared helper. Tests do not duplicate a build engine;
   only first-party wiring and private payload operations are exercised.

Origins maintains source definitions; pkg-mgr still owns trusted execution,
materialization/state and consumer policy; userland owns exact native profile and
provider qualification. Partial effects stay owned by the caller. Real source trust,
upstream outputs, effective configuration/library audits, native behavior, review
and admission remain the existing OR-04 gates. Next use the concrete package tree
and these controls for the affected-owner handoff; do not equate host controls with
permission to run the real package build.
