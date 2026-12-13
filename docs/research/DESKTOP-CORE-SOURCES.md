# Core desktop: upstream source and option dossiers

2026-09-07. SPDX-License-Identifier: BSD-2-Clause (original analysis only).
Research progress for OR-08-D02/D03/D04 and P23/P24/P25. No native package builds,
archives, selected release pins, applied patches or owner acceptance.
Work/status remains in [ROADMAP](../../.planning/ROADMAP.md); this document supplies
research evidence under the [source/options policy](../contracts/DESKTOP-SOURCE-OPTIONS.md).
The original 58-entry matrix remains an unchanged historical feasibility snapshot.

**Conclusion:** upstream already offers the main no-X switches for labwc and Firefox.
Foot has useful text/accounting controls, but systemd metadata discovery needs explicit
handling. Those are promising recipe choices; none supplies Aether's missing or
unaccepted native runtime, compositor backend or browser containment contracts.
Gentoo provides a closer Firefox no-X option comparison than the captured FreeBSD
framework, whose shared Gecko rules still declare X libraries.

## Evidence and release anchors

The [reference index](../evidence/desktop-core-sources/references.json) binds IDs used
below to URLs, compressed and decoded hashes, retrieval time and source revisions.
All code was inspected as text, never executed. Moving release/directory APIs are
observations; build files and sampled patches use resolved commit URLs. Tags can move;
the full resolved commit and response hashes are the research anchors. None is an
approved source-release record or an independently authenticated trust root.

| Candidate | Observed release and fixed build-file revision | Source/authentication observation | Still missing |
| --- | --- | --- | --- |
| foot | 1.28.0; `ab33c9a19d626f8d0ac0bd1adfdba21946ada948` | Creator release API lists `foot-1.28.0.tar.gz` (1,202,880 bytes) and `.sig`; Codeberg reports its annotated tag verified | Independent signer bootstrap and archive signature/hash verification; no archive fetched |
| labwc | 0.20.2; `97f28877a343e062f3178d201f0248cd9c2610cf` | GitHub release API lists no uploaded assets, supplies generated archive route; annotated tag API reports unsigned | Reviewed source authentication route, exact archive bytes/hash and generated-archive/tag relationship |
| Firefox | 155.0.1; `fb95137a04eb8fe1196cb12f26b100c1e060295c` | Mozilla source directory lists creator `.source.tar.xz` and `.asc`; SHA256SUMS names its digest | Signer/bootstrap verification, archive-byte verification and release archive versus Git source/generation closure |

Firefox's published, **unverified here**, source SHA-256 is
`7548acd4788d4d0dce7ef9e14e62f7041df8746d9cfe4c05e923747954370d13`.
The directory displays 774M, not an exact byte count. It exceeds the [store limit](../contracts/LOCAL-STORE.md); no archive import, splitting or size-limit change is authorized.
Mozilla's product-details snapshot also lists ESR channels (140.15.0esr and
153.2.0esr in distinct fields). This study examines rapid-release 155.0.1 only;
ESR versus rapid and actual maintained version selection remain D01/D02 decisions.
Do not assume rapid-release switches or patches apply unchanged to ESR.

Source discovery links: [foot releases](https://codeberg.org/dnkl/foot/releases),
[labwc releases](https://github.com/labwc/labwc/releases),
[Mozilla 155.0.1 source](https://archive.mozilla.org/pub/firefox/releases/155.0.1/source/).
Foot's signature presence/Codeberg verification label is useful evidence, not our
verification. Labwc's unsigned tag is an authentication gap, not proof of bad code.
No package is promoted by a donor Manifest, release API or descriptive checksum.

## Foot — P23

Inspected upstream `meson_options.txt` and `meson.build` at the revision above
(reference IDs `foot-options`, `foot-build`). License file says MIT. The source
release route is preferable to the FreeBSD recipe's generated Codeberg archive route;
do not substitute one archive's checksum for the other.

| Decision | Verified upstream control / observed behavior | Proposed initial disposition and consequence |
| --- | --- | --- |
| Grapheme clusters | `-Dgrapheme-clustering=enabled` / `disabled`; uses libutf8proc, useful with fcft built with HarfBuzz | Prefer enabled for usable Unicode; exact text/glyph tests required. OFF can remove libutf8proc edge but sacrifices clustering |
| IME | `-Dime=true` / `false`; default true | Keep true unless owner explicitly narrows input scope; protocol/runtime behavior still needs a witness |
| Terminfo | `-Dterminfo=enabled` / `disabled`, `default-terminfo`, custom install location; `tic` is a native host tool | Keep foot-specific terminfo through D09; separate output package is possible, not permission to omit data |
| Login accounting | `-Dutmp-backend=none`, `libutempter`, `ulog`, `auto`; helper-path setting | Propose explicit `none` pending native accounting owner; do not inherit Linux/FreeBSD helper choice |
| Docs/themes | `docs` feature, `themes` boolean | Keep required license/notices and useful manual; theme selection is small data, not a reason for a custom downstream fork |
| Tests/optimization | `tests` boolean; Meson PGO appears in build logic | Record host/target test split; omit PGO initially because donor training executes built target programs |
| systemd units | Auto `dependency('systemd', required: false)` plus string `systemd-units-dir`; no explicit disabled feature in inspected options | Empty path is NOT an OFF switch if systemd metadata is discoverable. Require controlled discovery/payload audit, or a small separately reviewed upstreamable switch patch |
| Notifications/openers/server | FreeBSD NOTIFY/XDG add runtime helpers; upstream builds desktop/server artifacts | Runtime/separate helper choices, not verified upstream booleans. No implicit notification daemon, xdg-utils or service activation |

Direct dependency observations: wayland client/cursor, wayland-protocols >=1.41,
xkbcommon >=1.6.0, pixman, fontconfig, tllist >=1.1.0,
fcft >=3.3.1 and <4.0.0, threads and selected libutf8proc. Scanner, scdoc and tic
are host tools. Optional epoll-shim discovery and native polling/PTYS remain D01/D05;
no Linux ABI emulation is established by finding a shim. tllist/fcft fallbacks and
all transitive font/text sources need explicit offline closure.

**Donor dispositions:** pinned Gentoo recipe is 1.27.0, not the upstream 1.28.0
anchor. It usefully separates foot terminfo, requires HarfBuzz when clustering is
selected and maps accounting to libutempter/none. Its `sed` edits suppress systemd
discovery, alter docs and remove LICENSE installation; its install phase adds
OpenRC/systemd files. These are donor packaging behavior, not patches to import.
Retain licenses and route lifecycle to sys-init. The captured Gentoo files listing
contains only `foot.initd`; no separate portability patch is demonstrated there.

FreeBSD 1.28.0 explicitly depends on epoll-shim and evdev-proto. It edits `/etc`
prefixes and sample-config installation in its recipe; those changes are specific
to FreeBSD layout/config policy. Its default PGO runs generated target programs.
Use this as evidence of portability needs, not native build readiness or a reusable
cross-build procedure. No foot patch is accepted; native polling/source audit and
systemd-discovery handling remain open.

## Labwc — P24

Inspected `labwc-options`/`labwc-build`; creator LICENSE is GPL-2 text. Confirm
per-file notices and combined dependency licenses during intake. Gentoo's pinned
0.20.2 ebuild is a same-version feature comparison and does not show a package patch
phase. That is not proof the complete build closure is patch-free.

| Decision | Verified upstream control | Proposed initial disposition |
| --- | --- | --- |
| Xwayland | `-Dxwayland=disabled`; upstream sets HAVE_XWAYLAND false | Required OFF; matching wlroots and all dependencies must also exclude X. Gentoo `X` maps here and controls XCB/Xwayland edges |
| SVG buttons | `-Dsvg=disabled`; source forces HAVE_RSVG false | Start without librsvg-dependent buttons if UI remains usable; inspect actual linkage because discovery still occurs |
| Window icons | `-Dicon=disabled`; HAVE_LIBSFDO follows choice | Candidate OFF to reduce libsfdo components; verify linked/payload closure, not only macro value |
| Notification helper | `-Dlabnag=disabled` declared in options | Candidate OFF; subdirectory/build behavior not yet audited completely |
| systemd session file | `-Dsystemd-session=disabled` | Required OFF for this proposed session; sys-init owns actual lifecycle |
| Translations/docs/tests | `nls`, `man-pages`, `test` feature controls | Freeze locale/manual/test inputs explicitly; do not inherit auto discovery |

Actual 0.20.2 minima differ from some older donor hints: wlroots-0.20 >=0.20.1
and <0.21.0, wayland-server >=1.22.90, wayland-protocols >=1.39. It also declares
xkbcommon, libxml2, GLib, Cairo/Pango, pixman, libpng; DRM and libinput depend on the
wlroots backend (libinput >=1.26 when required). Icon components require libsfdo
>=0.1.3. These are observed upstream constraints, not selected closure versions.

wlroots backend flags cannot create an Aether display/input/allocator interface.
D05 must pin a compatible no-X wlroots closure, expand GLib/Pango/Cairo/libxml2/libpng
and determine whether proposed icon/SVG exclusion really removes those dependency
edges. Keep Meson fallback acquisition off and supply exact inputs. No labwc patch
is accepted from this inspection; native backend changes belong to owner work.

## Firefox — P25

Inspected Mozilla's fixed-revision `toolkit/moz.configure`, browser/top-level config
and licensing pointer. The full `toolkit/content/license.html` reference is retained.
Mozilla does not grant trademark rights with the code license: distribution naming,
branding and third-party notices need review separately from source retention.

| Decision | Evidence at 155.0.1 | Disposition / limitation |
| --- | --- | --- |
| Wayland-only toolkit | Upstream accepts `--enable-default-toolkit=cairo-gtk3-wayland-only`; GTK X11 condition excludes this choice | Concrete no-X recipe candidate. Plain `cairo-gtk3-wayland` permits optional X discovery and is insufficient |
| Printing | Upstream `--disable-printing` | Candidate OFF; confirm transitive GTK/CUPS and resulting payload closure |
| WebRTC | Upstream `--disable-webrtc` | Candidate OFF for initial no-capture POC; absence of WebRTC does not prove all audio/video code removed |
| DBus | Upstream GTK configuration exposes `--disable-dbus`; Gentoo requires DBus with Wayland | Open portability/behavior decision: a source switch is not proof no-DBus Wayland works. Do not inherit or discard Gentoo's constraint without native witness |
| Wi-Fi geolocation scanning | Upstream checks Linux Wi-Fi scanning requires DBus or disabling `necko-wifi` | Candidate omit optional scanning; network browsing/DNS are separate required functions |
| Browser sandbox | Upstream default recognizes particular Linux CPUs, WINNT, Darwin and OpenBSD; no Aether branch in this inspected function | Required native security work. `--enable-sandbox` alone cannot implement containment. Donor disable branches do not qualify online POC |
| PGO | Gentoo has separate X/Xvfb and no-X/tinywl paths | Initial omit PGO; even no-X training requires working target compositor/runtime and extra sources |
| System libraries | Gentoo exposes individual system-library choices and patchset inputs | Review each against Mozilla constraints. Keep upstream-required vendoring; no blanket unbundle policy |
| Hardware media, audio, sync, DRM content | Donor flags and prefs are not a complete upstream compile-out model | Still unaudited at full closure level. Record excluded user features separately from code/dependencies that remain required |

Gentoo 155.0.1 has `|| ( X wayland )`, defaults X on and maps `-X +wayland` to the
upstream Wayland-only toolkit. This is useful option/dependency prior art, not an
Aether command. Its ebuild inherits many eclasses and downloads a separate patchset;
that patch archive was NOT fetched or reviewed. Its Linux target/sandbox/WASI SDK
assumptions cannot be imported unchanged.

FreeBSD's `Makefile.options` shows optional audio backends, DBus, FFmpeg and PGO,
but shared `bsd.gecko.mk` declares X11/XCB and other X libraries unconditionally.
The donor's `www/wayland` category does not satisfy our no-X closure. It also requires
native compatibility facilities such as epoll-shim and FreeBSD-specific executable
memory handling. Neither that compatibility approach nor a browser build is a
native Aether security contract.

### Sampled FreeBSD patch decisions

Five patches were read at donor revision
`48110e11e625bb262596f0a851dd1a2d1cb00c36`; reference IDs start `bsd-patch-`.
The full directory listing is retained, but uninspected patches have no disposition
beyond pending. “Exclude” below is a research recommendation, not an applied patch
stack or a security review. Patch applicability to the selected Aether source base,
license/author provenance and upstream resolution remain unaccepted.

| Donor patch | Observed change | Research disposition and future witness |
| --- | --- | --- |
| `patch-ipc_glue_ForkServer.cpp` | Adds FreeBSD headers/path handling to fork server | Portability lead only; Aether process/exec/IPC semantics must be designed by owners. Native child launch and denial/teardown tests required |
| `patch-build_moz.configure_toolchain.configure` | Adjusts WASI target naming for FreeBSD LLVM behavior | Exclude unless actual chosen host SDK reproduces this naming issue; inspect SDK target and successful/invalid target configuration later |
| `patch-bug1504834_comment5` | Graphics byte-order/Skia changes, labelled rough progress | Exclude absent an actual target byte-order defect; never apply a broad graphics change just because Ports carries it. Require pixel-format regression tests if reconsidered |
| `patch-hal_moz.build` | Extends Linux UdevLib export to FreeBSD for gamepad work | Exclude from initial scope; does not create Aether input support |
| `patch-env-api-keys` | Restores environment fallback for service API keys | Exclude from vanilla POC; not required for basic browsing and introduces unrelated build inputs |

Donor framework and ebuild contained public service API values; those value lines
are explicitly redacted in the retained text. Original response hashes and redaction
locations are in receipts; originals remain private scratch, not Git. The derived
references cannot be described as byte-identical copies. No credentials are adopted.

## What this research closes, and what it does not

D02 now has three concrete release/revision discovery anchors, signature observations
and license references. D03 has recipe-level adaptation findings and five sampled
Firefox patch decisions. D04 has verified examples for boolean/features, conditional
text dependencies, runtime helper separation, hard no-X constraints and discovery
hazards. All remain partial preparation; none closes complete source intake,
independent authentication, patch acceptance, native build or source handoff.

Next bounded research follows D05/D07/D09/D10: pin and inspect fcft/tllist/utf8proc,
no-X wlroots and GTK/Pango/Cairo constraints; audit browser platform/DBus/JIT/IPC
requirements against owner contracts; decide terminfo/font source and host generators.
Prepare a small inert feature-contract example for pkg-mgr using these actual cases,
without changing its current schemas. Driver-ready evidence and native owner
acceptance remain required before any candidate build, including CLI packages.
