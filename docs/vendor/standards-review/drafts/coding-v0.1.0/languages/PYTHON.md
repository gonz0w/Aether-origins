# Python host-tooling profile

## CP-01 — Readable, bounded tooling

Declare supported interpreter versions and keep straightforward modules with clear
entry points. Follow PEP 8 with four-space indentation; the pilot uses a 79-column
source target. Use type hints where they clarify interfaces, not as runtime validation.
Validate untrusted types explicitly, including bool-versus-int distinctions where
numeric protocol fields require integers. Bound parsing, reads, recursion and retries.
Use context managers for owned resources and narrow exception handling; never catch
and discard every exception or rely on assert for untrusted-input validation.

## CP-02 — Process and file boundaries

Pass subprocess arguments as a sequence with shell=False. Keep executable selection,
working directory, environment, timeout, output bounds and exit handling explicit.
Do not interpolate untrusted input into Python or shell source. A timeout on a direct
child does not alone guarantee descendant cleanup; use an owned-process strategy when
needed. Use pathlib or equivalent carefully: normalization does not establish path
confinement or eliminate races. Use private temporary directories and preserve failure
information when cleanup also fails.

## CP-03 — Dependencies and checks

Prefer the standard library when it expresses the required behavior clearly; evaluate
additional packages through CD-01. Python examples here are development tools, not
prescribed target runtimes. Syntax, meaningful unit tests and declared-version execution
are required in the owning scope. A project MAY add a pinned formatter/type checker
with reviewed configuration; no Python formatter dependency is imposed by this pilot.
The [editor configuration](../configs/editorconfig) supplies common whitespace defaults.
Static typing, PEP 8 and syntax checks do not establish runtime security.
