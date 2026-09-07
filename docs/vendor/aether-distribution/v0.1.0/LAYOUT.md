# Filesystem, configuration and base-image profile

FS-01. Propose a read-only vendor base with separately writable runtime and data.
Logical roles apply even before native pathname services exist. No path grants
authority. Directory traversal remains relative to delegated namespaces, with
explicit symlink/device and ownership handling at privileged boundaries.

| Path proposal | Owner / semantics |
| --- | --- |
| /usr/bin, /usr/lib | Package-owned programs/libraries, immutable within selected generation |
| /usr/share | Package-owned architecture-independent data and default themes |
| /usr/lib/sys-init | Vendor service descriptors; no local enablement state |
| /etc | Administrator configuration/overrides; preserve edits and disable intent |
| /run | Boot/instance-scoped volatile state, endpoints and bounded scratch |
| /var/lib | Service-owned durable state with writer/recovery contracts |
| /var/log | Optional persistent diagnostics with bounded retention |
| /var/cache | Disposable, never authoritative or required for rescue |
| /home | User data, outside ordinary system rollback |
| /tmp | Bounded temporary storage with explicit per-principal access/cleanup policy |

FS-02. Early boot/recovery executables, trust inputs and minimal configuration
MUST be available in a verified boot bundle before the resources they repair.
Do not require mounting /usr to start the service that mounts /usr. Missing /var
may permit declared volatile operation, but durable writes fail/defer honestly.
The first fixture may use a boot bundle plus RAM scratch without claiming this
whole filesystem exists.

FS-03. A base manifest binds all paths, ordinary modes, types, content digests,
package ownership, target profile and dependency closure. Missing mode/link/type
support is an explicit incompatibility, not inferred from hashes. First staging
may reject links/special files; do not invent executable bits or uid ownership.
Loader paths are consumer-validated, never expanded as shell/make input.

FS-04. Vendor update never overwrites local intent implicitly. Compare old vendor,
local and proposed values, with absent and uninspectable distinct. Conflicts block
or require an explicit reviewed merge operation. Preserve deleted local files and
unowned additions. Changing layout needs versioned migration and retained evidence.

Acceptance: immutable vendor base, missing early prerequisite, bounded/full scratch,
read-only /var, path escape/link, ownership/mode conflict, local edit/delete and
failed migration. Exact native VFS semantics and default persistent engine remain
separate; choosing this layout proposal does not establish an OpenZFS port.
