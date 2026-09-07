# Local coverage completion results

SPDX-License-Identifier: BSD-2-Clause

This record supplements the rc1 review and manual evidence without changing their
historical conclusions. Commands, input/tool identities and raw results are retained
per attempt. Scope: test inventory, bounded host exploration, available host matrix
and dependency identity review. Independent acceptance remains pending.

Attempt 01 passed 30 requirement/gap dispositions covering all 57 discovered tests:
16 source-store, 38 optional TUF and 3 new extended cases. The checker rejected
missing mappings, duplicate mappings and missing local references. It parses test
sources without importing optional dependencies. The standard project gate now
invokes this inventory check; it still does not install or require TUF.

Extended execution took about 3.3 seconds on this host: 32 seeded payload round trips,
17 fixed malformed/over-limit identity cases and 48 cooperating writers in 12 rounds.
These are workload observations, not a release latency threshold or sustained soak.
All four matrix selections passed 16 store cases each: Python 3.14.7 with /bin/sh,
/bin/dash and /bin/bash invoked as sh, plus Python 3.13.15 with /bin/sh. The shim
selects both CLI interpreter and shell; direct test subprocesses use that interpreter.
Python 3.9.6 is below the intended floor and was not tested. Python 3.10–3.12 and
Linux/native witnesses remain unavailable. No interpreter or system configuration
was changed. No host result establishes native or pkg-mgr consumer acceptance.

All 38 TUF cases passed and the deliberately unprovisioned interpreter (-S) returned
TUF-FIXTURE-UNAVAILABLE with exit 1. It is a passing missing-tool *control*, not a
successful verifier run. The lost-history/exhaustion characterization gaps remain.
The [dependency follow-up](DEPENDENCIES.md) records local identity checks, current
public-channel observations and unresolved publisher/source-closure gates.

Next actionable gates require Aether-standards/pkg-mgr source and recovery agreement,
userland's authenticated selected source closure, actual pilot resources/storage,
missing target/tool provisioning, and real independent review/security contact.
Finite host coverage still has explicit untested branches in the inventory; expanding
it does not unblock those owner-controlled milestones. No full-release completeness,
exception, independent review, scheduler activation or publication is claimed.

Attempt 02 is the final qualification run after integrating the inventory gate and
requiring explicit extended/TUF discovery counts. All selected checks pass, including
four matrix runs. Final scope verification retains the exact resulting input hashes;
original tools/source_store.py, tools/source-store.sh, existing store/TUF tests,
release locks, vendor and all earlier committed evidence remain byte-identical to
the starting commit. Only the new test/coverage surfaces and their documentation
change. No manual rendering rerun is needed because the canonical manual is unchanged.
