# Aether Desktop development sources

SPDX-License-Identifier: BSD-2-Clause.

[Origins issue #26](https://github.com/gonz0w/Aether-origins/issues/26) owns this
source inventory. The records describe the inputs used by the separate
[Aether desktop development work](https://github.com/gonz0w/Aether/issues/244).
Each source.kv keeps verification_result=defer and
result_label=source-authenticity-not-proven. Matching a SHA-256 value establishes
byte agreement with this inventory. Publisher authenticity and package admission
remain deferred.

## Rust display service selection

For [Aether #249](https://github.com/gonz0w/Aether/issues/249), use
`python3 -B tools/desktop_inputs.py --manifest packages/inputs/aether-desktop-display.json`.
This development selection adds the Aether display executable and its BSD
notice and requires the X.Org build that exchanges frames and input with
that service. The modules manifest still selects the direct device build.
The dependency describes installation order only. The session owner controls
startup and the kernel grants device access separately. This profile requires
version 4 of `aether-desktop-owner` from `command/repeat-owner.raw`,
`display/repeat.elf` and `server/Xvfb-repeat.elf`. The packaged supervisor
can admit eight sessions per boot, including up to seven fresh starts
from serial after cleanup. Both display peers check the current generation.
No client or package script receives serial access.

## Filesystem Zsh selection

For the separate combined development image, use
`packages/inputs/aether-desktop-zsh.json`. It derives from the display
selection by replacing only the owner with version 5 and
`command/zsh-owner.raw`. The Rust owner returns a completed session to the
waiting filesystem supervisor and resumes only for a new shell request.
All server, display, client and dependency inputs remain exactly pinned.
Run `python3 -B tests/test_desktop_inputs.py` for rejection controls.

## Source records

| Source | Development use |
| --- | --- |
| [libX11 1.8.12](libx11/1.8.12/source.kv) | Xlib declarations and keyboard dependency |
| [libXau 1.0.12](libxau/1.0.12/source.kv) | X11 authentication structures |
| [libXfont2 2.0.10](libxfont2/2.0.10/source.kv) | Bitmap and built-in fonts |
| [libfontenc 1.1.10](libfontenc/1.1.10/source.kv) | Font encoding data |
| [libmd 1.1.0](libmd/1.1.0/source.kv) | Server digest dependency |
| [libxcb 1.17.0](libxcb/1.17.0/source.kv) | X11 client transport |
| [libxkbfile 1.2.0](libxkbfile/1.2.0/source.kv) | Compiled keyboard map support |
| [pixman 0.46.4](pixman/0.46.4/source.kv) | Software rendering |
| [xcb-proto 1.17.0](xcb-proto/1.17.0/source.kv) | Client protocol generation |
| [xkbcomp 1.4.7](xkbcomp/1.4.7/source.kv) | Host compilation of the selected keymap |
| [xkeyboard-config 2.44](xkeyboard-config/2.44/source.kv) | Source keyboard map data |
| [xorg-server 21.1.26](xorg-server/21.1.26/source.kv) | Xvfb server sources |
| [xorgproto 2026.1](xorgproto/2026.1/source.kv) | Protocol headers |
| [xtrans 1.6.0](xtrans/1.6.0/source.kv) | Server transport code |
| [zlib 1.4](zlib/1.4/source.kv) | Compression support |

The [development ledger](../inputs/aether-desktop.json) also records sixteen
Desktop source-file hashes at commit 39dbcd3ff970d9685cd372b0753fd15b400dec18,
the Go 1.27.2 darwin/arm64 host compiler archive, twelve proposed package payloads
and remaining dependencies. The compiler is a host build input. The ledger's
package and remaining-work sections describe the development assembly and do
not select packages for the base or authorize activation. Upstream terms and
notices remain attached to their source and payloads.

## Offline input comparison

Run from the Origins checkout root with Python 3.10 or later.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -B tools/desktop_inputs.py
PYTHONDONTWRITEBYTECODE=1 python3 -B tests/test_desktop_inputs.py
```

The first command validates exact source-record membership, matching URI, hash
and byte count, and deferred authenticity fields. It reports external inputs
as not-checked when their directories are omitted. Supply explicit local roots
to compare their actual bytes. The following paths match the isolated Aether
worktrees used by this development batch.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -B tools/desktop_inputs.py --archives ../desktop-xorg-247/.deps/x11 --desktop ../../../fvwm3 --host-go ../desktop-go-414/.deps/go-bootstrap
PYTHONDONTWRITEBYTECODE=1 sh tests/check.sh
```

The checker reads files and hashes bytes. It does not download or unpack an
archive, evaluate a recipe, run the Desktop plan command, build, install or
activate a package. It refuses missing or changed bytes, differing record
fields, duplicate input entries, unsafe paths and symlink inputs. Desktop
comparison checks the listed file contents without authenticating a Git commit.
Payload verification, plan evaluation, native behavior and release qualification
have separate owners and evidence.

The existing base catalog and its pinned counts keep their own checks. This
ledger separately accounts for fifteen development source records. The base
catalog's dependency and trust decisions do not follow from this input check.

## Parallel live desktop selection

[The live ledger](../inputs/aether-desktop-live.json) selects Desktop source
commit 9c6308ca287bd5ef2a51d6386579af9f67e91ae8. It preserves the fifteen source
records, host compiler input and existing X11/dependency/keymap/server payload
selections. The first ledger and its receipts remain unchanged. Select a ledger
explicitly when supplying inputs to pkg-mgr.

The live ledger replaces the standalone MFL peer with the manager executable
containing the selected MFL code. The executable layout is as follows.

| Package | Bundle input | Logical installed path |
| --- | --- | --- |
| aether-desktop | command/fvwm3 | usr/local/bin/fvwm3 |
| go-command-client | command/go.elf | usr/libexec/aether-development/go-command-client |
| aether-window-check | client/draw-client.elf | usr/libexec/aether-development/aether-window-check |
| aether-desktop-owner | command/owner.raw | usr/libexec/aether-development/desktop-owner.raw |

Go depends on the manager package. The owner is a private four-worker ABI17
fixture carried as development data. Its presence installs no supervisor policy
and activates no service. All executable paths retain mode 0755 except the raw
owner input, which retains mode 0644.

The manager includes Desktop COPYING and THIRD_PARTY_NOTICES.md, the compiler-rt
license and the musl notice. Its linked client overlay is pinned by receipt
SHA-256 85dc244da08cb206aead32d1f2a736753cd17cb89ef3bea18396278068b5012c.
All 66 files under that receipt's sysroot/usr/share/licenses tree are explicitly
retained under usr/share/licenses/aether-desktop/linked. The receipt is carried
as usr/share/aether-development/aether-desktop-client-overlay.json. The overlay
also identifies its additional upstream source archives, target libraries and
build inputs. It has its own source versions, including Xlib, alongside the
unchanged Xvfb development dependencies.

The checker validates all 29 pinned Desktop source/selection files. With the
explicit overlay directory it also checks the receipt, all 653 recorded overlay
files and complete notice membership. It refuses changed dependency selections,
missing notices and changed receipt bytes. This remains offline byte comparison
with deferred publisher authenticity.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -B tools/desktop_inputs.py --manifest packages/inputs/aether-desktop-live.json --archives ../desktop-xorg-247/.deps/x11 --desktop ../../../fvwm3 --host-go ../desktop-go-414/.deps/go-bootstrap --client-overlay ../../../fvwm3/builddir/port52-c-package-20261218/native
PYTHONDONTWRITEBYTECODE=1 python3 -B tests/test_desktop_inputs.py
PYTHONDONTWRITEBYTECODE=1 sh tests/check.sh
```

The default checker selection stays on aether-desktop.json. An overlay receipt
may include zero-byte metadata files, which are checked exactly. Source archives
and notice files still require positive sizes. Package execution, installation,
activation and native qualification remain separately controlled by their owners.

## Standalone module selection

[The module inventory](../inputs/aether-desktop-modules.json) keeps the earlier
live trial available. It adds the fvwm-mfl package with the native executable at
`usr/local/libexec/fvwm3/1.1.6/FvwmMFL`. It depends on aether-desktop for the
matching manager and linked component notices. The Go client depends on
fvwm-mfl. Neither package starts a process during staging.

Only this five-worker profile selects `server/Xvfb-modules.elf`, with a
1.5 MiB private X.Org heap. The earlier profiles retain `server/Xvfb.elf`
with 1 MiB. Both use the same upstream source, staged path and notices.

The 36 source pins cover the previous inputs plus the manager entry, event
loop, module launcher, module queues, upstream pipe protocol and stream parser.
Run from the Origins worktree with the same archive and overlay roots as above.

```sh
python3 -B tools/desktop_inputs.py --manifest packages/inputs/aether-desktop-modules.json --archives ../desktop-xorg-247/.deps/x11 --desktop ../../../fvwm3 --host-go ../desktop-go-414/.deps/go-bootstrap --client-overlay ../../../fvwm3/builddir/port52-c-package-20261218/native
```

The result checks source bytes and notices only. The pkg-mgr source map binds
the separately built adapted executables and the Aether development owner.

For #26 and Aether #246, select `packages/inputs/aether-desktop-pty.json`
in the same command. The terminal replaces the scripted window client.
Owner 6 and the matching Go helper expect one managed Aether Terminal.
The Rust display service retains exclusive device access. The existing
filesystem Zsh supplies the slave side at activation. The ledger and
pkg-mgr records alone grant no PTY or device access.

For on-demand windows with Zsh line editing, select
`packages/inputs/aether-desktop-vt.json` and pkg-mgr's `vt-sources.json`.
Use the module input check above with this ledger. Version 6 of the
terminal adds local text selection and explicit X11 clipboard shortcuts
to the VT client. It uses libxcb from the existing dependency set.
The menu manager, supervisor version 8,
display service and remaining inputs retain their menu digests.
The installed filesystem supplies Zsh and the shared home directory.
No history file is shipped. Check the selection and mixed inputs with
`python3 -B tests/test_desktop_inputs.py`.

For on-demand terminals select `packages/inputs/aether-desktop-menu.json`
and pkg-mgr's `menu-sources.json`. This pairs the pinned menu manager,
terminal version 3 and owner version 8. One initial window and up to seven
further openings use the same installed client. The two-window ceiling and
separate display service remain in effect. Run the module input check above
with this manifest and the pinned Desktop revision. Run
`python3 -B tests/test_desktop_inputs.py` to check mixed-profile rejection.

For two independent terminals use `packages/inputs/aether-desktop-dual.json`
in that command. Owner 7 launches two copies of terminal 2. Each has a
separate X11 connection and a private PTY. The filesystem supervisor keeps
serial Zsh waiting and starts two fresh copies of the installed shell.
The matching Go helper observes two distinct managed window IDs.

## Installed AF_UNIX build inputs

For [Aether #246](https://github.com/gonz0w/Aether/issues/246) select
`packages/inputs/aether-desktop-installed.json` explicitly. This inert
selection orders Xvfb, FVWM, FvwmMFL and the Go client with their notices.
The manager pair is prebuilt by Aether Desktop #52. The separate Aether
pkg-mgr receipt binds each file and this exact ledger. A source comparison
cannot establish the identity or compatibility of the four executables.

```sh
python3 -B tools/desktop_inputs.py --manifest packages/inputs/aether-desktop-installed.json \
  --archives "$X11_ARCHIVES" --host-go "$GO_ARCHIVES"
python3 -B tests/test_desktop_inputs.py
```

Supply physical directories. The check compares the 15 local archives and
compiler to the pinned inputs. It rejects diskless substitutions. It never
builds, installs or activates a service. Existing selections stay separate.


## Installed visible session inputs

Cam approved the separate installed selection for Aether #246 and #249.
Select `packages/inputs/aether-desktop-installed-visible.json` with the same
input check command above. Its launch ABI is `aether-installed-af-unix-v1`.
It retains the four installed programs and adds the Rust display service
from `installed/aether-display` at `/usr/libexec/aether/aether-display`
and the XCB terminal from `installed/aether-terminal` at
`/usr/local/bin/aether-terminal`. Each added package depends on xvfb-aether,
which already supplies the linked Aether, musl, XCB and Xau notices.
Two terminal instances consume the same executable.

The Aether pkg-mgr receipt must bind all six program images and this exact
selection before installation. The separate session owner has ten socket
endpoints. Sys-init owns activation, PTY lifetimes and serial recovery.
The Rust seat receives the scoped device grant. These source records do
not supply runtime authority. No additional upstream archives are selected.
Run `python3 -B tests/test_desktop_inputs.py` for the installed selection
and mixed-input rejection checks.

For Origins #53 the visible manager also owns the inert Desktop #530 input
`packages/inputs/installed/aether-visible-manager.argv`. Copy its exact
118 bytes into the payload as `installed/aether-visible-manager.argv`.
Install at `/usr/local/share/fvwm3/aether-visible-manager.argv` with mode
`0644`. Its SHA-256 is
`9e2e8466b558568a0f395e4d14405dd39a2040bcd3f61f0a446ceb9d86dc872a`.
Preserve all seven LF-terminated arguments literally, including the star
and spaces. Never evaluate the file as shell text. The new receipt must
bind this digest and the updated manifest. The six-program receipt alone
is incomplete. Headless launch and notice ownership remain unchanged.

See the [visible build input comparison](visible-abi.md) for the Desktop
source pins, Aether ABI, notice checks and outstanding receipt gaps.

## Slate window decoration candidate

The separate selection for Desktop [#541](https://github.com/gonz0w/aether-desktop/issues/541)
is `packages/inputs/aether-desktop-installed-visible-slate.json`.
It starts from the 130-file [Origins #49](https://github.com/gonz0w/Aether-origins/issues/49)
ledger at `b78480a`, SHA-256
`d4a2835b2d0eae06dbe3dbb9d98ba472b7bf7102400db21203a26c5bea9c6778`.
That input selects FvwmCommand at `/usr/local/bin/FvwmCommand` and retains
its Go license and Desktop COPYING notice. The existing 129-file visible
report, terminal-53 receipts and headless selection retain their original
inputs. This candidate adds no upstream source archive, program or dependency.

The 131-file ledger has SHA-256
`04eb0766e3571c305037f34e0640c757b7f8dbf1a6def104c265ec6080072f98`.
Its manager package owns both inert inputs below with mode `0644`.

| Payload input | Installed path | Bytes |
| --- | --- | ---: |
| `installed/aether-slate-manager.argv` | `/usr/local/share/fvwm3/aether-visible-manager.argv` | 173 |
| `installed/aether-decorations.fvwm` | `/usr/local/share/fvwm3/aether-decorations.fvwm` | 1372 |

The bytes come from Desktop `75f72e02d` and its
[visible-decorations command](https://github.com/gonz0w/aether-desktop/blob/75f72e02d/tools/maintenance/AETHER-PACKAGING.md#preview-visible-decorations).
Preserve all nine literal argv entries and their LF terminators. The appended
Read command loads only the stock title, border, button and window controls.
The fragment keeps automatic placement, click focus and recoverable icons.
It launches no panel, wallpaper or worker. Apply any trusted personal rules
after the fragment. Never read commands from the temporary socket directory.

Run the metadata and input checks from the Origins checkout.

```sh
python3 -B tools/desktop_inputs.py --manifest packages/inputs/aether-desktop-installed-visible-slate.json
python3 -B tests/test_desktop_inputs.py
```

The checker requires exact ledger, fragment and argv bytes. It does not build,
install or activate the candidate. Source authenticity remains deferred.
For a fresh Aether #246 payload receipt, bind this ledger digest and all 131
distinct input names and hashes to the selected paired Desktop build. Copy
the two inputs above as ordinary files and check their installed ownership,
mode and digest through pkg-mgr. Keep the receipt separate from the frozen
installed-visible.json record. The Aether launch must use the nine entries
and match Desktop's complete packed-record digest. The existing visible v1
verifier still requires its original seven entries. Installed focus, controls,
personal override and headless checks remain with #541 and Aether #246.
