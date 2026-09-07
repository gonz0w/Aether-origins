# Native desktop POC feasibility matrix

Generated from [desktop-poc.json](desktop-poc.json) by
`python3 docs/research/render-desktop-matrix.py`. Original analysis: BSD-2-Clause.

Read the [scope, recommendation and gates](DESKTOP-POC.md) first. All entries are
research-only and native execution is **NOT RUN**. No versions or distfiles are
selected. Effort is a qualitative porting inference, not a schedule. The rows
are a candidate/dependency outline, not 58 packages to install or complete closure.

Every entry requires the GPU build gate plus its listed native prerequisites.
Detailed host tools, target dependencies, donor versions/licenses and positive/
negative native witnesses are in the JSON. Donor references are inert snapshots.

## Core Apps

| Candidate | Intended role | Native adaptation / selection issue | Gates beyond GPU | Effort |
| --- | --- | --- | --- | --- |
| [foot](https://codeberg.org/dnkl/foot) | Preferred native Wayland terminal | FreeBSD recipe needs epoll-shim and evdev headers: concrete event/input portability work, not Linux-only copy. No X backend. | ABI, TTY, IPC, WAYLAND, TEXT | very-high |
| [labwc](https://labwc.github.io/) | Preferred minimal stacking desktop | Disable Xwayland explicitly; donor requires xorg-server-xwayland. Disable Meson fallback downloads; native backend/seat integration required. | ABI, IPC, WAYLAND, DISPLAY, INPUT, SESSION, TEXT | very-high |
| [firefox](https://www.mozilla.org/firefox/) | Preferred browser feasibility target | New OS port, not a configure-only package. Donor has X-based PGO and mixed desktop dependencies. Plan Wayland-only GTK and build flow; qualify browser isolation. | ABI, CXX, RUST, IPC, WAYLAND, TEXT, NETWORK, SANDBOX | very-high |

## Terminal Tools

| Candidate | Intended role | Native adaptation / selection issue | Gates beyond GPU | Effort |
| --- | --- | --- | --- | --- |
| [jq](https://jqlang.github.io/jq/) | Initial JSON/filter utility | Bound regex/dependency choices; no X dependency. | ABI | moderate |
| [ripgrep](https://github.com/BurntSushi/ripgrep/) | Initial recursive search | Qualify mmap, directory traversal and threading; choose PCRE2 explicitly. | ABI, RUST | high |
| [fd](https://github.com/sharkdp/fd) | Initial file finder | Qualify path, directory, metadata and threading APIs. | ABI, RUST | high |
| [bat](https://github.com/sharkdp/bat) | Initial syntax-aware file viewer | Keep plain mode usable; pin syntax data and pager integration. | ABI, RUST, TTY | high |
| [fzf](https://github.com/junegunn/fzf) | Initial interactive fuzzy finder | A custom OS needs a Go runtime port; a GOOS variable is not sufficient. | ABI, GO, TTY | high |
| [zoxide](https://github.com/ajeetdsouza/zoxide) | Directory navigation convenience | Integrate only with approved shell hooks; no silent shell config mutation. | ABI, RUST | high |
| [eza](https://eza.rocks) | Directory listing convenience | Review optional Git metadata, user/group lookup and EUPL license obligations. | ABI, RUST | high |
| [starship](https://starship.rs) | Prompt convenience | Bound external probes/timeouts and preserve prompt responsiveness. | ABI, RUST, TTY | high |
| [yq-go](https://mikefarah.gitbook.io/yq) | Optional YAML processor | Select this implementation explicitly; the name yq also names other tools. | ABI, GO | high |
| [btop](https://github.com/aristocratos/btop) | Preferred monitor candidate | Implement Aether process/CPU/memory metrics backend; Linux procfs/NVML readings cannot be fabricated. | ABI, CXX, TTY, METRICS | very-high |
| [tmux](https://tmux.github.io) | Terminal multiplexer | PTY/session/job control and local socket support must be real; account for optional utmp helpers. | ABI, TTY, IPC | high |
| [neovim](https://neovim.io) | Preferred editor candidate | Port libuv/event/process behavior and LuaJIT or evaluate supported Lua route; plugins/LSP downloads excluded. | ABI, TTY, IPC | very-high |
| [yazi](https://yazi-rs.github.io) | File manager convenience | Start with text browsing; disable content-preview/ffmpeg/PDF/image tool fan-out until separately selected. | ABI, RUST, TTY, IPC | high |
| [lazygit](https://github.com/jesseduffield/lazygit) | Git TUI convenience | First use local repositories only; no network authentication flow in initial witness. | ABI, GO, TTY, IPC | high |
| [delta](https://github.com/dandavison/delta) | Git diff viewer | Port only after Git and pager work; capture plain mode as machine-readable fallback. | ABI, RUST, TTY | high |

## Wayland Tools

| Candidate | Intended role | Native adaptation / selection issue | Gates beyond GPU | Effort |
| --- | --- | --- | --- | --- |
| [fuzzel](https://codeberg.org/dnkl/fuzzel) | Launcher after minimal desktop | Requires supported layer-shell/input protocols; menu may initially be a compositor binding instead. | ABI, IPC, WAYLAND, TEXT | high |
| [wl-clipboard](https://github.com/bugaevc/wl-clipboard) | Clipboard commands | Protocol/seat permissions matter; no X selection fallback. | ABI, IPC, WAYLAND | high |
| [grim](https://gitlab.freedesktop.org/emersion/grim) | Diagnostic screenshots | A diagnostic utility, not content-creation suite; compositor capture authorization required. | ABI, IPC, WAYLAND, TEXT | high |
| [slurp](https://wayland.emersion.fr/slurp/) | Optional screenshot-region selector | Needs compositor-specific extension support; not required for first browser. | ABI, IPC, WAYLAND, INPUT, TEXT | high |
| [wlr-randr](https://gitlab.freedesktop.org/emersion/wlr-randr) | Output configuration diagnostic | Only useful if compositor exposes matching protocol; inspect suspicious donor distfiles interpolation before any fetch. | ABI, IPC, WAYLAND, DISPLAY | high |
| [wayland-utils](https://wayland.freedesktop.org/) | Protocol diagnostics / wayland-info | Use to inventory offered protocols without claiming their semantics implemented. | ABI, IPC, WAYLAND | high |

## Support

| Candidate | Intended role | Native adaptation / selection issue | Gates beyond GPU | Effort |
| --- | --- | --- | --- | --- |
| [git](https://git-scm.com/) | Source-control dependency for tools | Void donor includes Tk/X helpers and distro features; select a headless CLI with no git-gui/gitk. | ABI, IPC | high |
| [less](https://www.greenwoodsoftware.com/less) | Plain pager fallback | Terminal modes, resize and signals need native witnesses. | ABI, TTY | moderate |
| [ncurses](https://invisible-island.net/ncurses/) | Terminal capability library/data | Do not run target generators on the host; pin terminfo and verify foot entry. | ABI, TTY | high |

## Foundations

| Candidate | Intended role | Native adaptation / selection issue | Gates beyond GPU | Effort |
| --- | --- | --- | --- | --- |
| [wayland](https://wayland.freedesktop.org/) | Protocol library and scanner | Unix socket/FD passing, shared memory and event primitives need an Aether compatibility or native transport design. | ABI, IPC | high |
| [wayland-protocols](https://wayland.freedesktop.org) | Protocol XML/build input | Mostly source/data; generated code must match chosen compositor/client versions. | WAYLAND | moderate |
| [wlroots0.20](https://gitlab.freedesktop.org/wlroots/wlroots) | Compositor backend library candidate | Linux DRM/KMS, buffer and input/seat APIs are the port boundary; generic wlroots donor is only a metapackage. | ABI, IPC, WAYLAND, DISPLAY, INPUT, SESSION, RENDER | very-high |
| [mesa](https://www.mesa3d.org/) | Candidate graphics userspace implementation | Not automatically compatible with an Aether NVIDIA driver; choose API/driver route with graphics owner. | ABI, CXX, RUST, RENDER, DISPLAY | very-high |
| [libdrm](https://dri.freedesktop.org/) | DRM userspace interface candidate | Linux/BSD kernel ioctls are not available merely by compiling this library; native backend alternative may replace it. | ABI, DISPLAY | very-high |
| [libinput](https://www.freedesktop.org/wiki/Software/libinput) | Input processing candidate | Requires native input and device-discovery adaptation; no implicit udev/evdev implementation. | ABI, INPUT, SESSION | very-high |
| [seatd](https://sr.ht/~kennylevinsen/seatd/) | libseat/provider candidate | Library/provider are alternatives to native integration, not authorization to install a daemon or replace sys-init. | ABI, IPC, INPUT, DISPLAY, SESSION | very-high |
| [libxkbcommon](https://xkbcommon.org/) | Keyboard mapping library | Disable xkbcommon-x11; library and xkeyboard-config data do not require an X server. | ABI, INPUT | moderate |
| [xkeyboard-config](https://www.freedesktop.org/wiki/Software/XKeyboardConfig) | Keyboard layout data | X-origin name is data reuse, not an X11 client/server dependency. | INPUT | moderate |
| [fontconfig](http://www.fontconfig.org) | Font discovery/cache | Writable cache and per-user/font paths need native policy. | ABI, TEXT | moderate |
| [freetype](https://www.freetype.org/) | Font rasterization | Select font license and renderer closure; no X requirement. | ABI, TEXT | moderate |
| [harfbuzz](https://harfbuzz.github.io/) | Text shaping | Disable unnecessary feature fan-out; preserve multilingual text scope. | ABI, CXX, TEXT | moderate |
| [fcft](https://codeberg.org/dnkl/fcft) | foot/fuzzel font helper | Shared terminal/launcher dependency; pin optional shaping features. | ABI, TEXT | moderate |
| [pixman](http://pixman.org/) | CPU pixel composition | Software composition can be evaluated after NVIDIA gate; it is not GPU acceleration. | ABI, TEXT | moderate |
| [gtk+3](https://www.gtk.org/) | Firefox GTK/GDK toolkit candidate | Select Wayland-only backend; purge donor X11 dependencies. Candidate version must follow selected Firefox. | ABI, IPC, WAYLAND, TEXT, SESSION | very-high |
| [qt6-base](https://www.qt.io) | Qt foundation for Quickshell | Port OS platform abstractions; disable xcb/X11 and unselected modules. | ABI, CXX, IPC, TEXT, RENDER | very-high |
| [qt6-declarative](https://www.qt.io) | Qt Quick/QML for Quickshell | Pin QML imports and shaders; distinguish host generators from target runtime/JIT policy. | ABI, CXX, IPC, WAYLAND, TEXT, RENDER | very-high |
| [qt6-wayland](https://www.qt.io) | Qt client platform plugin | Client plugin first; compositor component is not required just to run Quickshell. No X fallback. | ABI, CXX, IPC, WAYLAND, RENDER | very-high |

## Alternatives

| Candidate | Intended role | Native adaptation / selection issue | Gates beyond GPU | Effort |
| --- | --- | --- | --- | --- |
| [bottom](https://github.com/ClementTsang/bottom) | Alternative system monitor | Alternative to btop, not a second required POC monitor. | ABI, RUST, TTY, METRICS | very-high |
| [htop](https://htop.dev/) | Alternative system monitor | Reuse portability design, implement native metric semantics. | ABI, TTY, METRICS | high |
| [helix](https://helix-editor.com/) | Alternative editor | Pin grammars; no automatic grammar or language-server downloads. | ABI, RUST, TTY | high |
| [alacritty](https://github.com/alacritty/alacritty) | GPU terminal alternative | Upstream supports selecting Wayland without default X11; donor has X libraries. Requires working graphics API beyond scanout. | ABI, RUST, TTY, IPC, WAYLAND, RENDER, TEXT | very-high |
| [kitty](https://sw.kovidgoyal.net/kitty/) | Feature-rich terminal alternative | Larger closure than foot; keep X backend out and defer advanced graphics/helpers. | ABI, CXX, GO, TTY, IPC, WAYLAND, RENDER, TEXT | very-high |
| [sway](https://swaywm.org) | Tiling compositor alternative | Same native wlroots/backend bottleneck as labwc; disable Xwayland and Linux service assumptions. | ABI, IPC, WAYLAND, DISPLAY, INPUT, SESSION, TEXT | very-high |
| [weston](https://wayland.freedesktop.org/) | Reference compositor bring-up option | Alternative native display/backend route; disable X11 backend/Xwayland. Not an extra mandatory compositor. | ABI, IPC, WAYLAND, DISPLAY, INPUT, SESSION, TEXT | very-high |
| [chromium](https://www.chromium.org/) | Alternative browser research | New OS/Ozone/sandbox work; donor mixes X and consumes a repackaged Linux tarball, not our selected upstream source. No --no-sandbox success claim. | ABI, CXX, RUST, IPC, WAYLAND, TEXT, NETWORK, RENDER, SANDBOX | very-high |

## Later Poc

| Candidate | Intended role | Native adaptation / selection issue | Gates beyond GPU | Effort |
| --- | --- | --- | --- | --- |
| [atuin](https://atuin.sh) | Optional shell history search | Local-only history first; synchronization, daemon/service and account setup excluded. | ABI, RUST, TTY | high |
| [quickshell](https://quickshell.org) | Preferred later panel/shell toolkit | Pin compatible Qt and private modules; initially disable audio/network/power/Bluetooth/lock integrations. Requires compositor protocols for chosen widgets. | ABI, CXX, IPC, WAYLAND, TEXT, RENDER, SESSION | very-high |
| [xdg-desktop-portal](https://github.com/flatpak/xdg-desktop-portal) | Desktop integration broker | Native authority/session semantics needed; no wholesale Flatpak/FUSE/geo/audio import for first browser. | ABI, IPC, SESSION | very-high |
| [xdg-desktop-portal-wlr](https://github.com/emersion/xdg-desktop-portal-wlr) | Optional screen-share/capture portal backend | Not a general file-chooser backend; defer screen sharing and audio/video stack. | ABI, IPC, WAYLAND, SESSION | very-high |

## Deferred

| Candidate | Intended role | Native adaptation / selection issue | Gates beyond GPU | Effort |
| --- | --- | --- | --- | --- |
| [xwayland](https://wayland.freedesktop.org/xserver.html) | Optional future X application compatibility | Not part of initial POC, no Xwayland fallback or X11 backend. Requires a separately identified must-have application. | WAYLAND, SANDBOX | very-high |

## Gate ownership

| Gate | Owner | Required evidence / decision |
| --- | --- | --- |
| GPU | Aether graphics owner | User gate: no candidate package builds until native NVIDIA drivers work. At minimum require accepted native connector/mode/scanout witness on the selected RTX 3060; firmware framebuffer is insufficient. Exact driver-ready sign-off remains owner-defined. |
| ABI | Aether + Aether-userland | Native C runtime, ELF/linker, filesystem, threads/TLS, signals, time, entropy and process APIs needed by each selected package; bounded M2 does not imply full POSIX. |
| CXX | Aether-userland + toolchain owner | C++ standard library, exceptions/unwinding, atomics, dynamic linking and thread/runtime support as required. |
| RUST | Aether-userland + toolchain owner | Rust target std and crate OS support; existing no_std services are not proof that std applications run. |
| GO | Aether-userland + toolchain owner | Go target runtime/scheduler, memory, signals, threads and network poll integration; not a GOOS flag-only change. |
| TTY | Aether-userland + Aether + sys-init | PTY/TTY, job control, resize, terminal modes, signal delivery, input and supervised session teardown. |
| IPC | Aether + Aether-userland | Unix-like local IPC, descriptor transfer, shared-memory lifetimes, polling and timers, or reviewed adaptations preserving upstream semantics. |
| WAYLAND | Aether display/ABI owners + userland | Wayland transport/protocol and required xdg-shell/layer-shell/clipboard/output versions; source availability is not native implementation. |
| DISPLAY | Aether graphics owner | Compositor display backend, modesetting, buffer allocation/sharing, synchronization and presentation; choose compatibility APIs or native adaptations. |
| RENDER | Aether graphics owner + userland | Separate rendering API/backend qualification (EGL/GBM/OpenGL/Vulkan or selected CPU path). Native scanout alone does not close this gate. |
| INPUT | Aether input owner + userland | Keyboard/mouse device events, keymaps, focus/permission semantics and device discovery; evdev/udev not assumed. |
| SESSION | sys-init + userland | Session, device grants, service lifecycle and optional DBus/portal/seat integration; no foreign init/logind assumptions. |
| TEXT | Aether-userland | Font/text/image library closure plus licensed monospace/sans fonts, locale and UTF-8 behavior. |
| NETWORK | Aether network owner + userland | Native sockets/DNS/TCP, TLS/entropy/time/certificate roots and usable clock; required for functional online browser. |
| SANDBOX | Aether + browser port owner + userland | Browser process/IPC/shared memory/JIT policy and renderer containment; no sandbox-disable shortcut for arbitrary web content. |
| METRICS | Aether + userland | Native process/system metrics and capability checks; Linux procfs/sysfs/NVML cannot be assumed. |
