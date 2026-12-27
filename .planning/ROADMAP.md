# Roadmap

> Archived on 2026-12-17 by [#1](https://github.com/gonz0w/Aether-origins/issues/1).
> [GitHub Issues](https://github.com/gonz0w/Aether-origins/issues) owns all current priorities, decisions
> and continuation. Earlier status and next-action text below is historical.
> See [#2](https://github.com/gonz0w/Aether-origins/issues/2) for paused package work.

## OR-02 / OR-05 / OR-06 — Source approval research

2026-12-17. Research complete. Cam asked how Origins could select upstream
versions, resist compromised releases, track advisories and approve
sources. Codex leads a documentation-only comparison and pilot proposal
from `ed93012` on `codex/origins-source-review-research`. Ground the
recommendation in published distribution practices and actual catalog
coverage. Distinguish missing evidence, affected inputs and supported
exclusions. Include hosting, model boundaries, later build evidence,
withdrawal, authority and next decisions.

No adopted policy, package scans, package changes, tests, builds,
deployment, credential access, new dependency, push or sibling work.
Check references, inventory, catalog counts and whitespace. Require
separate read-only review before local integration. Retain compact
research checks in ignored `work/source-review-research` under 2 MiB.
The [comparison and pilot](../docs/research/SOURCE-APPROVAL.md) propose
an inventory report before infrastructure. A local report reuses
existing metadata, keeps approval separate and avoids an additional
service. No model or network scanner receives approval authority.
Locally integrated `160541f53e93f45f8d2bb2feaff42f5d8d1e5678`.
The lead checked cited practices, catalog counts, inventory, local file
links and whitespace. A separate read-only `temper_reviewer` peer agent
found no blockers on tree `2360afeb488dbeeb80ea0915438d24e3760a8e53`.
The proposed next item is a report-only pilot for fzf, Helix and dash.
Cam retains policy and deployment decisions. No scan or clearance occurred.

## OR-04-B05 — Rust, Go and Helix source catalog batch 3

2026-12-17. Complete. Cam requests vanilla dependencies for the
cataloged Rust and Go programs and offline Helix grammar sources.
Codex leads on `codex/origins-catalog-03` from `eca6267`. Read the
pinned release manifests as data. Keep exact upstream versions, hashes,
revisions, grammar subdirectories and consumer relationships. Group
dependency inputs separately from top-level package choices. Document
unavailable inputs and distinguish upstream checksums from measured bytes.
No patches, new resolver, package execution, toolchain installation,
sibling work, push or change to trust or base membership.

Cam defers builds and tests, including the ordinary suite. Review only
source identity, catalog consistency, scope, inventory and whitespace.
Require separate review before local integration. Lead retains compact
receipts (32 MiB) and offline inputs (up to 4 GiB) in private ignored
`work/catalog-03` for the later batch. Limit each archive to 80 MiB,
eight simultaneous transfers, 60 seconds each and 1 GiB transient.
Keep failures, release only verified disposable copies and preserve
unique inputs.

[Batch 3](../packages/inputs/README.md) records 1,680 crate versions,
329 required Go module versions and 233 more versions with checksum
history. The 247 Helix grammars share 243 revision archives. The
original gotmpl URL returned 404. The upstream repository supplied
the exact commit. The Rust source bundle exceeded the object limit.
Keep the release commit archive, matching Cargo and backtrace sources
and the [recorded LLVM revision](../docs/evidence/catalog-03/observations.json).
No inferred compatibility with the earlier LLVM candidates.

Use inert indexes because crate versions and module paths overlap across
consumers. Individual top-level package selections would lose the locked
relationships. Keep the existing store and defer resolver, vendor layout
and native build work.

Locally integrated `8fb1db445299ef05a155fb9bbec85b13740fe425`.
A separate read-only `temper_reviewer` peer agent found no blockers on
tree `cf93ef6273e900be1226adecde220a9324d8f3ac`. The lead verified
the 13 staged files, consumer mappings, stored bytes, local links,
inventory and whitespace. Retained 3,158 private objects (970,414,480
bytes) in `work/catalog-03/store` and verified them again after
releasing temporary duplicates. No builds or test suites ran. Next
source work is Rust bootstrap and remaining submodule inputs within
the object budget. Review the vendor layouts before the combined job.

## OR-04-B04 / B05 — Headless source catalog batch 2

2026-12-16. Complete. Cam requested vanilla developer dependencies,
shell utilities, diagnostics and system administration packages. Codex
leads from `e2d524b` on `codex/origins-catalog-02`. Add source-only
candidates in those four groups under the existing package contract.
Keep overlapping providers optional and preserve prior pins. No new
base selection, service activation, patches, recipes, sibling work or push.

Check each unmodified upstream archive against a comparison digest,
record its size and SHA-256, and omit unverified or oversized inputs.
Review the inert records, catalog links, counts, inventory and staged
diff together. Cam explicitly defers builds and testing, including the
ordinary test suite for this batch. Require separate review before local
integration. Do not infer eligibility, authentication or native support.

Lead owns `work/catalog-02` with 16 MiB for retained metadata, commands,
hashes and failures. Stream archives without retaining them, at most
80 MiB each, four requests at once and 60 seconds per transfer. No
extraction or execution.

The [second catalog](../packages/HEADLESS-CATALOG.md) covers 36 developer
dependencies, 20 shell utilities, 16 diagnostics and 12 administration
tools. All 84 [measured archives](../docs/evidence/catalog-02/observations.json)
matched the expected digests. GNU mirror transfers recovered 13 direct
download timeouts. Versioned source records stay independent of the five
recipe drafts. Keep licensing, offline dependencies, recipe work and the
combined build and execution job open.

Locally integrated `510d1285bccb15ecd33ae2806df4cee20efd2e9d`.
A separate read-only `temper_reviewer` peer agent found no blockers on
tree `6dcb647c3be7e731f53ff462b8523232bf353fd9`. The lead matched the
90 staged files to the reviewed tree, checked the 84 measurements,
catalog links, inventory, counts and whitespace, and retained private
receipts under `work/catalog-02`. No builds or test suites ran.

## OR-04-B04 / B05 — Headless source catalog batch 1

2026-12-16. Complete. Cam prioritizes populating Origins and defers
package builds and execution tests to a later combined job. Codex leads
on `codex/origins-catalog` from `88f6660`. Cover the selected interactive
tools (B05-20–24), pager and elevation candidates, Python, CMake, Meson,
archive, compression, patch and transfer candidates (B05-10, 12–16)
and direct support libraries. Use the existing source-only layout and
guide. Preserve upstream bytes, every older pin and deferred authenticity.
No new schema, recipe execution, package admission, desktop, installer,
sibling changes, external publication or guest work.

Require an exact upstream archive size and SHA-256 with comparison
evidence. Omit mismatches and unmeasured inputs. Check records, links,
inventory, whitespace and the ordinary offline gate once per delivery.
No per-package builds. Require separate review and local integration.
Lead owns ignored `work/catalog-01` with 512 MiB transient, 80 MiB per
archive, 16 MiB compact evidence. Stream for measurement where possible.
Keep commands, identities, observations and failures, remove only owned
inactive intermediates after verification.

[Catalog batch 1](../packages/README.md#headless-source-candidates) adds
32 source-only candidates. All 32 streamed archives matched comparison
digests. The bundled Helix release exceeded the size limit. The smaller
25.07.1 tag matched Flathub, with grammar sources still outstanding.
The original Readline archive is 8.3 without downstream updates.
Use the existing eight fields and one [comparison record](../docs/evidence/catalog-01/observations.json)
for the batch. There is no new runtime, option language or test harness.
The next catalog work is offline inputs for the Rust and Go tools and
Helix grammars. Keep build qualification in a later combined job.

Locally integrated `96e97242d408eab15b331611f9b799c93dcfe5a7`.
A separate read-only `temper_reviewer` peer agent examined all 37 files
on tree `c0582c8dfb0485af23ad6675f52d52dc8a71abae` without findings.
The lead checked 32 records against the comparison inputs, verified
the staged and integrated tree identities and retained compact receipts
in `work/catalog-01`. The ordinary offline gate, coverage, local links
and whitespace passed. No archives were saved or executed.

## OR-04-B02d / OR-07-B01d — GNU Make guest handoff

2026-12-16. Complete. Cam approved merging [Aether PR #346](https://github.com/gonz0w/Aether/pull/346)
for [#341](https://github.com/gonz0w/Aether/issues/341). Codex leads the local
handoff on `codex/make-guest-handoff` from `5eccf2d`. Update the pkg-mgr
guide and DOC-45. Compare all four current previews with the registered
records, payloads and disk identities for the reviewed squash tree.
Distinguish the earlier guest trial from the merged host and linked checks.
Run the focused choices tests, ordinary gate, coverage, links and whitespace
within 300 seconds. Require separate review before local integration.
Keep compact receipts in `work/origins-choices/merged346-*` within the
existing 16 MiB budget. No recipe, installer, trust or release changes,
new guest runs or Origins publication.

[Ready PR checks](https://github.com/gonz0w/Aether/actions/runs/49892081479)
and [main checks](https://github.com/gonz0w/Aether/actions/runs/49892446956)
passed. The [squash commit](https://github.com/gonz0w/Aether/commit/eff79426912fbcf0638cdb1aed3373df692617f4)
matches reviewed tree `9edea522d0fb84f889bb6c8ae276ac1002160687`.
All four previews matched the retained stage receipts, distinct v2
registrations and the independently checked disk and stored-object
hash pairs. The executables matched across builds. Lean alone omitted
the manual. Only corrected selected the patch. The [guest handoff](../docs/PKG-MGR.md#configurable-gnu-make-in-a-development-guest)
separates the 16 successful boots on `45497de` from the final host and
linked checks. Replacement, arbitrary overlays and recipe execution
remain outside this profile. The compiler and installer retain their
separate scopes.

Local handoff `cb419bfd9f3dbcdba9ef686848cfe9e38ff025f5` passed nine
focused cases, 86 ordinary tests, local link checks, coverage (44 rows
mapping 127 tests) and whitespace checks. A separate read-only
`temper_reviewer` peer agent found no blockers on patch SHA-256
`685d245d2b2f8fc404944748996ab26b738ffb9ccf85ef25d878b98370dcf6b6`.
The lead verified the inputs, tools and check logs. Keep the compact
comparison and check records under `work/origins-choices/merged346-*`.
Further guest runs require a new decision. The remaining dash, Toybox,
dependency and user overlay cases require separate scope.

## OR-04-B02c / OR-07-B01c — GNU Make registration handoff

2026-12-16. Cam approved merging [Aether PR #321](https://github.com/gonz0w/Aether/pull/321)
for [#319](https://github.com/gonz0w/Aether/issues/319). Codex owns the
local handoff on `codex/make-registration-handoff` from `b8cf49c`.
Update the [pkg-mgr guide](../docs/PKG-MGR.md#private-gnu-make-registration)
and DOC-45. Check the merged tree, all four current previews and the
retained receipts against the v2 records, staged files, modes and
unchanged world. Confirm distinct records even for identical executables.
Run focused choices, the ordinary gate, coverage, links and whitespace
within 300 seconds. Require separate review before local integration.
Retain compact evidence in the existing 16 MiB budget under
`work/origins-choices/merged321-*`. No package edits, guest execution,
installer work, release changes or Origins publication.

[Ready PR checks](https://github.com/gonz0w/Aether/actions/runs/49857923749)
and [main checks](https://github.com/gonz0w/Aether/actions/runs/49858279304)
passed. The [squash commit](https://github.com/gonz0w/Aether/commit/e9415cf48fb281bc5ca2066bb6be4bda8a9be053)
matches reviewed tree `f8ccd992350ba7668b115b455a16a92da410ff21`.
The Make builder, registration helper, publisher and state script match
the four offline trials. All four previews matched the retained receipts
and their v2 records. The executable was identical across builds, lean
alone omitted the manual and each record had a distinct digest. The
registration left world unchanged. These host checks grant no native
installation or overlay replacement authority. The remaining dash,
Toybox, dependency and user overlay cases below stay open.

Local handoff `3a393844cb8b433f188a320cf607973fbb6c67bf` is complete.
Nine focused cases, the 86-test ordinary gate, local file links,
coverage (44 rows mapping 127 tests) and whitespace passed. A separate
read-only `temper_reviewer` peer agent reviewed patch SHA-256
`6d5c0d438d7ad9676bed4f342200712f1da95cbd05b4ba61fedbd2c54fcb15e5`
without findings. The lead verified the input, tool and log hashes.
Keep the comparison and check records under `work/origins-choices/merged321-*`.

## OR-04-B02b / OR-07-B01b — GNU Make choice handoff

2026-12-16. Cam approved merging [Aether PR #316](https://github.com/gonz0w/Aether/pull/316)
for [#313](https://github.com/gonz0w/Aether/issues/313). Codex owns the
local handoff on `codex/choices-make-handoff` from `dc4f510`. Update the
[pkg-mgr guide](../docs/PKG-MGR.md#private-gnu-make-build) and DOC-45.
Compare the merged tree to the reviewed candidate and four current
Make previews to the retained private build receipts. Check the
manual, executable, COPYING and selected correction. Run focused cases,
the ordinary gate, coverage, links and whitespace within 300 seconds,
with separate review before local integration. Use the existing ignored
evidence budget under `work/origins-choices`. No package, installer,
runtime, release, policy or remote Origins changes.

The [ready PR checks](https://github.com/gonz0w/Aether/actions/runs/49814440944)
and [main checks](https://github.com/gonz0w/Aether/actions/runs/49814857844)
passed. Squash commit `aa844874781726336f25dfad340f1651a1fb4d21` matches
the reviewed tree `8e8de881d6a8cb26e78ed1dadbb70283ed24f7ed`.
The merged builder matches the one used for four offline cross-builds
on the earlier Aether base `185fe18`. All four previews from `dc4f510`
matched the retained inputs and selections. Default kept upstream
`build.sh`, lean omitted only the manual and explicit `+docs` restored
it. Only `+grep-status` changed the script. In the error probe it
propagated statuses 2 and 127 before compilation. The four staged
executables matched. No guest or installation test used these stages.

Local handoff `f0310627ff5ef25c41efaa3eb766b85612b19a43` passed the
nine focused cases, ordinary gate (86 tests), local links, coverage
(44 rows mapping 127 tests) and whitespace. A separate read-only
`temper_reviewer` peer agent approved patch SHA-256
`ea0637879549d51f472075b49e52163bdf449b20a8a43af98f9dda032629f5b9`
without findings. The lead verified the input, tool and log hashes.
Keep the comparison and check receipts under
`work/origins-choices/merged316-*`.

This covers one named correction and a manual choice. OR-04-B02 still
needs the dash and Toybox cases and dependency checks. OR-07-B01 still
needs a user series with explicit replacement approval and rejection
tests. Select a separate pkg-mgr case before registration or execution
of user overlays. The earlier inspection handoff follows.

## OR-04-B02a / OR-07-B01a — Package flags and patch overlays

2026-12-16. The read-only consumer is on Aether main. Cam approved
[PR #312](https://github.com/gonz0w/Aether/pull/312), which closed
[#306](https://github.com/gonz0w/Aether/issues/306) and
[#310](https://github.com/gonz0w/Aether/issues/310). Codex owns the
local handoff update on `codex/choices-consumer-handoff` from `cce1f2c`.
Acceptance requires matching the merged tree and paired preview results
to [the consumer guide](../docs/PKG-MGR.md#package-choice-preview),
the ordinary gate, coverage, link and whitespace checks within
300 seconds and separate review before local integration.
Use the existing private evidence budget below. No changes to packages,
the installer, build policy or release pins.

The [PR checks](https://github.com/gonz0w/Aether/actions/runs/49799392001)
and [main checks](https://github.com/gonz0w/Aether/actions/runs/49799673081)
passed. Squash commit `185fe181fed9778626bd8310c1c12f2734aaf484` has
the reviewed tree `8773ee8e5a6df88f1a96a635c7160c6a0782bc9f`.
Local checks paired 15 previews across five drafts with pkg-mgr and
rejected a changed overlay patch under both default and lean profiles.
These results cover inspection. The GNU Make handoff above records
the subsequent build evidence and remaining work.

Origins handoff `0714db3a8f7e5688e3349087c9f5bb02cbc2b42a` passed
the nine focused cases and the ordinary gate (86 tests), local links,
44 coverage rows mapping 127 tests and whitespace. The separate
read-only `temper_reviewer` peer agent found no issues on patch SHA-256
`c43751a2444c39fbf31487ff31c4ebaf758eed11b2620ba6a7b61e31f40d114d`.
The lead checked input, tool and log hashes. Receipts are under
`work/origins-choices/merged312-*`. No native or release acceptance.

2026-12-15. Local preview complete. Cam requested USE-style choices and explicit
patch overlays while retaining vanilla defaults and protecting installer
work. Codex leads on `codex/origins-use-overlays` from `da32f43`.
Deliver one local authoring preview for the five existing drafts. Expose
package defaults, a lean manuals choice and per-package overrides,
fixed upstream settings, the two named research corrections and one
explicit, externally pinned, user-maintained patch series per preview.
Bind exact package, source record, recipe, configuration, notice inputs,
options and ordered patches. Keep patch selection separate from execution.
No package code during inspection, new dependency solver, release format,
trust, replacement, cache, installation, build, sibling or installer changes.

First write failing host controls. Expect no patches or ambient selection
by default, deterministic output, explicit reasons and unchanged inputs.
Compare manual choices with private synthetic dash and Make stage effects,
including mandatory notices. Check both corrections against existing pins.
Reject unknown, conflicting or constrained flags, wrong package, stale
base, changed order or bytes, missing or duplicate patches, link/path
escapes, malformed metadata, excessive inputs and implicit composition
without emitting a plan. Exercise only the existing first-party synthetic
phase scope. Run focused tests, ordinary checks, coverage, links and diff
within the 300-second gate and obtain separate review before local
integration. Stop for repeated unexplained failure. Codex owns 16 MiB of
logs under ignored `work/origins-choices` and 1 MiB of checked evidence
(645 GiB free). Retain compact receipts and failures for review. Clean
only successful disposable test roots. Next compare the handoff against
pkg-mgr ownership and identify remaining consumer decisions.

Verify the patch handoff independently of the preview. Use the existing
reviewed Make and Toybox corrections, previously pinned host patch tool,
exact retained preimages and recorded result hashes only. Replay one
user series example and both named selections against disposable copies,
with one 15-second call per selected patch, no fuzz, no offsets and no
package execution. Retain failure roots and logs within the same budget.
Recheck untouched originals and compare selected patch order before
acceptance. Do not enable application of arbitrary user patches.

The [preview](../packages/CHOICES.md) borrows explicit package-level
toggles from Portage. Raw environment variables alone cannot explain
defaults, reject conflicting choices or bind overlay order. One pinned
catalog and the existing stage controls avoid another recipe language,
dependency resolver or copied package tree. No existing path can be
removed because the consumer still needs its original recipe inputs.
The [three comparisons](../docs/evidence/choices/RESULTS.md) matched
the prior file hashes. The initial test recorded the missing preview.

The [consumer boundary](../docs/PKG-MGR.md#package-choice-preview)
was checked against public Aether `8a3ad71` using read-only Git objects.
At that checkpoint [Aether #47](https://github.com/gonz0w/Aether/issues/47)
still required a scoped child issue for consumer work.

Accepted Origins revision `9a0b27d4dbcded5ce413c9ad5b3d6bf1d04e10d3`.
The separate read-only Codex `temper_reviewer` peer agent (Sol/high
requested, runtime settings and client version unverified) reported no
blockers on patch SHA-256
`1b91148944e241ed5abb9fe67d3346bb160289791da545d625cca4c5a1aa89d9`.
Lead confirmed the committed patch, 18 changed inputs, log and tool
hashes, five vanilla previews and all three patch comparisons. The nine
focused cases passed, as did 86 ordinary tests, 44 coverage rows mapping
127 tests, links and whitespace. The private red run, comparison logs and
gate manifests remain under `work/origins-choices`. No public issue,
installer or consumer change followed from this local review.

## OR-04-B05 — Developer package issues

2026-12-13. Cam requested a developer package queue and the first package
work. Origins owns upstream pins, recipes, options, patches, notices and
consumer handoffs. Each row is a child of OR-04-B05. Order is by dependency,
with the offline C build first. "Planned" allows source research within
[base scope](../docs/BASE-PACKAGES.md). Select a finite delivery before
implementation. Each package still needs reviewed source and license,
reproducible offline inputs, a private payload, negative tests and owner
verification on Aether before counting as available. Keep every recipe
vanilla by default. Record any necessary patch separately. No installer,
live-prefix, desktop, service, platform or admission changes follow here.

| Issue | Package and state | Next work, dependencies and acceptance |
| --- | --- | --- |
| B05-01 | C build witness, host link checked | Map the target SDK and prove two source files, a static library and a link. Repeat natively after 02–05 with known output, no host fallback and a failed build. |
| B05-02 | LLVM source intake, [ten archives inspected](../docs/evidence/llvm-review/RESULTS.md) | Resolve signer authorization and licensing for 03–05 and 09. Review bounded xz intake for compiler-rt first. |
| B05-03 | Clang and resource headers, planned | After 02, separate bootstrap tools from the Aether compiler. Compile 01 using only declared target headers. Reject ambient host includes. |
| B05-04 | LLD, llvm-ar and llvm-ranlib, planned | After 02, bind linker and archive tools to 03. Check indexed archive, static link and rejection of missing symbols in 01. |
| B05-05 | musl and compiler-rt, [SDK receipts compared](../docs/evidence/make-disk/RESULTS.md#guarded-sdk) | Check the [vanilla builtins proposal](../packages/LLVM.md#vanilla-compiler-rt-builtins) and ABI providers for the C witness. Qualify the target headers, guarded libc and startup objects, then link 01 without host objects. |
| B05-06 | GNU Make 4.4.1, development import and cold version probe passed | See [B05-06b](#b05-06b--make-disk-handoff). Native builds need the shell, toolchain and build-directory access for the C witness. |
| B05-07 | Shell and build utilities, grep and cut tested on home input | Follow the [native handoff](#b05-07c--toybox-package-inputs-and-native-handoff). Require fail-closed Make and manifest callers before build use. Prove quoting, exit status and usable generated headers with the existing dash, mawk and Toybox inputs. |
| B05-08 | pkgconf 3.0.11, host reference checked | Draft the C build after 05–07. Test pkg-config compatibility, static private dependencies, version failure and isolated target search. |
| B05-09 | libc++, libc++abi and unwind runtime, planned | After 02–05, bind a matching C++ runtime and test linking and exception handling for the chosen toolchain. |
| B05-10 | Python 3.14.11, source pinned | After 03–07, close the interpreter and module dependencies. Keep build Python distinct. Run an offline generator and reject missing modules. |
| B05-11 | Ninja 1.13.2, source pinned | After 09–10, separate host bootstrap from installed Ninja. Rebuild a changed input in a small graph and propagate failed commands. |
| B05-12 | CMake 4.5.1, source pinned | After 06 and 09, pin bootstrap dependencies. Configure 01 offline without downloading or probing host libraries and drive a Make or Ninja build. |
| B05-13 | Meson 1.12.1, source pinned | After 08, 10 and 11, pin Python requirements. Build 01 with wrap downloads disabled and reject missing dependencies. |
| B05-14 | Archive, compression and patch tools, candidate sources pinned | Audit actual recipes for tar, gzip, xz, zstd and patch needs. Verify exact extracted content and reject path escapes and stale patch bases. |
| B05-15 | curl 8.24.0, source pinned | After 05–08, identify TLS and CA inputs. Check an authorized local transfer and failed certificate validation without enabling recipe downloads. |
| B05-16 | SSH client, OpenSSH 10.6p2 source pinned | Identify crypto, terminal and key inputs. Require host verification and key-only client checks with an isolated peer. Exclude daemon setup. |
| B05-17 | Git, conditional | Keep outside the default base unless a required workflow needs it. Evaluate a local repository first and identify optional 15/16 transports. |
| B05-18 | Rust 1.100.1 release commit and three locks collected | Resolve bootstrap compiler, LLVM, remaining submodules, target standard library and C runtime. Compile and run a tiny offline Rust program on Aether. |
| B05-19 | Cargo 0.101.0 source and locked crates collected | After 18, prepare a vendor tree and test offline locked resolution. Reject missing crate inputs. |
| B05-20 | Helix 25.07.1, grammar sources and locked crates collected | Extend OR-08-P15 after 19. Build selected grammars and stage runtime data for offline editing without plugins or language servers. |
| B05-21 | ripgrep 15.2.0, source pinned | Extend OR-08-P02 after 19. Check recursive matches, ignore rules and optional PCRE2 selection. |
| B05-22 | fd 10.5.0, source pinned | Extend OR-08-P03 after 19. Check traversal, link handling and denied paths. |
| B05-23 | bat 0.26.1, source pinned | Extend OR-08-P04 after 19. Check offline syntax assets and pager-free output without a Git requirement. |
| B05-24 | fzf 0.74.3, Go source and module inputs collected | Extend OR-08-P05. Resolve Go bootstrap and offline module layout. Check terminal restoration on selection and cancellation. |

### B05-02a / B05-05 — LLVM archive and builtins review

2026-12-15. Archive review complete. Codex led from `b480114` on
`codex/or04-llvm-archive-review`. Following the Make disk handoff,
determine what the ten pinned 21.1.8 archives actually contain and what
the x86-64 compiler-rt builtins would require. Use existing local
archive, signature and key snapshots only. Compare sizes and digests
before inspection, recheck signatures offline, inventory member types,
paths, links, case collisions and notices, and read build definitions as
data. Reject changed or truncated originals before streaming. Compare
observations with the existing intake limits and record mismatches.
Do not materialize a source tree, execute upstream code, change pins,
enroll a key, decide licensing, build or install packages, or touch Aether.

Use the existing host tools. Bound each xz scan by its recorded tar size,
200,000 members and 120 seconds. Codex owns up to 16 MiB of compact
logs under ignored `work/or04-llvm-review` and 1 MiB of checked evidence
under `docs/evidence/llvm-review` (633 GiB free). Keep historical and
failed evidence. Remove only disposable test inputs created for this
review. Stop on source drift or repeated unexplained failure. Require
focused comparisons, ordinary checks and coverage within the 300-second
gate, link and diff checks, and separate review before local integration.
Identify what can proceed and what requires owner approval.

The [measurements](../docs/evidence/llvm-review/RESULTS.md) identify
per-package limits without adding an extractor. The existing upstream
[standalone build](../packages/LLVM.md#vanilla-compiler-rt-builtins)
offers a smaller first test than a new recipe or patch. Retain the
offline replay as evidence only. Reuse the existing source checks.
B05-02 and B05-05 remain open. Obtain owner agreement on source use
and review the license and extraction plan before any build.

Accepted Origins revision `fd0b35cdb5842c031c44685b27f7fb89dc23e2b5`.
The independent `temper_reviewer` peer agent (Sol/high requested,
runtime settings and client version unverified) suggested aligning the
replay instructions with the Python 3.10 minimum. After that correction,
the reviewer found no blockers on patch SHA-256
`c07f14f422e0f83c6d7b4017c84aa67f5cc472f572a1ea62680762a43abf462c`.
Lead verified the committed diff, all seven inputs, tool and log hashes,
byte-identical replay, independent compiler-rt listing, 12 import tests,
77 ordinary tests, 42 coverage rows mapping 118 tests, links and whitespace.
Private manifests and logs remain under `work/or04-llvm-review`.

### B05-06b — Make disk handoff

2026-12-15. Handoff complete. Codex led on `codex/or04-make-disk-handoff`
from `2d8d11d` following the approved Aether PR #296 merge. Reconcile the
Origins package guide and consumer handoff with the verified system tree.
Check the exact inert source record against the independent trial pin.
An edit that preserves the archive digest but changes record bytes must
fail that comparison. Keep the original bootstrap evidence, default
recipe, pins and source deferral. No installer, new guest, upstream
execution, distribution or runtime changes.

Verify the merged tree, intake receipt, four-boot disk lineage and
detached version result. Run the Make intake tests, ordinary suite and
coverage within the 300-second total gate, check links and whitespace, then
obtain separate review before local integration. Codex owns private
logs under `work/or04-make-disk` (8 MiB, retain compact evidence after
review). Identify the remaining native build prerequisites by comparing
the retained SDK member hashes with the service and Make receipts and
the Origins musl source pin. Check that omitting a startup object changes
the manifest digest. This is a read-only comparison for B05-05.

[Results](../docs/evidence/make-disk/RESULTS.md) cover Aether's
[merged consumer](https://github.com/gonz0w/Aether/pull/296) and the
detached cold boot at `50f2505`. The previous field checks accepted
reordered metadata. Checking the reviewed digest in the existing test
catches drift without a new format, runner or sibling dependency.
The SDK and service agree on 231 entries. B05-06 remains blocked for
builds by the version-only launch policy, child process and build-tree
access, and B05-02–05 and 07. Resolve LLVM signer and license review
before using compiler sources. No general native execution is selected.

Accepted Origins revision `3a230e2aa8939327a3f54faac011ea7528a70909`.
An independent read-only `temper_reviewer` peer agent (Sol/high
requested, runtime settings unverified) found no blockers on patch
SHA-256 `61de6a4429030dbf6d2a40026889d8c63675758b2959bfb2762e2febb875ed3d`.
Lead confirmed the committed patch, 11 changed inputs, receipt checks,
reordered-record rejection, both Make tests, 77 ordinary tests, 42
coverage rows mapping 118 tests, links and whitespace. The earlier
field-only result and corrected rejection remain in the private logs.
Source authentication and the parent native build remain open.

### B05-06a — GNU Make 4.4.1 source and bootstrap

2026-12-13. Cam requested GNU Make as the next package. Research complete, native use blocked.
Codex led on `codex/or04-gnu-make-bootstrap` from b7337e5.
Use the existing archive pin and intake code. Check the detached
signature and independently compare the fingerprint. Keep signer
authority, recipe exceptions and native admission separate. Require
approval for any new trust or patch decision. No sibling edits,
installation, deployment, publication or implicit host fallback.

Cam approved isolated offline research builds of the exact pinned
4.4.1 bytes despite EXPKEYSIG and testing an opt-in grep correction
on a separate copy. Preserve vanilla. No signer enrollment, default
patch, distribution or release approval. Compare the C witness with
the guarded SDK and existing development provider profile, link only.

Reject tampered archives and signatures, links, unsafe paths, changed
bootstrap inputs and unexpected header decisions. Preserve vanilla.
Test the real bootstrap with a prior header, match, miss and error
before accepting a correction. After source and execution gates, use
the existing recipe and C witness in private scratch. Require version,
notices, docs on/off, 42, no-op, changed header 43, compiler failure
and absent header. Distinguish host proof from a guarded Aether SDK
fit and actual native execution. No substitute syscall providers.

The first configure picked up host g++ and staging under umask 077
left the license and manual at 0600. Require an explicit CXX input
(false for C-only), no ambient compiler, 0755 binary and 0644 data
under the private stage. Test missing CXX and both docs choices before
repeating the C-only builds. Check the ELF with the owner parser only.

Lead owns work/or04-make (1 GiB, 660 GiB free) and compact evidence
under docs/evidence/make-bootstrap (8 MiB). Retain signed inputs,
commands, identities, logs and failures. Remove only generated scratch
after review. Bound fetches to 60 s each, build stages to 300 s each
and ordinary checks plus coverage to 300 s. Inspect any failure before
one explained correction and checkpoint repeated uncertainty. Require
focused tests, whitespace, affected lint and separate review before
local integration. B05-03–05 and B05-07 still gate native use.

[Results and failures](../docs/evidence/make-bootstrap/RESULTS.md).
Host 4.4.1 completed the offline witness. The guarded SDK linked both
the fixture and Make. Corrected and vanilla target bytes matched. Make passed
layout before and after stripping (98 backing pages). No target execution.
Aether must approve a fourth record, capacity and launch policy. The 296,016-byte stripped Make exceeds 176 KiB
before notices. No installer changes or increases approved. Require
an owner path for recipe processes, build-tree I/O, timestamps and
failure handling. Retain signer, license, B05-03–05 and 07 gates.

**Accepted for local integration** at
`3a44b701f1a15bf811fca69a3e75d6a2dc440d6e`. Separate read-only
`temper_reviewer` peer review (Sol/high requested, actual settings
unverified) found no blocking defects on diff SHA-256
`cc13729b76a085952a2593b6cf1f9a0c8b233639bd8212fdc58a655d665e7087`.
The committed diff matched. The reviewer inspected the logs, binaries
and 76 inputs (manifest retained locally, see the [public summary](../docs/evidence/make-bootstrap/RESULTS.md)) without
rerunning upstream. Lead verified those hashes, 77 ordinary tests,
coverage (42 rows, 118 discovered tests), shell lint and whitespace.
A first post-check looked for raw configure logs in the normalized
copies. Reading the three original probe logs under work/or04-make
verified all 33 raw digests and their normalized copies.

Keep the signed inputs, generated trees, private payloads and failed
evidence for owner review. The root remains within budget at 190 MiB.
Automatic approval review declined deletion of the two generated Zig
caches without a specific owner cleanup boundary. Nothing was removed.
The unchanged upstream script is simplest but replaces a valid header
after a read error. The optional one-branch fix avoids a second
bootstrap, custom extractor and patch selector.

### B05-07c — Toybox package inputs and native handoff

2026-12-13. Cam approved the scoped Toybox read correction and single
object with two launch names under the proposed development limits,
then requested integration. Codex leads the Origins side from 3f77079
on `codex/or04-toybox-handoff`. Keep the package tree usable as the
source of build inputs. Stage the exact reviewed patch beside the recipe,
record how to select it for the development image only and reconcile
the [system results](https://github.com/gonz0w/Aether/issues/253)
with the vanilla baseline. No new recipe engine, upstream execution,
installer, release, source admission or general command access.

Check the version, archive, patch, preimages, results, miniconfig and
notices against the system build. Reject changed patch or source bytes.
The synthetic default patch phase must leave source unchanged even
with the optional patch present. Keep evidence in docs/evidence/dev-handoff
(8 MiB limit, over 650 GiB available). Use private disposable copies for
the patch check. Retain identities, logs and failures. Allow 300 s for
the ordinary gate and coverage, inspect any failures before one correction
and stop on repeated uncertainty. Require a separate review of the exact
diff, lead verification and local integration. External publication of
Origins needs a confirmed destination. Aether owns its own PR and CI.

Reuse the system builder's existing flag. A link into old test evidence
alone would leave a package checkout without its correction. The single
package file and a digest check avoid a new option parser or installer.
Aether still needs native read and write fault checks and a safe Make
caller before these tools can support the actual build workflow.

**Integrated locally** at `bba8e730a430d4dbc2ca33753ad4efad158c7029`.
The separate `temper_reviewer` peer agent (Sol/high requested, runtime
settings unverified) found no blockers on diff SHA-256
`3f68be4426cfb376a6e81856801434c28bcdbfecbd7581afdd0fb455f2439c1f`.
The lead confirmed the [input and log hashes](../docs/evidence/dev-handoff/validation.json),
patch drift checks, 75 ordinary tests, coverage, whitespace and exact
tree `ab4943c6fe31420dedd8682cb04953de08f10a1f` on local main.
On 2026-12-13 Cam selected [private GitHub hosting](https://github.com/gonz0w/Aether-origins)
for development and deferred local hosting until release planning.
Codex replaced the unused Forgejo URL with this GitHub origin and pushed
only `main`. The initial remote head and tree matched local `b82100a`.
The local roadmap remains the tracker. Source admission and build-caller qualification remain
open under B05-07. The Aether delivery is tracked in
[#250](https://github.com/gonz0w/Aether/issues/250) and
[#253](https://github.com/gonz0w/Aether/issues/253).

### B05-07a and B05-07b — Read errors and package capacity

2026-12-13. Cam approved an isolated comparison, followed by capacity
design. Codex leads from 69d5409 on `codex/or04-read-comparison`.
[Aether #250](https://github.com/gonz0w/Aether/issues/250#issuecomment-7682948796)
owns the guarded SDK, fresh vanilla and opt-in target fits, wc control
and host controls on a separate branch. Require exact patch inputs and
outputs, unchanged selection, ordinary output, grep status 2 and cut
status 1 on late reads. Preserve failed controls. Check whether callers
stop on errors and keep failed manifests private. Compare single and
duplicate payloads against current framed, aggregate and execution
bounds. No installer, runtime, grant, limit, patch adoption or release
change. No package code execution here.

Retain compact inputs, calculations, commands and logs under
docs/evidence/dev-compare (8 MiB budget, over 650 GiB available).
Run focused calculations, ordinary checks (300 s), coverage and diff,
inspect failures before one correction, stop on unexplained repetition.
Separate review and lead verification of the exact candidate precede
local integration. Record blockers and owner decisions here.

The [comparison](../packages/base/toybox-dev/0.8.14/README.md#isolated-comparison)
and [capacity proposal](../docs/PKG-MGR.md#capacity-for-two-commands-in-one-package)
supersede the earlier request to try the correction. The local
[system checkpoint](https://github.com/gonz0w/Aether/issues/250#issuecomment-7683126909)
is 4d48bc5 on the isolated worktree, with a separate review. Public
main moved through storage #252 independently. Compare against current
main again before integration. Only the generated config time differed
between fits. The initial host recorder shadowed its results path.
Both failed attempts and corrected receipts remain in the worktree.
The [one-time capture](../docs/evidence/dev-compare/capture.py.txt)
checked retained inputs before generated trees were retired. Replay
the calculations from the root with
`python3 -B docs/evidence/dev-compare/capacity.py.txt`.

| Child | At the comparison checkpoint |
| --- | --- |
| B05-07a | Corrected host statuses and real fixture publication passed. The Make header branch still permits an error. Review the Toybox exception separately and select a fail-closed bootstrap approach with B05-06 before testing the actual bootstrap. Keep vanilla recipes. |
| B05-07b | One shared stripped object with two exact bindings fits the proposed Owner page budget on paper. Cam decides on the representation and development-only resource proposal. Require exact serialization, native caller inputs, grants, fault, interruption and cold checks before admission. |

The simpler two-copy stage remains appropriate for Origins. It cannot
fit the development storage ledger even alone. A single verified
payload removes duplicate storage without links or a general dispatcher.
The opt-in comparison reuses the same builder and leaves wc separate.

**Comparison and design integrated locally** as
`54b90404acc153da883279b7303a60b29fbd2e5a`. The separate
`temper_reviewer` peer agent (Sol/high requested, runtime settings
unverified) found no actionable findings on Origins diff SHA-256
`414d9fe17e9d825af13ce190c0ef293bcfb457ad71127197826f08c7481a8478`.
The lead verified the [inputs and logs](../docs/evidence/dev-compare/validation.json),
tool identities, deterministic sizing replay, retained receipts and
committed tree. All 74 ordinary tests, coverage and diff checks passed.
The decisions were open at that checkpoint. See [B05-07c](#b05-07c--toybox-package-inputs-and-native-handoff) for the subsequent approvals.

### B05-07 / B02 — Aether development fit and stage

2026-12-13. Cam requested isolated Aether work starting with grep and cut.
Origins lead Codex on `codex/or04-toybox-stage` from 8fc110d. The public
[Aether fit](https://github.com/gonz0w/Aether/issues/250) owns the
independent system build and its bounded checks. Keep installer work,
image, limits, grants, release pins and upstream bytes unchanged. No
private inputs in the public tree. Use the existing first-party stage
draft on disposable copies of the verified unstripped ELF, LICENSE,
.config and headers. Bind miniconfig, source, dispatch, builder and
compiler to the fit. No upstream script or binary execution in Origins.
Require two single-link mode 0555 files, exact content and notices,
no other files. Reject altered identity, a repeated stage and a stale
or mismatched consumer. Keep this separate from recipe activation.

Use a fresh private directory under work/or04-dev-tools, 8 MiB maximum
with over 660 GiB free. Lead retains compact commands, hashes, failures
and outcomes in Git. Remove only the owned temporary payload after
inspection. One stage check, 15 s per child, then focused draft checks,
ordinary suite (300 s), coverage, diff and separate review. Inspect any
failure before a correction. Stop for actual gaps or repeated unexplained
failure. Record the tested package boundary and native blockers.

B05-07a scope amendment after the measured failure. The same lead
will prepare one inert correctness patch for review only, as part of
this handoff. The reference system build remains unmodified. Check the
pinned source and one creator revision, require exact patch and source
hashes, reject drift before applying to two scratch copies, compare full
output with intended edits and preserve original inputs. Use the same
scratch and check budget. No upstream execution here, no application
to any recipe, no public submission or waiver of native tests.

The [stage and host results](../packages/base/toybox-dev/0.8.14/README.md#aether-build-and-private-stage)
show why a smaller one-file package alone would be insufficient. Even
one stripped copy exceeds the current two-package allowance and the host
read controls failed. Reuse the stage draft and keep the unmodified pin.
No new adapter, alias, patch or installer integration is selected.
Aether's local b1701fd measured the pair on public 4fc93d5, independently
of installer PR 251. [System results](https://github.com/gonz0w/Aether/issues/250#issuecomment-7682771342)
record the tested identities and failed controls. Public main has since
advanced. Keep that fit separate from release acceptance.

The [proposal](../packages/base/toybox-dev/0.8.14/README.md#review-only-correction)
is an inert two-file comparison. The first patch hunk failed despite
matching context. The corrected representation explicitly replaces the
getdelim line and passed the same full-result hashes. Retain the first
inputs, result and log. No patched execution or exception was authorized at that stage.

| Child | At the preceding stage checkpoint |
| --- | --- |
| B05-07a | Blocked for use. Resolve the two read-error paths with upstream evidence or review a minimal correctness exception. Verify Make aborts on grep errors and manifest publication stops on cut errors. |
| B05-07b | Blocked for native admission. Coordinate package identity, allowed arguments, inputs and measured size with Aether. Preserve existing programs, grants and capacities. Repeat both consumers with failure injection on target. |

**Origins stage assessment integrated locally** as
`2fc89a31f859e0dd47560cd766009b85cf83bba2`. The lead verified
[all inputs and logs](../docs/evidence/dev-stage/validation.json), the
measured stage size, Aether receipts and committed diff. All 29 focused
and 74 ordinary tests, coverage and diff checks passed. Separate
`temper_reviewer` peer agent (Sol/high requested, runtime settings
unverified) found no actionable findings on patch SHA-256
`3a4575fb6649a5a3e3f513552af71fa5c0a8757da1f32cf5686bf238c9a5313a`.
The three host read-error cases failed at this checkpoint. The later
comparison above covers the authorized trial. No image or public
system branch changed as a result of this review.

### B05-07 / B02 — Toybox development commands

2026-12-13. Cam selected grep and cut and requested continued headless
administration and development work. Origins lead Codex from 8fff89e on
`codex/or04-toybox-dev`. Prepare a separately named two-command recipe
using Toybox 0.8.14, leaving the six-applet draft, wc and 19-command
system trial untouched. Use upstream controls for hidden aliases. Only
regular command files and required notices may enter a fresh private
stage. No links or automatic replacements. Reuse the recording harness
and the existing package contract. No upstream execution, sibling edits,
release changes, installation or target acceptance. Treat owner extraction,
source authority and native testing as open gates.

Check the exact generated config and ordered dispatch list, refusal of
missing, extra, duplicate and privileged selections, command failures,
stale paths and blocked phases. Test Make's generated-header decision and
manifest projection with independent host reference commands, exact
stdout, failure and space-containing paths. Separate host observations
from actual Toybox behavior. Preserve inputs and failures in Git and in
ignored lead-owned `work/or04-dev-tools` through review (32 MiB, 671 GiB
free). Run focused tests, ShellCheck, ordinary suite within 300 s, coverage,
diff checks and separate review before local integration. Stop on drift
or repeated unexplained failures. Next assess pkgconf and the selected
base diagnostic roles without bundling a second utility suite.

The [development pair](../packages/base/toybox-dev/0.8.14/README.md)
uses one existing upstream release. Extending the six-applet proposal
would change its command set and would still lack explicit external
paths. Two regular copies avoid a new link policy or a second source
provider at the cost of duplicate bytes. No existing path can retire
before the native consumer checks. Retain the late-read failure cases
for both commands before accepting any generated header or manifest.

**Integrated locally** as `d8c4541f5a38512af256eb694c77469460c51c9f`.
[Validation](../docs/evidence/dev-tools/validation.json) records the
initial missing-draft failure, 29 focused passes, Clang declaration
replay, ordinary suite, coverage and diff checks. Lead verified staged
input hashes, log digests and the committed patch. Separate peer agent
`temper_reviewer` (Sol/high requested, runtime settings unverified)
found no blockers on SHA-256
`e8dfbc40f656b067c983fbf5b985bd73b9f759990def8bcf3980dc3167e3076c`.
Its sandbox denied a redundant tree write during identity inspection.
The reviewer verified the diff instead. The lead verified both identities.
B05-07 remains open for the source, extraction, shell and SDK gates above.

### B04 / B05-08 — Headless tool compatibility

2026-12-13. Cam requested continued progress on administration and
development packages. After the pair, Origins lead Codex from d8c4541 on
`codex/or04-headless-fit`. Check seven read-only diagnostics (du, stat,
df, free, uptime, ps and top) against the existing Toybox pin and the
specific Aether state-import provider sources. Identify usable operations,
false successes and required native evidence. Do not extend the allowlist.
For pkgconf, audit 3.0.11 configuration and minimum payload as text.
Provide a reusable private .pc fixture for existing host pkgconf as a
reference ahead of B05-05–07. No package execution during inspection,
new recipes before their dependencies, program installation, platform
changes, activation, trust decisions or sibling writes.

Require pinned archive and owner input identities. Test known version
and too-new constraints, public versus static private flags, a missing
dependency and isolation from conflicting ambient search paths. Never
evaluate returned flags. Use a clean environment with a single private
search directory. Check exact tokens and successful versus rejected
queries. Keep first-party fixtures, script, tool identities, output and
failures in Git and ignored lead-owned work/or04-headless-fit through
review (16 MiB with 671 GiB free). Run one inspection and host witness
with 10 s per query, ordinary suite within 300 s, coverage, diff and
separate review before integration. Stop on drift or repeated unexplained
failure. Identify the next action the owners must take to qualify each
tool. Keep base and release selections unchanged.

[Tool findings](../packages/HEADLESS.md) give these B04 follow-ups.
The existing stat mode operation is smaller than importing all diagnostic
applets. Its provider cannot report allocated blocks. Keep the narrow
test and avoid another suite or compatibility filesystem. The two .pc
files exercise real lookup and link ordering without a new resolver.

| Child | Status and continuation |
| --- | --- |
| B04-01 | File metadata and disk usage blocked on userland. Test stat mode/length and du apparent bytes privately. Require allocated blocks, complete walks and mount statistics for stat, du and df. |
| B04-02 | Resource and process tools blocked on native measurement and visibility contracts. Verify free and uptime counts, ps process filtering and top samples before choosing providers. |
| B05-08 | Host 3.0.7 reference passed nine checks. Repeat on the 3.0.11 candidate after 05–07. No alias or host path fallback. |

**Assessment integrated locally** as `8a851e288dce3aac9707e0f083b2ef22fea42044`.
The lead verified all 34 [inspection inputs](../docs/evidence/headless-fit/observations.json),
staged files, run digests and committed diff. [Checks](../docs/evidence/headless-fit/validation.json)
passed including the 12 focused tests, 74 ordinary tests, coverage, pins
and links. Separate peer agent `temper_reviewer` (Sol/high requested,
runtime settings unverified) found no blockers on patch SHA-256
`b06cf4b6410059e592f1a2747d9a7bc04a639037cc79b7e782ccb6fd891a1d37`.
The two private evidence roots together use less than 1 MiB. Retain
through owner review.

**Earlier handoff before the isolated build above.** Agree on the Toybox source authority
and redistribution review, then bind the [existing research intake](../packages/base/wc/0.8.14/README.md)
to an owner-approved extraction and recipe path. With the Aether SDK
and launch grants, generate the real two-command table, verify both
names, measure the two copies and exercise Make and manifest failures.
The [current image](../docs/PKG-MGR.md#development-image) accepts only
bytecount and wc. No new record, grant or capacity is assumed here.
B04-01 can first check stat mode and logical size in the system trial.
The table above records the remaining diagnostics and pkgconf dependencies.

### B05-02 / B05-07 — Compiler archives and Make command audit

2026-12-13. Cam approved the **80 MiB source-object ceiling** for the
separate upstream LLVM and Clang archives and asked to continue. Origins
lead Codex on `codex/or04-llvm-core` from 735c44d. Update the private
store, package handoff and manual. Keep the TUF download profile, extraction
limits, five-file trial, released pins, signer policy and siblings unchanged.
Use the previous manifest and key snapshot. Match signed original archives,
reject corruption and truncation, round-trip both through the store and
check pkg-mgr's host verifier. Keep the monorepo out. Audit build.sh and
the package workflow against known utility selections as data only.
No upstream execution, native build, package approval or installation.

Accept exactly 83,886,080 bytes and reject one more before I/O. Check
streaming, retry, interrupted publication, disk-full behavior, stale object
refusal and no output on mismatch. Run focused tests, extended storage,
TUF compatibility, manual and ordinary gates, coverage, diff checks and
separate review before local integration. Use existing chunked I/O and
eight-field records, avoiding a new large-file protocol or repacking.
Keep logs and failures in evidence and lead-owned private downloads and
store under ignored `work/or04-llvm-core` through owner review. Allow
1 GiB aggregate including temporary test roots (664 GiB free). Preserve
earlier snapshots. Stop on input drift or repeated unexplained failures.

Manual attempt 04 passed rendering and examples. Its nested project gate
failed when umask 077 turned the dash test's requested 0755 directory
into an accepted 0700 parent. Repair only that fixture with explicit
chmod in its private temp tree and check both masks. Production extraction
checks and policy remain unchanged. Preserve attempt 04.
Attempt 05 passed the fixture and found a Markdown fragment in ignored
scratch. Its relative links belong to the published Make recipe guide.
Keep the matching fragment as scratch text, verify the complete local
link set, then repeat the assembled gate. Retain attempt 05 too.

**Integrated locally.** The [compiler observations](../docs/evidence/llvm-core/observations.json)
cover full readback, retry, two valid signatures against the earlier key
snapshot, changed signature inputs and rejected checksum and size cases.
A sandbox DNS failure preceded successful bounded retrieval. No archives
were extracted. [Manual attempt 06](../docs/evidence/source-store-manual/attempt-06/validation.json)
passed all 14 checks. The lead checked both terminal widths, HTML, examples
and the revised operand limit. The [coverage run](../docs/evidence/coverage/attempt-03/validation.json)
passed 67 ordinary, 3 extended storage and 38 TUF tests plus four host
interpreter/shell combinations. A raw unittest line tripped the staged
whitespace check. Its [lossless JSON encoding](../docs/evidence/llvm-core/boundary-red.json)
decodes to the original boundary-red.log hash in the input manifests.
Lead verified all final input hashes and run log digests. Separate Codex
peer-agent `temper_reviewer` (Sol/high requested, actual settings and
client version unverified) reported no blockers on patch SHA-256
`dbcc725b0fdfca69f06972849616b8a806b5c53d3404be7413860948f0fa2a73`.
The committed diff matched and local main fast-forwarded to
`f56428426d2bba3403275e9ca27017ad30535ae8`. Retain private source
inputs and comparison files (about 331 MiB) through owner review.

**Original B05-07 handoff, now drafted above.** Prepare a separate Toybox development
selection for [grep and cut](../packages/base/make/4.4.1/README.md#bootstrap-utilities)
and byte-level tests for generated headers and tab-separated paths.
Keep the six-applet draft and import experiment intact. Check actual
configure and config.status needs before selecting further utilities.
B05-02 still needs signer authorization and license review. Qualify xz
extraction and SDK bindings separately before building compiler packages.

### B05-02 — LLVM release and source limits

First eight records integrated, 2026-12-13. Origins lead Codex on `codex/or04-llvm-intake`
from 078ab8b. Compare the official 21.1.8 assets with the six host tools
used by B05-01. Determine exact sizes, digests, authentication options and
the smallest matched inputs for 03–05 and 09. Check actual consumer limits.
Use only original upstream archives within existing bounds for any new
source records. Require measured size, hash comparison, explicit deferred
trust and bad-input checks. Test the 16 MiB boundary and prevent treating
a remote digest as a locally verified object. Document any blocked inputs
and the smallest viable decision. No change to storage limits, trust roots,
SDK, installer, siblings or existing pins. No extraction or upstream execution.
Use existing metadata and verification tools. Retain receipts and failures
in Git and private inputs in lead-owned ignored `work/or04-llvm` through
review, 64 MiB aggregate budget (660 GiB free). Stop on drift or repeated
unexplained failures. Run targeted checks, ordinary suite (300 s), coverage,
diff checks and separate review before local integration.

The [LLVM review](../packages/LLVM.md) records eight unchanged source
archives and three oversized metadata-only entries. All eight signatures
matched the downloaded key bundle. All changed copies failed. The host
verifier also rejected truncated copies. The store returned exact bytes.
The [evidence](../docs/evidence/llvm/validation.json) includes the initial
DNS failure and successful retry, missing-evidence test failures and final
checks. All 67 host tests passed, with 108 tests mapped. The lead checked
23 staged input hashes and three logs. Separate Codex peer-agent
`temper_reviewer` (Sol/high requested, actual runtime and client version
unverified) found no blockers on staged SHA-256
`95e8e260fa8568e18937bbc2079256fe8ac1c2d9ab01d4c53970a7e2712be615`.
The first commit subject exceeded the 72-character hook limit. Shortening
it left the reviewed patch unchanged. Local main advanced by fast-forward
to `0b1cc8fc5a24bfbb4e8dc74e30a5bd0c656fa5db`. Private inputs and
store remain in the recorded scratch root (20 MiB).

At the first intake, increasing the 16 MiB limit to 80 MiB required
owner review. The subsequent compiler entry above records that approval. Signer approval, license review, safe xz extraction and
target qualification remain open. **Next ready work is B05-07**, mapping
GNU Make's bootstrap and pkg-mgr commands to shell and utility providers.

### B05-01 / B05-06 — First C witness and GNU Make recipe

Initial handoff complete. Origins lead Codex on `codex/or04-developer-bootstrap` from
29d93a6. Prepare the developer SDK handoff, first-party two-file C test
and GNU Make configure, bootstrap and staging draft. Use the existing
source pin, package layout and recording fixture. No upstream code runs,
no sibling changes and no authority to execute target artifacts. Keep
extraction and target tests blocked. Use a direct host LLVM object/archive
and static link check with explicit headers and no runtime. Require missing
header and unresolved-link failures. No host result qualifies a native build.
Test required variables, rejected options, correct phase commands, notices
with and without docs, failed tools, confinement and the existing drafts.
Run focused tests, ShellCheck, coverage, `sh tests/check.sh` within 300 s,
diff checks and separate review before local integration. Keep compact
inputs, logs and failures. Lead owns ignored `work/or04-bootstrap` with
16 MiB for small objects and logs through review (660 GiB free). Preserve
the prior archives. Stop affected work on drift or repeated unexplained
failures. Reusing upstream build.sh removes a target Make prerequisite.
Existing records and synthetic tools avoid a second package builder.

The [GNU Make draft](../packages/base/make/4.4.1/README.md) passed synthetic
phase checks after the expected missing-draft failure. The [C link](../packages/BUILD-TOOLS.md#first-c-build)
produced identical receipts in two fresh directories, including missing-header
and unresolved-symbol failures. No target program or upstream code ran.
The [validation record](../docs/evidence/developer-bootstrap/validation.json)
covers 65 passing host tests, 106 mapped tests and diff checks. The lead
verified all 21 input hashes and the command logs. Separate Codex peer-agent
`temper_reviewer` (Sol/high requested, client version and actual settings
unverified) found no blockers on staged SHA-256
`4422a4af4bdf141004e5757198cf227cf50cd8a054e2fbc370947713ed21eb8d`.
The committed patch matched. Local main advanced by fast-forward to
`4f3de7b200ca0209a2e647d823d83daedd789c13`.

**At the C handoff**, B05-02 was next to size LLVM inputs and identify release
authentication evidence before proposing any large-object intake.
B05-01 and B05-06 remain open for native testing after the toolchain,
runtime and shell bindings. Source trust, license review, safe extraction
and owner acceptance still gate the Make build. B05-07 can proceed
independently with a command inventory for the bootstrap.

## OR-04-B05 — First developer-tool sources

2026-12-13. Source-only batch complete. Cam prioritizes packages for building software on
Aether. Origins lead Codex on `codex/or04-build-tools` from 9950560.
Prepare vanilla GNU Make, Ninja and a pkg-config provider candidate as
source-only inputs. Identify the host versus Aether build requirements
and the smallest offline compile, link and run test. Reconcile the wc
handoff with Aether c63814e. No sibling edits, installation, new grants,
package execution, release pin changes, provider admission or trust changes.

Accept an existing eight-field source record per measured archive only
after size and SHA-256 checks against independent pins. Inspect notices
and build inputs as data. Keep source authentication deferred. Preserve
the five-input importer. Test changed bytes, inventory, owner metadata
compatibility, `sh tests/check.sh` (300 s), coverage and diff, then obtain
separate review before local integration. Keep private inputs and failures
in ignored `work/or04-build-tools` within 32 MiB through owner review
(650 GiB free). Retain compact receipts. Stop affected work on drift.
Reuse the source-only layout to avoid a parallel installer or speculative
option format. Keep development inputs out of the rescue selection.

The [three records and build order](../packages/BUILD-TOOLS.md) use
unchanged upstream bytes. Initial sandbox DNS failed. The bounded HTTPS
retry succeeded. The [host verifier](../docs/evidence/build-tools/observations.json)
accepted all three archives and rejected three changed and three shortened
copies. No upstream build ran. The [ordinary checks](../docs/evidence/build-tools/validation.json)
passed 61 host tests, 102 mapped tests and diff checks. Separate peer-agent
`temper_reviewer` (Sol/high requested, actual runtime settings unverified)
found no blockers on SHA-256
`35ec2cb71e027f9fb6e718671f170995bf6933b4a4698c326509ef8580f1e42c`.
The committed patch matched and local main advanced by fast-forward to
`b49fada2d77f494d4cc34f644ffd2e8a8a957514`.

**At source intake.** The next step was to map the matching Aether-native Clang, LLD,
archive tools, resource headers and runtime inputs to an offline two-file
C build. Review large source intake separately. Then draft GNU Make's
bootstrap and test with the same program. Source authentication, license
review, the SDK and native workspace/child execution are still required.
Package removal in the system repository does not block this preparation.

## OR-04-B02 / B05 — Private wc source preparation

2026-12-13. Source preparation complete, Origins lead Codex on `codex/or04-wc-intake`
from 2d95be6. Continue Cam's wc request with one bounded research step.
Prepare the pinned Toybox archive in private scratch for owner inspection
and verify every file, directory and link. Reuse the dash descriptor and
archive checks, keeping dash CLI, schema and acceptance unchanged. Exclude
package execution, recipe activation, trust, SDK and sibling changes.

Require an exact size/hash before parsing, 16 MiB expansion, 1024 members,
the pinned PAX comment, only the six recorded same-directory links to
regular files and a larger allowance only for the known website PNG.
Check synthetic success, changed source/comment/link/target/size, link
ancestors, retained partial failure, dash regressions and the real private
tree against independent reads of the pinned archive. No link traversal,
unverified output, overwrites, host installs or upstream commands.
Run focused tests, sh tests/check.sh (300 s), coverage, diff and separate
review before integration. Stop on input drift or repeated unexplained
failure. Keep the single real tree and failures for owner review in private
ignored work/or04-wc (within the 32 MiB budget) and compact tracked
receipts. Clean only successful disposable fixtures.

The simpler alternative of using dash intake unchanged rejects this
archive. Sharing one bounded reader and writer avoids duplicating path,
failure and publication checks. Two fixed entry points keep Toybox's
exceptions out of dash. No generic archive interface is added.

Five controls passed after the expected missing-module run.
`python3 docs/evidence/wc-intake/verify.py.txt` compared [all 639 members](../docs/evidence/wc-intake/real.json)
including the six links and checked the receipt. For the [dash regression](../docs/evidence/wc-intake/dash.json),
the archived input path from the historical receipt was read only. All
81 member rows and other fields matched after normalizing only the new
directory. Both private trees and the other wc scratch files occupy 9 MiB
under `work/or04-wc`. Keep through owner review. No package code ran.

[Validation](../docs/evidence/wc-intake/validation01.json) passed 60
host tests, coverage mapping of 101 tests and whitespace checks. Separate
peer-agent `temper_reviewer` (requested Sol/high, runtime settings unverified)
checked the receipts, source and tests and found no actionable issues on
staged diff SHA-256
`ec28684cda1fd196958e2d8ea6ebad29ce884c779f4e80ac3446aea676952b74`.
The committed diff matched. Local main advanced by fast-forward to
`4b5203cd70f1722de52d5afb195806b8826f2e46` with hooks enabled.

**System follow-up, 2026-12-13.** [Aether #226](https://github.com/gonz0w/Aether/pull/226)
merged the standalone wc build and both bundles. See the [handoff](../docs/PKG-MGR.md#second-command-standalone-wc)
for the separate system builder and pre-rebase guest evidence. The
Origins recipe remains blocked on authentication, license review,
materialization and the actual SDK/recipe adapter. Development source
preparation can proceed independently under B05.

## OR-04-B02 / B04 — Standalone wc for the second development package

2026-12-13. Cam selected wc after bytecount. Origins lead Codex on
`codex/or04-wc` from 428256f. One delivery covers the unpatched Toybox
0.8.14 standalone source recipe and handoff for redirected `/pkg/wc -l`.
Use Aether 7e10276 read-only. Preserve bytecount, the multicall drafts,
source/release pins and all admission gates. Exclude sibling changes,
upstream execution, guest or real-prefix changes and binary publication.

Accept the exact userland miniconfig, a single hidden dispatcher adjustment
in generated config, and only APPLET(wc) in the preprocessed table.
Test with recording tools, missing/duplicate/conflicting settings, stray
applets, command failures and rejected roots. No host artifact, link,
installation or success on unbound phases. Check against retained reference
config and headers in private copies and account for notices and the current
bundle limit. Document native providers, launch restrictions and guest
oracles including errors, persistence and bytecount coexistence.

Run focused controls, ordinary checks (300 s), coverage and diff checks
and obtain separate candidate review before local integration. Stop on
input drift or repeated unexplained failures. Lead retains compact hashes,
logs and failed fixtures, with up to 32 MiB under ignored work/or04-wc
(671 GiB free at planning). Remove only successful disposable test fixtures.

The [draft](../packages/base/wc/0.8.14/README.md) uses Toybox's existing
source record and userland's miniconfig. Reusing the multicall binary
would be simpler but would expose another dispatcher. Reusing the owner's
generated-config change and table probe avoids a new build system, custom
wc implementation and source patches. No existing package is retired.

After the expected missing-recipe test, all 19 recipe controls passed.
The [initial replay](../docs/evidence/wc/observations01.json) reached the
correct blocked link, but a Clang wrapper temp-directory warning preceded
the expected diagnostic and failed the assertion. The first script SHA-256
was `515198a104fab0040ec779ee3e8ab1206cf2242c742bd3f30a865e3556494c6f`.
The [replay](../docs/evidence/wc/observations.json) with the resolved
Clang executable and a separate table capture passed. Both used private
copies of retained reference text and inert generator replacements.
Command was `python3 docs/evidence/wc/observe.py.txt`. No native ELF was
created. See the [system handoff](../docs/PKG-MGR.md#second-command-standalone-wc).

Source recipe delivery complete. [Checks](../docs/evidence/wc/validation01.json)
passed 55 host tests, 96 mapped tests and whitespace verification. Separate
peer-agent `temper_reviewer` (requested Sol/high, runtime settings unverified)
found no actionable issues on staged diff SHA-256
`7f6d4dd10b7ab5a83bffb884975d1c85a4597a622e158aae8d7a41850204cb15`.
The committed diff matched and local main advanced by fast-forward to
`2d95be6cf47e2249ed14eecd45ba753191cb0391`. At that checkpoint the system inputs were
pending. See the follow-up above for the later developer image.

## OR-04-B04 / B02 / B05 — Native package import source set

2026-12-13, offline source preparation complete. Origins lead Codex on `codex/or04-native-package-sources`
from ba5fe59. Cam requested progress toward installable packages on the bootable
system. One delivery covers the five upstream archives consumed by Aether's
package script trial at `31c58e0b79f7969680620d04fd85778c89141d67`.
Use its source locks, scripts and existing local archive copies read-only.
Keep the boot image's single bytecount import separate from the script trial.
Dash B01 retains its signer and owner gates. Exclude sibling edits, guest
execution, new package admission, build, binary distribution, trust changes,
service activation, desktop work and network access.

Accept four additional source-only records alongside Toybox and one offline
host command producing a fresh private directory of exact upstream bytes for
musl, ncurses, Zsh, mawk and Toybox. Retain original filenames. Document
the owner build paths, applets, required adaptations and remaining install gap.
No implicit fetching, metadata evaluation, overwrite or partial success.
Check known-good files and exact real source hashes, malformed/drifting pins,
missing, truncated, same-size corrupt and linked inputs, unsafe roots, collision
and write failure. Keep IO errors distinct from rejection. Use Python host
tests, ordinary gate (300 s), coverage, diff and separate reviewer before
local main integration. Stop on repeated unexplained failure or pin drift.

Compare the archive copies against owner locks, then implement and exercise
the handoff. Bound this to one local five-archive pass and focused
corrections. Lead owns private work under ignored work/ (64 MiB handoff budget,
675 GiB free at planning), normal disposable test roots and compact retained
logs and input hashes. Keep real output through consumer review, preserve
failures for diagnosis and remove only successful disposable test fixtures.

The five archive SHA-256 values match. Check the exact eight-field source
records against a frozen private copy of the system's `verify-metadata.sh`
from the revision above (SHA-256
`e58ecb22378f751caf98f59bcf2a358da8064f83385e59c6624247e0188351f9`).
Only its inspected `verify-source` operation may run in this explicit host
check. Expect five source-bytes-match results and source-hash-mismatch for a
same-size mutation. Keep it outside ordinary checks. No sibling checkout
execution or writes. Check detached Zsh and ncurses signatures offline with
isolated public keys against the system manifest without enrolling trust.

All five copies and the tamper control matched the expected verifier results.
Both detached signatures matched their system fingerprints. See
[host observations](../docs/evidence/import-sources/observations.json)
and the [package guide](../packages/README.md). The retained local handoff
and supporting files occupy 12 MiB under `work/or04-import`. The eight
focused controls passed after the expected missing-module run.

The simpler alternative was manual copying. It leaves partial sets under
final names and requires separate digest checks. Reusing store descriptors
and byte checks avoids a second storage engine or general metadata parser.
No existing path can be retired because dash intake also extracts its archive.

Separate peer-agent review by `temper_reviewer` (requested Sol/high, runtime
settings unverified) of staged diff SHA-256
`66c443392c03a1b63bfc052ec717fd684b4918667fca7855e7160eb055ae226d`
found unconditional test cleanup on unexpected failure. The test fixture
now removes only successful cases. A [controlled failure](../docs/evidence/import-sources/retention.log)
propagated and retained its private files for review. The helper and real
inputs are unchanged, so the original byte and signature evidence still
applies. [Refreshed checks](../docs/evidence/import-sources/validation02.json)
passed (49 ordinary host tests, coverage mapping of 90 tests, whitespace).
The same separate reviewer confirmed retention and no remaining findings on
diff SHA-256 `f541ab1fd27493bad13330008a087b333e24ff84c874cda10341bf7ad2f3ee02`.
The committed diff matched. Local main advanced by fast-forward to
`8d31e2798f30bf7ee54c68e44c48aeefac204ad1` with hooks enabled.

OR-04 remains open for
trust, license, consumer and native approval. Proposed system follow-up
is [standalone wc](../docs/PKG-MGR.md#second-command-standalone-wc), subject to
owner selection and measured fit. No further package work is selected here.

## OR-18 — Route Temper guidance by development step

State: planned. Triage owner: Cam. Implementation lead: unassigned.
Authority: the owner authorized tracker intake for
[Temper #71](https://github.com/gonz0w/agent-temper/issues/71).
Implementation requires local selection.

Outcome: use reviewed Temper revision `35492a5376b48ce1603dc847624104b9af175ec1` for one
adoption update. Keep a short startup section and route each development step
to its applicable checks, authority, prerequisite sections and active
exceptions. The current local entry or project policy requires a broad
selected-module read.
Upstream work: [Temper #69](https://github.com/gonz0w/agent-temper/issues/69)
and [reviewed PR #72](https://github.com/gonz0w/agent-temper/pull/72).

Prerequisites: confirm the current immutable pin, affected local policy,
active work and permitted gates. Reconcile any earlier pin refresh or open
integration work in the same local update (see OR-17).

Acceptance: compare the full bundle and manifest with the reviewed revision.
Verify the startup and action links offline and walk a fresh or resumed
representative work item. Preserve required gates, local authority and active
work. Run the project's applicable checks and obtain separate final review
before local integration.

Scope excludes product changes, CI, role settings and native or release work.
Next action: select a local adoption batch when the owner is ready to use the
shared candidate.

## OR-17 — Refresh current Temper template

State: complete. Owner: Cam. Lead: Temper template rollout agent.
Authority: owner's 2026-11-13 request to update every project using Temper
as its template so development can continue.

Outcome: pin the unchanged ten-file upstream guidance bundle to `1c9e9fb7e5e1152691dbc669d5f7222a7c0c377d`.
Only artifact-lifecycle guidance changes from the preceding pin; refresh source
identity and manifest without changing local roles, gates, product code or
automatically enabling optional executable guards. Preserve history and active
work. No native execution, deployment, security change or cleanup is selected.

Acceptance: exact upstream inventory/bytes and manifest, local links and policy
selection; `sh tests/check.sh`; separate source/reader review, then normal local integration.
The optional capacity/Git guard requires producer-specific integration; this
template update alone does not make the project automatically self-cleaning.

Verification (2026-11-13): exact ten upstream files, manifest and selected-policy
checks passed; ordinary host/source gate passed. Separate read-only peer review
by `review_local_templates` (requested Sol/high; no independent runtime model
attestation) verified bundle inventory/bytes, internal links and unchanged gates.
ReverseProxy tree provenance and DIST tracker findings were corrected and
rechecked. This is documentation acceptance, not runtime or release qualification.
Canonical local main was fast-forwarded to `a28b37ee1eb0bc224677babe49308317dfde3a61`,
tree `36cf2265faf4e0c27b351d11fc0889896cf504b0`, after final gates and separate
source and acceptance-record review. The signature matches the existing authorized identity and
the actual-author DCO is present. The ordinary host/source gate passed without native execution. No native acceptance, automatic cleanup or publication is claimed.


## OR-16 — Adopt Temper artifact retention

State: complete. Owner: Cam. Lead: Temper rollout agent.
Authority: owner-selected existing-adopter refresh in
[Temper #65](https://github.com/gonz0w/agent-temper/issues/65).

Adopt reviewed Temper `bc4ae7f68ee346b9970f07c7c4bff020120f0278` as one bundle. Refresh provenance, the
active method pin and reader routes. Preserve role selection, historical
records, product source, released bytes and required checks. Cleanup and
publication are separate decisions.

Check the old and new bundle bytes, complete manifest, local links and policy
selection. Run `sh tests/check.sh` and obtain separate review before signed
local integration.

Source integrated on local main as `978ea5f88f8a6563384e053d171baf701bf15d12`, tree `8767141d269f908cfc0c6266ddfcdd4c862ff34b`.
The current host gate passed including 82 discovered tests and 30 offline descriptor cases.
Historical and current bundle audits, SHA-256 and selected-policy checks passed.
Separate peer review cleared the source and tracker corrections. Existing-key
signing and actual-author DCO were verified. This work provides local source
acceptance. Native qualification and publication have their own work records.

## OR-15 — Align economical Temper guidance

State: complete; source integrated and canonical identity verified.
Owner: gonz0w; lead: Temper adoption coordinator.
Authority: owner-selected 2026-11-02 existing-adopter refresh,
[Temper coordination](https://github.com/gonz0w/agent-temper/issues/38).

Outcome: adopt reviewed Temper `5222ac45c9edaa23c188816c7727fc70780a95a8` for economical context,
bounded work and evaluation-input preflight. Scope: retained nine-file bundle,
provenance/checksums, active pin references and this owning record/selection.
Preserve local policies/work authority, historical receipts, role/model files,
product work, hooks/checkers and all execution/integration gates. No new hosting,
installation, native campaign, release, deployment or model trial.

Acceptance:

- [x] Exact reviewed bytes, manifest/inventory and offline links agree; protected
  source and roles remain unchanged outside the selected paths.
- [x] Existing required gate `sh tests/check.sh`, applicable policy selection and focused
  source checks pass; unavailable checks remain explicit blockers.
- [x] Separate final source/preservation review resolves findings.
- [x] Local integration follows current authority; reconcile actual identity,
  checks and remaining limits without rewriting old evidence.

Attempt: one bounded source update and required checks. Diagnose failures before
one scoped repair/recheck; stop on unavailable authority/executor, source drift or
repeated unexplained failure. Do not broaden into product or gate repairs.

Continuation: this source update is complete; no additional work is selected.

### Source integration evidence — 2026-11-02

Canonical source commit `6876d372526bb7a6af526f6c012bdc0892b741c0`, tree
`00490376313b8d71af2b408aeff8adfa5567977c`, matches the separately reviewed candidate.
The exact retained nine-file source, provenance/checksums, offline links and
protected roles/policies passed review and source checks. The required local
gate passed; normal hooks were retained. Source/preservation review was
peer-agent review, not independent human or native qualification. Signed source
and actual-author DCO were verified against the existing authorized SSH key;
the initial unavailable-default-GPG failure is retained, with no persistent
Git/security change. Local main was fast-forwarded only after these gates and
was clean at source acceptance. No remote, release or product work followed.

## OR-14 — Bounded Temper delivery instructions

State: complete; reviewed source adopted and canonical integration verified.
Owner: Cam; implementation/integration lead: the assigned Temper rollout agent.
Authority: owner-selected 2026-10-31 method rollout, coordinated in
[Temper issue 38](https://github.com/gonz0w/agent-temper/issues/38).

Outcome: retain reviewed Temper `cf928f4120b687f34f1b1f974603a4979b5b874c`
and route agents to bounded issue/batch selection, discovery disposition,
milestone prioritization and verification stopping rules. Preserve this project's
local tracker, selected policies, current ownership and all required gates.

Scope: exact nine-file method bundle, provenance/manifest, concise AGENTS route
and current framework pin reference only; this record owns the finite update.
Non-goals: product/runtime/checker changes, CI/hooks/validators, roles/models,
standards/release pins, new executors, permissions, remote setup or publication.
No historical exception or attempt allowance is renewed.

Acceptance:

- [x] Exact upstream bytes, inventory, manifest and offline reader routes agree.
- [x] Existing policy, tracker history, roles, protected source and unrelated dirty
  work remain intact; no silently expanded WIP or execution authority.
- [x] Existing applicable checks pass on the identified source and separate final
  source/reader review resolves findings; unavailable gates stay blocked.
- [x] Integrate only under current local authority and verify canonical source.

Attempt: one source preparation plus applicable required checks and separate
review; repair material source findings within this boundary. At drift, missing
required tools/executors or repeated unexplained failure, preserve evidence and
checkpoint/replan; do not broaden into tooling or product fixes. Source evidence
does not establish native qualification, runtime role routing or productivity.

Continuation: none for this completed method update. Select subsequent work
through the existing tracker and authority; unfinished product/native gates remain.

### Source acceptance evidence — 2026-10-31

The existing permitted host gate passed on the prepared source; required final
review is CLEAR after the recorded navigation repairs where applicable. Exact
source/reader review preserves local authority, WIP and stronger gates. All nine
upstream files match the reviewed source and all role/model bytes are unchanged.
The checked-source manifest and command log are retained as inert local evidence.
This receipt-only update adds no behavior, gate or execution authority; existing
check evidence is reused for unchanged relevant inputs. Normal hooks still apply.

Review type: separate peer-agent source/reader examination, with concrete WIP and
tracker routing findings repaired. Requested reviewer settings were Sol/high;
actual model/effort execution identity was not exposed. No independent human,
native/platform, runtime-routing, release or productivity assurance is claimed.
Local integration and canonical source verification remain pending.

### Canonical source integration — 2026-10-31

Reviewed source integrated by clean local main fast-forward at
`da0d03ed0023f45701bd66e4247cd2efcc70cdad`, tree `6d744fa19455043d1022ceb60397bbc5e88bbf44`.
The exact signed commits were cryptographically verified against the existing
authorized SSH public identity and actual-author DCO; normal hooks passed.
No key, agent identity, trust file or persistent signing setting was created.
Main and the reviewed source tree matched after integration, with clean primary
status. This completion receipt changes only the owning record and navigation;
the adopted instruction bytes and earlier scoped check evidence remain unchanged.
No remote, release, deployment, native workload or runtime model claim follows.


## OR-13 — Modular policies and pinned selection checker

State: complete; reviewed source adoption integrated and canonically verified.
Owner: Cam (`gonz0w`); assigned implementation agent prepares source; lead owns
records, final verification, review and integration.
Authority: owner-selected 19-adopter modular/checker migration on 2026-10-27,
coordinated in [Temper issue 32](https://github.com/gonz0w/agent-temper/issues/32).
Base: `97bb0f709077fdf33a48b6710f733a3ddf6fd457`. Target: local `main`; this repository remains local only.

Outcome: select reviewed Temper `781a4b9f71d002b93bc4ad26669d01a3b37c482e`,
extract existing verification, execution, integration and routing concerns where
useful, declare the selected modules in root `policy.toml`, and retain unchanged
upstream `tools/check_policy.py` at `tools/temper/check_policy.py` with its license,
source hash and manual command. PROJECT remains the policy entry point and retains
its original heading anchors; moved policy has one canonical home.

Non-goals: product/native execution, new services/tools/dependencies, remote setup,
CI wiring/repair, hook/validator changes, signing configuration, roles/models,
permissions, release/deployment, unrelated work or renewal of historical decisions.
Preserve existing product, licensing, standards/evidence pins, active/historical
limits, local work authority, all five role files and unrelated dirty primary work.

Acceptance:

1. Preserve all existing policy clauses and source identities; rebase moved links,
   retain root heading routes, and explicitly select an acyclic dependency graph.
2. Checker and BSD-3-Clause license match reviewed upstream exactly. Its manual
   report is selection data; approval, meaning, execution and conformance stay human
   review concerns. Python 3.11+ is needed only for this passive manual helper.
3. Record meaningful actual checker red/green contract evidence, source/hash,
   inventory, links/anchors, policy walkthrough, five-role auditor and all applicable
   existing gates. Required unavailable or failed gates block integration.
4. Resolve separate final reviewer findings, integrate only the exact checked
   candidate under existing local authority, verify the canonical result and
   reconcile this record. No completion is claimed before those gates.

Approach: move coherent existing sections with their normative wording unchanged
except relative Markdown link rebasing; keep pointer headings at PROJECT. Root
`policy.toml` is the sole module-selection home; local modules retain owner change
authority and bind to their containing source revision. Historical/expired records
remain evidence and do not become selected active exceptions. Preserve command
working directories and all current execution, fallback and resource boundaries.
The simpler alternative of leaving all policy in PROJECT does not supply the
requested modular reader route; extraction removes duplicated full policy homes.
No runtime mechanism can be removed in this source-only adoption.

Test-first evidence: before helper installation, the lead ran six inert external
contract cases here (valid, missing dependency, declared conflict, cycle, expired
exception and unsafe path); all six failed because the helper was absent. This is
observed new-tool adoption evidence, not invented historical checker execution.
Green exercised those same contracts with semantic JSON results after install.

### Prepared-source evidence — 2026-10-27

Extraction mapping (original PROJECT heading anchors still route to these sections):

- [integration policy](../docs/policy/integration.md): Review, local integration and external actions.
- [routing policy](../docs/policy/routing.md): Codex routing selection; Terra product routing update — 2026-10-27.
- [verification policy](../docs/policy/verification.md): Verification, documentation and preserved inputs.

Mechanical preservation compared all 7 original PROJECT sections with the recorded pre-adoption base:
each is retained verbatim or has exactly one canonical extracted copy after
Markdown link rebasing. The intentional additional change replaces only current
`4e6804a2c10be6e9ffc9fd057a7d109dcc167504` method pin references with
`781a4b9f71d002b93bc4ad26669d01a3b37c482e`; historical dated pins remain.
All five role files match the pre-adoption base byte for byte. Existing policy clauses, execution,
fallback and resource limits, product/standards/evidence pins and historical work
records were preserved. Original command paths/working directories are unchanged.

Actual green on the installed helper: all six inert synthetic cases pass. Valid
selection exits 0 with no errors; missing dependency, selected conflict, cycle,
expired date and unsafe path each exit 1 with `missing_dependency`,
`selected_conflict`, `dependency_cycle`, `expired_exception` and `unsafe_reference`
respectively. Authority and conformance fields remain `unverified`. Owned temporary
fixtures were removed. This follows the lead-observed pre-install absent-helper
red (all six exit 2); it does not claim a defect in the unchanged upstream helper.

Actual manual own-repository selection exits 0: 10 explicit modules, acyclic
requirements and zero errors. The checker and its BSD-3-Clause license match the
reviewed upstream exactly; helper SHA-256 is
`e61f9bac92fc5296c3f12182f6490ed957006da36cba9f2900213af864cd2d9c`.
The upstream read-only adoption auditor exits 0, compares all nine payload files
and reports all five roles; local role-instruction differences remain intentional.
Complete bundle hashes/inventory and 38 edited policy/helper links and heading
anchors pass. Whitespace passes after removing new final blank lines from PROJECT.
No CI, hook or validator was modified.

Existing required local commands ran with Python 3.14.7 and their existing bounds:

- `sh tests/check.sh`: exit 0, 3.74 seconds.

These preparation results retain their original inputs. The final checked source,
separate review and canonical integration are recorded below. Optional missing
renderer coverage, native/product, independent human/owner/release acceptance and
actual role/model runtime discovery remain distinct from source/host results.

Representative walkthrough: this finite item supplies acceptance and authority;
AGENTS routes to PROJECT, root policy.toml and all selected modules. Those modules
retain the local tracker, effect boundaries, verification and separate review.
A product task uses the unchanged Terra route or the explicit lead-selected Sol
fallback only when suitable tools/permissions exist. Final review stays separate;
selection success grants no execution or integration permission. The existing local
integration process still gates acceptance, checked source and canonical verification.

### Source completion and reconciliation — 2026-10-27

The separate read-only agent reviewer `modular_allowed_review` (assigned Sol/high)
examined the final source, policy composition, reader routes and evidence. Its
findings were resolved before integration. This is a separate agent source review,
not independent human approval or backend/model execution attestation. The lead
retained ownership of final checks and integration.

The final source-bound auditor, bundle inventory/hash comparison, helper/license
comparison, explicit policy selection and preservation checks passed. The audit
compared all nine imported payload files; all five local role files remain unchanged.
The final policy/helper/bundle document check covered 66 affected links.
The manifest is acyclic with zero selection errors and no active exceptions;
historical and consumed decisions retain their original scope. Helper identity is
unchanged from the SHA-256 recorded above. Conformance, approval, execution authority,
source authenticity and actual runtime routing are not established by the auditor
or selection checker.

Actual final source gates (Python 3.14.7; existing command/resource bounds):

- `sh tests/check.sh`: exit 0, 3.527 seconds.
- `python3 -B tests/check_coverage.py`: exit 0, 0.028 seconds.

The lead integrated the separately reviewed SSH-signed, actual-author-DCO source
from local `main` `97bb0f709077fdf33a48b6710f733a3ddf6fd457` to
source commit `fedbbc78ad91b3a4dcf853365a1cc6ab908916bd`, tree
`9433c9c50b4757c84e1c34594c07e6cfe6371ac5`. Its canonical integration receipt
verifies that the resulting source commit/tree matches the accepted candidate;
the signature and actual-author DCO were verified with existing authorized signing
configuration. No key, trust, permission or remote setup was introduced.

Acceptance 1 maps to preserved clauses/anchors, extraction and the explicit graph;
acceptance 2 to exact upstream helper/license identity and the manual source record;
acceptance 3 to actual red/green, auditor, selection, links, role preservation and
required source gates; acceptance 4 to resolved separate review and verified canonical
integration. This completes the bounded local source adoption. Existing product,
native, reader/owner, release, publication and operational gates retain their scope.

This completion reconciliation changes only the owning work record and its local
navigation. The integrated source commit/tree above remains the identity for the
source evidence; a later record-only commit does not replace that identity or claim
fresh runtime execution. The lead will apply the required affected checks and
separate delta review to this reconciliation before signing and integration.
Continuation: none for the completed source adoption; no new work is selected.

## OR-12 — Refresh Temper guidance and audit adoption

State: complete; reviewed source integrated and canonically verified. Owner: Cam;
implementation/integration: lead agent.
Authority: owner-requested 19-adopter refresh on 2026-10-27, coordinated in
[Temper issue 25](https://github.com/gonz0w/agent-temper/issues/25).
Base: `7db4f75723b9fac9a52ce526bd60ba9706341243`. Target: local `main`; no remote hosting/publication.

| Preflight | Agreed boundary |
| --- | --- |
| Source | Move retained pin `fcfb819f62d1a1091010db1df8fc5b7560cd1b8a` to reviewed `4e6804a2c10be6e9ffc9fd057a7d109dcc167504`. |
| Contract | Three upstream prose files add efficiency evaluation and execution guidance; replace complete bundle/provenance/manifest and current pin reference only. |
| Preservation | All five adapted role files, current models/effort, local policy/trackers, standards/product/evidence pins, CI/hooks and unrelated dirty work. |
| Checks | Exact source/inventory/manifest and five-role auditor; affected links/policy walkthrough; all existing required local checks and hooks. An unavailable required gate blocks integration. |
| Authority | Existing identity/signing/DCO conventions, separate final review, then verified local-main integration. No new permissions or exception. |
| Bounds | No VM/native/runner startup, CI repair, tool installation, runtime qualification, product change, release/deployment or remote setup. Stop on policy conflict, source drift or failed required gate. |

Acceptance:

1. Nine upstream files match the reviewed source; provenance/manifest are complete.
2. The five local role files and unrelated source remain unchanged; runtime routing,
   source authenticity and policy conformance are not inferred from the auditor.
3. Applicable local checks, source/link/policy walkthrough and auditor pass; record
   actual evidence and limits, with no fabricated test-first/runtime history.
4. Separate review findings are resolved before integration; verify canonical
   commit/tree and preserved dirty work, then reconcile this owning record.

Approach: trusted source preparation, passive comparison, existing required gates,
separate reader/source review and current local integration process. No checker,
CI or hook behavior changes. Verification and separate review completed as recorded below.

### Evidence and completion

Separate read-only agent reviewer `/root/refresh_local_review` examined the
source, policy, evidence and reader routes, and approved the final candidate
with no remaining findings after correcting current provenance links. The lead ran the upstream
read-only auditor: nine payload files compared, zero errors, all five explicitly
selected role files preserved. Model/effort observations include intentional local
instructions; actual routing, policy conformance and source authenticity remain
unverified by the auditor. No native/product qualification or measured gain.

Actual required checks (all exit 0):

- `sh tests/check.sh`: passed (3.79 seconds).
- `python3 -B tests/check_coverage.py`: passed (0.03 seconds).

Source integration complete: local `main` advanced from `7db4f75723b9fac9a52ce526bd60ba9706341243`
to the separately reviewed SSH-signed commit `2dd41bd67f35f29c95b0397982014979a4b90277`, tree
`924d9a5bba71f185fdc759c03deee4489cc2bb58`. The lead verified the cryptographic signature using the
existing approved allowed-signers source and verified actual-author DCO; no key
or trust configuration was created. Canonical commit/tree and preservation were
checked after integration. This is separate agent source review with lead-observed
execution, not independent human or runtime assurance.

This record-only completion reconciliation follows the checked source integration.
It changes no upstream payload, role, checker, CI, product or historical evidence.
Normal hooks and focused source/link checks apply; prior execution retains its
exact source identity. Continuation: none for this bounded method refresh.


## OR-11 — Add Terra product routing

State: complete; reviewed source integrated into local main and verified. Owner: Cam; implementation: delegated
Temper adoption agent; integration: lead after checks and separate review.
Authority: the owner requested Terra product routing across existing adopters on
2026-10-27, limited to workflow and model routing. Upstream work is
[Agent Temper issue 17](https://github.com/gonz0w/agent-temper/issues/17).
Base: `f31c67ffda289a8a2d2baefb09981ab6065f2f92`. Branch: `codex/terra-product-role`.
Integration target: local `main`; no remote publication is selected.

Outcome: pin reviewed upstream `fcfb819f62d1a1091010db1df8fc5b7560cd1b8a`,
add `temper_product` with `gpt-6.1-terra` / `medium`, and record lead-controlled
`temper_implementer` with Sol/high as fallback. Preserve the four existing roles,
local contracts, work authority, resource limits, and required checks/review.

Non-goals: CI infrastructure, workflows/hooks/tools/checkers, runtime/product code,
new tools, permissions, protection changes, releases, deployment, native guests,
remote setup or publication. Existing dirty work and immutable evidence remain.

Acceptance:

1. Complete upstream inventory/bytes/checksums match the immutable revision; only
   the Codex profile changes within the upstream payload.
2. PROJECT and AGENTS select the new role and explicit fallback. The four existing
   role files remain byte-identical. The new TOML matches the reviewed template.
3. Applicable existing checks pass; source/link/policy checks and representative
   work-item walkthrough are recorded honestly.
4. A separate reviewer examines the final source; resolve findings before local
   integration. Verify the canonical tree and reconcile this record afterward.

Approach: update the profile, provenance, local policy/routing entry and one role;
retain the repository's established process. Validate prose/configuration without
invented runtime red/green tests. The lead assigns accepted product work with facts,
requirements, ownership and checks; the separate final reviewer is not its author.
An unavailable model/tool returns to the lead, which may use the named Sol route
only within available permissions/tools. No tool installation follows.

Verification selected: exact bundle and role comparison, SHA-256 manifest/inventory,
TOML required fields/model/effort, offline local links/anchors, whitespace, existing
repository gates and normal local commit hooks. No runtime Terra invocation is
claimed; actual role discovery/model metadata and benefit remain unverified.

Verification — 2026-10-27: complete nine-file upstream byte comparison, exact
11-path bundle inventory with no symlinks, checksum verification, five-role TOML
syntax/fields, byte preservation of the four existing roles, offline bundle and
edited-entry-point links/anchors, and whitespace checks passed. SOURCE links into
the consumer were checked at the consumer boundary rather than as upstream files.
The initial supplemental checker used the bundle boundary for those provenance
links and was corrected; no repository assertions or source were weakened.

Representative walkthrough: this record supplies owner, accepted outcome, non-goals,
source and checks. PROJECT selects Terra/medium with lead-controlled Sol/high fallback
within existing tools/permissions and resource limits; AGENTS names the route. A
product agent receives owned files and observable acceptance; final review stays
separate and integration follows only the existing local gate. Tool/model absence
is reported rather than fabricated as execution or expanded authority.

Existing repository gate results:
- `sh tests/check.sh`: passed; 3.458 seconds.

After the inventory update, unchanged `sh tests/check.sh` passed again: 33
requirements/gaps map 82 discovered tests; offline pin and link checks passed.

Documentation inventory: existing DOC-01 owns project entry and contributor
workflow. Its document list now includes AGENTS.md and PROJECT.md; status remains
draft with no invented reviewer/acceptance. The immutable upstream bundle and local
role configuration remain identified separately by SOURCE and PROJECT.

Runtime Terra discovery, observed model/effort and measured benefit remain unverified.
Separate source reviewer `/root/terra_review` examined final source tree
`8709cac3b911de1eec97fca3fa4c8bcaa7caa8e9`, including corrections to owning-record placement,
historical decision pins and current provenance. It found no remaining blocking
source findings. This was a peer-agent source review, not independent human,
native, accessibility, model-routing or release assurance. Existing four roles,
exact upstream bytes, scope and fallback boundaries were checked independently.
The lead authorized local integration after applicable gates and review.

Canonical source integration — 2026-10-27: local `main` advanced from
`f31c67ffda289a8a2d2baefb09981ab6065f2f92` to accepted source commit
`8623671b885debcec3d785572c2dbc5bdd97a1c6`, whose tree
`c25ee1d4f499acd0e655323e9db5c4d48c4d4d0a` matches the final separately reviewed
candidate. Source and canonical tree identity were verified after integration.

The primary working tree was clean before and after the fast-forward.

Acceptance 1–2 maps to the exact-source/configuration checks above; acceptance 3
to the actual applicable gates and walkthrough; acceptance 4 to separate source
review and verified local integration. This completion reconciliation changes only
work records/navigation, with focused links/whitespace and normal hooks; it does
not alter the checked role/configuration or upstream payload.

Continuation: none for this bounded source adoption. Runtime discovery, observed
model/effort and benefit remain unverified; any later client evaluation is separate
accepted work and does not authorize infrastructure or permission changes.

## OR-10 — Update Agent Temper and select Codex routing

State: complete; reviewed source integrated locally. Owner: Cam; implementation: assigned Aether adoption agent;
integration: lead after required checks and separate review.
Base: `cffe93b1423a7035f85af25b4d990f5da9d7c463`. Branch: `codex/temper-codex-routing`.
Integration target: `main`. The owner's fleet-update request authorizes this
bounded method update and optional Codex selection; it grants no other authority.

Outcome: update the unchanged offline framework from
`588698ff019fbde5bfc01f426c02af66c4987b6d` to reviewed immutable revision
`c07af93dc99e770bf4f3ec6f30a0536cb2ae14c5`, deliberately select the Codex profile,
and install four project role files with explicit model/effort settings.
Keep the existing local work authority, domain policies, pins and integration gates.

Non-goals: product/runtime/checker changes, tracker migration, global settings,
permission or trust changes, remote setup/push, release/deployment, native guests,
new schedules or changes to standing automation. Preserve unrelated work and evidence.

Acceptance:

1. Exact upstream bundle, complete inventory, license, SOURCE and SHA256SUMS;
   compare changed obligations and verify offline links and hashes.
2. PROJECT explicitly selects Codex roles, model/effort, fallback, resource and
   change authority; AGENTS routes bounded tasks; four TOML files parse and match.
3. Preserve local policy and immutable inputs; run all required local checks on
   the exact candidate and record actual results, failures and unavailable coverage.
4. Walk a representative finite item through combined policy. Obtain separate
   review of final source/evidence; resolve findings before authorized integration.
5. Record final identities, integration and remaining routing limits here.

Approach and compatibility: core METHOD and existing local authority remain.
The upstream workflow adds bounded discovery/specification, orientation,
maintenance and outcome evaluation; these do not assign new work or schedules.
The bundled GitHub and strict-test-first profiles remain inactive. Codex is the
only newly selected profile. Keep local roles outside the immutable bundle.
The simpler alternative of updating only the bundle cannot select or install
routing; merge the four upstream templates with the existing local policy.
No checker or product behavior is changed. Validate syntax/source contracts and
reader routes honestly; parsing alone cannot establish actual runtime routing.

Verification: required existing repository gates, exact upstream byte/inventory/
SHA256 comparison, offline file/heading links, role TOML required fields/model map,
preserved-input comparison, normal commit hooks and whitespace. Record any
configuration classification concern before changing broader checkers or policy.
Role discovery/model metadata in a fresh client is unavailable in this running
chat; mark runtime routing unverified and use the recorded fallback. Existing
active agents do not change models or permissions when files are installed.

Initial checkpoint: candidate preparation and separate review were pending.
The executed results and actual integration are recorded below.

### Candidate verification — 2026-10-24

Historical pre-integration checkpoint. Checked implementation commit:
`3a4d9486bde0f395ebe5b49bba3093ac0333b0c4`. Interpreter: Python 3.14.7 on macOS arm64.
All selected gates below returned zero; no required check failed or was skipped.
The compact private evidence packet is `/private/tmp/temper-routing-aether-20261024/Aether-origins-evidence`; its results.json SHA-256 is
`ce386eaff6d269945986a01799ede3083ad522482d538f8d0b8cff27e472332d`. It retains commands, durations, exact implementation identity,
output logs and their hashes. This source record describes observations, not
independent review or actual Codex routing verification.

| Command or source check | Actual result |
| --- | --- |
| `/opt/homebrew/opt/python@3.14/bin/python3.14 -B disposable bundle/role contract checker .` | Pass; 0.138 seconds |
| `sh tests/check.sh` | Pass; 4.3 seconds |
| `git diff --check cffe93b1423a7035f85af25b4d990f5da9d7c463 HEAD` | Pass; 0.015 seconds |
| `git diff --exit-code HEAD --` | Pass; 0.017 seconds |

The required gate passes 16 source-store tests, 13 synthetic phase tests,
12 dash-intake tests, pinned reference cases, inventory and local file links.
Authenticated trust, deployment, native integration and specialist/independent
review were not run. Unchanged optional TUF/extended-store/manual inputs did not
trigger those separate gates.

All nine upstream files match Git objects at the selected full revision;
all eleven bundle paths and the complete SHA-256 manifest match, with no extras
or symlinks. Four TOML roles have the required fields and exact model/effort map.
Twelve deliberate wrong-name, wrong-model and empty-effort controls are rejected.
Current entry-point and imported-bundle offline links/heading anchors resolve.
Remote documentation links were not fetched. No global/default/permission file
was changed; runtime discovery and actual model metadata remain unverified.

An initial disposable source-contract run found that the proposed policy needed
an explicit runtime-unverified statement; the distribution policy also needed its
full pin written directly. Those source omissions were corrected and the same
contract check passed. This was source/configuration validation after preparation,
not a claimed test-first product/runtime red run. No production checker changed.

Preservation check: 0 pre-existing entries inspected; 0 changed.
Scope: pre-existing modified/untracked nonignored files; clean source preserved by isolated worktree. The original checkout was not used for checks.
No unrelated source, standards/release pin, evidence, identity or signing setting
is included in the candidate. Git diff and normal commit hooks passed.

Author walkthrough: this bounded item supplies outcome, non-goals, owner,
acceptance and checks; the existing local tracker supplies continuation. PROJECT
selects only Codex and records fallback/resources; AGENTS and four local files
route bounded interactive work. The lead verifies returned evidence and obtains
a reviewer who did not author the change before local integration. A missing
runtime role/model uses the reported fallback, never a fabricated routing pass.
No runtime guest, cross-component owner acceptance, release or operational action
follows from this procedure.

The source and evidence subsequently received the separate review recorded below.
The pre-integration checkpoint remains historical; it assigns no further work.

### Separate review and completion — 2026-10-24

Separate peer-agent reviewer `/root/aether_final_review` examined exact candidate
`d22871e65083a7d4f7b4e9ac2ea44646b3a769ad` and reported no actionable finding.
It read AGENTS, PROJECT, local acceptance and the final diff; independently
compared all nine upstream files and eleven bundle paths, rejected symlinks,
parsed the four local roles, and verified receipt/log hashes and scope.
Across the six bounded consumers that review parsed 24 roles. It did not rerun
project suites, prove actual role discovery, supply independent human or specialist
assurance, or approve a release. The lead requested `gpt-6.1-sol` / `high` for
that review; exact runtime model identity was not independently exposed.

The lead authorized local integration after that review. At
`2026-10-24T23:23:36Z`, the target `main` still matched reviewed base
`cffe93b1423a7035f85af25b4d990f5da9d7c463`. The exact reviewed candidate above was integrated locally, and
its commit/tree identity matched the verified source. No remote push, tag,
release, deployment, trust/permission change or runtime guest occurred.

Acceptance 1–3 maps to the exact bundle/configuration/local-gate receipts above;
acceptance 4 maps to the recorded policy walkthrough and separate review;
acceptance 5 maps to the actual source integration and persistent limits here.
This record-only reconciliation changes no bundle, role, model, runtime or gate
input. Narrow record/link/whitespace and normal hook checks apply; unchanged
executed suites retain their exact earlier source identities and limits.

Runtime routing remains unverified until a fresh trusted consumer client exposes
actual role/model/effort metadata. Until then use PROJECT's reported fallback.
A parsed TOML file, successful answer or agent self-description is not routing
proof. The update selects no further implementation, recurring work or spending.

Continuation: none for this bounded method update. Select future authorized work
through the existing local tracker and preserve remaining product/release gates.

The original integration checkout remains clean. Existing identity, signing,
hooks, immutable domain pins and historical evidence are unchanged.

## OR-09 — Adopt Agent Temper

Status: complete; reviewed adoption integrated into local main. Owner: Cam;
implementation: the assigned Origins agent; integration: the adoption lead.
This bounded process adoption selects no next implementation item. Preserve
OR-01–08 and all child IDs, acceptance, historical evidence and pending owner gates.

Outcome: adopt Agent Temper revision
`588698ff019fbde5bfc01f426c02af66c4987b6d` with no selected profiles, an offline
eight-file upstream bundle, and one local project policy. Keep this ROADMAP as
the sole authority for live work; STATE retains dated evidence history.

Non-goals: runtime/tool/recipe changes, package builds, trust enrollment, native
qualification, standards-pin updates, remote setup, publication or deployment.
Existing source-signing, SDK, consumer, licensing and NVIDIA gates remain open.

Owner decision, 2026-10-24: "Allow local integration after checks and separate
review." This authorizes local integration of bounded changes after their gates;
it does not authorize releases, deployments, remote setup or nightly commits.
Record this persistent authority in PROJECT.md. A separate peer-agent review is
a second examination, not independent human or specialist acceptance.

Acceptance and verification:

- Preserve the exact eight upstream files, LICENSE, provenance and SHA-256
  manifest; verify source identity, complete membership and offline links.
- Record the source-of-truth mapping, routine delegation, checks, review and
  integration boundaries; reconcile entry docs without creating another tracker.
- Preserve all existing vendor, pin, evidence, runtime, recipe and tool bytes.
- Run `sh tests/check.sh`, targeted bundle/link/policy checks and whitespace
  checks; record actual outcomes and retained failure evidence here.
- Obtain separate review, resolve findings, integrate locally, then close OR-09.

Approach: add the pinned method and root PROJECT.md; update the existing entry,
development, standards and coverage documents. The simpler alternative of adding
only a method link leaves authority and integration policy ambiguous. Reuse the
existing tracker and checks, and replace competing live-status pointers.
No new runner, service, runtime dependency or review framework is needed.

Validation, 2026-10-24: the pre-adoption document check observed the missing root
policy and method/provenance files; this is prose/source validation, not a claimed
runtime red test. `sh tests/check.sh` passed on macOS arm64 with Python 3.14.7:
16 source-store, 13 synthetic recipe-phase and 12 dash-intake tests; coverage
maps 82 discovered tests to 33 requirements/gaps, including optional unrun cases.
ShellCheck, the three pinned releases, approval/snapshot hashes, inventory and
local file links passed. The distribution reference checker passed 30 cases.

All eight method files match the exact upstream commit and manifest; membership
and provenance checks passed. A separate read-only audit checked 135 local links
across the 17 changed/bundled Markdown documents and preserved all 1,069 protected
vendor, pin, evidence, runtime, recipe, test, hook and license file hashes from
base `3572a151e7a28ff43fda2ac2965821f7ca848592`. Whitespace checks passed.
Full logs and the protected-input inventory are retained for this handoff under
`/private/tmp/aether-method-20261024/origins-evidence/`; earlier evidence is unchanged.

Author policy walkthrough: OR-09 supplies finite acceptance and non-goals; this
ROADMAP supplies ownership/progress; PROJECT.md identifies ordinary and adoption
checks, separate review and persistent local-integration authority. Completion
is recorded in the review/integration entry below. Peer-agent review cannot satisfy
the separate independent/owner gates of OR-02/04/08. No upstream method change
was needed; the local tracker mapping is a supported project choice.

Not applicable to this documentation-only change: package builds, TUF fixture,
extended storage/concurrency, manual rendering, native or deployment gates.
Remote URLs and Markdown fragment anchors were not checked. No independent
human/specialist review, source enrollment or native acceptance is claimed.

Review and integration, 2026-10-24: separate read-only peer-agent reviewer
`suite_adoption_checks_review` found no actionable issue on candidate
`37d31e5f674371d87e9905217ee594b8b6b56885`, tree
`a82bf36e9f190cd7d9b85a6369891d411779b8b1`. The reviewer independently matched all
1,121 committed files to the checked-input manifest, all 1,069 protected inputs
to base, all 20 changed paths to the handoff and logs to their recorded hashes.
It confirmed finite scope, persistent authority and unqualified technical gates.
This was a peer source/evidence review, not independent specialist acceptance.

The lead fast-forwarded clean local main from
`3572a151e7a28ff43fda2ac2965821f7ca848592` to that exact candidate and verified the
resulting tree and clean checkout. OR-09 acceptance is satisfied; this entry closes
the work record. Its record-only reconciliation receives ordinary checks and
separate delta review before local integration. No other product milestone closes.

Continuation: none for OR-09. Select/refine the next authorized finite item using
PROJECT.md and its actual prerequisites; adoption creates no package/build/native,
trust-enrollment, remote or deployment authority. Existing product acceptance
remains unchanged.

## Existing product roadmap

Status labels: setup complete, planned, blocked or accepted with linked evidence.
No runtime milestone is complete at initialization.

| ID | Work | Acceptance |
| --- | --- | --- |
| OR-01 | Project setup | Standard planning/docs, offline pins/checks, base scope, integration and deployment plans; validation recorded in STATE |
| OR-02 | Trust and source contracts | Threat model reviewed; inert bounded records, package identity, closure, overlay rules, trust bootstrap/time/recovery specified; shared ownership proposal reviewed in Aether-standards |
| OR-03 | Local source store | Private filesystem prototype; exact-byte admission, no overwrite, path/type/size limits, corruption/conflict/interruption controls; no WORM claim |
| OR-04 | First base-source handoff | Userland owner-approved candidate and exact input closure; pkg-mgr consumes from private cache with positive/rejection tests; offline tutorial; host/native evidence distinguished |
| OR-05 | Authenticated publication | Evaluated/pinned TUF dependency; real signature, unauthorized signer, rollback, freeze, mix-and-match, rotation and missing-tool tests; durable trust/time contract and restart evidence |
| OR-06 | Homelab pilot | Actual guest/storage versions and endpoints selected; isolated intake and publisher, static read service, least-privilege credentials, restore and interrupted-publication tests on Proxmox |
| OR-07 | Explicit overlay pilot | Base/overlay snapshots pinned, replacement allowlist and expected-base digest; transitive/core override and conflicting-provider rejection; pkg-mgr consumer witness |
| OR-08 | Base expansion and release | Userland admission/license review per package; independently reviewed critical changes, real security contact, incident/revocation and backup recovery drill, release authorization |

Optional later: metadata website generated from inert authenticated records,
additional recipes after explicit scope expansion, witnessed transparency,
additional storage backends. Binary publication needs a separately opened milestone.

OR-02 may proceed before homelab details are known. Deployment requires the actual
operator inputs in docs/HOMELAB.md. Native pkg-mgr acceptance waits for its owners;
local origins work need not wait for kernel readiness.

OR-02: local contract draft and [review packet](../docs/contracts/OR-02-REVIEW.md)
prepared 2026-09-06. Maintainer review of the local draft is recorded; central ownership review and
remaining consumer schemas are pending;
this is not milestone acceptance. Local OR-03 object fixtures may proceed.

OR-03: host fixture implemented with [contract](../docs/contracts/LOCAL-STORE.md)
and [validation plan](../docs/evidence/or-03/PLAN.md). Current host results are in
STATE; no authenticated publication, native or independent review acceptance.

OR-04: [first-handoff preparation](../docs/contracts/FIRST-HANDOFF.md) records the
existing dash evaluation pin and concrete owner/closure gaps. Local source-store
round-trip evidence does not complete first base-source handoff acceptance.

OR-05: [implementation evaluation](../docs/contracts/TUF-EVALUATION.md) and a
real-signature host fixture now uses six pinned wheels and passes 38 cases.
Explicit exhaustion, trusted time, durable recovery and owner-integrated consumer
acceptance remain pending; host characterization is not milestone completion.

OR-08 research extension, 2026-09-07: [native desktop POC feasibility](../docs/research/DESKTOP-POC.md)
records terminal/browser/Wayland candidates and source references without admitting
packages or changing earlier milestones. Candidate builds are NVIDIA-gated by the
maintainer; native display readiness does not imply compositor/render/runtime/network
or browser acceptance. Research remains separate from the current base queue.


## OR-08 native desktop source preparation stories

Added 2026-09-07 at maintainer request. This section is the authoritative backlog;
[the source/options proposal](../docs/contracts/DESKTOP-SOURCE-OPTIONS.md) defines
common acceptance, and the [feasibility matrix](../docs/research/DESKTOP-POC-MATRIX.md)
supplies native gates and witnesses. Existing R1/base milestones remain independent.
All stories below are **planned**, not owner-accepted or implemented. Research and
inert dossiers may proceed now. Every candidate build remains **blocked** on accepted
native NVIDIA evidence plus its other owner/source prerequisites. Later/alternative
rows are comparison or future preparation, not additions to the first image.

### Shared prerequisites and acceptance

Origins owns these local preparation stories. Named sibling work is a requested
handoff, not an assignment or a change to that owner's backlog. Stories involving
new formats or execution need explicit affected-owner acceptance before implementation.

| Story | Deliverable / dependency | Done when |
| --- | --- | --- |
| OR-08-D01 | Native gate and provider decisions; graphics, userland, runtime and sys-init handoff | Exact NVIDIA driver-ready evidence criterion recorded with owner; each of the 16 original gates has owner, missing semantics and witness; minimal shell/terminal/compositor/browser/editor/monitor providers selected without admitting alternatives |
| OR-08-D02 | Creator-source intake dossiers | Per selected package: immutable upstream release, authentication route, archive hash/size, licenses/notices, update contact and full submodule/vendor inputs; donor versions/checksums never silently promoted to release pins |
| OR-08-D03 | Patch and donor review | Per selected package: explicit no-patch result or ordered licensed patch dossier under source/options policy; FreeBSD/pkgsrc/Gentoo portability choices compared as available; accepted/rejected patches and upstream/removal path recorded; future wrong-base/hash/order rejection witnesses |
| OR-08-D04 | Feature-definition handoff to pkg-mgr; OR-02 | Owner agrees supported option types, defaults/overrides/constraints and inspection output; unknown/conflicting choices reject; maps current recipe phases and record gaps; no imported USE/EAPI/Ports DSL or new origins resolver |
| OR-08-D05 | Selected conditional source closure; D02/D04 | Exact host/build/runtime/test roles, feature reasons and provider identities resolved; missing sources and bootstrap cycles closed; feature OFF removes only its edge, dependencies required elsewhere remain explained; no hidden fetch or automatic library detection |
| OR-08-D06 | Evidence and variant/update handoff; D03–D05, OR-04/07 | pkg-mgr agrees feature/patch/SDK identity binding and changed-option preflight; incompatible output reuse and forbidden overlay replacement reject; no automatic uninstall or service action; current record versions preserved until reviewed extension |
| OR-08-D07 | Bootstrap and offline build preparation; D01/D05 | SDK and host generators/compiler/runtime closure pinned, target execution separated, no-network strategy defined; large archives get separately reviewed intake/storage policy before use; no implicit change to the store limit |
| OR-08-D08 | Strict initial Wayland profile; D04/D05 | Required features kept, optional X11/Xwayland/libX11/libxcb target paths forbidden; audit configuration, transitive inputs, linked objects, plugins/helpers and test/PGO paths; mandatory X requirement blocks candidate; optional desktop/media integrations explicitly dispositioned |
| OR-08-D09 | Small session data/support closure; D01/D02/D05 | Pin licensed monospace/sans fonts and needed glyphs/locales, foot terminfo, userland shell, launch/teardown flow and native device grants; no auto-activation; fontconfig/FreeType/HarfBuzz bootstrap addressed |
| OR-08-D10 | Online browser prerequisites; D01/D05 | Native sockets/DNS/TLS/time/entropy/root-store and update ownership, renderer/JIT/IPC containment agreed; local-page witness distinguished from HTTPS browsing; sandbox-disable build cannot pass online POC |
| OR-08-D11 | Future option/native qualification; D01–D10 and chosen package dossiers | Only after GPU/source/consumer gates: private offline builds, package native witnesses, supported ON/OFF and constrained combination tests, forbidden X/host-autodetection/mismatched variant controls with retained evidence; required missing tools fail |
| OR-08-D12 | Minimal image review and maintenance; D11, OR-08 admission | Owner reviews exact selected package/features/patches/licenses and integrated two-window terminal/browser/HTTPS workflow; updates/security patch tracking and independent review recorded; initial POC is not release/base admission or binary publication |

Preparation order: D01 criteria and D02–D04 research can proceed together now;
then freeze the selected features and complete D05–D10 dossiers. D11 is blocked
until the recorded owner gates pass. D12 follows real native evidence. Package
source research below can advance within that order without running package code.

### Package stories

Each row means: prepare this package's creator-source and feature/patch dossier,
then qualify it only after its gates. Every row inherits the six-part definition of
done in the source/options proposal, D02–D08 and D11; session/browser rows also need
D09/D10. Its original JSON row supplies exact donor path/hash, dependency outline,
required gates and native positive/negative witnesses. The reference ID below points
into the [retained source index](../docs/evidence/desktop-poc/references.json).
The upstream link is a discovery starting point, not a pinned or authenticated release.

The audit topics are desired decisions, **not verified upstream build switches**.
Dossiers must classify each as configurable, mandatory, runtime-only, separate package
or unsupported for the selected version. Package alternatives need an explicit provider
selection before advancing to implementation; later and deferred tracks stay out of
the initial closure. The 58 rows do not claim complete transitive dependency coverage.

| Story | Candidate / creator source | Track | Retained donor ID | Specific feature and dependency audit |
| --- | --- | --- | --- | --- |
| OR-08-P01 | [jq](https://jqlang.github.io/jq/) | core-tools | void-jq | Regex provider, decimal-number behavior and docs; retain required JSON/Unicode semantics |
| OR-08-P02 | [ripgrep](https://github.com/BurntSushi/ripgrep/) | core-tools | void-ripgrep | Optional PCRE2 versus default regex; compression helpers and SIMD portability |
| OR-08-P03 | [fd](https://github.com/sharkdp/fd) | core-tools | void-fd | Filesystem traversal/symlink behavior, completion generation and external command execution |
| OR-08-P04 | [bat](https://github.com/sharkdp/bat) | core-tools | void-bat | Paging/less, Git integration, syntax/theme data and offline asset generation |
| OR-08-P05 | [fzf](https://github.com/junegunn/fzf) | core-tools | void-fzf | Shell integrations, external preview commands and native terminal restoration; no preview dependency bundle |
| OR-08-P06 | [zoxide](https://github.com/ajeetdsouza/zoxide) | convenience | void-zoxide | Shell integration and optional fzf-backed selection; native database paths and locking |
| OR-08-P07 | [eza](https://eza.rocks) | convenience | void-eza | Git integration, icon/font assumptions and filesystem metadata; unsupported native fields explicit |
| OR-08-P08 | [starship](https://starship.rs) | convenience | void-starship | Prompt modules, optional network/VCS integrations and native metrics; no implicit font bundle |
| OR-08-P09 | [yq-go](https://mikefarah.gitbook.io/yq) | convenience | void-yq-go | Supported data formats, shell-completion tooling and Go module closure |
| OR-08-P10 | [btop](https://github.com/aristocratos/btop) | core-tools | void-btop | Native CPU/memory/process metrics; optional GPU vendor libraries and sensors off until separately proven |
| OR-08-P11 | [bottom](https://github.com/ClementTsang/bottom) | alternative | void-bottom | Native metrics, battery/sensors and GPU integrations; compare with btop before selection |
| OR-08-P12 | [htop](https://htop.dev/) | alternative | void-htop | Native process backend, Unicode ncurses and optional sensors/affinity; no invented procfs backend |
| OR-08-P13 | [tmux](https://tmux.github.io) | core-tools | void-tmux | UTF-8/terminfo, event backend and platform integration such as systemd; preserve PTY/job control |
| OR-08-P14 | [neovim](https://neovim.io) | core-tools | void-neovim | LuaJIT/luv/libuv, bundled versus system libraries, tree-sitter grammars and remote providers; plugins offline and optional |
| OR-08-P15 | [helix](https://helix-editor.com/) | alternative | void-helix | Grammar compilation/runtime assets, LSP servers and clipboard helpers; optional services not bundled silently |
| OR-08-P16 | [yazi](https://yazi-rs.github.io) | convenience | void-yazi | Text file browsing first; image/video/PDF/archive previews, external openers and clipboard helpers separately selected |
| OR-08-P17 | [lazygit](https://github.com/jesseduffield/lazygit) | convenience | void-lazygit | Git executable, diff/merge editors, credential helpers and network transports; no account service activation |
| OR-08-P18 | [delta](https://github.com/dandavison/delta) | convenience | void-delta | Pager, syntax assets and Git integration; optional external tools explicit |
| OR-08-P19 | [atuin](https://atuin.sh) | later | void-atuin | Local history versus sync/server features, TLS/SQLite and shell hooks; no sync/account activation |
| OR-08-P20 | [git](https://git-scm.com/) | support | void-git | HTTPS/TLS and optional SSH transport; exclude GUI/gitk/Tcl-Tk, email/Perl/Python helpers unless needed |
| OR-08-P21 | [less](https://www.greenwoodsoftware.com/less) | support | void-less | Wide-character terminal behavior, regex provider and optional lesspipe helpers |
| OR-08-P22 | [ncurses](https://invisible-island.net/ncurses/) | support | void-ncurses | Wide-character ABI, selected terminfo entries and host tic versus target libraries; avoid executing target tic |
| OR-08-P23 | [foot](https://codeberg.org/dnkl/foot) | core-desktop | void-foot | Wayland-only terminal, terminfo, fcft/text, optional server mode and desktop notifications; audit FreeBSD polling adaptation |
| OR-08-P24 | [labwc](https://labwc.github.io/) | core-desktop | void-labwc | Xwayland off, exact wlroots backend, image/theme helpers and session helpers; forbid Meson fallback downloads |
| OR-08-P25 | [firefox](https://www.mozilla.org/firefox/) | core-desktop | void-firefox | GTK Wayland/no X, native sandbox/JIT, NSS/NSPR, bundled libraries; audit printing/audio/codecs/WebRTC/sync and X-based PGO separately |
| OR-08-P26 | [alacritty](https://github.com/alacritty/alacritty) | alternative | void-alacritty | Wayland-only upstream feature selection, EGL/render path, font handling and X backend exclusion |
| OR-08-P27 | [kitty](https://sw.kovidgoyal.net/kitty/) | alternative | void-kitty | Wayland backend, embedded Python/helpers, renderer and optional image/remote-control integrations; no X closure |
| OR-08-P28 | [sway](https://swaywm.org) | alternative | void-sway | Xwayland off, native wlroots/seat backend, bar/launcher helpers and screenshot tools; tiling is a provider decision |
| OR-08-P29 | [weston](https://wayland.freedesktop.org/) | alternative | void-weston | Only selected native backend/renderer; exclude X11, RDP and unselected remoting/demo clients |
| OR-08-P30 | [quickshell](https://quickshell.org) | later | void-quickshell | Qt private version coupling, Wayland protocols, optional DBus/PipeWire/UPower/notifications/MPRIS/tray integrations |
| OR-08-P31 | [fuzzel](https://codeberg.org/dnkl/fuzzel) | convenience | void-fuzzel | Font/icon/SVG support, desktop-entry launching and layer-shell protocol; minimal selected image dependencies |
| OR-08-P32 | [wl-clipboard](https://github.com/bugaevc/wl-clipboard) | convenience | void-wl-clipboard | Data-control protocol compatibility, text/MIME transfer and paste lifecycle; no X clipboard fallback |
| OR-08-P33 | [grim](https://gitlab.freedesktop.org/emersion/grim) | convenience | void-grim | Compositor capture protocol, PNG and optional JPEG encoder; no broad image toolchain |
| OR-08-P34 | [slurp](https://wayland.emersion.fr/slurp/) | convenience | void-slurp | Layer-shell, cursor/text rendering and selected fonts; match compositor protocol versions |
| OR-08-P35 | [wlr-randr](https://gitlab.freedesktop.org/emersion/wlr-randr) | convenience | void-wlr-randr | Output-management protocol and authorized mode changes; no promise every compositor supports it |
| OR-08-P36 | [wayland-utils](https://wayland.freedesktop.org/) | support | void-wayland-utils | wayland-info protocol inventory and optional EGL diagnostics; scanner host/target split |
| OR-08-P37 | [chromium](https://www.chromium.org/) | alternative | void-chromium | Official creator source rather than donor Linux repack; native Ozone/no X, sandbox/JIT, vendoring and optional media/printing/sync |
| OR-08-P38 | [xdg-desktop-portal](https://github.com/flatpak/xdg-desktop-portal) | later | void-xdg-desktop-portal | Required DBus and selected portal implementations; permission UI/lifecycle; no automatic service activation |
| OR-08-P39 | [xdg-desktop-portal-wlr](https://github.com/emersion/xdg-desktop-portal-wlr) | later | void-xdg-desktop-portal-wlr | Selected capture/screen-share interfaces, PipeWire and portal protocol compatibility; no initial capture stack |
| OR-08-P40 | [wayland](https://wayland.freedesktop.org/) | foundation | void-wayland | Host scanner versus target client/server libraries, event-loop/FD transport and docs/tests separation |
| OR-08-P41 | [wayland-protocols](https://wayland.freedesktop.org) | foundation | void-wayland-protocols | Exact XML revision and required stable/staging protocols; host generation inputs with no runtime daemon |
| OR-08-P42 | [wlroots0.20](https://gitlab.freedesktop.org/wlroots/wlroots) | foundation | void-wlroots0.20 | Real versioned source rather than metapackage; native backend/renderer/allocator, libseat and Xwayland/X11 off |
| OR-08-P43 | [mesa](https://www.mesa3d.org/) | foundation | void-mesa | Graphics-owner-selected drivers/APIs/loader; EGL/GBM/Vulkan/OpenGL choices, LLVM dependency and no GLX/Xlib; NVIDIA readiness is separate |
| OR-08-P44 | [libdrm](https://dri.freedesktop.org/) | foundation | void-libdrm | Selected device/driver interfaces and helpers only; Linux DRM ioctl compatibility not assumed |
| OR-08-P45 | [libinput](https://www.freedesktop.org/wiki/Software/libinput) | foundation | void-libinput | Native input/device discovery versus Linux evdev/udev assumptions; debug GUI/tests off target unless selected |
| OR-08-P46 | [seatd](https://sr.ht/~kennylevinsen/seatd/) | foundation | void-seatd | libseat provider versus daemon, builtin/logind alternatives; owner-approved device grants without implicit privileged daemon |
| OR-08-P47 | [libxkbcommon](https://xkbcommon.org/) | foundation | void-libxkbcommon | X11/xcb integration off; required keymap/text functionality and optional tooling |
| OR-08-P48 | [xkeyboard-config](https://www.freedesktop.org/wiki/Software/XKeyboardConfig) | foundation | void-xkeyboard-config | Selected layout/locale data and compatibility with xkbcommon; no X server implied by data origin |
| OR-08-P49 | [fontconfig](http://www.fontconfig.org) | foundation | void-fontconfig | Native font discovery/cache paths, XML provider and host cache generation versus target runtime |
| OR-08-P50 | [freetype](https://www.freetype.org/) | foundation | void-freetype | Required rasterizers, compression/image dependencies and optional HarfBuzz shaping interaction; resolve bootstrap cycle |
| OR-08-P51 | [harfbuzz](https://harfbuzz.github.io/) | foundation | void-harfbuzz | FreeType/ICU/GLib and optional subset/tools choices; preserve required browser shaping and scripts |
| OR-08-P52 | [fcft](https://codeberg.org/dnkl/fcft) | foundation | void-fcft | Selected shaping/rasterization/image support and cache behavior; align foot/fuzzel text requirements |
| OR-08-P53 | [pixman](http://pixman.org/) | foundation | void-pixman | Target CPU/SIMD implementations, runtime dispatch and test inputs; retain CPU rendering path |
| OR-08-P54 | [gtk+3](https://www.gtk.org/) | foundation | void-gtk+3 | GDK Wayland only, X11 off; printing/CUPS, accessibility and introspection audited; required browser text dependencies retained |
| OR-08-P55 | [qt6-base](https://www.qt.io) | later-foundation | void-qt6-base | Wayland-compatible GUI/render backend, XCB off, TLS, DBus and optional SQL/printing; split host tools |
| OR-08-P56 | [qt6-declarative](https://www.qt.io) | later-foundation | void-qt6-declarative | Qt Quick/QML/JIT/native memory semantics, required imports and shader tools; pin compatible private modules |
| OR-08-P57 | [qt6-wayland](https://www.qt.io) | later-foundation | void-qt6-wayland | Client plugin and selected protocol extensions; compositor module only if needed, host generators and no XCB |
| OR-08-P58 | [xwayland](https://wayland.freedesktop.org/xserver.html) | deferred | none; deferred research | Only after a named must-have legacy application and separately approved X profile; source/donor dossier not yet captured |


Track meanings: core-desktop is the proposed first terminal/compositor/browser;
core-tools is a prioritized selection pool, not a mandatory all-at-once install.
Support/foundation follows the actually selected dependency closure. Convenience
follows core bring-up. Alternative is comparison only until selected. Later and
later-foundation cover optional history, portal and Quickshell/Qt preparation.
Deferred Xwayland needs a separate user-approved scope and profile, never an exception
that weakens the initial no-X profile. Package-specific selection can reduce this pool.

Additional transitive sources (including GLib/Pango/Cairo, NSS/NSPR, ICU, image/XML
libraries, event libraries, Lua and language dependencies) must be expanded under
D05 and their consuming package dossiers. Add concrete child stories here when those
sources are selected; do not treat absence from the initial 58 as permission to fetch
or omit them. D09 also owns fonts/data not yet selected by the study.


2026-09-07 research progress — D02/D03/D04 and P23/P24/P25:
[core source dossiers](../docs/research/DESKTOP-CORE-SOURCES.md) now bind foot 1.28.0,
labwc 0.20.2 and Firefox 155.0.1 research revisions, verified upstream option syntax,
donor adaptation comparisons and five sampled Firefox patch dispositions. These are
partial preparation only; all stories remain planned and builds blocked. No source
release or patch is selected/admitted. Follow-up within D05/D07/D09/D10: fcft/tllist/
utf8proc sources, wlroots/GTK no-X closure, fonts/terminfo and browser native DBus/
JIT/IPC/containment requirements. D04 can now use concrete text, X exclusion and
runtime-helper examples for an inert owner handoff without changing schemas.


## Simplicity adoption follow-up — 2026-09-07

SE-01–SE-05 is adopted prospectively as an unreleased local process snapshot; see
[scope and evidence](../docs/evidence/simplicity-adoption/RESULTS.md). These findings
use this existing backlog. They are author triage, not implementation defects proved
by a full audit or authorization for a cleanup campaign.

| Existing work / finding | Delivery impact and risk | Next action / acceptance |
| --- | --- | --- |
| OR-08-D04/D05/D06: option proposal includes constraints, roles, variants and update identity before a consumer schema exists | High risk before implementation: origins could duplicate pkg-mgr's solver/state authority and delay the first handoff | At the next real D04 design change, compare one explicitly resolved inert package case with general resolution; answer all three questions and assess responsibility/control flow/state/failure/cost in that same description. Keep only needed producer fields; defer machinery until an actual accepted case needs it |
| OR-03/08 evidence maintenance: six separate validation runners, including three similar desktop runners, repeat command/tool/input/log handling | Medium maintenance risk: fixes can drift; no current failing outcome established. Does not block package-source research or R1 | When the next runner change is required, compare reuse of an existing runner with a narrow common helper. Preserve old receipts, failure classification and exact input hashes; prove affected invocation/output compatibility before any consolidation. Do not rewrite retained historical evidence now |
| OR-05/06 and OR-08-D07: trust/storage proposals must serve the first exact source closure; browser archives exceed the current fixture cap | High scope risk before storage expansion: size pressure could prematurely justify general backends, daemon/database or homemade trust code | Use the already planned intake decision to compare a bounded direct filesystem path with a maintained component; justify dependency/operation/recovery costs and actual object limits. Preserve TUF evaluation, trust boundaries and current limits until separately reviewed implementation |

The prospective substantial-change assessment remains pending until actual design
work occurs. This process update neither implements those follow-ups nor certifies
the repository as simple/conformant. Existing desktop NVIDIA and R1 owner gates remain.

## Base-first source preparation — 2026-10-04

Maintainer direction and acceptance are detailed in [base scope](../docs/BASE-PACKAGES.md).
These extend existing milestones; they do not add another backlog or implement a
build engine. Preparation is actionable now; builds/admission await owner contracts.

| Story | Work and order | Acceptance |
| --- | --- | --- |
| OR-04-B01 | First: complete vanilla dash dossier | Resolve source authentication/license/update ownership, pin exact source/SDK/generator closure, record zero or justified patch set; consumer agreement precedes build and native admission |
| OR-04-B02 | Next: concrete feature and payload selections | Use dash and userland-selected Toybox applets; map real upstream controls into explicit minimal/development selections, required docs/licenses/locale/terminfo behavior, conditional dependencies and unsupported-choice rejections; no generic option DSL |
| OR-04-B03 | SDK/performance/cache handoff | Separate compiler/CPU/optimization/debug flags from features; define target measurements and correctness oracle, effective identity and cache-off baseline; evaluate optional maintained caches before owner implementation, never infer performance or trust from a cache hit |
| OR-07-B01 | User-maintained exact-base patch derivation | Retain unchanged upstream/base inputs, ordered licensed patches, derived identity and explicit replacement approval; stale base/patch conflicts/transitive overrides/cache mismatch reject in matching pkg-mgr witness; no priority-based replacement |

Dash progress (2026-10-04): [dossier evidence](../docs/evidence/dash-dossier/RESULTS.md)
records archive identity, Debian/pkgsrc checksum agreement, upstream two-file
comparison, real configure/payload controls and successful existing store round trip.
B01 remains partial: trusted authentication, full license/maintenance and native
SDK/generator/consumer agreement are open. B02 has actual control/donor-conflict
inputs; no generic option interface or package build was added.

Continuation (2026-10-04): [base closure evidence](../docs/evidence/base-closure/RESULTS.md)
adds valid upstream dash signature/tamper controls, Toybox's actual applet/help/library/
Bash/generator controls and33 command mappings. Archive pins and zero-patch proposal
are unchanged. OR-04 package execution/admission is **blocked** on accepted source
trust bootstrap and real target/SDK/recipe/materialization/review semantics; current
owner native/SDK work is acknowledged without promoting its bounded scope. The
FIRST-HANDOFF table lists known inputs and exact decisions needed. Further inert
provider research remains possible; it does not bypass these gates or admit a package.

Musl/SDK and ncurses/terminfo are prerequisite dossiers as the selected closure
requires; Zsh and unresolved external utility providers remain userland decisions.
No source was fetched, package built or overlay applied by this preparation update.


## Selected headless image implementation work — 2026-10-04

[BASE-PACKAGES](../docs/BASE-PACKAGES.md) is the authoritative local record of the
maintainer's completed membership/capability Q&A. These rows extend existing OR-04/
06/08 work; userland/pkg-mgr/sys-init/kernel/installer owner acceptance remains open.
Dossiers/configuration research may proceed now; no package build or activation is
performed or authorized merely by listing a capability. Desktop gates are preserved.

| Story | Work / owner handoff | Acceptance |
| --- | --- | --- |
| OR-04-B04 | Translate selected headless base into exact providers and closures; userland/pkg-mgr | Preserve named selections and dependency boundaries; choose pending utility/pager/archive/diagnostic/service providers using upstream-first evidence; authenticate source/license/SDK closure; Git is conditional, aliases retain script behavior; source/native witness per package |
| OR-04-B05 | Include local build environment; pkg-mgr/userland | LLVM/Clang and Rust/Cargo plus agreed build systems/runtime/dev inputs build a selected package offline on target; prove host/target distinction, unsupported option rejection and approved missing-tool offers; rescue omits compilers without breaking required apps |
| OR-08-B01 | Encrypted persistent and small live/rescue profiles; kernel/userland/installer | Easy setup/unlock, explicit key/recovery UX, qualified boot and disk/repair workflows; retained known-good kernel/base recovers offline; denial, corrupt/missing recovery inputs and interruption classified; no invented crypto or automatic rollback claim |
| OR-08-B02 | Network and secure service defaults; native/sys-init/userland/installer | Qualify Ethernet/Wi-Fi/IPv6 and static/automatic configuration; encrypted DNS choice excludes Google and no silent fallback; trustworthy time, key-only SSH, local password/doas, explicit firewall rules, rotated/redacted logging and per-user cron/timers work with grant/denial/teardown witnesses; partial development images state gaps |
| OR-08-B03 | Selected update policy; pkg-mgr/sys-init/installer | Authenticated security classification and trusted freshness, security updates automatic under configured policy, other updates require approval; notify both, no automatic reboot; configuration, reverse-dependency, interruption and offline recovery guards remain enforced |
| OR-08-B04 | Complete usable headless-image qualification; all affected owners | Run integrated boot/login/elevation, offline edit/help/diagnostic, source-build, networking/SSH/firewall, encryption/recovery, service and update-policy witnesses against exact image/profile pins; no complete-base claim from host tests or unavailable native roles |

This closes the local Q&A selection, not any implementation milestone. Continue
OR-04-B01's dash dossier, map the selected Toybox command gaps, then B04/B05 provider/
toolchain closure and the B01/B02 platform handoffs. Modern AI/mesh expansion is
future direction; it does not add packages or services to the first image.

## OR-04 authoring implementation — 2026-10-19

Maintainer authorized finishing the small local repository design and creating the
first package definitions. [Local v1 contract](../docs/contracts/PACKAGE-TREE.md)
now fixes layout, physical input names, checksum metadata, phase/owner boundaries,
options/payload/dependency roles and exact-base customization. Existing source
record/publisher/consumer schemas and released pins remain unchanged.

[Dash and Toybox](../packages/README.md) have real pinned source.kv files, literal
Make definitions, POSIX phase drafts, required license text and Toybox miniconfig.
These advance B01/B02; they do not complete OR-04. Source authority, combined license
and exact SDK/consumer agreement still block execution/admission. Extract/test phases
reject until the required owner binding/oracles exist; configure/build/stage are
unexecuted drafts, statically checked only. No donor engine, broad option resolver,
new parser, package build or sibling implementation is introduced.

Next on the existing B01/B02/B04/B05 path: affected owners review the concrete seam,
bind source trust, exact runtime/generator/bootstrap inputs and safe intake/test
oracles, then qualify the first private offline handoff. SDK/runtime and build/archive/
text prerequisites precede broader selected package recipes; desktop gate is intact.

OR-04 authoring follow-up, 2026-10-19: synthetic phase controls now exercise the real
dash/Toybox draft dispatch against recording tools and private test data. Arg/env
preservation, payload/notices, guards and failed/partial stage behavior are covered
without upstream compilation or metadata execution. The ordinary gate and coverage
inventory include 13 host tests. This advances B01/B02 recipe qualification only;
source enrollment, safe intake, effective config/library/native oracles and owner
consumer/SDK acceptance remain open. Evidence: docs/evidence/recipe-controls.

OR-04-B01 continuation, 2026-10-19: [dash intake and SDK gate](../docs/contracts/DASH-INTAKE.md)
adds actual pinned-source private extraction with 12 host policy/failure tests,
refreshed upstream signature/tamper observations and a narrowly scoped trust-enrollment
proposal. The corrected session candidate's 571 files/tool identities verify; its
prebuilt dash/CRT/libc and private ABI23 scope do not close the source SDK handoff.
Execution/admission is blocked on independent signer confirmation and owner-selected
source-rebuildable SDK/adaptation/generator/consumer inputs. No missing-tool or
extraction failure is invented. Source/standards pins and recipe gates stay intact.
Evidence: docs/evidence/dash-intake. This advances existing B01/B05; no new backlog.

## OR-19 — Adopt Temper engineering and verification guidance

Cam selected this update on 2026-12-13. The Temper lead owns this change.
The target is local `main` from `a25b7aec7dd25e6d49b117e6d7ffc99016e4c07b`.
The current source is `35492a5376b48ce1603dc847624104b9af175ec1`.
The reviewed replacement is `38582d6f08504a82b5990ce83a1aad30357828cb`.

Update the method, documentation, workflow and verification references, provenance,
manifest and any duplicate live pin. Check the owning component and caller contracts,
select checks by risk, and keep existing delivery requirements. Preserve local policy,
role choices, active work and budgets. No product or publication work is included.

Verify both inventories, hashes, links, startup and handoff. Require
sh tests/check.sh, applicable hooks and separate review.
Stop integration for drift, missing authority or failed checks. Keep temporary output
isolated. Record actual evidence and integration here.

Separate source reviewer: rollout_review (peer agent). The retained inventories,
checksums and ten upstream files matched the reviewed sources. The local
entry point leads to the selected item, applicable checks and integration policy.
No change to the local work selection rules is required.
The initial host source checks passed. Final check and review evidence belongs
to the private OR-19 receipt tied to the integrated tree. No runtime, native or
release acceptance follows. This item completes when the reviewed candidate
passes its gates and lands on the named target. Until then it remains in review.

## OR-20 — Adopt Temper Phase 2 guidance

Cam selected this update on 2026-12-13. The Temper lead owns this item.
Target local `main` from `ba12164b123f1c6e7afb1c996fa56372821a1116`.
Replace `38582d6f08504a82b5990ce83a1aad30357828cb` with
`94c09a95c1915c4cf07f81e98971f60e7767a2d2` in the retained bundle.

Refresh the workflow, verification and extension references, provenance,
manifest and any live policy pin. Reuse investigation findings, check affected
callers and preserve earlier behavior through follow-up work. Local decisions,
active tasks, Codex roles, retry limits and required gates stay in force.
This documentation update grants no execution, release or publication rights.

Check both inventories and manifests against the immutable sources. Follow
links from the agent entry point to this record and the governing policies.
Require `sh tests/check.sh`, applicable hooks and separate review.
Stop on source drift, missing authority or failed checks. Restore the previous
pin through the normal reviewed change process if a rollback is necessary.

The Temper integration lead reviews the exact candidate as a separate agent.
Keep actual checks, findings, reviewer and accepted commit in the private
OR-20 receipt under `temper-94c09a9`. This item closes only when the checks
and review pass and the accepted commit lands on the named local target.
No runtime or native qualification follows.
