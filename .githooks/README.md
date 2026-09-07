# Aether Git workflow v0.1.0 tooling

Canonical policy: Aether-standards/docs/GIT-WORKFLOW.md (unreleased proposal).
These copied tools are host development helpers, not an OS runtime dependency.
They run offline without sibling checkouts and require Git and Python 3.

After reviewing the code, run from the repository root:

```sh
python3 .githooks/setup.py
```

Setup preserves configured identity and signing preferences; it creates no remote.
New clones must explicitly install hooks. Compare copies against SHA256SUMS
before adopting changed tooling. Hooks themselves remain reviewable trusted code.

Before each commit, review the staged diff. Use a subject such as
`fix(parser): reject truncated input`, at most 72 characters; separate any body
with a blank line and record meaningful validation and limitations. The hooks
inspect staged files and whitespace and check message shape; they do not stage,
reformat, fetch or run the target system. They are bypassable and detect only
selected credential markers, not all possible secrets. A documented one-command
bypass requires review; do not permanently disable hooks for a false positive.

Run the repository's CONTRIBUTING/quality commands and selected runtime tests
before integration. Git success is not test evidence. Jujutsu does not necessarily
invoke Git hooks: validate the actual exported tree/message, not an unrelated Git
index. Preserve existing JJ metadata and reconcile external Git commits normally.

Retained evidence manifests, where present, inventory locally excluded payloads;
they are not backups. Preserve those files until durable artifact storage exists.
No origin, forge protection, signing-key provisioning or remote CI is configured
by these tools. Use explicit upstream selection once the owner supplies a remote.
