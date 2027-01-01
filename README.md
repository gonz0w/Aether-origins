# Aether-origins

## System source organization — 2026-10-22

The maintainer consolidated kernel, userland, sys-init and pkg-mgr into the
[Aether system repository](../Aether/docs/REPOSITORY.md). Kernel sources remain
at its root; the other components are `userland/`, `sys-init/` and `pkg-mgr/`.
Use these paths for new work; the original sibling checkouts may be removed.
Component names and backlog IDs still identify responsibilities, not repositories.
All four components target Aether only; other-OS product support and portability
qualification campaigns are retired. Host tools/tests and POSIX conventions remain
useful development inputs. Preserve capability boundaries, exact native contracts,
release pins, upstream source and historical evidence. This organizational change
is not native acceptance or release qualification.


Origins is Aether's source package collection. Start in the
[package tree](packages/README.md) to find upstream sources, build options,
patches, recipes, tests and staging instructions. Aether's pkg-mgr runs
the builds and manages installed packages. Forgejo on the maintainer's
Proxmox homelab is the planned home for the collection.

**Development status.** Aether's [GNU Make trial](docs/evidence/make-disk/RESULTS.md)
used a pinned Origins source record and a separate offline archive. The guest
installed the package and ran its version check after a cold boot. Origins
still has a local source-store fixture, draft recipes and proposed distribution
contracts. Repository serving, production TUF verification and deployment remain open.
The [package tree](packages/README.md) tracks 170 top-level upstream archives.
See [Rust, Go and offline Helix inputs](packages/inputs/README.md),
[developer dependencies, shell utilities, diagnostics and administration](packages/HEADLESS-CATALOG.md),
[headless tools and libraries](packages/README.md#headless-source-candidates)
and [developer tools](packages/BUILD-TOOLS.md). The [recipe drafts](packages/README.md#recipe-drafts)
cover IANA time zone sources, Meson and Python build inputs (Setuptools, Flit Core, build, installer, packaging and pyproject_hooks),
hwdata and smartmontools databases, libtasn1, libcbor, GDBM, libb2, GNU Parallel, Zsh developer completions, GNU bc and dc, tmux, libedit, attr, acl, libestr, libfastjson, libmd, libbsd, popt, Nettle and Hogweed, librelp, libgpg-error, build-host Bash, Coreutils tail and sort, logrotate, libpipeline, libpsl, libxslt, libidn2, GNU libiconv, libunistring, GMP, MPFR, GNU MPC, libffi, mpdecimal, libevent, libuv, PCRE2, SQLite, RHash, fzf, shfmt, direnv, yq, ripgrep, fd, bat, eza, hyperfine, procs, bottom, dust, duf, rclone, libxml2, Brotli decoding, nghttp2, nghttp3, ngtcp2, ncurses, Zsh, mawk, jq, Oniguruma, GNU time, GNU which, Expat, libyaml, JsonCpp, utf8proc, Flex, Bison, gperf, re2c, pkgconf, Ninja, Autoconf, Automake, Libtool, GNU tar, static libarchive and libzip, GNU grep, findutils, gawk, less, tree, GNU patch, diffutils, sed, M4, bzip2, gzip, XZ, Zstandard, [LZ4](packages/base/lz4/1.11.1/README.md), [xxHash](packages/base/xxhash/0.8.4/README.md), [GNU Make](packages/base/make/4.4.1/README.md), dash, Toybox, [grep and cut](packages/base/toybox-dev/0.8.14/README.md) and [standalone wc](packages/base/wc/0.8.14/README.md). [Prepare five offline archives](packages/README.md#prepare-the-native-import-sources)
for Aether's native package tools or [see what the development image can install](docs/PKG-MGR.md#development-image).
No binaries are distributed by this project in the initial scope.

Start with [project policy and Agent Temper adoption](PROJECT.md),
[product intent](.planning/PROJECT.md), [architecture](docs/ARCHITECTURE.md),
[GitHub Issues](https://github.com/gonz0w/Aether-origins/issues) and [dated evidence history](.planning/STATE.md).

| Reader need | Document |
| --- | --- |
| Try the private object fixture | [Commands, limits and recovery](docs/contracts/LOCAL-STORE.md) |
| Read the host command manual | [source-store(1)](docs/man/man1/source-store.1) |
| Understand trust and storage | [Security](docs/SECURITY-DESIGN.md), [storage](docs/STORAGE.md) |
| Compare version and approval policies | [Distribution practices and a private Origins review pilot](docs/research/SOURCE-APPROVAL.md) |
| Compare a synthetic release and a tag export | [Offline quarantine and hold receipts](docs/contracts/QUARANTINE.md) |
| Choose vanilla shell and utility candidates | [Normal and rescue command map](packages/SHELL-CORE.md) |
| Compare system shell candidates | [Provider requirements and Dash hold](docs/evidence/shell-providers/RESULTS.md) |
| Review the original 140 candidates | [Provenance screen and shortlist](docs/evidence/provenance-screen/RESULTS.md) |
| Replay a retired archive comparison | [c-ares tree comparison and remaining gaps](docs/evidence/cares-reconstruction/RESULTS.md) |
| Review an existing library for admission | [zlib 1.4 evidence and blockers](docs/evidence/zlib-review/RESULTS.md) |
| Assess independent evidence for a source | [Admission policy](docs/contracts/SOURCE-CONFIDENCE.md) and [Dash assessment](docs/evidence/dash-confidence/RESULTS.md) |
| Review provider dates and evidence gaps | [Offline advisory snapshots](docs/contracts/ADVISORY-SNAPSHOTS.md) |
| Trace exact inputs to their consumers | [Source coverage and review limits](docs/contracts/SOURCE-COVERAGE.md) |
| Compare two offline build receipts | [Rehearse the build evidence review](docs/contracts/BUILD-EVIDENCE.md) |
| Trace affected builds and review a replacement | [Rehearse withdrawal and recovery](docs/contracts/WITHDRAWAL.md) |
| See when a review would need to be repeated | [Inspect the decision draft](docs/contracts/DECISION-DRAFT.md) |
| Compare fictional releases with dated coverage | [Review a version proposal](docs/contracts/VERSION-REVIEW.md) |
| Review the installed desktop separately | [Desktop sources and approval gaps](docs/DEVELOPMENT.md#installed-desktop-review) |
| Inspect the catalog and its evidence gaps | [Run the offline source inventory](docs/DEVELOPMENT.md#offline-source-inventory) |
| Review OR-02 source contracts | [Source records](docs/contracts/SOURCE-RECORDS.md), [trust/overlays](docs/contracts/TRUST-OVERLAYS.md), [ownership packet](docs/contracts/OR-02-REVIEW.md) |
| Prepare pinned dash without execution | [Bounded host research intake and SDK gate](docs/contracts/DASH-INTAKE.md) |
| Prepare the first source handoff | [Candidate, owner gates and byte walkthrough](docs/contracts/FIRST-HANDOFF.md) |
| Evaluate authenticated publication | [TUF implementation comparison](docs/contracts/TUF-EVALUATION.md) |
| Plan the homelab | [Deployment preparation](docs/HOMELAB.md) |
| Plan upstream sources and feature choices | [OR-08 stories](.planning/ROADMAP.md), [source/patch/options policy](docs/contracts/DESKTOP-SOURCE-OPTIONS.md) |
| Study the native desktop POC | [NVIDIA-gated feasibility](docs/research/DESKTOP-POC.md), [core source dossiers](docs/research/DESKTOP-CORE-SOURCES.md) |
| See the selected headless system | [Base membership, secure defaults and smaller rescue image](docs/BASE-PACKAGES.md) |
| Integrate pkg-mgr | [Compatibility plan](docs/PKG-MGR.md) |
| Review design choices | [Architecture decision](docs/decisions/0001-source-distribution.md), [research](docs/RESEARCH.md) |
| Contribute and verify | [Contributing](CONTRIBUTING.md), [development](docs/DEVELOPMENT.md), [standards](docs/STANDARDS.md) |

With Python 3.10+, ShellCheck and a POSIX shell, run `sh tests/check.sh` from this checkout.
Checks use vendored standards without network or sibling checkouts. They verify
scaffold integrity/reference cases and host object-storage behavior, not authenticated
distribution security or deployment.
Installing an Origins package from the network remains open under OR-04/05.
Original work is [BSD-2-Clause](LICENSE); upstream packages retain their own terms.
See [security reporting status](SECURITY.md) before publication.

## Git workflow

Review [the local Git workflow](.githooks/README.md), then run
`python3 .githooks/setup.py` after cloning. Hooks are opt-in per clone;
run the owning quality checks before integration. No origin is configured yet.
