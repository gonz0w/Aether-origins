# Homelab deployment preparation

Operator planning guide; commands for an actual deployment do not exist yet.
The maintainer will host on Proxmox and use Forgejo. No remote configuration,
firewall rule, DNS record, bucket, VM or Forgejo repository has been created.

## Proposed topology

- Forgejo: recipe history and reviews; no release root key in CI.
- Disposable intake/build guest: upstream access only for controlled fetching;
  isolated offline build phase with no publication credentials.
- Publisher: admitted inputs and scoped signing workflow; separate from builds.
- Read service: static metadata and immutable source objects; no recipe execution.
- Storage/backup: separate privileges and restore location, with offline root-key
  custody outside the application guests.

Role separation is required in the design; exact VM count is not selected.
Keep a local filesystem implementation as the first test backend. S3 can be
qualified later without changing the client object identity scheme.

## Operator inputs before deployment

Network exposure (LAN/VPN or public), Linux guest OS/version, Forgejo URL/namespace,
SSH/admin access method, source-serving URL/TLS, available CPU/RAM/disk, storage
backend/version and backup destination, retention needs, signing devices/custodians,
security contact and recovery owner. Never place credentials in this document.
These inputs do not block local schema/fixture work. Network exposure is undecided;
no automatic public exposure is authorized by the scaffold.

## Pilot acceptance

Record actual guest/hypervisor/storage versions, access policy, tool/dependency
identities and resource bounds. Prove read-only serving, upload isolation, restored
release verification, interrupted publication, exhausted storage, stale metadata
and client restart behavior. Retain evidence and remaining gaps. Select an initial
private pilot before considering public distribution unless the operator chooses
otherwise. A website remains optional and outside the pilot's critical path.
