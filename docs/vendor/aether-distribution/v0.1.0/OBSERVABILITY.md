# Bounded observability

OB-01. A logical event includes schema version, component, stable reason ID,
severity, trusted operation/instance identity when available, sequence, time
basis and message. The initial vocabulary separates accepted, completed, failed,
blocked, cancelled, unknown and cleanup-incomplete. These concepts do not replace
existing kernel markers, sys-init state enums or package machine record formats.

OB-02. Correlation IDs connect one operation across producer, transport and
consumer; they are not authority or proof of authenticity. Trusted identity comes
from the enforcing/observing context. Untrusted service text is a separate escaped
field. Never emit credentials, usable capability values or secret environment data
by default. Inspection and mutation authority remain separate.

OB-03. Each sink/queue has a documented byte/event bound and overflow behavior.
Optional subscriber loss cannot block lifecycle progress; report loss counters
and sequence gaps. Monotonic ordering is scoped to its clock/owner; wall-clock
absence is explicit and events from separate cores are not globally ordered by
assumption. Default durable-log claims require the persistence contract.

OB-04. Keep a bounded emergency path available when display/logging services fail.
Normal display uses scoped user services; emergency diagnostics must not become an
unrestricted rendering or authority bypass. Rate limits preserve actionable
failure identity and counts without unbounded memory or recursive logging.

Acceptance: trace one real operation across components with missing/out-of-order
observations, forged identity text, slow subscriber, overflow, unavailable wall
clock and sink failure during cleanup. Synthetic fixtures only test presentation/
state rules. DTrace compatibility, network protocols, compositor and hardware
drivers require their own later consumer-driven profiles.
