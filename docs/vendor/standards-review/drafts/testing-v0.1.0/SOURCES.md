# Sources and provenance

This original profile combines existing Aether contracts and informative references.
It does not import an external certification scheme or promise complete compliance.
No network access is required to use the profile or run its examples.

- [Foundations evidence](../../foundations/v0.1.0/EVIDENCE.md): existing E-01–E-08
  on pins, isolation, layers, negative controls and direct claim evidence.
- [Distribution release policy](../../distribution/v0.1.0/RELEASE.md) and
  [performance](../../distribution/v0.1.0/PERFORMANCE.md): existing proposed gates
  and baseline/measurement discipline. Current licensing is in the shared policy.
- [Archived sys-init test strategy](../../foundations/v0.1.0/sources/sys-init/docs/specs/TEST-STRATEGY.md.txt):
  provenance snapshot of layered testing and control design. Current implementation
  status remains sys-init-owned; this draft does not recertify the snapshot.
- [Distribution evidence draft](../distribution-v0.2.0/EVIDENCE.md): separate
  behavior, evidence, review and adoption states.
- [Documentation draft](../documentation-v0.1.0/README.md): coverage and usability
  requirements, still subject to its own review/adoption.
- [NIST SSDF](https://csrc.nist.gov/projects/ssdf), consulted 2026-09-05:
  informative secure-development lifecycle reference, not a compliance claim.
- [AddressSanitizer](https://clang.llvm.org/docs/AddressSanitizer.html) and
  [libFuzzer](https://llvm.org/docs/LibFuzzer.html), consulted 2026-09-05:
  examples of memory-error detection and coverage-guided fuzzing for compatible
  components; no native runtime/tool support is inferred.
