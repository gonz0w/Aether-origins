# Simplicity review outline

Use these prompts within the existing change or design review. Do not create a
second record when one already exists. Keep detail proportionate to the change.

Requirement and scope:

- Current problem, affected component and relevant design constraint.
- If borrowing: the specific upstream idea, needed mechanisms and deferred scope.

Three questions:

1. What is the simpler alternative?
2. Why is it insufficient, or why are we choosing it?
3. What complexity can this change remove? If none, explain the necessary cost.

Supporting evidence where relevant:

- Ownership, effects, state transitions, failure/cleanup and resource bounds.
- Algorithm/dependency alternatives and measurements for claimed benefits.
- Tests and compatibility impact; removal or follow-up work if justified.

Actual review outcome and remaining issues: pending until reviewed.
