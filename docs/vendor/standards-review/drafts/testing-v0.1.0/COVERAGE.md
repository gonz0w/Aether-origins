# Test families and coverage

## TC-01 — Inventory requirements and supported scope

Each project MUST map supported interfaces, critical invariants and user workflows
to stable test IDs, owner, family, execution layer, stage, oracle and evidence.
Inventory exclusions explicitly. Aether-dist MUST combine component inventories and
add assembled-image tests; adding green component reports is insufficient.
One test can cover several requirements when each assertion is identifiable.
Use separate applicability entries for unsupported features; do not manufacture
network, graphics, device, POSIX or update coverage before those features exist.
Correct unsupported-operation rejection may itself be a required test.

## TC-02 — Test families

| Family | Required when applicable |
| --- | --- |
| Unit/property | Algorithms, parser bounds, resource accounting and invariants; independently stated expected behavior |
| Contract/integration | Real producer/consumer revisions, framing, version mismatch, ordering and failure propagation |
| System/workflow | Boot through useful state, commands, services, package operations and complete user tasks on the candidate |
| Static/build | Compiler diagnostics, applicable static analysis, link/ABI/layout checks, clean builds and toolchain changes |
| Memory/undefined behavior | Host sanitizers for compatible components; explicit native strategy for unsupported runtimes, allocator/guard/invariant tests |
| Fuzz | Bounded untrusted-input parsers, archives, images, descriptors and protocols; retained corpus, seeds, crashes and minimization |
| Security | Granted and denied authority, stale handles/identities, isolation, path traversal, malformed trust metadata, secret/log handling and attack-surface review |
| Fault/recovery | Allocation/launch failures, storage full, I/O error, delayed/lost reply, interruption at commit boundaries and failed cleanup |
| Concurrency | Races, deadlocks, generation reuse, ordering, lost wakeups and SMP schedules; synchronized fixtures and saved traces |
| Stress/soak | Repeated launch/stop, install/remove or I/O under sustained load; bounded resource use, latency, correctness and cleanup |
| Compatibility | Declared POSIX edition/options, applications, old/new interfaces, configuration and supported upgrade paths |
| Performance | Boot/useful state, latency distributions, throughput, memory, resource bounds and responsiveness with workload/baseline identity |
| Hardware | Advertised CPU/device/firmware combinations and degraded/missing-device behavior; emulator results remain separate |
| Usability/accessibility | First-run, keyboard/terminal modes, encoding, paste, diagnostics, recovery tasks and representative-reader walkthroughs |
| Documentation/package | Executable examples, manuals, offline lookup, dependency closure, file modes/types, licenses and artifact integrity |

Not all techniques work on all native targets. A missing sanitizer port MUST be
reported and compensated through a reviewed native test strategy; host sanitizer
results do not establish kernel memory safety. Fuzzing and bounded schedule exploration
are not exhaustive proofs. Use real cryptographic verification for trust claims.
VM reset tests do not alone establish physical power-loss durability.

## TC-03 — Subsystem planning matrix

| Area | Minimum case families to plan |
| --- | --- |
| Kernel/loader/ABI | Valid/invalid images, range/permission checks, isolation, exhaustion, lifetime, concurrency, native positive and semantic negative witnesses |
| Process/FD/IPC/memory | Inheritance, close/exec/wait, EOF and partial I/O, stale identities, ownership/reclaim, denied mappings and race schedules |
| Filesystem/persistence | Path/type/mode boundaries, local edits, storage full, interrupted publication, recovery coherence and user-data preservation |
| Services | Readiness versus started, graph validation, timeouts/retries, lost observations, stop/reclaim, diagnostic pressure and repeated lifecycle |
| Packages/trust | Malformed archives/manifests, traversal/links, signature policy, stale/replayed metadata, dependency closure, transactions and recovery |
| Userland/POSIX | Supported call/utility semantics, shell pipelines/redirection/errors, locale/TTY behavior, upstream suites where applicable and honest adaptations |
| Distribution assembly | Exact image manifest, independent boot/workflows, install/update/recovery, offline content, target matrix and artifact provenance |
| Networking, when shipped | Framing, connection lifecycle, isolation/authentication, malformed packets, congestion/loss/timeouts and parser fuzzing |
| Drivers/graphics, when shipped | Device initialization/loss, DMA/authority bounds where applicable, display/input recovery and actual supported hardware |
| Documentation/contribution | Clean-checkout walkthrough, build/test instructions, command/manual agreement and accessibility |

## TC-04 — Release profiles

Define research, experimental and supported profiles with exact included features,
targets, known limits and required case inventory. Initial Aether remains experimental.
An experimental label permits a narrower advertised scope; it MUST NOT turn failed
critical invariants, invalid provenance or missing required tests into success.
Removing unsupported features requires explicit scope review and a new plan digest.
Do not remove a failing test solely to make an unchanged product claim pass.
