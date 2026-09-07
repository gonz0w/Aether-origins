# Fictional documentation pilot

This pilot is implemented only by a host-side Python example in this standards
repository. `doc-sample.py` is not an Aether command, service API or product proposal.
It reads one bounded JSON configuration and prints its message. No Aether runtime,
sibling checkout or network is required. Python 3.9 or newer is development tooling.

The five documents exercise the proposed authoring approach:

1. [Tutorial](tutorial.md): run the sample successfully.
2. [Command manual](doc-sample.1): invocation, errors and effects.
3. [Configuration reference](configuration.md): exact accepted input.
4. [Recovery guide](recovery.md): diagnose invalid configuration.
5. [Architectural explanation](architecture.md): boundaries and a Mermaid sequence.

The configuration manual [doc-sample.conf.5](doc-sample.conf.5) is the canonical
configuration reference; the Markdown page routes to it without copying its rules.
The [source](doc-sample.py), [valid fixture](valid.json) and
[invalid fixture](invalid.json) support offline verification. The command accepts
any readable host file, so use these supplied fixtures for the pilot.

Run the checks from the repository root:

```sh
python3 drafts/documentation-v0.1.0/conformance/check.py
```

Manual rendering and a Mermaid preview have been checked; see
[validation results](../VALIDATION.md). Independent reader/authoring review and
release theme/font review remain pending. The inventory template is deliberately draft, even when example tests pass.
The template manual is not a completed page and is excluded from rendered pilot checks.
