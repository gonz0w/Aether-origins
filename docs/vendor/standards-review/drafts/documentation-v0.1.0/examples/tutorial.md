# Run the documentation sample

Type: tutorial. Status: fictional pilot v0.1.0. Audience: a new contributor with
basic shell knowledge. Goal: observe a successful configuration read.

## Prerequisites

Use Python 3.9 or newer on the host. Start in the Aether-standards repository root.
No administrator privileges or Aether image are needed. Commands below use literal
paths; there are no placeholders. This exercise does not modify files.

## Procedure

1. Read the sample's help:

   ```sh
   python3 drafts/documentation-v0.1.0/examples/doc-sample.py --help
   ```

   The output describes the required configuration path. The command exits with 0.

2. Run the supplied configuration:

   ```sh
   python3 drafts/documentation-v0.1.0/examples/doc-sample.py drafts/documentation-v0.1.0/examples/valid.json
   ```

   Expected standard output is the following line, followed by a newline:

   ```text
   Hello from the documentation pilot.
   ```

   The command exits with 0. This proves that the sample accepted and printed this
   fixture; it does not demonstrate any Aether service or package behavior.

## Troubleshooting and cleanup

If Python cannot open the script, check the working directory. If the sample reports
invalid configuration, use the [recovery guide](recovery.md). No cleanup is needed.
See the [manual](doc-sample.1) for invocation and the [explanation](architecture.md)
for how the sample works.
