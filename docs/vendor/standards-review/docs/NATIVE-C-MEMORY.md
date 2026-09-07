# Native C anonymous memory extension proposal

Draft 2026-09-05; userland UL-003/028. Not an accepted ABI, released standard,
owner sign-off or native implementation. This proposal belongs to Aether-standards;
its evidence and implementation tasks remain in Aether-userland. Changes to the
pinned Distribution profile require a new release through CONTRIBUTING.md.

## Problem, scope and owners

The bounded native C fixture runs musl startup but supplies no general allocation.
The userland Linux reference now exercises 18 bounded TLS, memory and I/O cases.
Propose the next single-core, single-thread anonymous-memory slice. Aether owns
mechanisms and enforcement; userland owns libc translation and consumer tests;
sys-init owns admission/lifetime policy; pkg-mgr supplies inert exact artifacts.
No owner acceptance is asserted here. Preserve existing fixture ABI/markers and
service work; select any extension explicitly through a kernel-owned profile.

Use three symbolic operations: anonymous-map, memory-protect and anonymous-unmap.
No numbers, register layouts, supervisor handles or global POSIX service are
allocated here. Existing kernel-owned profile limits take precedence over older
host-model examples. File/shared/executable mappings, demand paging, overcommit,
SMP, threads and general POSIX address-space compatibility are outside this slice.

## Admission, authority and accounting

Admission binds memory authority to the actual caller instance and generation,
not a supplied PID, pointer or UID. A missing grant rejects mutation before
allocation. A process cannot name another process to spend its quota or modify
its mappings. Terminating instances cannot start new operations.

Propose keeping the existing 128 backing-page total per instance initially,
including image, stack, TLS and anonymous allocations. Count PROT_NONE backing:
reserve and zero it eagerly, even though user access is disabled. Separately bound
page tables and mapping records (at most one record per backing page suffices for
this experiment); reserve all required records/tables before effects. Arithmetic
must check rounded length and every aggregate without wrapping. Allocation costs
include libc metadata, retained metadata guards and temporary realloc old+new
storage. No quota is released merely because access became PROT_NONE.

Treat these as a resource-policy proposal, not a capacity promise. The target
probe must record initial occupancy and available capacity before choosing bounded
sizes. Do not reuse the reference's MiB-scale workloads under the 512 KiB fixture
limit or increase the limit silently to make them pass.

## Operations and error conventions to review

| Operation | Proposed supported input | Completed effect / failure |
| --- | --- | --- |
| anonymous-map | Nonzero length rounded safely to 4 KiB; anonymous private, fd -1, offset 0; zero address hint; permissions NONE, R or RW | Kernel selects a disjoint range from its declared runtime arena, charges records/backing/tables, zeros backing and installs final access before return; no partial mapping on failure |
| memory-protect | Page-aligned start; nonzero safely rounded length; entire range consists of caller-owned anonymous pages; NONE, R or RW | Validate all pages before changing any; apply permissions and complete required translation invalidation before return; preserve bytes and quota |
| anonymous-unmap | Page-aligned start; nonzero safely rounded length; complete coverage by caller-owned anonymous pages | Validate full coverage first; remove access and outstanding references, invalidate translations, zero/reclaim backing and release charges before successful return |

Allow protection and unmapping of subranges; musl enables metadata pages inside a
larger PROT_NONE reservation. Splits must stay within reserved bookkeeping bounds.
Reject spans containing image/stack pages, holes or foreign ownership without
partially changing earlier pages. This strict holes policy is an explicit native
subset, not general POSIX munmap compatibility. Runtime arena boundaries and
placement algorithm are kernel-owned and must exclude image/stack/guards and
reserved kernel addresses; they remain an owner decision, not an invented address.

Proposed result mapping: invalid/overflowing/zero-length or unknown flag fields ->
EINVAL; absent mutation authority or permission escalation -> EACCES; unmapped
protect/unmap range -> ENOMEM; exhausted backing/table/record/arena capacity ->
ENOMEM; unsupported operation class (file/shared/fixed mappings, remap) -> ENOSYS.
Validate request structure before allocation and define precedence in the exact
owner ABI. Wrong-generation authority must be denied at the enforcing boundary;
its native status maps to EACCES in this libc slice. Unsupported PROT_EXEC rejects,
including RWX; it never silently becomes RW. Linux conventions stay inside the
adapter, not the authority model. Do not use loader panics for routine exhaustion.

## Lifetime and access details

The scheduler/operation boundary must prevent publication of intermediate state.
On failed reservation, release only resources acquired by that operation; existing
mappings, contents and accounting stay intact. If the caller terminates during
an operation, reconcile the operation's reservations before terminal cleanup is
reported complete. Define this critical section in kernel-owned implementation.

For PROT_NONE, user PTEs and syscall buffer validation must both deny access.
A page's presence in a bookkeeping array does not make it readable. Every kernel
copy checks caller ownership plus current read/write permissions across the full
range, with overflow checks, and cannot bypass protections via a kernel alias.
Protection/unmap must reject pinned ranges such as active FS/TLS or registered
clear-TID storage, or use an explicitly reviewed equivalent invalidation protocol;
the first proposal is rejection with EACCES. Stack/image ranges remain immutable
to these operations. Do not turn an ordinary unmap into a later kernel fault.

Unmapping invalidates access before reuse; zeroing is complete before backing is
visible to any new mapping. Retained allocator metadata may legitimately survive
free until process exit. Teardown accounts for every live allocation/reservation,
invalidates generation-bound authority, preserves observer status and clears the
runtime pool only after mapping/reference cleanup. Same-address reuse inside one
process cannot detect all dangling C pointers: do not claim capability-style
stale-pointer protection for ordinary virtual addresses. Cross-instance authority
and stale generation checks remain required.

## Musl adaptation decisions and traps

Prefer no program-break facility initially. UL-027 proves brk growth denial can
select metadata mmap/mprotect, but it does not prove raw -ENOSYS on the initial
brk query is safe. Before accepting that choice, exercise the exact native error
translation from the first query through allocator initialization; otherwise add
an explicit reviewed libc adaptation. Do not invent successful break growth.

Remap may return ENOSYS: UL-026 injected that at __mremap and exercised successful
allocate/copy/free. Quota must accommodate both buffers, and failure preserves the
original allocation. Native translation still needs its own witness.

Musl 1.2.6 rounds mprotect addresses before issuing its internal syscall; preserve
and test that facade convention while requiring aligned native requests. Its
mallocng metadata path also tolerates mprotect failure when errno is ENOSYS.
That is unsuitable as a substitute for real metadata protection. Implement the
required transition and fail closed on denial; review a narrow libc patch to
remove that exception for this native profile, with denied-transition tests.
Do not assume a protection error propagates as ENOMEM: pin the observed errno
or document the deliberate translation. Larger initial TLS can allocate before
main; test failure/teardown there separately before widening the current TLS cap.

## Required implementation witnesses

1. Two isolated native instances: allocate, verify zero bytes, write different
   patterns, protect subranges, restore access, free and allocate again. Observe
   successful terminal cleanup; no peer bytes or stale grants become accessible.
2. Exhaust backing, record, table and arena limits separately. Exact error and
   before/after accounting must distinguish semantic failure from panic/timeout.
3. Reject absent/wrong/stale authority, EXEC/RWX, unsupported flags, overflowing
   ranges, mixed owned/unowned spans and image/stack/pinned TLS/clear-TID mutation.
4. Direct accesses and kernel buffer copies reject PROT_NONE; read-only writes
   fault/deny under the target profile. Skipping enforcement must fail the oracle.
5. Fail each reserve/install boundary; prior mappings and peer progress survive.
   Teardown during partial setup leaves no charged reservations or live aliases.
6. Exercise native brk-denial startup, metadata map and protect denial/retry,
   unsupported remap with successful and quota-failed fallback, and retained
   allocator metadata cleanup at exit. Match adapter source and linked assembly.
7. Preserve the existing default and bounded-native success/negative witnesses.
   Record exact producer/consumer sources, envelopes, commands and expected errors.

The tests above are required before claiming the extension, not results already
obtained. Shared acceptance must name owners, reviewed clauses, exclusions and
evidence. Domain task IDs retain progress; this draft is not another task board.

## Evidence and governing documents

- [Distribution native C](../distribution/v0.1.0/NATIVE-C.md), unchanged proposal.
- [Foundations](../foundations/v0.1.0/README.md): O-01–05, I-01/03–06, E-01–08.
- [Aether native contract](../../aether/docs/NATIVE-C.md), exact implementation owner.
- [Userland reference matrix](../../Aether-userland/experiments/musl-reference/RUNTIME.md#bounded-reference-suite-complete-ul-019).
- [Userland implementation plan](../../Aether-userland/docs/NATIVE-MEMORY-PLAN.md).


## Reference follow-up, UL-029

[Userland adapter-error evidence](../../Aether-userland/experiments/musl-reference/RUNTIME.md#native-adapter-error-questions-ul-029)
now covers raw brk ENOSYS from the first allocator query, baseline metadata
protection EACCES/ENOSYS, and a strict candidate condition that returns failure
instead of tolerating ENOSYS. Four replacement-object Linux-emulation cases pass
their expected outcomes, including the baseline fault. This resolves reference
uncertainty; native transport/patch adoption and owner acceptance remain gates.
No published profile, ABI or review sign-off changes through this evidence note.


[Implementation review and resource budget](NATIVE-C-MEMORY-REVIEW-2026-09-05.md)
now records the current descriptor footprint, candidate owner choices and isolated
quota-test requirements. It is review input, not owner acceptance or ABI allocation.

## Unreleased review and offline cases

The [v0.2.0 memory review map](../drafts/distribution-v0.2.0/MEMORY-REVIEW.md)
assigns MR-01–MR-06 to the sections above and adds synthetic consistency cases.
It does not change the proposed native ABI or convert reference evidence into
native acceptance. Review, implementation and consumer adoption remain separate;
this repository's task authors standards only.
