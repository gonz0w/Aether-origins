# Identity, administrative authority and recovery

ID-01. Distinguish a developer-only QEMU console from authenticated operation.
The former MUST be labelled and MUST NOT be distributed as a secure login path.
A username/UID identifies a compatibility view; authentication establishes a
principal, while explicit policy delegates bounded native rights. UID 0 alone
MUST NOT create global authority.

ID-02. Login MUST bind an authenticated principal, policy revision, session ID,
initial namespace and explicit grants. Default grant inheritance is deny unless
declared by the launch profile. Credential changes cannot retain undeclared
privileged grants. Exec, child creation and descriptor transfer each need an
inheritance rule and denial tests. Session teardown inventories actual children,
FDs and grants and retains unknown cleanup rather than losing ownership.

ID-03. Authentication policy MUST specify verifier storage/access, secure input,
rate limits, enumeration behavior, secret erasure limits and recovery enrollment.
Do not select custom cryptography or placeholder password verification. External
identity/password algorithms and constants need a reviewed implementation profile.
Missing trustworthy entropy, clock where required, or verifier fails closed for
that authentication mode; boot diagnostics remain available without granting a shell.

ID-04. Administrative actions use explicit scoped delegation and recorded target/
operation. Read-status and mutate authority are separate. Recovery requires its
own verified early payload and authentication/delegation path independent of the
failed normal service. Possession of a console or recovery media is not silently
sufficient authorization. Offline recovery policy must explicitly state its trust
assumptions and cannot silently bypass encrypted-data or capability boundaries.

ID-05. Repeated failed login is bounded; logs omit credentials and usable grants.
Audit records bind authenticated identity from trusted context, not client text.
Test invalid principal/secret, replay, missing grants, stale session, failed logout
cleanup and unavailable verifier/storage. A rescue prompt without these witnesses
remains a developer feature, not acceptance of this profile.

Owners: userland login/session UX, sys-init startup/recovery, Aether enforcement.
Authentication backend, enrollment and actual reporting contact remain open
implementation/product decisions. No native authentication code exists here.
