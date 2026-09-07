# Inert service descriptors and publication

SV-01. The first shared format experiment is bounded UTF-8 JSON data, maximum
64 KiB, with duplicate keys rejected at every object, unknown keys rejected,
no code evaluation and no shell string command. This is an offline candidate
format, not a required sys-init implementation language or an existing CLI.
The package record format remains unchanged; descriptor is an ordinary bound file.

SV-02. A descriptor has exactly schema (`aether-service-experiment-v1`), id,
package, executable_sha256, target, argv, environment, kind, requires, after,
readiness, restart and authority_requests. IDs/package/target use 1–64 ASCII
letters/digits plus `._-`, starting alphanumeric. Digest is lowercase SHA-256.
argv has 1–16 strings, each at most 4096 UTF-8 bytes, no NUL; no interpolation.
Environment is at most 16 key/value entries, shell-style ASCII identifier keys,
values at most 4096 bytes, no NUL. Total serialized descriptor stays bounded.
kind is long-running or oneshot. requires maps service IDs to started,
notified-ready or completed; after is unique service IDs. Each edge list is at
most 64, graph at most 64 services, with distinct service IDs and no self edges.

SV-03. readiness is started/notified-ready for long-running, completed for oneshot.
restart is never or on-failure, with finite retry count 0–16 and delay_ms 0–60000;
never requires zero retries; oneshot requires never. These are fixture bounds,
not production policy defaults. authority_requests is at most 16 unique symbolic
IDs resolved separately; strings never confer capabilities. Reject missing graph
providers, cycles in combined ordering edges and incompatible required evidence.
Actual notified-ready transport support is a later target/policy validation stage.

SV-04. Vendor descriptor, local override, enablement and selected/running generations
remain separate. Explicit administrator disable beats presets. Enable/disable
changes future automatic activation only; explicit start of a disabled service
requires its own policy decision, and a separate mask may prohibit all activation.
This first experiment does not implement mask or override syntax. Unknown override
semantics block selection rather than silently merge.

SV-05. Prepare binds candidate/old descriptor and package digests, graph, target,
policy and operation identity. Revalidate before selection; changed inputs reject.
Publication reports prepared, package-published, selected, action-pending,
action-unknown, complete or failed with actual instance/cleanup state. Lost reply
requires observation/reconciliation, not blind retry. No automatic start from
installation, no arbitrary hooks, and no rollback claim for external effects.

Acceptance: inert shell-shaped argv, duplicate/unknown keys, conflicting ownership,
unknown version, missing/cyclic/incompatible dependencies, stale plan, preserved
disable and ambiguous action result. Reference parser only establishes bounded
syntax/graph rules; sys-init BG-035–037/050 own runtime implementation decisions.
