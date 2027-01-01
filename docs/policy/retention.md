# Aether-origins artifact retention policy

Canonical sections routed by [PROJECT](../../PROJECT.md). Existing owner change
authority and all applicable contracts remain in force. Literal repository commands
and paths retain their original working directory.

## Artifact retention

Follow the adopted [artifact lifecycle](../../.agent-temper/docs/reference/artifact-lifecycle.md).
Before substantial generated output, record the location, storage limit, owner
and retention trigger in the owning work item. Keep required receipts and unique
inputs separate from temporary output. Preserve release and recovery assets,
active work and applicable holds under existing local authority.

## Test log retention

`sh tests/check.sh` captures the offline suite. Extended and optional trust
experiments retain their separate execution and evidence controls.
Cam authorizes retirement only for logs created by this runner. The
[limits](../../retention.toml) apply to the private POSIX store under
`$HOME/.temper-test-logs-v1/aether-origins/` across linked checkouts. Reserve
64 MiB per run, cap project logs at 512 MiB and leave 1 GiB free, in
addition to existing checks. Estimates cannot reserve concurrent capacity.
On overflow keep forwarding both streams, mark the private capture truncated
and block a successful result. An existing failed status survives. Signal
the complete process group when supervising an interrupted command.

Each suite groups host OS and architecture separately. Count the last two
completed passes or failures. Keep compact reports, failed logs and interrupted
logs. Interruptions do not advance the count. Before removing older unheld
logs, verify a fresh matching plan and the exact file identities and digests.
Never include earlier output, Git, active work, dependencies, media or caches.

Inspect a group's private directory with
`python3 -B tools/retention.py inspect "$GROUP"`. Use the helper's
`set_hold` function with the cycle ID and reason before the next check for
other holds. Only the authorized owner may release a hold. Stop on refusal,
partial writes or unexpected files. Preserve remaining evidence for recovery.
Use `python3 -B tools/test_run_retained.py` for disposable runner tests.
The retention and storage helpers derive from the pinned Temper source under
its [BSD-3-Clause license](../../.agent-temper/LICENSE). No package install is needed.

Before the first two-cycle run on a bound three-cycle store, coordinate
all checkouts and stop new admissions for that suite. With owner approval
and an idle group, run `python3 -B tools/run_retained.py --migrate SUITE`
with the exact suite name under its normal account. Keep the printed receipt.
This verifies limits, log contents, group and ledger under lock, rebinds
the window, then retires only expired unheld logs against a matching plan.
Keep compact reports and diagnostic holds. A repeat checks the current
state again. Stop on refusal, partial removal or an unexpected writer.
Do not edit the ledger, switch stores to avoid a refusal or run an older
three-cycle wrapper against a migrated group. Roll back unrelated changes
separately. Retired log detail cannot be restored from a digest.

## Device number recovery

A changed device number stops normal admission and migration. Stop writers
and preserve the refusal. Check the mounted volume and store history with
the owner. Matching inode numbers and hashes alone cannot identify a volume.
Only after explicit owner authorization for that store and transition,
record the directory's old and current decimal device numbers and the
SHA-256 of the complete cycles.json file. Under the normal account run

```sh
python3 -B tools/run_retained.py --rebind-device offline "$OLD" "$NEW" "$LEDGER_SHA256"
```

The command checks the ledger, policy, suite, directory and retained log
inodes, sizes and digests under the store lock. It requires at least one
retained log. It changes only the directory and retained file device
numbers and refreshes the ledger checksum. Retired records and hold
decisions remain intact. No logs are removed. Preserve the receipt, compare
the ledger and files against the prior evidence, then rerun the failed gate.
Stop on any mismatch or refusal. Never use this for a copied store or as
an automatic retry. The #165 decision covers one Origins offline recovery.
