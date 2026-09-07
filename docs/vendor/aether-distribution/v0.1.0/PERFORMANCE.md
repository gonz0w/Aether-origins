# Resource and performance evidence

PF-01. Every measurement identifies source/artifact digests, profile, command,
compiler/options, host CPU/OS, target/emulator/firmware and environment. Specify
warm/cold state and whether setup/build time is included. Emulator and physical
hardware results are separate populations. Never infer native latency from a
Python model or compare its RSS directly with a freestanding client image.

| Workload | Record |
| --- | --- |
| Boot to useful state | Time from VM start/boot entry to exact declared ready witness; missing witness fails |
| C/shell launch | Repeated known startup/exit, p50/p95 and maximum, failure count |
| IPC | Fixed payload/queue/core count, throughput, latency and full-queue behavior |
| Package operations | Fixed payload/file counts, verify/stage/import/replacement times; retain integrity outcomes |
| Supervision | Fault-to-observation and stop/reclaim/replacement latency, retries and leaked resources |
| Storage | Fixed sizes/access pattern, cache/flush policy, latency and full/error outcomes |
| UI/diagnostics | Bounded update rate and queue, CPU cost, loss under slow sink; lifecycle progress retained |

PF-02. Use at least 10 measured repetitions for initial comparative reports after
explicit warmups; report all samples, median, nearest-rank p95, max and failures.
For expensive boot experiments fewer samples are exploratory and labelled so.
Use monotonic measurement, record timeout as failure/censored observation, never
as a fast success or discard it silently. Measure memory with named method/units.

PF-03. Establish baseline before enforcing numerical product budgets. A regression
policy names workload, platform, absolute/relative threshold, noise allowance and
reviewed baseline. No arbitrary global boot/RSS promise is adopted now. Resource
exhaustion must be bounded and correctness/security tests cannot be bypassed to
meet a speed target. Record capacity limits alongside performance.

Acceptance: saved machine-readable sample set, deterministic summary, repeatable
command, explicit skips and a negative control that exceeds a declared test budget.
First-party release claims require target workloads; standards fixture timing is
only development-tool evidence. No daemon or benchmark framework is required.
