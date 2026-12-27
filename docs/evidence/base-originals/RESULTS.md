# Check top-level source availability offline

SPDX-License-Identifier: BSD-2-Clause.

The intake host can verify every current top-level source outside
[parked Dash](../shell-providers/RESULTS.md) without fetching anything.
Git holds the records. The originals stay in private stores.

Run from the physical checkout on the intake host with Python 3.10 or
later. Use stable owner-controlled paths. Supply the actual store roots
if the collection has moved.

```sh
w="$PWD/work"
python3 -B docs/evidence/base-originals/replay.py.txt \
  "$w/or04-llvm/tmpdnm9tpvg/store" "$w/or04-llvm-core/tmpr_y2ofxu/store" \
  "$w/catalog-03/store" "$w/large-sources-31/store" \
  "$w/toolchain-inputs-32/store" "$w/native-libs-33/store" \
  "$w/developer-originals-34/store" "$w/toybox-host-35/store" \
  "$w/base-originals-36/store" "$w/admin-inputs-37/store" \
  "$w/network-inputs-38/store" "$w/storage-input-39/store"
```

The [check](replay.py.txt) reads the [pinned inventory](../../DEVELOPMENT.md#offline-source-inventory).
It checks each distinct digest once, requiring the same byte count for all
of its records. It skips only the parked Dash record and searches only the
specified stores, in order. An absent object permits trying the next store.
A bad object, invalid store or missing original stops the check. Keep failed
evidence and check the original against its pin before recovering a copy.
A zero exit confirms byte identity and availability at the time of the check.
It grants no source approval or permission to build, install or run services.

## Base utility batches

On 2026-12-22 UTC [issue 36](https://github.com/gonz0w/Aether-origins/issues/36)
preserved 47 unchanged originals from the catalog at `f400a68`. The earlier
Zsh and jq copies matched their pins. All 45 downloads matched on the first
transfer. All 47 passed private `put` and `verify` in `base-originals-36/store`.

| Batch | Original archives | Bytes |
| --- | ---: | ---: |
| Shell, terminal, manuals and text tools | 18 | 18,922,923 |
| Resource and hardware diagnostics | 13 | 13,979,033 |
| Remote access, file management, networking and services | 16 | 20,534,463 |
| Total | 47 | 53,436,419 |

The [catalog guide](../../../packages/HEADLESS-CATALOG.md) describes the
roles. The [issue](https://github.com/gonz0w/Aether-origins/issues/36)
lists the exact groups. The SHA-256 of the ordered source-record manifest
was `a3e67ff14659f2fb04a66dad50417d3182d0cbfa245ec2ecb1eedd8ac8cc9a52`.
Each line contained the lowercase record SHA-256, two spaces, the relative
source.kv path and LF.

Before adding that store, the check stopped at the missing acl digest
without success output. With all nine stores it verified 151 records,
149 distinct originals and 1,603,812,879 bytes. Three Toybox selections
share one digest. The counts exclude secondary crate, module and grammar
indexes. No dependency closure, licensing or native support is implied.

## Administration inputs

[Issue 37](https://github.com/gonz0w/Aether-origins/issues/37) added
[13 originals](../../../packages/HEADLESS-CATALOG.md#administration-inputs)
totaling 24,818,781 bytes. The [comparison metadata](../admin-inputs/observations.json)
records nine Homebrew SHA-256 values and four Alpine SHA-512 values.
The metadata digests identify retained responses. Live URLs may change.
Use the source records for the SHA-256 and length of each original.

GNU connections timed out for Nettle, libtasn1 and GDBM. Their unchanged
archives from the kernel.org GNU mirror matched the selected pins.
All 13 passed private storage verification. At this revision the ten-store
check verified 164 records, 162 distinct originals and 1,628,631,660 bytes
outside parked Dash.

## Network administration

[Issue 38](https://github.com/gonz0w/Aether-origins/issues/38) added
[six originals](../../../packages/HEADLESS-CATALOG.md#network-administration)
totaling 8,601,449 bytes. Four matched Homebrew SHA-256 values. Both
dhcpcd and wpa_supplicant matched Alpine SHA-512 values and the SHA-256
values from the Buildroot [dhcpcd](https://raw.githubusercontent.com/buildroot/buildroot/master/package/dhcpcd/dhcpcd.hash)
and [wpa_supplicant](https://raw.githubusercontent.com/buildroot/buildroot/master/package/wpa_supplicant/wpa_supplicant.hash)
files. The [comparison record](../network-inputs/observations.json) identifies
the retained Homebrew and Alpine metadata. The two Buildroot digests
match the source records. No distribution patches or settings were imported.

All six passed private storage verification. The eleven-store check at
this revision verified 170 records, 168 distinct originals and
1,637,233,109 bytes outside parked Dash.

## Storage source

[Issue 39](https://github.com/gonz0w/Aether-origins/issues/39) preserved
[OpenZFS 2.4.4](../../../packages/base/openzfs/2.4.4/source.kv) from a
local copy of the original commit archive. The [Aether identity record](https://github.com/gonz0w/Aether/blob/18ffb671f44d9c2e036c1f535d21ae4ca1af10cb/docs/evidence/openzfs-review-2026-09-06/identity.json)
and accompanying tag records map zfs-2.4.4 through annotated tag object
`f75f3256a0916c5ba090b088e6ea5a9528f6f956` to commit
`71a9f9578616a90c3c14bb59629fb4d31bfd68d1`. The archive digest and
member prefix matched and META reported 2.4.4. The source URL records
the commit location. This check involved no new download, signature
verification or independent authentication.

The 33,808,411-byte original passed private storage verification. It
exceeds the 16 MiB [experimental target limit](../../contracts/TUF-TOP-LEVEL-PROFILE.md).
The twelve-store replay verified 171 records, 169 distinct originals and
1,671,041,520 bytes outside parked Dash at this revision.
