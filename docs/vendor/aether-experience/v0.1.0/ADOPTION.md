# Adoption and conformance

Canonical owner: Aether-standards/experience/v0.1.0. Release files are immutable after pinning; subsequent edits require a new version. SHA256SUMS hashes all release files except itself. Each consumer stores docs/vendor/aether-experience/v0.1.0 plus docs/experience.lock pinning version, source and the SHA256SUMS digest. Do not fetch during builds or consult an unpinned sibling tree automatically.

Ownership: Aether implements bounded kernel/boot diagnostics and its display-service presentation; sys-init owns service lifecycle messages/readiness distinctions; pkg-mgr owns package commands/transaction outcomes; Aether-userland owns first-party user tools, theme packaging and provisional upstream integration. Third-party CLIs retain their interfaces. Use supported upstream themes instead of maintaining cosmetic forks.

New first-party user-facing work follows the baseline. Existing implementations migrate in scoped changes with regression tests. Documentation adoption is not renderer conformance. Record exceptions in docs/EXPERIENCE.md with scope/reason and revisit trigger. Shared standards never override domain safety or native authority contracts.

Release check: python3 conformance/check.py (Python is development-only, no runtime requirement). It verifies release hashes and full RGB contrast. Implementation acceptance additionally requires: plain/no-color output, light/dark and 80/40-column presentation, non-TTY/TERM=dumb/NO_COLOR/CI behavior, flag conflicts, stdout/stderr separation, unchanged machine bytes/exit contracts, unsafe-control escaping, long paths, cancellation recovery text, no terminal residue, keyboard access for monitors, and exact boot markers for kernel changes. The release checker cannot prove these implementation properties.

Future versions require review from affected project owners, explicit pin updates and new screenshots/transcripts/tests where behavior changes. Each project may lag on its pinned release; network-independent builds take priority over automatic synchronization.
