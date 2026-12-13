# Desktop source and feature policy proposal

2026-09-07. SPDX-License-Identifier: BSD-2-Clause.

This is the maintainer's upstream-first direction translated into proposed
acceptance criteria. Work and status live only in the [OR-08 roadmap](../../.planning/ROADMAP.md).
This is not executable configuration, a new source schema, pkg-mgr acceptance or
permission to build. The [58-candidate study](../research/DESKTOP-POC.md) and its
unchanged source receipts supply the starting evidence. No candidate is admitted.

## Reuse and ownership

| Observed surface | Reuse | Remaining decision |
| --- | --- | --- |
| pkg-mgr `mk/pkg.mk`, BUILD-FIXTURE | Trusted Make/shell recipes and fetch/verify/extract/patch/configure/build/test/stage/manifest phases | Per-package option translation and offline cross-build adapters after owner agreement |
| pkg-mgr `mk/package-evidence.sh` | Recipe/helper/source hashes and dependency-record fingerprints | Complete effective feature/patch/SDK closure binding; current evidence is advisory |
| pkg-mgr PACKAGE-STATE | Editable world, explicit dependencies, reverse dependencies and non-deleting orphan reports | Conditional dependencies, provider/variant identity and option-change rebuild policy |
| pkg-mgr UPDATE-PREFLIGHT and REPLACEMENT-POLICY | Existing read-only comparison and guarded private-root replacement contracts | Feature/ABI transitions must be represented in accepted records before those guards can cover them |
| pkg-mgr roadmap, “Later, when evidence supports it” | Existing options/overlays and dependency-resolution intent | General USE-style resolution remains owner-planned in the inspected contracts |
| Origins SOURCE-RECORDS draft | Ordered patch inputs, resolved option name/value pairs and exact dependency references | Option definitions/constraints and role expansion are not represented; no silent field additions |

The read-only [owner input receipt](../evidence/desktop-roadmap/owner-inputs.json)
identifies this inspection. Make variables and CLI command options are not evidence
of a package feature resolver. Existing package-state docs explicitly say there is
no version-constraint solver. This is a bounded interface audit, not a claim that
all past research or every pkg-mgr implementation file was exhaustively reviewed.

Origins prepares reviewable sources, package feature descriptions and exact selected
closures. pkg-mgr owns resolution, execution, local intent/state and update policy;
userland selects image membership/providers; Aether owns native facilities; sys-init
owns lifecycle. Shared format changes require OR-02 and affected-owner acceptance.
Published Foundations ownership remains authoritative; the origins split is still
a local coordination proposal. No sibling implementation or roadmap is changed here.

## Upstream sources and a small patch stack

Prefer creator-published immutable releases and their build definitions. For each
selected version, retain canonical project/release URL, exact archive bytes/size/hash,
release/tag/commit relation, available signature and signer-validation evidence,
license/notices and update authority. A hash copied from a donor is only an observation.
Missing upstream signatures need an explicit reviewed authentication route; neither
a HTTPS URL nor a tag alone grants admission. Follow existing OR-04/05 trust gates.

Record submodules, LFS objects, generated-source provenance, Rust crates, Go modules,
language lockfiles, grammar/data/font inputs and bundled libraries. Verify whether
release archives differ from Git-generated archives. Prefer upstream distributions;
justify any repack, preserve its original inputs and transformation, and review its
license. A browser's vendored dependencies may be required by upstream; do not force
unbundling where it breaks supported versions or security maintenance.

Use upstream switches first, then upstream fixes/backports, then individually reviewed
portability patches from FreeBSD Ports/pkgsrc/Gentoo, then the smallest Aether-specific
adaptation. Void recipes remain useful dependency comparisons. This is a preference
order, not automatic trust in any donor. Never execute donor code to discover metadata.
Do not import eclasses/framework helpers wholesale or copy Linux service assumptions.
Existing supplemental receipts are `freebsd-foot`, `freebsd-firefox`,
`pkgsrc-ripgrep`, `pkgsrc-tmux` and `pkgsrc-firefox` in the original source index;
use these alongside each row's Void comparison. Gentoo feature guidance has been
consulted, but no package-specific ebuild/patch set has been captured or accepted.
D03 must locate and pin relevant donor files before considering their patches.

Each patch dossier must bind original author/license, source URL and immutable donor
revision/path/hash, upstream issue/submission, exact base version, rationale, ordered
application, feature condition if any, tests, maintainer and removal/rebase condition.
Distinguish portability, build determinism, optional integration, security and local
behavior changes. Prefer no patch; keep unrelated changes separate. Required security
or native-correctness patches cannot be disabled while retaining eligibility. Optional
behavior patches need explicit selection and separate identity. Record rejected donor
patches and reasons so future updates do not reintroduce them accidentally.

Future patch execution must reject wrong base bytes, fuzz/offset drift unless expressly
reviewed, missing/reordered patches and digest mismatch. Record the resulting source
tree identity and configuration. Upstreaming/removing a patch is part of its lifecycle;
a new release requires re-audit, not automatic forward application. No patches or
source archives are imported by this planning change.

## User-selectable features

Borrow the principle of deliberate optional dependencies from
[Gentoo's USE guide](https://devmanual.gentoo.org/general-concepts/use-flags/):
features should have meaningful user effects and should not depend on accidental
build-host library discovery. [Gentoo PMS 8](https://projects.gentoo.org/pms/8/pms.html)
supplies prior art for constraints and dependency feature requirements.
[FreeBSD's options framework](https://docs.freebsd.org/en/books/porters-handbook/makefiles/#makefile-options)
supplies prior art for option groups and configure/dependency mappings. These are
references, not a promise to support their syntax or all framework behavior.

The following are local proposal requirements for the pkg-mgr handoff:

- Describe package-scoped positive feature names, purpose, supported versions/targets,
  type (boolean or constrained choice), default, dependency/capability effects and
  exact upstream build switch. Treat build-time choice, runtime configuration,
  separately installable component and required capability as different things.
  Do not invent an OFF switch for a required dependency or patch just to create one.
- Resolve package defaults, selected profile defaults and explicit per-package user
  choices in a documented order; hard target/profile constraints override none
  silently. Reject conflicting explicit requests with the reason and dependency path.
  Record requested and effective values, the source of each decision and policy revision.
  Global conveniences must expand into declared package options, never arbitrary flags.
- Express required-together, conflicts, exactly-one/at-least-one groups and dependency
  feature requirements where actual cases need them. Unknown names, unsupported
  values, impossible combinations and missing providers fail before build effects.
  Keep compiler optimization and build/test policy separate from application features.
- Lock initial target X11/Xwayland/libX11/libxcb paths off, including plugins and
  transitive dependencies. Runtime Wayland preference is insufficient. If a mandatory
  dependency needs X, mark the candidate blocked. Do not quietly relax the profile.
- Initially omit optional audio/video capture, printing, account sync, heavyweight
  previews and desktop-service integrations. Audit upstream support before promising
  their removal. Retain essential text, terminal behavior and browser security/TLS.
  A disabled unsupported native capability cannot count as a working required feature.
- Translate every supported selection into explicit configure/CMake/Meson/Cargo/etc.
  arguments; override automatic dependency detection and disable fallback downloads.
  Record enabled features too: default-off everywhere can yield a useless package.
  Unrelated installed host libraries must not alter the selected target closure.
- Separate host executables, target build libraries, runtime dependencies and test
  inputs. Record exact providers, versions, roles and required feature variants.
  Map upstream/donor names to stable owner-agreed package identities; do not copy
  display labels into a stricter schema. For example, the research label `gtk+3`
  contains a character disallowed by SOURCE-RECORDS tokens, and `wlroots0.20` is an
  observed donor family label, not a selected origins version or slot policy.
  Deduplicate shared inputs without losing reasons or roles. Existing source-v1 only
  has `build`/`target` roles and one dependency per package: richer semantics require
  a reviewed revision, not incompatible data labelled v1.
- Removing a feature removes its optional dependency edge. The package can remain
  because another selected root/feature needs it. Show why each dependency remains;
  report newly unnecessary packages through pkg-mgr's existing non-deleting views.
  A flag edit alone never authorizes removal, service shutdown or replacement.
- Bind effective features, profile, ordered patches, sources, dependency/SDK identities
  and recipe revision into owner-agreed evidence/cache identity. Never reuse outputs
  built with different required features. Feature/ABI changes need affected reverse
  dependent analysis and existing preflight/recovery guards, not a new origins engine.
  Side-by-side variants, slots/subslots or a solver are deferred unless real cases
  require and owners accept them; first closures can be explicitly resolved.
- Treat overlays as explicit scoped selections under OR-07. User feature preferences
  cannot bypass base/toolchain replacement allowlists, trust policy or security fixes.
  Collection membership, build choices, installation and service activation are separate.

For example, optional ripgrep PCRE2 support needs an audited on/off mapping and PCRE2
edge only when selected; a different root may still retain PCRE2. A Wayland compositor
requesting Xwayland conflicts with the initial profile even if upstream defaults it
on. These are planning examples, not implemented option names or commands.

## Definition of done for every package story

Each roadmap package row inherits all of these requirements:

1. **Preparation:** choose disposition/provider with userland; locate the actual
   creator release and build documentation using the recorded upstream URL and donor
   receipt; select no moving version implicitly. Write the source/authentication/license
   dossier, donor comparison and explicit zero-patch or ordered patch decision.
2. **Feature audit:** resolve the row's choices for that exact version. For each, record
   upstream switch/location or “runtime”, “separate package”, “mandatory” or “unsupported”;
   default/effective setting, dependency impact and reason. Unknown support remains
   blocked or pending, never a fabricated flag. Record what remains mandatory when OFF.
3. **Closure:** enumerate and pin all transitive sources, selected features, patches,
   licenses, host tools and target dependencies; account for generated/bundled inputs,
   bootstrap cycles and archive limits. The 58 entries are starting candidates, not
   a complete dependency graph. Missing dependencies become prerequisites under these
   existing stories; do not mark closure complete or enlarge the base queue silently.
4. **Build gate:** attach graphics-owner NVIDIA-ready evidence plus every applicable
   ABI/runtime/render/input/IPC/network/security gate from the original matrix, then
   obtain source/consumer acceptance. Before this, research only. No candidate builds
   (including CLI packages) are authorized. Archive intake/extraction needs its own
   reviewed policy; the [store limit](LOCAL-STORE.md) grants no desktop intake approval.
5. **Future witnesses:** after those gates, use pkg-mgr's accepted phases in an explicit
   private root. Run the original row's native positive and negative witness. Exercise
   each supported option both ways, constrained pairs and representative combined
   profiles; inspect actual configuration, dependencies, linked objects, loaded modules
   and payload. An intentionally impossible combination must reject before effects.
   Demonstrate OFF removes the feature/edge and cannot be undone by host discovery;
   ON works on the declared native target. Unsupported ON is a rejection case.
6. **Handoff:** retain exact inputs/commands/tool identities/logs/failures; distinguish
   host staging, native acceptance and independent review. Future completion requires
   a no-network build, no-X target closure and owner-approved source handoff. Desktop
   selection does not itself admit a base package or authorize publishing/installation.

A browser POC must ultimately show HTTPS with correct DNS/TLS/time and effective native
renderer containment. Local-page rendering or disabling the sandbox is not that
acceptance. A complete minimal session also needs fonts, terminfo, trusted roots,
input/session teardown and a userland-approved shell; those are explicit shared stories.
