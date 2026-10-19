# Local v1 package authoring and first recipe drafts

2026-10-19. SPDX-License-Identifier: BSD-2-Clause.

[PACKAGE-TREE](../../contracts/PACKAGE-TREE.md) completes the local v1 authoring
contract. [Package directories](../../../packages/README.md) contain real source
pins, literal proposed pkg-mgr Make definitions, POSIX phase drafts, license payloads
and the actual Toybox miniconfig. This is implementation of the authoring tree, not
another package feasibility matrix. It does not claim a complete published
repository, accepted shared profile or build-ready native package.

## What changed and why

Dash keeps the existing source identity and no-patch proposal, fixed real configure
switches and ORIGINS_DOCS yes/no stage choice. Toybox keeps its six-app reference
scope plus bracket alias, explicitly rejects SUID/crypto/zlib additions in the
requested config and keeps uncompressed help. Hidden dependencies, generated config,
optional-library probes and target behavior remain test/admission requirements.
All first-party recipe/config/license input paths fit existing lowercase logical
path grammar; original upstream names remain inside the unchanged archive.

The owner Make/shell interfaces were read, not executed; [owner-inputs.json](owner-inputs.json)
binds their current identities. The definition files reuse source.kv's existing
checksum fields and mk/pkg.mk's phase layout. Required extra environment bindings
are explicitly proposed and not falsely claimed exported by the current owner.
No metadata parser, solver, phase engine, cache or publisher was added here.

Extract and test explicitly exit2 because safe intake and exact target oracles are
not bound. Other phase commands remain unexecuted. No arbitrary tar extraction,
placeholder native SDK digest, successful no-op test, target-on-host execution,
automatic multicall link, provider switch, live-prefix install or service activation
was introduced. Path sanity tests do not claim hostile filesystem isolation.
No source enrollment, owner acceptance or independent review was fabricated.

## Validation and failures

[validation.json](validation.json) retains exact tools/commands/status/log hashes;
[inputs.json](inputs.json) binds dirty repository inputs, excluding generated
validation outputs. Ordinary gate now uses sh -n/ShellCheck on the two phase texts
without executing them. A valid command-substitution/canary recipe stays inert
under syntax inspection; an invalid shell fragment is rejected by the same sh -n.
Source.kv identities match the existing archive receipts; copied GPL text matches
the retained full-text reference. Required local document links and static files
were checked. The ordinary suite still runs the16 source-store cases.

The first ShellCheck attempt flagged SC1007 for an intentionally empty CROSS_COMPILE
assignment. The original input/log is retained; spelling it as an explicit quoted
empty string clears the warning without suppression. No package code ran during
that failure or retry. Source/standards pins, vendor and historical evidence stayed
unchanged. Existing runtime/tooling bytes stayed unchanged except the intended
ordinary checker extension; affected validation is recorded separately from native
acceptance. No upstream, shell runtime or native recipe test result is claimed.

## Simplicity assessment

1. **Simpler alternative:** plain versioned directories with the existing checksum
   format, Make assignments and small shell phase files, checked by existing tools.
2. **Why choose it:** the current requirement is to author the first two vanilla
   packages. Actual upstream switches/configs borrow explicit Portage-style choices
   without importing its resolver/eclasses or another schema. A new metadata parser,
   build runner or generic feature layer would not resolve missing native authority.
3. **Complexity removed:** none from runtime now. Lowercase collected inputs avoid a
   needless source-record grammar migration; direct Bash script invocation avoids
   a second target-specific Make layer for Toybox. No build framework or default
   dependency bundle is imported. Performance/footprint benefits are unmeasured.

Origins owns these definitions and retained inputs; pkg-mgr owns admission,
execution/cache/staging/state; userland owns native provider/SDK acceptance. Partial
build/stage effects must be retained and reconciled by the owner; draft scripts
perform no cleanup. Real compiler/SDK/config/patch/license/test identities and owner
reviews must precede promotion to a complete origins-source-v1 record and publication.

The next work is the existing OR-04 source/SDK/consumer handoff, using these concrete
files. SDK/runtime and bootstrap/archive/text tools precede wider package builds.
Further inert recipe preparation is possible; native execution and admission stay
gated. This does not reopen base membership or lift the NVIDIA desktop gate.
