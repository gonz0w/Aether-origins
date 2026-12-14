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

**Status: local source-store fixture, initial package authoring tree and draft distribution contracts.** No source repository server,
production TUF verifier, integrated package recipe, deployment or native package support is implemented.
The [package tree](packages/README.md) tracks 19 archives, including [developer tools](packages/BUILD-TOOLS.md), and draft recipes
for [GNU Make](packages/base/make/4.4.1/README.md), dash, Toybox, [grep and cut](packages/base/toybox-dev/0.8.14/README.md) and [standalone wc](packages/base/wc/0.8.14/README.md). [Prepare five offline archives](packages/README.md#prepare-the-native-import-sources)
for Aether's native package tools or [see what the development image can install](docs/PKG-MGR.md#development-image).
No binaries are distributed by this project in the initial scope.

Start with [project policy and Agent Temper adoption](PROJECT.md),
[product intent](.planning/PROJECT.md), [architecture](docs/ARCHITECTURE.md),
[authoritative work records](.planning/ROADMAP.md) and [dated evidence history](.planning/STATE.md).

| Reader need | Document |
| --- | --- |
| Try the private object fixture | [Commands, limits and recovery](docs/contracts/LOCAL-STORE.md) |
| Read the host command manual | [source-store(1)](docs/man/man1/source-store.1) |
| Understand trust and storage | [Security](docs/SECURITY-DESIGN.md), [storage](docs/STORAGE.md) |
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
