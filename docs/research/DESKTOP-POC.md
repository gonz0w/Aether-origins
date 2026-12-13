# Native Aether desktop POC: feasibility and source preparation

2026-09-07. Original analysis: SPDX-License-Identifier: BSD-2-Clause.
Audience: maintainer and affected graphics, runtime, userland, init and package owners.
Status: research-only; no package built, configured, installed or admitted.

The proposed minimal application path is **labwc + foot + Firefox**, with an approved
userland shell inside foot. Quickshell is the preferred later panel/shell layer once
Qt Quick works; it does not need to block the first terminal and browser. These are
recommendations for feasibility work, not final provider selections. The
[58-entry matrix](DESKTOP-POC-MATRIX.md) includes alternatives and dependency candidates;
it is not a 58-package installation plan. The [canonical data](desktop-poc.json)
records host tools, target dependency outlines, native blockers and proposed positive
and negative witnesses for each entry. Every native witness is NOT RUN.

The tool list is a curated set of familiar modern terminal applications and CLI
companions, not a measured popularity ranking. It covers search/navigation (ripgrep,
fd, fzf, zoxide, eza), structured data (jq/yq), viewing/diffs (bat/delta), editing
(Neovim with Helix as alternative), files (Yazi), Git (lazygit), sessions (tmux),
prompts (Starship), and monitoring (btop with bottom/htop as alternatives).
Atuin is a later local-history convenience. Select only one editor/monitor/terminal
for the first image rather than building all alternatives.

## User scope and stop conditions

The user chose native Aether first, a functional terminal and minimal desktop with a
browser, no content-creation tools, no initial X use, and no candidate builds until
NVIDIA drivers work. Source/recipe research is authorized now. This extends local
research under OR-08; it does not expand the current base admission queue or change
a sibling roadmap. It creates no new dependency on desktop work for existing R1 gates.

The GPU gate is not fulfilled by bootloader/firmware framebuffer output. The current
Aether M6 roadmap separates native connector/mode/scanout enablement from later
accelerated rendering and compositor work. The graphics owner must identify the exact
accepted driver-ready evidence before any package-build work begins. Additional
backend, input, IPC, runtime and browser gates still apply after that decision. We do
not silently strengthen M6 into a desktop promise or treat it as proof of EGL/OpenGL.
Exact read-only owner input hashes are in
[owner-inputs.json](../evidence/desktop-poc/owner-inputs.json).

No recipe, source archive, Qt/browser source tree, compiler or dependency is installed
or executed by this study. Retained donor text is not in an executable recipe search
path. Existing release pins and immutable evidence remain unchanged.

## What the minimal POC must do

| Layer | Proposed choice / scope | First native acceptance, after the build gate |
| --- | --- | --- |
| Session | Existing owner-approved shell/session flow | Explicit display/input grants, predictable launch/exit and teardown |
| Desktop | labwc, without Xwayland | Keyboard/mouse focus, move/resize/close two native Wayland windows; no client crash takes down compositor |
| Terminal | foot, pinned monospace font and foot terminfo | Shell editing, Unicode, Ctrl-C, job control, resize, paste and clean return/exit |
| Browser | Firefox feasibility target; Chromium comparison retained | First local HTML/CSS/JS and scrolling/input, then HTTPS with correct DNS/TLS/time and renderer containment |
| Basic tools | Small chosen subset from the terminal matrix | Exact file/search/JSON/edit workflows, failure and terminal-restoration cases |
| Convenience | fuzzel and wl-clipboard after core windows work | Authorized launch and clipboard transfer; neither needs an X server |

A static local page is a browser bring-up step, not completion of the online-browser
POC. Printing, DRM-protected streaming, codecs/hardware video decoding, WebRTC screen
sharing, audio integration, account sync, content creation and elaborate theming are
outside the first witness. A browser still needs its security architecture; disabling
its sandbox does not qualify arbitrary web use. Browser networking requires native
sockets, DNS, reliable time/entropy, certificate roots and TLS validation, beyond GPU
support. Offline source handling and these runtime capabilities are separate concerns.

## Native dependency outline

This is an architectural outline, not an exact resolved dependency graph:

- **Host build side:** an explicitly pinned cross SDK; C/C++/Rust and later Go support;
  make/CMake/Meson/Ninja as needed; Python/Perl/Node and project generators where
  required. Wayland scanner, Qt tools, grammar generators and terminfo tools execute
  on the host and must not be mistaken for target dependencies. Target code is not
  run during this study, and future builds need explicit cross-build handling.
- **Common target side:** native libc/C++/Rust/Go runtime facilities as selected,
  threads/TLS, files, processes, signals, polling/timers and shared memory. The existing
  bounded native musl milestone and freestanding Rust services do not establish the
  complete runtimes expected by these applications.
- **Wayland side:** protocol library/scanner/data; local transport with handle passing
  and shared-buffer lifetimes; a compositor backend; input/keymaps/seat permissions;
  chosen rendering/presentation path. labwc adds wlroots plus its documented text,
  image, XML and supporting libraries. A native wlroots backend or reviewed compatible
  interfaces are substantial owner work, not recipe flags.
- **Terminal/text side:** foot uses its font helper and text stack, keymaps and PTYs;
  pin a licensed monospace/sans font selection, terminfo and required glyph coverage.
  Foundation candidates include FreeType, fontconfig, HarfBuzz, fcft and pixman.
- **Browser side:** Firefox introduces Gecko/SpiderMonkey, Rust and C++ dependencies,
  NSPR/NSS, the chosen GTK/GDK Wayland route, text/image libraries, process/IPC/JIT
  semantics and native security integration. Chromium substitutes a different large
  stack and Ozone/platform work; it is not a small fallback.
- **Later Quickshell side:** Qt Base/Declarative/Wayland, Quick/QuickControls and
  compatible private interfaces, host QML/shader tools, selected imports and render
  backend. Add DBus/audio/power/notification/portal integrations only when selected.

GLib, Pango, Cairo, libxml2, libpng, utf8proc, libffi, expat, libevent, libuv,
LuaJIT/luv, tree-sitter grammars, SQLite, zlib, regex libraries, ICU, NSS/NSPR, fonts,
Rust crates and Go modules need expansion into exact source records after provider
and feature selection. Their presence in an outline does not complete the source,
license, build or bootstrap closure. The [store limit](../contracts/LOCAL-STORE.md)
applies independently. Do not raise it or split archives implicitly to accommodate
large browser/Qt archives. A reviewed intake/storage change would be separate work.

## No-X policy

The initial target closure must have no X11 server, Xwayland, libX11/libxcb client
path or automatic X fallback. Running with a Wayland environment variable is not
evidence that X dependencies were excluded at build time. Check resolved features,
linked objects, runtime module loading, startup helpers and test/PGO workflows.

Server-independent libraries/data such as libxkbcommon, xkeyboard-config and pixman
can serve Wayland without an X server; disable their X11-specific integration where
available. A donor category named `x11` or `x11-fonts` is not by itself an X dependency.
The copied FreeBSD foot reference is a concrete example of that distinction.

Specific findings from retained references:

- labwc's upstream documentation permits disabling Xwayland. Its Void recipe depends
  on Xwayland by default; the recipe must be adapted. Its Meson fallback may fetch
  wlroots, so future offline builds must supply the subproject and prohibit downloads.
- Sway's donor also pulls Xwayland; compositor alternatives require the same audit.
- Alacritty documents a Wayland-only feature selection, while the donor includes X
  libraries. GPU rendering requirements make it an alternative after foot evaluation.
- Firefox's donor has an X-based PGO path and mixed desktop dependencies. Selecting
  Wayland at runtime or choosing a toolkit option alone does not close the no-X audit.
- Chromium's donor contains X dependencies and references a repackaged Linux source
  tarball. Treat both as review findings, not instructions for our source intake.
- Qt/GTK donors must be reduced to the chosen Wayland backend. Quickshell configurations
  must use protocols the chosen compositor actually offers; it is not itself a compositor.

Xwayland appears only as a deferred candidate for a specifically identified must-have
legacy application. There is no such application selected now. Its possible future
scope does not justify importing X into the initial POC.

## Donor strategy and feasibility judgment

Use upstream source/build definitions as authority, pkgsrc for portable utilities and
portability patterns, FreeBSD Ports for concrete non-Linux adaptation examples, and
Void recipes for dependency/feature comparisons on the modern desktop. Gentoo remains
a useful feature-option reference; no ebuild/EAPI/eclass engine is adopted. All origins
recipes must eventually conform to pkg-mgr's existing owner-agreed build contract.

The matrix's **moderate**, **high** and **very-high** ratings describe inferred native
adaptation effort, not elapsed time or present buildability. Ordinary C data/library
work is generally moderate; OS-sensitive tools and Rust/Go runtime consumers are high;
compositor backends, native metrics, GUI toolkits and browsers are very high. All still
wait for the same user GPU gate and exact source/owner acceptance.

The highest-risk branch is the browser/platform stack, followed by compositor/device
integration. foot has useful non-Linux packaging precedent, but its FreeBSD dependency
on epoll-shim and evdev headers shows real compatibility work. btop/bottom/htop need
Aether metrics backends; they cannot report Linux procfs/sysfs or NVIDIA management
counters that Aether does not supply. Yazi starts with text browsing, without expanding
into image/video/PDF preview tool suites. Fzf/lazygit require a native Go runtime; the
Rust CLI group requires std support and crate-by-crate OS review.

## Source preparation and next action

The [reference receipt](../evidence/desktop-poc/references.json) and original snapshots
make research concrete now: exact donor bytes, observed versions/checksums, upstream
locations, declared dependency hints and licenses are retained without evaluation.
Observed donor versions are **not selected origins versions**. No archive digest in
an unreviewed donor script becomes a trust root; source authentication and exact
feature/patch/submodule/vendor closure remain admission work. Some values use shell
expansion and are intentionally not evaluated. A captured branch commit is context;
individual response hashes identify the files read, not an asserted coherent release.

Next, once the graphics owner supplies driver-ready evidence, freeze the minimal
provider/features and obtain native ABI/input/render/network/security decisions from
the affected owners. Only then select immutable upstream releases, authenticate source
and dependency closure, adapt recipes under pkg-mgr, and execute the per-package
positive/negative witnesses. Local metadata research may be refined before that gate;
this document supplies no build authorization. See the existing OR-02/04/05/08 gates.

Sources inspected: [labwc build/scope](https://github.com/labwc/labwc/blob/master/README.md),
[Wayland protocol model](https://wayland.freedesktop.org/docs/book/Protocol.html),
[Firefox target support](https://firefox-source-docs.mozilla.org/build/buildsystem/supported-configurations.html),
[Chromium Ozone](https://chromium.googlesource.com/chromium/src/+/main/docs/ozone_overview.md),
[Quickshell build](https://git.outfoxxed.me/quickshell/quickshell/src/branch/master/BUILD.md),
[Alacritty backend selection](https://github.com/alacritty/alacritty/blob/master/INSTALL.md).
Per-package donor references are bound in the data and evidence, with licenses/notices
preserved. No sibling implementation or owner acceptance is claimed.
