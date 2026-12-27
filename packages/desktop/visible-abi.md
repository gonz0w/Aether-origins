# Installed visible session build inputs

[Origins #53](https://github.com/gonz0w/Aether-origins/issues/53) on
773f18e. Development evidence only. The [input pins](visible-abi.json)
record SHA-256 values for this comparison. They do not replace the
[visible manifest](../inputs/aether-desktop-installed-visible.json)
or the consumer receipt. Never apply these observations to headless,
diskless or later builds without rechecking them.

## Source and output bindings

Use Desktop [#531](https://github.com/gonz0w/aether-desktop/pull/531)
at the exact desktop_revision in the input pins. Its tree
`4c3b6b54f1663535eef74b0e5fbde1654d0a1de4` also matches the reviewed
head `63f46473c45c440ed56fa28259724b6d55633316`. No signer enrollment
or signature verification follows from tree equality.

- Read the files at that revision with Git. Compare each terminal file
  byte for byte with the same basename under Aether
  `userland/experiments/x11/` at aether_revision. Compare the BSD license
  instead with Aether's root LICENSE and the receipt's notices/aether/LICENSE.
  All five matched. The state test is a host control. The terminal uses
  xcb-terminal.c, terminal-state.h and terminal-font.h. The selected terminal
  executable is unchanged. Equivalent sources alone cannot prove its origin.
- Compare Desktop's tools/maintenance/aether-visible-manager.argv with
  the Origins copy and its installed input digest. All matched. Hash the
  exact pkg-mgr fixture `fixtures/desktop-development/installed-visible.json`
  under pkg-mgr, check its manifest digest and require the same 129 distinct
  input names. The receipt is a separate local input. Aether's source
  revision here identifies the recipes, not a commit containing that receipt.
- Run the [installed comparison](README.md#installed-af_unix-build-inputs)
  with the visible manifest. All 15 archive pins and the host Go archive
  matched. In each verified archive, compare regular members named by
  stripping the `notices/xvfb/` prefix with the corresponding receipt
  digests. All 51 matched, including XCB and Xau. The terminal depends on
  xvfb-aether for those notices, the shared BSD license and musl notice.
  The SDK musl notice matched. This does not establish license completeness
  or source authentication.

## Inputs for the package recipes

Origins owns package inputs and adaptations. The recipes below are reference
implementations at [Aether 5e75e06](https://github.com/gonz0w/Aether/tree/5e75e06936dfed49740eef7de61d9e873def11ba/userland/experiments/x11).
Aether owns the OS interfaces, capability checks and pkg-mgr. Desktop owns
the terminal and visible policy. Aether-dist owns assembly.

1. Require the recorded SDK SHA256SUMS digest. The retained server runtime
   record matched all 240 SDK members, including the staged headers,
   startup objects, libc, musl notice and tools.lock.json. The six locked
   tools clang, lld, ar, readelf, nm and objdump matched local bytes. Use
   only the selected target headers. The C target is x86_64-linux-musl,
   with static linking and Aether adapters. It is not a Linux runtime grant.
2. Under userland/experiments/x11, build.py selects xorgproto, Xau,
   xcb-proto and libxcb. Bind the host Python generator and generated
   headers as well as the archives on a new build. Its Unix address
   initialization is an Aether adaptation. dependencies.py selects the
   size profile for Xfont2, fontenc, zlib and pixman. keymap.py generates
   the fixed US XKM. Keep the original archives and distinguish generated
   and modified sources from upstream bytes.
3. For aether-installed-af-unix-v1, filesystem-service/desktop-service.py
   under userland/experiments compiles the listed fd units freestanding
   for x86_64-unknown-none with AEFD_FORK_BINDINGS, AEFD_EXEC_BINDINGS
   and AEFD_DESKTOP. The server uses AEFD_XVFB. The terminal requires
   --terminal and AEFD_XCB_TERMINAL. Their descriptor archives differ.
   Both link native-service-runtime/build.py's desktop runtime as a whole
   archive, crt1.o, crti.o, libc.a and crtn.o. Keep each link map.
4. Xvfb requires the installed descriptor manifest, display service,
   installed.c, devices.c, devices-input.h, display-producer.h and
   precompiled-keymap.c. server.py owns the exact source edits at this
   revision, including listener lock handling, event queue changes and
   installed hooks. Require the listed server_wraps and installed startup,
   with no diskless device entry. terminal.py uses libxcb and libXau,
   the terminal descriptor and the same wraps except sysconf. Verify
   XCB connection and window creation, native descriptor startup and the
   main, connect, writev, recv and poll wrappers before accepting a link.

## Evidence and remaining gaps

The retained 249-placement xvfb.json identifies the adapter files.
Excluding the generated server descriptor, all 158 source entries matched
Git bytes at aether_revision. Check the runtime source map separately
against userland/experiments/native-service-runtime. The server build
record named by xvfb.log matched the pinned digest, display profile,
installed ABI, link wraps and receipt Xvfb digest. All 568 recorded
commands reported zero. The log reports 244 of 244 units compiled.

The recorded_link_inputs values come from libs.log, deps.log, keymap.log,
both descriptor logs and the server runtime record. The server descriptor
matches the adapter manifest. The terminal descriptor matches terminal.py.
The terminal digest in expected.txt matches the receipt but is an expected
value only. Historical generated archives and payloads were unavailable
for a complete byte replay. The adapter manifest includes local paths, so
its exact file hash identifies only that historical observation.

### Fresh private stage

The subsequent Aether host run is recorded separately under fresh_stage.
Rechecked the new adapter manifest and server record using the same
comparisons. Their file hashes changed with the work paths. Both sets
of recipe pins, link input identities and selected output hashes agree.
Read back all 159 adapter entries, including the generated server archive.
Both descriptors, all six listed libraries, the US keymap and terminal
executable matched the recorded hashes. The runtime archive digest remains
a build record observation.

The stage report bound the selected manifest and receipt. For every
package file, compare the bundle input and staged bytes with the receipt
digest, and the package-relative destination and mode with the manifest.
All 129 files matched across six packages, including the literal argv
and notices. No extra staged regular files were present. Earlier 128-file
results cannot stand in for this comparison.

The [subsequent terminal capture](../../docs/evidence/terminal-53/RESULTS.md)
binds a fresh host build to the selected executable. Preserve the earlier
stage as a separate observation. Dependency provenance, guest execution
and release qualification remain separate.
