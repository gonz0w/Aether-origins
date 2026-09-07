# Language and states

Use short active sentences and specific nouns. Start success with the achieved result. Errors explain what failed, cause when known, what changed, and a useful next action. Do not claim “Nothing changed” without evidence. Avoid blame, jokes in failures, vague “Something went wrong”, or success claims when a facility is unsupported.

Status labels: RUN = action in progress; OK = stated action completed; WARN = nonfatal concern; FAILED = attempted action failed; BLOCKED = prerequisites prevent proceeding; SKIPPED = deliberately omitted; CANCELLED = cancelled action; UNKNOWN = unavailable evidence. Use status text even with color/icons. A blocked action is not necessarily a failed service.

Domain vocabulary remains distinct:
- install: publish package files/state according to the package contract.
- enable: configure future service activation; never imply it started.
- start: request service execution; ready requires a separately observed readiness condition.
- verify: state the property checked (hashes, modes, signature, etc.); never imply overall security.
- prepare: stage a proposal/transaction; never imply it committed.
- retained: preserved older data; never imply automatic rollback or authority to delete it.

First-party tools SHOULD use common verbs where semantics match: list, show, status, verify, help. Preserve domain-specific verbs and established upstream/POSIX interfaces. Never rename third-party options just for consistency. Product command names remain a separate decision.
