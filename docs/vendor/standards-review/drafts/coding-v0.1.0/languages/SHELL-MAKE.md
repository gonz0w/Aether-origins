# POSIX shell and make profile

## CS-01 — Declared portability and data

Use POSIX sh for portable scripts unless a different shell is explicitly required.
Quote expansions unless intentional splitting/globbing is both necessary and bounded.
Preserve argument boundaries with "$@". Use fixed printf formats. Do not eval untrusted
data, build shell source by concatenating arguments or parse filenames from ls output.
If a text format cannot represent newline/NUL or other names, define and enforce that
boundary; do not claim arbitrary-path support. Never assume -- is supported by every
utility; use its documented option-termination/path handling.

## CS-02 — Status and resources

Check important command statuses explicitly. set -e is not a complete error policy;
pipeline behavior depends on the declared shell. Do not require pipefail for a generic
POSIX profile without verifying the selected edition and implementations. Use owned
private temporary roots and traps that preserve original failures. Document host-specific
secure temporary-file tools. No predictable shared temporary path, broad kill/remove
operation or real-prefix write belongs in a fixture. Avoid pathname check/use races
where authority matters; use a suitable narrow compiled helper when shell cannot
safely express a required atomic operation.

## CS-03 — Make and validation

Declare make implementation/features and shell dialect. Preserve recipe tabs and
escape separately for make expansion and shell interpretation. Make phases and their
network/trust boundaries explicit; builds must not install or fetch as a hidden side
effect. Avoid hidden parse-time shell execution for mutation. Use ShellCheck in sh mode,
syntax checks and execution on each advertised shell/make implementation. GNU-only
features require a declared boundary. A passing host /bin/sh test is not broad POSIX
or BSD make conformance. The [argument example](../examples/arguments.sh) has no
mutation and illustrates quoting only.
