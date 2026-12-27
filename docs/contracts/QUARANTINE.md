# Offline source quarantine

SPDX-License-Identifier: BSD-2-Clause

This host fixture exercises [issue 6](https://github.com/gonz0w/Aether-origins/issues/6).
It handles one synthetic package, `base/fixture/1`. Every completed receipt
says `hold`. A receipt describes what was preserved and what needs review.
It grants no signing, build, installation or publication authority.

## Authority boundary

Apply the [Origins source admission policy](SOURCE-CONFIDENCE.md) after
quarantine. Keep creator verification separate from independent distribution
provenance. No fixture receipt supplies an enrolled authority.

Discovery can report a location, redirect chain, tag, revision and bytes.
It cannot supply its own trusted digest, signer, independent witness or clock.
For the exercise the operator supplies the exact SHA-256 of a reviewed record
outside the bundle and a simulated assessment time. The record pins the
expected release, independently obtained tag export, fixture proof, locations,
controlling accounts, reviewer and signer. Never derive this pin from an
untrusted bundle. Two mirrors run by the same account constitute one path.
The fixture flags overlapping reviewed or observed hosts as shared control.
Different account labels alone cannot establish independence. Review actual
control, ownership changes and common infrastructure outside intake.

A future reviewer must establish the upstream identity through independent
channels and bind the full signer fingerprint or the exact issuer, subject,
builder, workflow and parameters to the expected project and artifacts.
Keep original signed tag objects, detached signatures or attestations and
verifier outputs alongside their subjects. Use a separately approved verifier
and independently established time and revocation state. Reconstruct and
bind the export to that verified commit before comparing files. The fixture
models that step with pinned inert evidence. It performs no cryptography
beyond hashing and never reads a keyring. Real enrollment belongs to Cam.

For rotation, retain the previous decision, suspend the changed identity,
check continuity and revocation independently and require fresh review and
a new pin. On compromise, suspend affected decisions, trace dependent inputs
and preserve the exposure window for withdrawal review. Recheck freshness
and revocation at use. For unsigned or unverifiable inputs retain the bytes,
record the missing evidence and request manual review. No implicit fallback
to an unsigned mirror, trust on first use or automatic exception.

## Input contract

Run from the checkout with Python 3.10+ and a stable, private, caller-owned
parent. Use physical absolute paths under the [store rules](LOCAL-STORE.md).
The root must be new. The bundle is a local directory of synthetic data.
Use the [synthetic tests](../../tests/test_quarantine.py) for worked inputs.

```sh
python3 -B tools/quarantine.py "$new_root" "$bundle" "$review_sha256" "$as_of"
```

All times are positive Unix seconds up to 9999999999, exclusive at expiry.
The three JSON objects are each at most 16 KiB, ASCII, with exactly the
listed fields. Duplicate or unknown keys reject. Digests are lowercase
SHA-256. Revisions are 40 lowercase hex digits. Owner and reviewer names
are lowercase ASCII tokens of up to 64 characters. Routes list one to four
exact HTTPS locations including the initial URL and every redirect. Only
simple paths under synthetic .invalid hosts are accepted. No URLs are opened.

- `review.json` uses schema `origins-fixture-review-v1`. Fields are
  `schema`, `reviewer`, `route`, `release_owner`, `reference_owner`,
  `reference_url`, `revision`, `signer` (fingerprint of 40 lowercase hex
  digits), `state` (active, rotating or revoked), `expires`, `release_sha256`,
  `reference_sha256` and `proof_sha256`. Package, tag v1 and archive root
  fixture-1 are fixed by this profile.
- `retrieval.json` records `route`, `first_seen`, `retrieved`, `tag` and
  `revision`. Times must be ordered through assessment. These are untrusted
  observations. The initial URL must agree with the source record.
- `proof.json` is synthetic verifier output. It records `reference_url`,
  `tag`, `revision`, `signer`, `status` (signed, unsigned or revoked),
  `expires` and `reference_sha256` for the exported tag. Unsigned evidence
  uses the literal signer `none`. Tag labels follow the token grammar.
- `source.kv` is the existing eight-field release archive record with
  SHA-256, positive canonical size, deferred verification and the
  source-authenticity-not-proven label. Use [printable ASCII and final LF](PACKAGE-TREE.md#metadata-recipes-and-phases). Maximum 4096 bytes.
- `release.tar.gz` and `reference.tar.gz` are synthetic release and tag
  exports, at most 16 MiB compressed each. Use the bounded
  [archive rules](DASH-INTAKE.md) with root fixture-1 and no exceptions.
  The comparison covers paths, file/directory types, file SHA-256 and the
  owner's executable bit. It includes generated and build files. It does
  not compare timestamps, ownership or all POSIX permissions. Nothing is
  materialized or run.

## Results and recovery

The fixture checks the review pin before creating the new private store.
It copies all six bounded originals under their measured digests using the
store's no-replace operation. It rechecks the source and review pins before
archive comparison. Digest or size conflicts, invalid metadata, unsafe
archives and incomplete writes produce no completed receipt. Keep the
original bundle and any partial root for diagnosis. Use a new root for a
retry. Never infer authority from an object name or retained temporary file.

A completed `receipt.json` is linked into place last without replacement.
The schema is `origins-quarantine-v1`. It records the fixed package, decision,
assessment time, original object references (size and SHA-256), retrieval,
review, proof, reasons and per-path differences with release and reference
values. Absent paths use null. Flag unexpected locations and identities,
re-tagging, shared control, rotation, unsigned, revoked or expired evidence
and content differences for human review. Even identical inputs retain the
synthetic-evidence hold. The receipt and objects remain under the store's
same-UID and durability assumptions. Keep the receipt hash separately to
detect changes. This directory has no connection to any publication store.

Exit 0 means a completed hold. Save the receipt SHA-256 from stdout. Exit 2
blocks on policy or malformed data, 1 indicates I/O failure and 64 indicates
usage error. Ctrl-C exits 130. Interruptions or I/O failures after linking
can leave a complete receipt. Inspect and recheck the root and all hashes
before drawing conclusions. There is no automatic cleanup or resume.
