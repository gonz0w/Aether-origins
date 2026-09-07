# Aether Distribution Profile 0.1.0

Status: proposed implementation baseline, 2026-09-05. User-authorized standards
work; no independent owner sign-off or runtime conformance is implied. This
version defines the initial distribution direction and testable acceptance gates.
MUST means required for a claim of this profile, not that it exists today.

| Contract | Scope |
| --- | --- |
| [Boot artifacts](BOOT.md) | Exact multi-module fixture transport; legacy handoff stays separate |
| [Native C](NATIVE-C.md) | Minimal source-rebuilt native C launch and ownership proposal |
| [POSIX scope](POSIX.md) | POSIX.1-2024 reference, staged compatibility matrix and shell witnesses |
| [Identity and recovery](IDENTITY.md) | Authentication, scoped authority, session and rescue boundaries |
| [Binary trust](TRUST.md) | Fail-closed eligibility, offline and key lifecycle requirements |
| [Services](SERVICES.md) | Inert descriptor experiment, policy and publication states |
| [Filesystem and base](LAYOUT.md) | Logical ownership and initial filesystem layout proposal |
| [Persistence](PERSISTENCE.md) | Durable completion, replacement, retention and reconciliation |
| [Performance](PERFORMANCE.md) | Repeatable workloads, measurements and evidence-derived budgets |
| [Contribution and release](RELEASE.md) | Experimental support, review, reporting and publication gates |
| [TTY comfort](TTY.md) | Hearth-compatible interaction, paste, Unicode and terminal restoration |
| [Observability](OBSERVABILITY.md) | Bounded events, correlation, privacy and diagnostic loss |
| [Sources and decisions](SOURCES.md) | External references, local basis and unresolved owner decisions |

Run `python3 conformance/check.py` for offline reference validation and integrity.
Examples are synthetic policy/format fixtures, not a service manager, security
enforcer or kernel ABI. Existing Experience and Foundations releases remain
unchanged. Consumer adoption adds a separate distribution pin, never substitutes
this draft for a native protocol or a production readiness claim.
