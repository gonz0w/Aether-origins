# ADP-07 candidate review validation plan

Review only: no behavior, dependency, pin, native interface or post-R1 feature change.
Validate the complete captured candidate before executing its copied reference
checks in a private temporary tree. Never run sibling tools against their original
checkout. Record candidate/archive/manifest/source identities and the separate current
ADOPTION handoff. Candidate check success is kit integrity/reference evidence only.

Run origins `sh tests/check.sh`, the optional provisioned TUF suite to confirm the
current coverage being cited, and non-mutating Python/shell syntax checks. Verify
all current pin/vendor bytes against the starting Git tree. Validate clause inventory
completeness and referenced local implementation/test/evidence paths. Retain commands,
tool identities, stdout/stderr, failures and exact dirty input hashes. No unrelated
kernel workload or post-R1 implementation is selected. Review staged content, run
installed commit guards and commit only this review and its navigation/tracking edits.
