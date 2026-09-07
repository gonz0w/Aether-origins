# C profile

## CC-01 — Language and diagnostics

Declare a supported C edition, compiler and freestanding/hosted environment. C17 is
the pilot baseline. GNU/compiler extensions require a reason and portability boundary.
Use prototypes, explicit linkage, const where it expresses intent, size_t for host
object sizes and explicitly sized fields for specified formats. Do not assume a
fixed-width field can hold every pointer or object size. Avoid VLAs and input-driven
stack allocation in new first-party code unless bounded and specifically reviewed.

The pilot uses -std=c17 -Wall -Wextra -Wpedantic -Wconversion -Wsign-conversion
-Wshadow -Wstrict-prototypes -Wmissing-prototypes -Werror. This is a tested example
selection, not a claim that every compiler/target accepts it. Owners pin their own
applicable diagnostics. Do not force -Weverything or warnings-as-errors onto unmodified
upstream sources. New warnings on an upgraded compiler require triage, not silent suppression.

## CC-02 — Selected CERT review mapping

The following IDs identify external review references, not copied rule text. The
normative Aether behavior is in CE-02 through CE-07; full CERT compliance is not claimed.
Consult the [official rule index](https://cmu-sei.github.io/secure-coding-standards/sei-cert-c-coding-standard/rules/).

| Aether review topic | CERT references |
| --- | --- |
| Array bounds and adequate allocation | ARR30-C, MEM35-C |
| Integer range, conversion and overflow | INT30-C, INT31-C, INT32-C |
| Initialization and object lifetime | EXP33-C, MEM30-C, MEM31-C |
| Library errors and numeric conversion | ERR33-C, ERR34-C |
| Format strings and file check/use races | FIO30-C, FIO45-C |
| Lock ordering and data races | CON35-C, CON43-C |

## CC-03 — Resource and low-level rules

Prefer pointer-plus-length contracts over implicit unbounded strings. Document NUL
requirements and distinguish byte length from capacity. Check allocation arithmetic
before allocation; handle failure without losing the original pointer or ownership.
Use structured cleanup, including a local goto cleanup chain when that makes partial
acquisition clearer. Do not ban all goto or mandate a single return merely for style.
Macros must not evaluate arguments unexpectedly; prefer typed helpers where possible.
Explicitly initialize externally visible fields and padding-sensitive representations.

Pointer casts, aliasing, alignment, atomics and FFI require a reviewed contract. Assertions
are not sufficient validation for untrusted buffers. Host sanitizer results complement
native boundary tests. [The C example](../examples/range.c) demonstrates arithmetic
bounds only; it does not validate actual pointer lifetime or authority.

## CC-04 — Presentation

Use [the candidate clang-format configuration](../configs/clang-format.yaml) for new
first-party code in the adopted scope. It uses four-space indentation, an 80-column
target and function braces on a new line. It is Unix-influenced, not exact OpenBSD
KNF compliance. Preserve meaningful include order and upstream styles. Stable formatting
requires the selected formatter version as well as the configuration.
