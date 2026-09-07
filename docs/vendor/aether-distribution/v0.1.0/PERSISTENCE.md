# Durable completion, updates and recovery

DS-01. Distinguish accepted write, completed transfer, durable commit and unknown
outcome. A storage profile MUST specify write ordering, flush/barrier behavior,
atomic-unit bounds, error reporting and assumptions about controller/device caches.
Do not claim durable commit from rename, process success or a driver acknowledgment
without the required lower-layer guarantees.

DS-02. One authoritative writer owns each mutable volume/state scope. Versioned
transaction intent binds old/new artifact and metadata identities, policy inputs,
operation and recovery obligations. Prepare is read-only with respect to accepted
state; apply revalidates. Normal readers detect pending/inconsistent state and
cannot report success from a mixed package payload/record generation.

DS-03. Record recoverable boundaries before publishing effects. Recovery verifies
actual bytes and authoritative state rather than trusting an unbound phase counter.
Unknown evidence is preserved and blocks automatic replay. Repeated completion
is idempotent only within its declared retained identity/precondition window.
Power loss, process termination and service death are separate failure classes.

DS-04. Retain the previous coherent system generation and all artifacts required
by still-running instances until explicit reachability/quiescence confirms release.
User data and irreversible application migrations are outside ordinary system
rollback. Switching boot selection, package records and service selection requires
an explicit coordinator; filesystem snapshots alone do not supply that transaction.
No automatic pruning or real-prefix mutation is introduced by this profile.

DS-05. Restart/replacement invalidates old handles and accounts for outstanding I/O
before a new owner touches the same storage. A timed-out request may have executed;
retry requires operation semantics/reconciliation. Device DMA quiescence requires
mechanism-specific evidence before backing reuse.

Acceptance: disposable images only; inject full storage and interruption at each
publication/flush boundary, then verify exact old/new data and pending state.
Test mismatched records, uncertain completion, retained running dependencies and
failed reclaim. Existing pkg-mgr process-kill results stay valid only for their
single-writer private-root scope; no power-loss claim follows from this document.
