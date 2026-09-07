# First native C launch profile

NC-01. The first target is one source-rebuilt static x86-64 musl startup probe:
argc/argv/env, initialized data/BSS, TLS initialization/update, bad-FD error,
known output and retained exit status. Linux-reference machine code is comparison
evidence, never an Aether payload without native transport adaptation.

NC-02. Propose the existing host-static-c-v0 envelope: ELF64 LE System V ET_EXEC,
input at most 1 MiB, 1–16 program headers, 4 KiB pages, image addresses
[0x00200000,0x40000000), at most 16 MiB image+stack mappings, R/RX/RW LOADs with
no overlapping pages; entry inside file-backed RX bytes. Exactly one mapped
PT_PHDR and readable PT_TLS (1–4096 bytes); explicit NX GNU_STACK; optional
bounded GNU_EH_FRAME and at most one complete-page RELRO view. Reject unsupported
segments/interpreters and overflow before allocating or publishing runnable state.
These are proposed experiment limits, not allocated native ABI constants.

NC-03. Propose a 64 KiB stack at 0x70000000 with guard below, initial RSP aligned
to 16, argc/argv/null/env/null/auxv ending AT_NULL, at most 16 args and 16 env
entries, 8192 combined string bytes. Reject embedded NULs and duplicate env keys.
Provide truthful mapped program-header values, identity/secure state and 16 bytes
of real entropy for a hardened native launch; public deterministic test bytes
MUST remain confined to labelled host fixtures.

NC-04. Loader owner removes writable aliases before entry, zeroes fresh backing,
sets final permissions and initializes CPU state. FS-base/TLS, FP/SIMD preservation
and red-zone/interrupt behavior MUST be agreed and tested across two contexts.
An integer-only fixture is insufficient evidence for general compiler output.

NC-05. Native symbolic operations are launch-static-c, set-thread-pointer,
register-thread-exit-address, write-output and exit-process. Do not allocate
syscall numbers in this standards release. Write validates caller FD/grant,
readable bounded buffer, copy lifetime and partial/error outcomes. Clear-TID
requires actual supported semantics or an explicit tested musl adaptation, never
synthetic success. Exit stops execution, retains observer-authorized status and
reclaims only after mapping/grant cleanup. Failed launch leaks no partial task.

Proposed owners: Aether mechanisms; userland musl/FD facade and consumer tests;
sys-init bootstrap/observation policy; pkg-mgr exact artifact transport. A native
sink owner and operation ABI require explicit implementation-owner acceptance.

Acceptance: retain Linux reference; consume rebuilt native probe; inject malformed
image, quota exhaustion, denied/stale output grant, bad pointer, context switch
and setup-failure cases. Second launch witnesses zeroing and stale isolation.
Allocator, processes/signals, pthreads and dynamic loading are separate extensions.
