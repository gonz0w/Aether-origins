# Coordinated standards candidate rc1

Status: assembled review candidate, not a published release or consumer pin.
This kit preserves approved files and existing immutable dependencies together in
one offline directory tree. It is intentionally a coordinated review kit: four
separate independent release archives have not been approved or registered.

- [Documentation entry point](content/DOCUMENTATION.md)
- [Testing entry point](content/TESTING.md)
- [Coding entry point](content/CODING.md)
- [Complete Distribution composition](content/DISTRIBUTION.md)
- [Migration and owner review](content/MIGRATION.md)

The archive and its external metadata are bundle.tar.gz and ARTIFACT.json in this
directory after assembly. ARTIFACT identifies the archive digest, internal manifest
digest and exact source-file identities. These are candidate identities only.
The archive carries LICENSE, notices/policy, all approved drafts, original release
inventories, provenance, templates and offline reference checkers. External/sibling
research links remain optional historical navigation, never build inputs.

Build a candidate with `python3 tools/build-candidate.py`. It refuses to overwrite
an existing candidate archive. Verify it with `python3 tools/check-candidate.py`.
Verification checks the archive and full inventory before executing any copied
reference checker in an isolated temporary tree with no sibling checkout.

The original draft entry points retain their historical status wording. The four
candidate entry points explain composition without rewriting those approved bytes.
Source inventories describe the captured working bytes, not merely a Git HEAD.
Final publication needs the outstanding review and acceptance decisions; successful
assembly or host checks cannot supply those decisions.
