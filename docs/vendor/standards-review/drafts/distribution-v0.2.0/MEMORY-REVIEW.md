# Memory proposal review map

The [existing anonymous-memory proposal](../../docs/NATIVE-C-MEMORY.md) remains
the single detailed draft. This map adds review IDs and offline acceptance cases;
it does not allocate native operations or repeat an implementation specification.
All MR IDs are proposed and require affected-owner review.

| Review ID | Existing proposal section | Required evidence / open decision |
| --- | --- | --- |
| MR-01 | Admission, authority and accounting | Wrong holder/generation rejected before charging; owner chooses arena and accounting limits |
| MR-02 | Operations and error conventions | Entire map/protect/unmap request validated; denied or unsupported mutation preserves prior state; owner defines error precedence |
| MR-03 | Lifetime and access details | PROT_NONE denies both direct access and copy paths; pins protect active TLS/clear-TID; no quota release merely from permission reduction |
| MR-04 | Lifetime and access details | Detach, invalidate translations/references, zero and only then expose reused backing; generation-specific evidence |
| MR-05 | Musl adaptation decisions and traps | Exact brk/remap/metadata-denial translation; reference evidence remains distinct from native evidence |
| MR-06 | Required implementation witnesses | Exhaust each resource independently, inject partial-setup failure, preserve original realloc contents and peer progress |

Offline memory observations in examples/cases.json reject denied mutations,
PROT_NONE quota release and reuse before cleanup. They are logical consistency
checks, not a memory manager, page-table inspection or validation of ELF/libc code.
They intentionally contain no kernel addresses, syscall numbers or claimed runtime
results. Add owner-produced native witnesses before promoting MR clauses.

The pending owner-review template can name MR-01–MR-06 alongside CT/EV clauses.
The original proposal's unresolved implementation choices remain open; its linked
reference follow-ups do not constitute native adoption or reviewer acceptance.
