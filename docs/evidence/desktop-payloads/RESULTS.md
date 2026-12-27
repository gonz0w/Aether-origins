# Installed desktop receipt comparison

[Origins #49](https://github.com/gonz0w/Aether-origins/issues/49) · **Hold all four.**

[installed.json](installed.json) reproduces the
[pkg-mgr fixture](https://github.com/gonz0w/Aether/blob/1a954385fe0ccc7ad14df58f230ddd347bef75d2/pkg-mgr/fixtures/desktop-development/installed.json)
with its [license](LICENSE). That revision defines the frozen comparison. Later replacement evidence is separate.
The [offline report](../../DEVELOPMENT.md#installed-desktop-review) checks
the receipt SHA-256
`af2d0633bad770fa21b066ee7d9a4d545657f1048b6aee46f6c36a8d16f160f8`,
its binding to the [ledger](../desktop-installed/aether-desktop-installed.json)
and exact input coverage. The ledger supplies dependency order, versions,
installed paths and modes. The receipt supplies expected digests only.
Neither authenticates the producer.

## Separate local observations

These comparisons used retained development files, outside the report.
The staging log (`163ccf4c4e05ff972cd714bf9138eb6a1cc24b03a23036859d847ae0f2c73b77`)
names both pins, the same four packages in order and 125 files.
It cannot verify deployed paths or modes. All 15 server archives and the
Go host archive matched ledger sizes and SHA-256. All 121 notice digests
matched local bytes using the
[collector's mapping](https://github.com/gonz0w/Aether/blob/1a954385fe0ccc7ad14df58f230ddd347bef75d2/pkg-mgr/fixtures/desktop-development/bundle.py).
These included 51 server archive members, three shared notices, 66 client
sysroot notices and the Go license. This comparison establishes neither
linkage nor license completeness.

| Installed input | Matching observations | Evidence still needed |
| --- | --- | --- |
| Xvfb | Server receipt and link log agree on 1,358,576 bytes and the expected digest. The later installed manifest matches 154 Git files and the descriptor digest. | Bind the actual adaptations, archives, compiler, SDK and manifest to the link in one producer record. Recover or reproduce the executable. |
| fvwm3 | Candidate B staged bytes, size and 0755 mode match its receipt and the ledger plus digest map. | Reconcile exact source and dependency revisions and rebuild for the installed process interface. |
| FvwmMFL | Same direct comparison as fvwm3. | Require the paired rebuild and explicit notice coverage. No separate module notices are listed. |
| go-command-client | Two installed receipts match the expected digest, profile and host compiler digest. All 20 listed source hashes in each match Git under userland/experiments/go-runtime. | Establish complete build inputs and bootstrap provenance. Recover or reproduce the executable. Reject the older nine-source output beginning caa1e3b2. |

The earlier Xvfb manifest (`889e7da1fbf05c7bd240539f33452855f98da6801e257d495e9e198323cf426b`)
differs from Git at userland/experiments/x11/installed.py (c5682ee2 versus
65c6ca37). Keep that observation separate. The later manifest includes the
committed version and accompanies a matching output. Co-location cannot
prove which inputs were consumed. The earlier notice aggregate remains
unexplained. Compare individual notice bytes against pkg-mgr instead.

The descriptor log and Candidate B identify the same SDK checksum list.
All 240 listed files matched locally. Candidate B's client tree pin begins
5b1a0bd7. Its libX11 1.8.14 and zlib 1.3.2 notices differ from the
server's 1.8.12 and 1.4. Keep those inputs separate. The
[desktop owner](https://github.com/gonz0w/aether-desktop/issues/52#issuecomment-7960911772)
tracks the older process client and installed X11 changes. Replacement
outputs require a new comparison with #26 before changing any pin.

## FVWM and FvwmMFL input comparison

Keep Candidate B on hold. Both staged executables match the installed
digests at [Aether 8e58516](https://github.com/gonz0w/Aether/blob/8e58516fdcd9838de9cbf69e17e6cc6e1fc81ced/pkg-mgr/fixtures/desktop-development/installed.json).
[Two offline boots](https://github.com/gonz0w/Aether/issues/451) verified
145 persisted files. That test does not establish a working display session
or identify the sources used for the two executables.

### Process client

For each revision below, read the 49 Git blobs in
[Desktop's SOURCES order](https://github.com/gonz0w/aether-desktop/blob/ed8e1f8ac1c0113d03ebabe787b17ce79446c922/tools/maintenance/aether_process.py).
Hash the concatenation of each lowercase SHA-256, two spaces, relative
path and newline with SHA-256. Compare the result to the receipt's
`process_client`. Only the selected bytes are identified by this method.

| Aether revision | SHA-256 | Interpretation |
| --- | --- | --- |
| 1c03d3e | `be3d9947f6e7079473a757a58079207163f34437010d770973c4b64b2786a73b` | Dispatch planning baseline. Reject as a match for B. |
| 3ed0909 | `ba9eb04df399fbf9e994f1ff0dc7380cf8821eda1eb826c6157b9041a695ff00` | Matches B and Desktop ed8e1f8ac. |
| 3a00995 | `2a89556c9753be98b0eba5a8f6aa1102a50a140dcc6fb186550cbb341f68246e` | Changes fd-desktop-socket.c for the X11 alias and readable byte query. |
| 814c568 and 8e58516 | `970c40af2e1cb4e3b33f7b9d47bad1649573174ef7917bad14ca929df16a3f70` | Also changes fd-desktop-native.c for Xvfb and Go startup roles. |

The [installed adapter](https://github.com/gonz0w/Aether/blob/8e58516fdcd9838de9cbf69e17e6cc6e1fc81ced/userland/experiments/filesystem-service/fd-desktop-socket.c)
maps exactly `/tmp/.X11-unix/X0` to `/tmp/X0`. Desktop's wrapper list
omits `ioctl`. With SDK LLVM objdump 21.1.8, disassemble
`_XDefaultIOError` in fvwm3 and `evbuffer_read` in FvwmMFL. Both pass
`0x541b` (SDK FIONREAD) to plain `ioctl`. Neither ELF defines
`__wrap_ioctl`. These are static calls, with no evidence of execution
or of a specific session failure.

### Client inputs and shared notices

Recomputed both [client inventories](https://github.com/gonz0w/aether-desktop/blob/ed8e1f8ac1c0113d03ebabe787b17ce79446c922/tools/maintenance/aether_clients.py)
from regular files. Hash sorted-key Python JSON with default separators
mapping each `sysroot/...` path to `bytes` and `sha256`. All 123 overlay
files persisted unchanged among 648 final files. The overlay matched
the client receipt and the final inventory matched B's `clients`.

| Record | Receipt SHA-256 | Recomputed tree SHA-256 |
| --- | --- | --- |
| Event and font dependencies | `8dc62013ee17c719ca35d488ed91d0669d29af3ed3b06eae72115b0dab1d8997` | `a1b982a28a66afb4ce35e18704caa642f542945b584ed0c376f46c9ebefae31d` |
| C clients | `85dc244da08cb206aead32d1f2a736753cd17cb89ef3bea18396278068b5012c` | `5b1a0bd79f441e949bc758a5885cf83261b6751f025dc85d5d6f5cecff6588e7` |

All six overlay and 15 client archive hashes matched their respective
source lists. Direct reads stopped on links for reused inputs. Checked
the original regular files separately, including the second hop for
libpng. These receipts cannot establish which objects entered each link.

All 66 shared notice digests matched. COPYING, THIRD_PARTY_NOTICES.md and
libs/queue.h match Desktop ed8e1f8ac. FvwmMFL's main source refers to
FVWM's license. Its main calls libevent's event_base_new and the shared
set contains libevent 2.1.13-stable's LICENSE. Both ELFs call cJSON_Delete
(from CMD_PrintInfo and mfl_request_parse respectively). Neither
`cJSON` nor `Dave Gamble` occurs in those 66 files ignoring case.
Review the [bundled permission text](https://github.com/gonz0w/aether-desktop/blob/ed8e1f8ac1c0113d03ebabe787b17ce79446c922/libs/cJSON.c#L1-L21)
for both binaries and identify the exact linked source before accepting
notice coverage. The manager's notice list alone cannot clear the module.

[Desktop #52](https://github.com/gonz0w/aether-desktop/issues/52) needs
a paired rebuild with the selected process inputs, verified wrapper
calls, exact X11 alias and private `/tmp/f` separation. Capture the
Desktop revision and edits, link inputs, tools, configuration, both ELF
identities and a notice map for each. Compare any replacement against a
new pkg-mgr selection separately. Preserve the frozen four-package record.

## Paired rebuild for the replacement selection

[Desktop #52](https://github.com/gonz0w/aether-desktop/issues/52) supplied
a new pair. An independent local build from a clean detached worktree at
`1700348073f255b19c2c3f645bec06d5a55f01e0` reproduced the two files,
both notices and the entire receipt byte for byte. This observation
uses a separate development selection. Keep the older ledger, payload
report and guest evidence above bound to their original bytes.

| Output | Bytes | SHA-256 |
| --- | ---: | --- |
| fvwm3 | 3,749,736 | `3dbe46d50ef9d6706dfdf1351447d4abd98883b45e8b32138377ea8e341f33e2` |
| FvwmMFL | 328,376 | `252f50c938c02f3074e5ab84eaf012f800767a53d49967722ae097c4f1686e0c` |
| cJSON-LICENSE.txt | 1,121 | `3384d75264549cd04a5c00538a15871785f3f6ba60a779781df747d591655892` |
| compiler-rt-LICENSE.TXT | 16,708 | `1a8f1058753f1ba890de984e48f0242a3a5c29a6a8f2ed9fd813f36985387e8d` |
| receipt.json | 1,305 | `3564f5f29dd4e060c8117c7d6483445aaf97a4c7117ed3d22e247b94e5b24290` |

Use Desktop's AETHER-PACKAGING.md process build with Aether
`8e58516fdcd9838de9cbf69e17e6cc6e1fc81ced`, the guarded SDK, the
648-file client tree above, compiler-rt 21.1.8 and a freshly built desktop
runtime. Select Meson 1.9.1, Ninja 1.13.0 and local Go 1.27.4. The default
Go 1.27.0 failed the version check. The isolated export needed the
userland build directory and boot dependencies for the host checks.

**Output location matters.** Set the output to
`builddir/port52-installed/candidate` under the Desktop source root.
An initial sibling output embedded paths such as `../desktop/fvwm/events.c`
instead of `../../../fvwm/events.c`. Its manager was 16 bytes larger
(SHA-256 `ecdbfda3e2e23379dcd6eafb2353d68f88b47c789dfa620e5f7a77c19262741b`).
Reject it even though the module matched and the host loader passed.
Changing only the output layout reproduced the selected pair. This does
not establish path-independent builds.

All 38 focused Desktop tests and `make check` passed. Disassembly of
both call sites above now shows `0x541b` passed to `__wrap_ioctl`.
Aether's host traffic checks covered the exact X11 alias, rejected path
variants and readable-count errors. Both loader modes passed using the
producer's one-line test fixture addition `const total_ticks: u64 = 0;`
in tests/desktop_loader.zig. The fixture is outside the executable inputs.

Compared with the frozen selection, [Origins #26](https://github.com/gonz0w/Aether-origins/issues/26)
at `63c545da1df6da1a6d69a727ff7256933584affd` adds only the complete
libs/cJSON.c header as a 0644 notice under aether-desktop, required by
fvwm-mfl. The ledger SHA-256 is
`626066d5f9cdeca1e06aa22f2321d42ef7aa05455fd89f090ef7cf0b5af0c9bd`.
The observed pkg-mgr receipt
`9241b8c841cce565b3ce481382868571f6818ffc33374e3995b1381d273e91da`
binds that ledger and covers 126 distinct inputs and paths. Only the two
0755 executable hashes changed among existing inputs. These results cover
the named attribution and local reproduction. They supply no general
license clearance, production approval or live guest result. Require
fresh persistence and session evidence for this selection from
[Aether #246](https://github.com/gonz0w/Aether/issues/246).

## Observation identifiers

SHA-256 values identify private records for follow-up. No private inputs
are required to run the report.

| Record | SHA-256 |
| --- | --- |
| Later installed manifest | `d826f501440c8495f7d141772d2093b25549120adee15ff66e216f581edaffaa` |
| Later server receipt | `b1d58186b4c08f45c7a5c24d817a940fb4bba2118f03fa89dec5123229326889` |
| Descriptor archive | `055f9677370feae6a4639847ca85ad994e00891162451b52ce27f62f169a8c40` |
| SDK checksum list | `f6bc6d6da3b051e1e4617e60ae256cbd35d193b608631ac29f7c42dbe73b13dc` |
| Candidate B receipt | `580a79e672fcdc5492173736527ec962ba46adbbaaea125cdac01d710cf34a48` |
| Checked Go receipt | `b13102d6479d31af4c95881b094f070cd74edff27e36794eb185d7a8e7986632` |
| Staging Go build receipt | `cf092722eef55bcd067d67e421bdff9ed699b41353c3c1fc87d848c7c623b157` |

No build, guest, installation, advisory clearance or independent provenance
decision occurred here. Keep #29, #12 and #48 separate.

## Xvfb follow-up on the same selection

Four additional local server records identify the expected installed ELF
and the same 2,700,740-byte server archive. The following SHA-256 values
identify the full server records in observation order.

- `240457c29e85587ea07bfa5a2991f0d59d4766a2ce07e4b8f78173acd434d867`
- `5f3847c372a95ecafd6b51b0d48beac887ffedecdf92b72dd6d8b1541de812bf`
- `31d28e8ec7a541a1af967e69afec482a17e3fce735ae8555c4ac3a225a522014`
- `29c2671d46d750f185f52fd90efba710725bc724421799a8aad3e51f03723f98`

For each run, follow the receipt names in the server, dependency and keymap
logs. Check the installed ABI, absence of compile failures and all recorded
statuses (566 server, 224 dependency and 42 keymap checks per run).
Compare the server command and status arrays after replacing only the
run-specific descriptor archive path with a common placeholder. They agree.
Among the server output entries only the link map differs. The map bytes
were unavailable to explain the differences. These observations share
the same toolchain and cannot count as independent builds.

### What the records establish

- All 15 ledger archive names and digests correspond to pins in the
  [X11 recipes](https://github.com/gonz0w/Aether/tree/1a954385fe0ccc7ad14df58f230ddd347bef75d2/userland/experiments/x11).
  Local archive bytes matched again. The keymap receipts agree with the
  embedded keymap pin. Dependency receipts for Xfont2, fontenc, zlib and
  pixman and the Xau build log match the five archive pins checked before
  linking. The commands name those five inputs. Other preparation inputs
  such as XCB should not be counted as directly linked archives.
- Each runtime record matches the SDK seal, 240 member hashes, build
  receipt, libc and tool lock. Rehashing the six named server tools matched
  the lock, including Clang and LLD. The lock digest is
  `2c72123a27ec11e2bdcae7e334be6493176ba6643f517a1478d5b55565547ac7`.
  This leaves host library and bootstrap provenance open.
- Each installed manifest matches the same 154 repository files and
  descriptor digest. Each link command names its run's descriptor path.
  The 12 runtime source digests agree with Git. The installed recipe
  changes server locking, event limits, stage reporting and Xtrans
  directory handling, embeds the keymap and selects the installed entry
  and runtime wrappers. Keep these adaptations distinct from the original
  upstream archives.
- Three retained package pair records agree on both package pins and the
  set of four executable digests. One accompanies a failed guest attempt.
  None establishes persistence. All four accompanying Go receipts agree
  on the same 20 sources, host archive and output. The Go admission check
  also reads admission.zig and kernel/native_elf.zig outside that list.

### Where the trace stops

The [server recipe](https://github.com/gonz0w/Aether/blob/1a954385fe0ccc7ad14df58f230ddd347bef75d2/userland/experiments/x11/server.py)
checks the supplied manifest before compilation and again after linking.
The full server records omit the supplied manifest digest. The manifests
include server.py and installed.py but omit build.py, dependencies.py
and keymap.py. Matching a recipe at the selected commit cannot identify
the exact helper bytes used in a historical run.

For the next authorized Aether build, retain the original ELF and link
map. Have the producer record the actual manifest digest, helper and
adaptation digests, input archives, generated and transformed inputs,
tool and SDK identities, linked archive hashes and output hashes together.
Compare the retained ELF directly with the pkg-mgr pin. Preserve any new
selection for separate review. No retrospective producer attestation or
source approval follows from this comparison.

## Go client follow-up on the installed selection

[Origins #49](https://github.com/gonz0w/Aether-origins/issues/49) · **Executable
identity matched. Bootstrap provenance on hold.** This supersedes the earlier
request to recover the Go executable. It does not change the offline report's
scope or the package pins.

### Compiler archive

The [release index](https://go.dev/dl/?mode=json&include=all) matched both
Go 1.27.2 archives by size and SHA-256. The source archive digest was
`03495da2ba64894d40f5c4992e49454fa78b50690604ff92b6afff5081b76e62`.
The Darwin arm64 archive matched the ledger and fit.py at
`76812b213b1b2302c978d28fa52fa92d541704b9e7d9d5db8002c50e4018c4c5`.

- The [release tag](https://go.googlesource.com/go/+/refs/tags/go1.27.2)
  identified commit `022c8636110ebac86a9b88724cda168ed713c21f`. Reconstructing
  Git objects from the [mirror archive](https://github.com/golang/go/tree/022c8636110ebac86a9b88724cda168ed713c21f)
  reproduced tree `a2409750556ae73b4831625055df5a289e947f69`.
  The source distribution contains 15,636 matching files. The 14 omissions
  are .gitattributes, .gitignore and 12 .github files. Release modes matched
  [distpack](https://github.com/golang/go/blob/022c8636110ebac86a9b88724cda168ed713c21f/src/cmd/distpack/pack.go),
  including 19 executable-bit differences from the mirror.
- The compiler distribution includes all 15,636 files with identical bytes
  and modes. Its 21 additions are five byte-matched runtime header copies,
  six generated Go files and ten host executables. The generated files and
  executables were not independently rebuilt.
- Both detached signatures verified with gpgv against the
  [published key](https://dl.google.com/linux/linux_signing_key.pub) in
  isolation. Signing subkey `0E225917414670F4442C250DFD533C07C264648F`
  belongs to `EB4C1BFD4F042F6DDDCCEC917721F63BD38B4796`. No key was enrolled.
  Sandboxed codesign reported unavailable authority and invalid signatures.
  The host repeated strict verification on the same ten files with macOS
  trust services. All passed under Google LLC, team EQHXZ8M8AV. Retain both
  results. Neither the mirror nor Apple developer identity establishes a
  separate build from that revision.

### Direct executable comparison

Export the [Aether recipe](https://github.com/gonz0w/Aether/tree/089a0a0b51889e0f7b49370ea382d06a98c70e72/userland/experiments/go-runtime)
with kernel/native_elf.zig and the installed pkg-mgr fixture from that same
revision. The private offline development run used Python 3.14.7, Zig 0.16.0
and the pinned compiler, with fresh output and caches. All exported files
matched Git and the receipt's 20 listed sources matched disk. Separately
bind the loader inputs omitted from that list.

| Observation | SHA-256 |
| --- | --- |
| go-runtime/admission.zig | `b69af378d0374f23328e02bc9aaf6d0d2811e25473823cce0db6cd77a495d02e` |
| kernel/native_elf.zig | `db8db2fce8ca0f00e1d46faab09aa3239379f0f2036c98999d98f525aed22649` |
| Private build receipt | `65ea48669b99a91a349316bca4f6a477f9b703b5e8b18c6fe0ab4ab989eed19e` |
| Retained go-command-client | `f72984031adc095ff8573adc46a17bfe535641bc7cd2f8023635e88b37eb5058` |

All 14 recorded commands, four host tests and loader admission passed.
The retained 28,410-byte ELF matched both pkg-mgr and the frozen receipt.
Admission reported 53 pages. No target execution or installation occurred.

The [Go rebuild report](https://go.dev/rebuild) captured for this review
did not include 1.27.2. Require independently authenticated evidence
connecting this exact compiler archive to the reviewed revision under the
[source policy](../../contracts/SOURCE-CONFIDENCE.md). Review generated
files, bootstrap chain, signer authority and current advisory coverage
before requesting admission. No approval transfers from an output match.

## Go compiler reconstruction

[Origins #49](https://github.com/gonz0w/Aether-origins/issues/49) · **Local
reconstruction passed. Source admission remains on hold.** This closes the
earlier local reproduction gap for the six generated files and ten tools.
Keep the original signed distribution and the local rebuild distinct.

### Inputs and method

On 2026-12-24, we rechecked the preserved source and signed Darwin arm64 archive
against the preceding SHA-256 pins. The source corresponds to the reviewed
Go 1.27.2 tree above. The development build used the installed Homebrew
Go 1.27.0 bottle as GOROOT_BOOTSTRAP. Its go driver SHA-256 was
`71c4991041d8e44975c882e4f72005719c958013d3340dc665a3808b72ddf702`.
The pinned 1.27.2 compiler was only a comparison input.

The private build used a fresh source tree, home, temporary directory,
GOPATH and build cache. We ran make.bash with -distpack from src for
darwin/arm64 with two workers, local toolchain selection and module downloads
disabled. The regenerated source archive was byte-identical. The rebuilt
Darwin archive SHA-256 was
`28e54038a36e9610317467abdba0ae6599fd8aa9250f6308fac1a171140b067d`.
Its raw digest differs from the signed release. Never substitute it for
the original pin.

### Distribution comparison

Following [Go's macOS comparison rule](https://go.dev/blog/rebuild),
compare the entire member set and account separately for signatures.
All 17,373 entries agreed on name, type, permissions, owner, group and
modification time. Of 15,657 regular files, 15,647 matched directly,
including the six generated Go files and five header copies.

The ten exceptions were go, gofmt, asm, cgo, compile, cover, fix, link,
preprofile and vet. Each pair had the same signature offset. The local
comparison required a terminal signature within the final link-edit
segment. It compared the complete prefix by SHA-256 after accounting
for only the signature length and the link-edit file and virtual sizes.
In these pairs the release rounded the virtual size to 16 KiB and the
rebuild used the exact file size. No other prefix differences remained.
The original signed files were unchanged. The earlier macOS verification
covers the publisher signatures separately.

Controls rejected a missing member, altered content, changed permissions,
a changed executable byte and a truncated signature. The private comparison
script SHA-256 was
`434e48d8d567aef57831ccf63236580aeefabb22f22a32998c8d444f256331e7`.
The paired member inventory SHA-256 was
`f5f71e2925df4eb19b0b84a7ef62708df02618a09f5e466423f9b058d7368e16`.

### Installed client replay

We rechecked the previous Aether export and used its fit.build installed profile
with the separately pinned reconstruction in fresh scratch. This comparison
calls the build function directly. The standard producer still requires the
original archive. All 14 recorded commands succeeded, including the existing
loader test at 53 pages. The resulting 28,410 bytes were identical to the
previously retained client and matched pkg-mgr. The private replay record
SHA-256 was `a8f9034423da8badf34896e1818e1cff20c75651781d9c1f64f24d6dd3d6c923`.
The separate host test suite and guest execution were outside this replay.

The seed is a different Go version from another distribution. It shares
Go lineage and its own bootstrap chain remains unverified. This local
experiment supplies reproducibility evidence only. The
[source policy](../../contracts/SOURCE-CONFIDENCE.md) still requires two
independently authenticated statements binding the exact signed archive
to its revision, signer review and the remaining admission checks.

## Go bootstrap authentication

[Origins #49](https://github.com/gonz0w/Aether-origins/issues/49) · 2026-12-24 · **Hold**.
Two Homebrew publication statements verified for two distinct bottles.
Neither names the selected Google Darwin archive as its subject. Neither
asserts that the builder checked the Go source revision against that archive.
The earlier reconstruction stands. No trust root or release pin changed.

### What the attestations cover

For each SHA-256 below, retrieve the exact bottle from the Homebrew registry
and the GitHub attestations for that subject in Homebrew/homebrew-core.
Each lookup returned three identical bundles. Count each set once.
Use GitHub CLI 2.98.0 with its standard Sigstore roots, stored separately
for offline verification. Require the Homebrew/homebrew-core repository,
GitHub Actions OIDC issuer, GitHub-hosted runner, exact workflow certificate
identity for .github/workflows/publish-commit-bottles.yml on refs/heads/main
and the corresponding workflow source digest. Check the signed subject
against the bottle bytes. Rekor times fell within the certificate intervals.
Wrong issuer and revision controls failed. The seed bundle also failed
against the Google archive. The initial check without available trust
metadata failed. The verification used CLI defaults for fetching roots,
without independent Origins enrollment or a separate revocation assessment.

| Bottle | SHA-256 | Signed workflow revision | Rekor time (UTC) |
| --- | --- | --- | --- |
| Go 1.27.0 | `7e059927dfd466ed7beeedded750b3e5446624363f9d0b42932e05af4fd466ce` | `3c20a0e969494e02b464586d9e52773df3d51975` | 2026-08-21 04:58:59 |
| Go 1.27.2 | `b9db31a0d9486338e059fbfbd5ce6c7cabff043019c70fd7052d134a542bd5d8` | `dcf705ce468518c7b1961fae6174f43e78bf3533` | 2026-10-09 00:35:03 |

The [seed workflow](https://github.com/Homebrew/homebrew-core/blob/3c20a0e969494e02b464586d9e52773df3d51975/.github/workflows/publish-commit-bottles.yml)
checks out the PR separately and attests bottle files. Its workflow
revision still carried Go 1.26.7. The [publication run](https://github.com/Homebrew/homebrew-core/actions/runs/32448786000)
reported a failed upload job. Its individual steps were unavailable.
Do not infer successful completion from the signature. The
[merged formula](https://github.com/Homebrew/homebrew-core/blob/d720de1353f63ddd7d6d723c9571967f7963e177/Formula/g/go.rb)
matches the embedded 1.27.0 recipe after removing the added bottle block,
which pins the verified digest. The merge is separate from the attestation.

### Seed and upstream checks

All 15,568 regular files under the installed seed's libexec matched their
bottle bytes, including the driver, compiler, assembler and linker recorded
before reconstruction. The two command symlink targets matched. The installed
SBOM differs from the packaged one, adding installation metadata, compiler
and bottle records. The install receipt is local. Neither serves as a trust root.

The embedded recipe selects Go 1.27.0 source and Go 1.24.13 Darwin arm64
as its own bootstrap. Both retrieved archives matched the release index and
recipe. Their detached signatures verified under the same
[Google primary key](https://www.google.com/linuxrepositories/) as the
1.27.2 archives. This identifies one signing authority across the chain.
The workflow statement does not prove actual consumption of those inputs.

| Archive | SHA-256 | Git revision | File comparison |
| --- | --- | --- | --- |
| Go 1.27.0 source | `7002403d7cc44529ef6d26f69a44818263395ead7c16c05a5808ae047ebeb0e5` | `8af21751f066eced273ca3ce49506b366847c623` | 15,615 common files matched, 19 executable-bit differences |
| Go 1.24.13 Darwin arm64 | `f282d882c3353485e2fc6c634606d85caf36e855167d59b996dbeae19fa7629a` | `96e4e2b1616c3c59577d48abcf2823bf1fdcd2e2` | 14,147 common files matched, 17 executable-bit differences and 32 distribution additions |

Both reconstructed Git trees matched the canonical tag metadata. Both
archives omitted 14 Git or GitHub metadata files. The older toolchain's
additions and mode differences remain outside the byte matches. No
independent rebuild of the older bootstrap occurred.

### Independent distribution comparison

The [1.27.2 publication](https://github.com/Homebrew/homebrew-core/actions/runs/37865385075)
had a successful upload job. Its [formula](https://github.com/Homebrew/homebrew-core/blob/c3f28069dc2318bc4f4abb201fab91516410975c/Formula/g/go.rb)
pins the reviewed 1.27.2 source digest and the same 1.24.13 bootstrap
as the seed recipe. Eight tools matched the local reconstruction
byte for byte, including compile, asm and link. The go and cgo binaries
differed even after accounting for signing. The two generated zdefaultcc.go
files use Homebrew's cc and c++ defaults. This is consistent with the
recipe but does not establish the cause of every binary difference.
The recipe removes 67 test data files. LICENSE and README.md matched at
the bottle root. Do not substitute this distribution for the selected archive.

### Remaining decision

The [1.27.2 tag](https://go.googlesource.com/go/+refs/tags/go1.27.2)
points directly to the reviewed commit. The GitHub mirror reported the
commit unsigned. Queries for the exact signed compiler and source archive
digests in golang/go, actions/go-versions and Homebrew/homebrew-core
returned HTTP 404. Those results provide no usable statements and cannot
establish global absence. The two Homebrew statements share a publisher,
and the seed ultimately depends on another Google release.

The [source policy](../../contracts/SOURCE-CONFIDENCE.md) still requires
two independently authenticated statements covering the exact selected
archive, version and source revision with independently checked derivation.
No qualifying pair was established. Preserve the failed job and all
nonmatches. Further copies of the same checksums cannot close this gap.

## Go and cgo compiler defaults

[Origins #49](https://github.com/gonz0w/Aether-origins/issues/49) ·
**The Homebrew differences are reproduced. Go remains development only.**
Cam retained the production hold. This comparison resolves the two binary
differences in the earlier [distribution comparison](#independent-distribution-comparison).
It leaves the authentication decision unchanged.

We repeated the [compiler reconstruction](#go-compiler-reconstruction) from
fresh source with the same Go 1.27.0 seed and separate caches. The only
build settings changed were `CC=cc` and `CXX=c++`, taken together from the
[Homebrew recipe](https://github.com/Homebrew/homebrew-core/blob/c3f28069dc2318bc4f4abb201fab91516410975c/Formula/g/go.rb).
Go's [dist generator](https://github.com/golang/go/blob/022c8636110ebac86a9b88724cda168ed713c21f/src/cmd/dist/buildgo.go)
writes those choices into cmd/go/internal/cfg/zdefaultcc.go and
cmd/cgo/zdefaultcc.go. The original build selected clang and clang++ on Darwin.

The source archive reproduced exactly. Between the two local Darwin
distributions, only those two generated files and the go and cgo executables
changed among 15,657 regular files. File modes, times and numeric owners
and groups agreed. The new distribution SHA-256 was
`821519cac63d56f0bc974de5adbed10c1470e5130e27b921cadb1dc19edbcd31`.

| Tool | Original local SHA-256 | Local with Homebrew defaults and attested bottle SHA-256 |
| --- | --- | --- |
| go | `8aebfed5ca983beae5d733bbd90f7f48f62996ff1a6dba8f751cd74e4ffeeb4a` | `fc32e163235c4b98a67a7caae7cbd60c73f706cbd6138ff7bcf6c9d60d5e3312` |
| cgo | `eacc9352f2d14aa03e6fe86d484fc7cef6129436e0a3d44d1c1191cf28fc3613` | `e519127479daeb59d1e54f8436acfb5d9f19d183e6516ba8bb86853507539c1c` |

All ten executables and both generated files matched Homebrew byte for
byte without signature adjustments. All 15,590 comparable regular files
matched by digest after mapping LICENSE and README.md to the bottle root.
The 67 test data omissions remain as documented. This comparison excludes
Homebrew packaging metadata and symlinks. Substituting the original,
truncating or changing one byte in each of the four files failed all
12 controls.

With the same installed client profile and cgo disabled, all 14 recorded
commands passed. The 28,410-byte ELF matched the previous client byte for
byte and passed loader admission at 53 pages. Private replay SHA-256
`f6af1ce35425b541cc894eb431874797053088656e3fbfa53f53d5629c0b9b7c`.
No guest or cgo-enabled workload ran. Keep the original compiler pin.
Reproducing another distribution's choices does not authenticate the
selected Google archive or establish an independent bootstrap chain.
