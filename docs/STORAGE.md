# Source storage

Proposed deployment requirements; no production backend is qualified.
The [local host fixture](contracts/LOCAL-STORE.md) now implements bounded byte
admission, no-replace publication and verified reads in private storage.

Git holds recipes, small patches and reviewable metadata. Upstream archives are
separate objects addressed by algorithm and digest, for example
`objects/sha256/ab/<full-digest>`. Preserve original bytes and source provenance;
never make moving upstream refs authoritative build inputs. Published release
records name the exact objects. A mutable search index is a rebuildable cache.

Start with a local filesystem prototype. Production may use an open-source
S3-compatible backend after testing exact versions and APIs. The initial prototype's
no-overwrite rule is application behavior, not administrator-resistant immutability.
WORM/object-lock, retention periods, privileged bypass and clock dependencies must
be verified for the actual backend. Do not assume S3 compatibility includes them.

Separate disposable intake, admitted objects, signed metadata, signing material
and backups. Build workers cannot publish; serving credentials cannot sign or
modify stored objects; source upload authority cannot replace trust roots. Keep
keys and credentials out of Git, recipe environments and publicly served paths.

Replicate released source closures and metadata with independent backup credentials.
Test restore with recorded hashes and key-recovery procedures. Keep supported release
inputs according to an explicit license-aware retention policy. Delete only owned,
unpublished scratch by default. Revoked content remains unavailable to ordinary
selection, with restricted evidence retention where lawful. Legal deletion requires
an explicit audited policy; immutability is not a promise of perpetual retention.

A Git mirror protects availability of recipes, not all source objects. Storage
snapshots protect some failures, not a compromised administrator. An S3 endpoint,
filesystem or transport change must preserve artifact identities and client policy.

## Offline pilot sizing

At Origins `b4243c5`, one copy of every distinct indexed object would take
**2,530,384,394 bytes**. This planning estimate includes held candidates,
parked Dash, alternate toolchains and historical checksums. It measures
recorded object lengths. It establishes neither present cache contents nor
the complete dependencies of a build. Keep every source on hold.

| Input | References | Distinct within row | Bytes within row | Objects over 16 MiB |
| --- | ---: | ---: | ---: | ---: |
| [Top-level sources](../packages/README.md) | 172 | 170 | 1,671,303,060 | 14 |
| [Cargo crates](../packages/inputs/crates.json) | 1,680 | 1,680 | 285,879,135 | 0 |
| [Required Go module files](../packages/inputs/modules.json) | 987 | 979 | 441,175,852 | 7 |
| [Additional Go checksum history](../packages/inputs/go-sums.json) | 296 | 245 | 37,317,741 | 0 |
| [Helix grammar archives](../packages/inputs/helix-grammars.json) | 243 | 243 | 94,709,036 | 0 |
| **Combined after deduplication** | **3,378** | **3,309** | **2,530,384,394** | **21** |

Eight objects totaling 430 bytes occur in both Go rows. Count them once
across the catalog. Checksum history alone adds no build requirement.

### Reproduce the count

1. Use the [offline inventory](DEVELOPMENT.md#offline-source-inventory)
   at the stated revision. Stop on catalog or index drift. Use the four
   indexes named by the [receipt](evidence/catalog-03/observations.json).
2. Pair each source record's `source_hash` with decimal `source_size`.
   For each crate and grammar archive use `sha256` and `bytes` once,
   regardless of consumer count. For the 329 Go requirements include
   `info`, `mod` and `zip` separately. For each historical version take
   the union of file types in `checksums_in`. Require each named file's
   own SHA-256 and length. Never substitute a Go content hash.
3. Count references before grouping. Group by SHA-256 within each row
   and again over all references. Reject inconsistent lengths for the
   same digest. Sum one length per digest in each group. Count lengths
   strictly greater than 16,777,216 bytes for the last column.

### Transfer and recovery budget

The last column records the former 16 MiB boundary. It excluded 21
objects totaling 1,633,266,697 bytes, including seven Go ZIPs required
directly or indirectly by rclone. All 3,309 indexed objects fit the
current [1 GiB signed target limit](contracts/TUF-TOP-LEVEL-PROFILE.md#store-compatible-target-boundary)
and [private store limit](contracts/LOCAL-STORE.md). The largest is the
Rust LLVM fork at 277,756,415 bytes. These comparisons establish size
only. See the [synthetic metadata measurement](#signed-inventory-sizing) below.
Source approval and publication remain separate.

Assume one full private copy, one isolated backup and an empty restore
destination. With no transport overhead or further compression, each
full transfer carries 2,530,384,394 bytes. A backup followed by a restore
transfers 5,060,768,788 bytes. Keeping all three copies during a drill
requires 7,591,153,182 payload bytes across the three locations.
Verify the restored lengths and digests against the original inventory
before discarding any recovery copy under the applicable retention policy.

Allow additional space for filesystem allocation, metadata, evidence,
quarantine, retained versions, extraction and build scratch. Measure
throughput, peak workspace and restore time on the selected infrastructure
before provisioning. These estimates include no measured transfer times.

### Signed inventory sizing

At Origins `2998770`, the same 3,309 distinct lengths fit a synthetic
top-level targets document with **423,943 bytes to spare** under the
1 MiB local read limit. This measures a proposed naming layout. No
source digest was signed or approved. A release manifest, custom fields,
more signatures or a different serializer would change the result.

| Signed targets bytes | Result in a fresh private cache | Cached targets bytes |
| ---: | --- | ---: |
| 624,633 | Reached lookup, requested name absent | 624,633 |
| 1,048,576 | Reached lookup, requested name absent | 1,048,576 |
| 1,048,577 | PROFILE-METADATA-LIMIT before lookup | 1,048,577 |

The last case matters for provisioning. The [host profile](contracts/TUF-TOP-LEVEL-PROFILE.md)
rejected the file **after** the updater stored it. No payload request
occurred in any case. Do not budget network or cache use from the local
read limit alone. In the first case the root, timestamp and snapshot were
1,568, 469 and 470 bytes respectively. Allow separately for root history,
old versions, writes in progress, retained failures and filesystem overhead.

To repeat this offline with the [pinned signature fixture](../tests/test_tuf_fixture.py):

1. Reproduce the count above and sort the distinct objects' lengths in
   ascending order, retaining equal lengths. Number them from zero.
   For each number hash its ASCII decimal spelling with SHA-256. Use
   the lowercase hex result as both the synthetic target hash and the
   full digest in `objects/sha256/ab/<full-digest>`, replacing `ab` with
   its first two characters.
2. In a fresh SignatureTests fixture replace all targets with those
   TargetFile entries. Use the fixture's version 1, one ephemeral
   Ed25519 signature per role, no custom fields and default Python-TUF
   7.0.0 serialization. Call `publish()` and count the signed bytes.
3. For each boundary run, start fresh and divide the additional bytes
   needed by 3,309. Append that many ASCII x characters to every target
   name and one more to each of the first remainder entries. Use matching
   paths in the TargetFile entries. Sign again and check the exact length.
4. Use MemoryFetcher and the fixture's synthetic time window with
   `download_top_level`, requesting `absent`. Check for PROFILE-TARGET-ABSENT
   in the first two runs and the limit rejection in the third. Inspect
   the fetch log, cached file lengths and empty payload directory before
   fixture cleanup. This probes metadata processing only.

### Decisions needed from pkg-mgr

This proposal follows the [consumer recovery boundary](https://github.com/gonz0w/Aether/blob/8e58516fdcd9838de9cbf69e17e6cc6e1fc81ced/pkg-mgr/docs/ORIGINS-CONSUMER.md#trust-state-time-and-failure-boundary).
It leaves native limits and acceptance with the consumer owner.

| Decision | Proposed condition before returning a fresh selection |
| --- | --- |
| Transfer | Bound each role and total metadata bytes before caching, including rotations and retries. Charge actual transfers against a cumulative budget. Count distinct missing objects for the initial payload estimate, then charge retries too. Stop when the remaining budget cannot cover the next request. |
| Free space | Reserve capacity per filesystem before writing. The host download and store handoff can each need two simultaneous copies of a new object. At the current maximum that is 2 GiB for one 1 GiB object. Add existing files, concurrent attempts, retained failures, metadata and a free-space reserve. Budget extraction separately. |
| Durable state | Serialize writers. Bind intent and committed state to the repository, root history, role versions, selected snapshot, policy generation and trusted time. Require the consumer to specify write and flush order and demonstrate restart before and after commit. Never lower a verified floor on retry. |
| Recovery | On uncertain commit, full disk, stale restore or lost history, preserve evidence and block fresh use. Require independent authenticated recovery for lost floors. Recheck withdrawal, expiry and the entire trusted time interval at final admission. A cached path alone grants no install or activation permission. |

Before agreement, exercise exact and exceeded cumulative budgets, interrupted
transfers, disk exhaustion, concurrent refresh, recovery from an older backup
and a clock regression. Require no partial handoff or change to installed
state on refusal. The host measurements supply no power-loss or guest proof.

## Offline recovery rehearsal

Use this procedure to test recovery of original bytes before proposing a
hosted pilot. Keep the pilot offline and all decisions on hold. The
[sizing estimate](#offline-pilot-sizing) covers payloads only.

| Role | Access for a future pilot | Keep separate |
| --- | --- | --- |
| Intake | Write new quarantine objects and intake receipts | No changes to accepted originals or backups |
| Analysis | Read a pinned copy in disposable storage and write findings | No network, credentials or promotion rights |
| Review | Compare receipts against independent records and record decisions | No unreviewed worker output in a published snapshot |
| Backup | Read preserved objects and evidence, write isolated generations | Separate credentials and failure domain, no signing keys in the object store |
| Restore | Read one backup generation into a new private store | No overwrite of the current store or client history |
| Publication | Serve only separately approved, signed snapshots | No signing, intake or backup access for the serving process |

### Restore one known object

From the checkout root, use a POSIX shell with Python 3.10+, a private
writable parent and the [store prerequisites](contracts/LOCAL-STORE.md#commands-and-bounds).
Supply a fresh absolute physical path as `DRILL`. Keep it outside any
live store. Run the block in a separate shell. It stops on unexpected
results and leaves its directory for inspection. The test uses one host
identity and three stores. It cannot test administrative isolation.

The expected SHA-256 below belongs to the three ASCII bytes `abc`
without a newline. Never derive the expected identity from a backup
under test. Keep each export private until its command succeeds.

```sh
set -eu
umask 077
case ${DRILL-} in /*) ;; *) exit 64 ;; esac
mkdir "$DRILL"
digest=ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
store() { sh tools/source-store.sh "$@"; }
printf abc > "$DRILL/input"
for role in original backup restored; do
    store init "$DRILL/$role"
done
store put "$DRILL/original" "$digest" 3 "$DRILL/input"
store get "$DRILL/original" "$digest" 3 > "$DRILL/copy"
store put "$DRILL/backup" "$digest" 3 "$DRILL/copy"
store get "$DRILL/backup" "$digest" 3 > "$DRILL/export"

printf abd > "$DRILL/altered"
for name in missing altered; do
    case $name in
        missing) expected=1; reason=IO-ERROR ;;
        altered) expected=2; reason=IDENTITY-MISMATCH ;;
    esac
    rc=0
    store put "$DRILL/restored" "$digest" 3 "$DRILL/$name" \
        > "$DRILL/$name.out" 2> "$DRILL/$name.err" || rc=$?
    test "$rc" = "$expected"
    grep -F "ORIGINS-$reason:" "$DRILL/$name.err" >/dev/null
    test ! -s "$DRILL/$name.out"
    test ! -e "$DRILL/restored/objects/$digest"
done

store put "$DRILL/restored" "$digest" 3 "$DRILL/export"
for role in original backup restored; do
    store verify "$DRILL/$role" "$digest" 3
done
store get "$DRILL/restored" "$digest" 3 > "$DRILL/result"
cmp "$DRILL/input" "$DRILL/result"
```

The [synthetic rehearsal](https://github.com/gonz0w/Aether-origins/issues/44)
against the store at `c296f8a` exited 0. The missing and altered inputs
failed with the expected diagnostics before publication. All three stores
verified and the restored bytes matched. Require the same results on repeat.
Keep command versions, expected identity, exit statuses,
diagnostics and directory evidence private. Preserve failed attempts
under the [recovery rules](contracts/LOCAL-STORE.md#interruption-and-recovery).
Review the evidence before removing owned disposable files. Never
reuse an interrupted root or a partial export as a clean recovery.

### Before relying on a restore

Stop promotion on any discrepancy. Keep the last known good store
intact and isolate the failed generation. A real restore must reconcile
every expected object, review receipt, license obligation and withdrawal
against an independently protected inventory. Retain supported generations
and evidence under owner-approved retention and legal holds. Log the
generation, operator, time, byte counts, failures and decision without
credentials. Test key recovery separately.

Keep clients on hold if metadata is stale or history is incomplete.
Follow the [withdrawal procedure](contracts/WITHDRAWAL.md) and preserve
version and time floors. Restoring bytes cannot authorize rollback or
reactivate withdrawn software. Before live operation, obtain owner review
of isolation, retention, measured recovery time, resource budgets and
the separate private reporting delivery check.
