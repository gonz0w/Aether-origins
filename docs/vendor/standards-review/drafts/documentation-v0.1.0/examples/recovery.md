# Diagnose an invalid sample configuration

Type: how-to. Status: fictional pilot v0.1.0. Audience: a contributor who can run
the sample. Goal: identify invalid input and return to a known valid fixture.

## Prerequisites

Use Python 3.9 or newer and start in the Aether-standards repository root.
No administrator privileges are required. The supplied fixtures are disposable
examples, and this procedure does not edit them.

## Procedure

1. Reproduce an invalid-input failure:

   ```sh
   python3 drafts/documentation-v0.1.0/examples/doc-sample.py drafts/documentation-v0.1.0/examples/invalid.json
   ```

   Expected standard error:

   ```text
   FAILED: invalid configuration; see doc-sample.conf(5).
   ```

   The command exits with 1 and writes nothing to standard output. The fixture
   contains an empty message. The sample has not written any files.

2. Compare your input with the [configuration contract](doc-sample.conf.5).
   Check the encoding, size and exact message requirements. An unreadable file
   produces a different diagnostic; check its path and your read permission.

3. Confirm the sample still works with the supplied valid fixture:

   ```sh
   python3 drafts/documentation-v0.1.0/examples/doc-sample.py drafts/documentation-v0.1.0/examples/valid.json
   ```

   Expected output is `Hello from the documentation pilot.` followed by a newline,
   with exit status 0. No cleanup is needed. This check does not repair other input.
