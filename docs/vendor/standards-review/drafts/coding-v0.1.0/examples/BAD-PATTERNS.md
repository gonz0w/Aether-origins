# Bad patterns and why they fail

These snippets are deliberately incomplete teaching examples. Do not copy them into
product code. Only the bounded C arithmetic mutation and a shell static-analysis
control are generated in disposable test directories by the checker.

## Arithmetic checked after it can wrap

```c
return (uint32_t)(offset + count) <= total;
```

With total 4, offset UINT32_MAX and count 1, the converted sum becomes zero, so this
accepts an invalid range. The [C](range.c), [Rust](range.rs), [Zig](range.zig) and
[Python](range.py) examples first reject offset greater than total, then compare count
against the remaining capacity. This also avoids subtracting when that would underflow.
An empty range at the exact end is explicitly allowed. None of these helpers establishes
actual buffer lifetime, pointer validity, synchronization or capability authority.

The C control uses defined unsigned conversion/wrap; it does not dereference a bad
pointer or execute undefined behavior. The harness requires the mutant to compile
and fail a named range case, so a compiler error cannot count as a semantic rejection.

## Quoting lost at a process boundary

```sh
printf '%s\n' $@
```

Unquoted arguments are split and globbed. The [shell example](arguments.sh) uses "$@"
and a fixed format. The checker supplies spaces, wildcard characters, option-looking
strings and literal shell syntax, and confirms their exact output without evaluation.
This example is a display helper; line-oriented output is not a lossless argument protocol.

## Other review examples

```text
bad:  allocate(count * element_size), then check whether it was too large
better: validate count/size arithmetic and the resource budget before allocation

bad:  unsafe operation with a comment that merely says "safe"
better: explain alignment, validity, aliasing, lifetime and who upholds each condition

bad:  catch every exception, log nothing and return success
better: handle expected failures, retain error identity and clean up owned resources

bad:  disable runtime safety to meet an unmeasured performance target
better: measure the workload, preserve invariants and review the shipped build mode

bad:  introduce a daemon/plugin layer for an imagined future use
better: meet the current interface and record when a new abstraction becomes necessary
```

These contrasts illustrate CE rules; automated formatting cannot assess the underlying
design decisions. Review them with the [interface outline](../templates/interface.md).
