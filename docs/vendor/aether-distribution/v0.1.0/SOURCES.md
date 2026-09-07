# Sources, decisions and limits

Reviewed 2026-09-05. Local basis: Foundations v0.1.0 source snapshots; current
Aether scripts/image.py, scripts/lifecycle.py and COMPANION-PROJECTS; pkg-mgr
mk/aether-boot.sh and tests/aether-boot.sh; userland host-static-c-v0/native handoff;
sys-init R-01–R-18 and PS-01–PS-11 research. Those exact native formats remain
implementation-owned. This is a proposed distribution profile, not owner sign-off.

External primary references consulted:

- [POSIX.1-2024 Shell Command Language](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html): reference for shell/pipeline/job-control requirements; no conformance claim.
- [TUF specification 1.0.26](https://theupdateframework.github.io/specification/v1.0.26/): prior art for trusted metadata versions, expiry and rollback/freeze defenses; no TUF implementation claim.
- [Reproducible Builds quickstart](https://reproducible-builds.org/docs/getting-started/): compare repeated build outputs; repeatable commands alone are insufficient.

The service JSON grammar and numerical experiment bounds are new proposed design
choices for offline fixtures. Native operation numbers, production POSIX service
topology, cryptographic implementation, filesystem engine, release license and
real security contact are deliberately not fabricated. The user can choose
license direction; implementation owners must review the concrete ABI/policy
before native adoption. Examples do not implement authentication or cryptography.
