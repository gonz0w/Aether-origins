# Inputs, builds and evidence

E-01. Inputs MUST be pinned before consumption. Record source and patch digests,
toolchain versions/options, dependencies, build/host/target identity and runtime
environment. Moving references are research leads, not reproducible pins. A
matching digest establishes byte identity, not signer authority, freshness,
compatibility or permission to execute.

E-02. Fetch, verify, build, test, stage and install MUST be explicit trust/network
boundaries. Verify consumed bytes before processing them. Builds and tests SHOULD
work offline after explicit dependency setup. Required confinement MUST fail
closed; a dry run or a no-network intention is not live sandbox evidence. Keep
plain-text specifications, inspectable records and small offline examples. No
particular implementation language or mandatory shared library follows from this.

E-03. Experiments MUST use private output/staging roots or disposable VM/disk
images, with explicit ownership and cleanup. Do not install to a real prefix or
modify host services merely to demonstrate a fixture. Unsafe path/type behavior,
source changes and output conflicts require negative cases before broadening
mutation. Historical evidence and generated outputs have different retention rules.

E-04. Claims MUST name the layer actually tested:

| Evidence | Establishes only within recorded scope | Does not establish by itself |
| --- | --- | --- |
| Research / adopted documentation | Direction, requirements and unresolved questions | Implemented behavior |
| Object generation / linking / ELF inspection | Particular build and structural properties | Execution or native loader enforcement |
| Deterministic model | Tested synthetic transitions and event schedules | Real process ownership, timing or transport authority |
| Host execution / Linux emulation | Behavior in that identified environment | Native Aether behavior or POSIX conformance |
| Aether VM execution | Tested target profile and negative boundaries | Physical hardware support or all race schedules |
| Physical target experiment | Recorded device/firmware/workload results | Broad hardware support or production security |

E-05. Integration acceptance MUST identify matching producer/consumer artifacts,
contract versions, exact commands, expected outcomes and retained results. A
companion's passing milestone or old receipt cannot substitute for consuming the
current artifact set. Record omissions, skips and unsupported features explicitly.
Documentation adoption is not implementation conformance.

E-06. Exercise relevant denial, malformed input, exhaustion, stale identity and
interruption cases. Test oracles MUST distinguish semantic rejection from missing
tools, boot failure or watchdog timeout. A missing runner or zero tests MUST NOT
look like a passing suite. Native ABI changes preserve exact smoke markers and
require target witnesses; documentation-only migration does not require rerunning
unrelated native workloads.

E-07. Security, performance, reproducibility and recovery claims MUST have direct
evidence for the claimed boundary. For performance record workload, host/target,
configuration, measurement method, repeated observations and resource limits.
Publish a baseline before choosing numerical budgets. Small binaries, a language
choice or upstream maturity do not prove security or speed. Do not conflate a
repeatable build procedure with identical artifact bytes.

E-08. Keep requirements, implementation status and evidence separately identifiable.
Preserve stable project work IDs and link unresolved follow-ons. The standards
catalog is a routing index, not a second project task/status system.
